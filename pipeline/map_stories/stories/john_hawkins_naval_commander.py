"""John Hawkins, 1532-1595 — map story builder (schema 3, exploration).
Sources: Wikipedia, "John Hawkins (naval commander)" and "Battle of San Juan de Ulua", read through brief and research.
Anchors: Plymouth, Dakar, Borburata, Riohacha, Fort Caroline, San Juan de Ulua from their P625; Puerto Plata, Cacheu,
Margarita, Monte Cristi, La Isabela from the places tool. Reconstructed: every sea route (waypoints are the usual
sailing tracks, not logged courses), the Atlantic return legs, the 1588 Channel area and the 1595 course to Puerto Rico.
Left out: nothing on the far side of the 180th meridian is involved."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain, site

PLY = (-4.142, 50.371)
TENERIFE = (-16.25, 28.47)
CAPVERT = (-17.52, 14.745)
DAKAR = (-17.432, 14.673)
CACHEU = (-16.165, 12.274)
SIERRA = (-13.4, 8.4)
PTA_PLATA = (-70.693, 19.798)
MONTE_CRISTI = (-71.66, 19.88)
ISABELA = (-71.074, 19.884)
MARGARITA = (-63.91, 11.3)
BORBURATA = (-67.963, 10.55)
RIOHACHA = (-72.91, 11.6)
FORT_CAROLINE = (-81.45, 30.39)
ULUA = (-96.1325, 19.2075)
SAN_JUAN_PR = (-66.1, 18.6)

OUT = [PLY, (-6.5, 48.5), (-10.5, 43.5), (-10.5, 37.5), (-14.0, 32.0), (-16.0, 28.6)]
TO_AFRICA = [(-16.0, 28.6), (-17.6, 21.0), CAPVERT]
GUINEA = [CAPVERT, (-17.5, 11.8), SIERRA]
V1_ATL = [SIERRA, (-25.0, 9.0), (-45.0, 12.0), (-60.0, 17.0), (-67.0, 20.8), (-70.4, 20.3), PTA_PLATA]
V1_COAST = [PTA_PLATA, ISABELA, MONTE_CRISTI]
HOME = [MONTE_CRISTI, (-72.5, 21.8), (-74.0, 25.0), (-70.0, 31.0), (-50.0, 40.0), (-25.0, 46.0), (-9.0, 48.8), PLY]
V2_ATL = [SIERRA, (-30.0, 9.0), (-50.0, 11.0), (-62.0, 12.0), (-65.0, 11.9), BORBURATA]
CARIB_W = [BORBURATA, (-68.5, 12.7), (-70.5, 12.7), (-72.0, 12.2), RIOHACHA]
TO_FLORIDA = [RIOHACHA, (-76.0, 14.5), (-80.5, 17.0), (-84.0, 19.5), (-85.4, 21.8), (-84.5, 23.6), (-82.0, 24.8),
              (-80.2, 26.5), (-79.9, 29.0), (-80.9, 30.4), FORT_CAROLINE]
HOME2 = [FORT_CAROLINE, (-79.0, 33.0), (-65.0, 38.0), (-45.0, 43.0), (-25.0, 47.0), (-9.0, 48.8), PLY]
V3_COAST = [CAPVERT, (-17.2, 12.4), CACHEU]
V3_BACK = [CACHEU, (-17.5, 11.5), SIERRA]
V3_ATL = [SIERRA, (-30.0, 9.0), (-50.0, 11.5), (-60.0, 12.0), MARGARITA]
MARG_BORB = [MARGARITA, (-66.0, 11.7), BORBURATA]
TO_ULUA = [RIOHACHA, (-76.0, 14.5), (-80.5, 17.0), (-84.0, 19.5), (-85.4, 21.8), (-87.5, 22.6), (-91.0, 22.6),
           (-94.5, 21.0), (-96.0, 19.5), ULUA]
HOME3 = [ULUA, (-93.0, 23.0), (-88.0, 24.5), (-82.0, 25.0), (-79.8, 27.5), (-70.0, 33.0), (-45.0, 42.0), (-22.0, 47.0),
         (-9.0, 48.8), PLY]
V4 = [PLY, (-6.5, 48.5), (-10.5, 43.5), (-12.0, 36.0), (-25.0, 29.0), (-45.0, 24.0), (-62.0, 20.0), SAN_JUAN_PR]

ENG = ("Elizabeth I of England", "Q7207")
SPAIN = ("Spanish West Indies", "Q12213222")


def build() -> dict:
    st = Story()
    plyents = [ent("Plymouth", "Q43382", role="home port")]

    st.step("plymouth", "A Plymouth shipping family", "1532 to 1561",
            """John Hawkins was born in Plymouth, probably between late 1532 and early 1533, the second son of a family of shipbuilders and captains. His father William had been the first Englishman to sail to Brazil. John worked with his brother in shipping and privateering, then took his share of the business and moved to London about 1559. He married Katherine Gonson, daughter of a navy administrator. Voyages to the Canary Islands before 1561 taught him how people seized on the Guinea coast were being sold in the Spanish Caribbean.""",
            date=when(1532, end=(1561,)), camera={"center": [-12.0, 40.0], "zoom": 3.4},
            entities=plyents + [ent("William Hawkins", "Q18531374", role="father"), ent("Canary Islands", "Q5813", role="where he learned of the trade")])
    st.state("plymouth", active=True)
    st.put("hawkins", at=list(PLY))

    st.step("v1out", "The first voyage to Guinea", "1562",
            """In 1562 Hawkins sailed with three ships, Saloman, Jonas and Swallow, for the African coast. He had formed a syndicate of backers that included Sir William Winter, Sir Lionel Duckett, Sir Thomas Lodge and his father-in-law Benjamin Gonson. Working down the coast as far as Sierra Leone, he seized people and enslaved them as he went, around 300 in all. The exact route the ships took is not given in the sources, so the track shown here follows the usual sailing course by the Canaries and Cape Verde.""",
            date=when(1562), camera={"center": [-12.0, 25.0], "zoom": 3.0},
            entities=plyents + [ent("Sierra Leone", "Q1044", role="where the captives were taken"), ent("Benjamin Gonson", "Q4888716", role="backer")])
    st.state("route1", active=True, line=chain(OUT, TO_AFRICA, GUINEA))
    st.state("sierra", active=True)
    st.put("hawkins", at=list(SIERRA), move="sail", via=(OUT + TO_AFRICA + GUINEA)[1:-1])
    conj(st)

    st.step("v1sale", "Selling captives on Hispaniola", "1562 to 1563",
            """Crossing the Atlantic, Hawkins had no licence from Spain or Portugal to trade in their colonies. He sold the captives at Isabella, Puerto de Plata and Monte Christi, where the local authorities did not enforce the embargoes, and took pearls, hides and sugar in exchange. The profit was so large that Hawkins was granted a coat of arms showing an enslaved man. He is usually counted the first English merchant to profit from the triangular trade, which is why this voyage opens the story of English slaving.""",
            date=when(1562, end=(1563,)), camera={"center": [-40.0, 25.0], "zoom": 2.6},
            entities=[ent("Triangular trade", "Q647110", role="the pattern he began"), ent("Atlantic slave trade", "Q10701282", role="the wider trade")])
    st.state("route1", line=chain(OUT, TO_AFRICA, GUINEA, V1_ATL, V1_COAST, HOME))
    st.state("hispaniola", active=True)
    st.put("hawkins", at=list(PLY), move="sail", via=(V1_ATL + V1_COAST + HOME)[1:-1], start=list(SIERRA))
    conj(st)

    st.step("v2out", "The Queen's ship Jesus of Lubeck", "October 1564 to January 1565",
            """For a second voyage Hawkins won the backing of Elizabeth I, who lent the 700-ton Jesus of Lubeck and let her royal standard fly from it. Courtiers including Robert Dudley and Edward Clinton invested, with William Cecil as supervisor. Four vessels left Plymouth on 18 October 1564. On the African coast Hawkins took over 400 people, buying some from the Portuguese and raiding for others, and left Africa on 29 January 1565.""",
            date=when(1564, 10, end=(1565, 1)), camera={"center": [-12.0, 25.0], "zoom": 3.0},
            entities=plyents + [ent(*ENG, role="lent the Jesus of Lubeck"), ent("Robert Dudley, 1st Earl of Leicester", "Q318017", role="investor"),
                                ent("William Cecil, 1st Baron Burghley", "Q354309", role="supervisor"), ent("Edward Clinton, 1st Earl of Lincoln", "Q1291914", role="investor")])
    st.state("route1", active=False)
    st.state("route2", active=True, line=chain(OUT, TO_AFRICA, GUINEA))
    st.put("hawkins", start=list(PLY), at=list(SIERRA), move="sail", via=(OUT + TO_AFRICA + GUINEA)[1:-1])
    conj(st)

    st.step("v2carib", "Forcing sales at Borburata and Rio de la Hacha", "April 1565",
            """Reaching Borburata on 3 April 1565, Hawkins was told he could not trade without the governor's licence. After days of talks, officials agreed to buy a few sick captives while the governor decided. At Rio de la Hacha he used force to get the terms he thought fair and sold about 300 people, with cloth and wine, for gold, silver and other valuables. He took orders for a future voyage. The Atlantic leg and the track between the two towns are reconstructed.""",
            date=when(1565, 4), camera={"center": [-62.0, 16.0], "zoom": 3.6},
            entities=[ent("Borburata", "Q592499", role="first landfall"), ent("Riohacha", "Q826566", role="sales by force"), ent(*SPAIN, role="the market")])
    st.state("route2", line=chain(OUT, TO_AFRICA, GUINEA, V2_ATL, CARIB_W))
    st.state("borburata", active=True)
    st.state("riohacha", active=True)
    st.put("hawkins", at=list(RIOHACHA), move="sail", via=(V2_ATL + CARIB_W)[1:-1], start=list(SIERRA))
    conj(st)

    st.step("fortcaroline", "Fort Caroline and home", "Mid 1565",
            """Short of water, Hawkins put in at the French colony of Fort Caroline in Florida. The colonists were in need and were preparing to leave, so he traded his smallest ship and supplies for cannon, powder and shot they no longer wanted. The provisions let the French prepare to sail home. Hawkins then returned to England, bringing the sweet potato and tobacco. The voyage was reported to have paid 60 percent. The Florida Straits track and the French site point are approximate.""",
            date=when(1565, 6), camera={"center": [-42.0, 40.0], "zoom": 2.3},
            entities=[ent("Fort Caroline", "Q1438483", role="French colony he supplied")])
    st.state("route2", line=chain(OUT, TO_AFRICA, GUINEA, V2_ATL, CARIB_W, TO_FLORIDA, HOME2))
    st.state("fortcaroline", active=True, state="held")
    st.put("hawkins", at=list(PLY), move="sail", via=(TO_FLORIDA + HOME2)[1:-1], start=list(RIOHACHA))
    conj(st)

    st.step("lovell", "John Lovell's voyage", "1566 to 1567",
            """After the first two voyages angered Spain, the Queen forbade Hawkins to go to sea. He arranged the next slaving voyage under a relative, John Lovell, with Francis Drake aboard. Lovell reached West Africa in 1566 and took five ships by piracy, three of them slavers, then carried the cargo to the Spanish West Indies. The sale went badly: he put 92 enslaved people ashore unpaid. Drake later recalled the trip with embarrassment, and Hawkins blamed his deputies' simpleness. The Caribbean landing place is not named, so the point shown is a guess.""",
            date=when(1566, end=(1567,)), camera={"center": [-40.0, 18.0], "zoom": 2.6},
            entities=[ent("Francis Drake", "Q36517", role="aboard"), ent(*ENG, role="had forbidden Hawkins to sail")])
    st.state("route2", active=False)
    st.hide("hawkins")
    st.put("lovell", start=list(CAPVERT), at=[-70.0, 15.0], move="sail", via=[(-30.0, 13.0), (-50.0, 14.0)])
    conj(st)

    st.step("v3africa", "The third voyage: failure on the Guinea coast", "October 1567 to February 1568",
            """The Queen relented, and Hawkins left Plymouth on 2 October 1567, with Francis Drake again among the crew. Portuguese agents on the coast would not deal with him. A raid on a village on the Cap-Vert peninsula, near Dakar, was beaten off, Hawkins was wounded and eight men died from poisoned arrows. At Cacheu he took several trading vessels but was driven back by the Papel people and lancados. With the help of a Sierra Leone king he seized over 500 people and sailed west on 7 February 1568.""",
            date=when(1567, 10, end=(1568, 2)), camera={"center": [-13.0, 20.0], "zoom": 3.2},
            entities=plyents + [ent("Francis Drake", "Q36517", role="second cousin, in the crew"), ent("Dakar", "Q3718", role="near the failed raid"), ent("Sierra Leone", "Q1044", role="where captives were taken")])
    st.hide("lovell")
    st.state("route3", active=True, line=chain(OUT, TO_AFRICA, V3_COAST, V3_BACK))
    st.state("dakar", active=True)
    st.state("cacheu", active=True)
    st.state("sierra", active=True)
    st.put("hawkins", start=list(PLY), at=list(SIERRA), move="sail", via=(OUT + TO_AFRICA + V3_COAST + V3_BACK)[1:-1])
    conj(st)

    st.step("v3carib", "Margarita, Borburata and Rio de la Hacha", "1568",
            """Hawkins sold captives at Margarita and at Borburata, again forcing the residents to buy. He careened his ships, and Francis Drake received command of the Judith. At Rio de la Hacha the governor refused leave to trade; Drake fired on the governor's house and Hawkins took the town in a fight before the sale went ahead. The fleet that had left Plymouth with six armed merchantmen was now deep in the Spanish Main, trading under a cooperation that Madrid regarded as plain smuggling.""",
            date=when(1568, 3, end=(1568, 8)), camera={"center": [-62.0, 16.0], "zoom": 3.6},
            entities=[ent("Francis Drake", "Q36517", role="commands the Judith"), ent("Borburata", "Q592499", role="forced sale"), ent("Riohacha", "Q826566", role="taken by force")])
    st.state("route3", line=chain(OUT, TO_AFRICA, V3_COAST, V3_BACK, V3_ATL, MARG_BORB, CARIB_W))
    st.state("borburata", active=True)
    st.state("riohacha", active=True)
    st.state("margarita", active=True)
    st.put("hawkins", start=list(SIERRA), at=list(RIOHACHA), move="sail", via=(V3_ATL + MARG_BORB + CARIB_W)[1:-1])
    conj(st)

    st.step("ulua", "Battle of San Juan de Ulua", "24 September 1568",
            """Hawkins's six ships anchored at San Juan de Ulua, now Veracruz, to repair after a storm. Two Spanish galleons arrived carrying the new viceroy, Martin Enriquez, and the commanders agreed a truce. The Spanish never meant to keep it. They seized the shore guns and tried to board, were beaten off at first, then turned the guns on the English ships. Two English vessels escaped; four were sunk or captured. Drake fled in the Judith, and Hawkins brought home only the Minion, with about 15 crew. The English called it treachery; Spain called it a necessary answer to smuggling.""",
            date=when(1568, 9, end=(1568, 9)), camera={"center": [-96.1, 19.2], "zoom": 8.0},
            entities=[ent("Battle of San Juan de Ulúa", "Q2889912", role="the battle"), ent("Philip II of Spain", "Q34417", role="whose officials attacked"), ent(*SPAIN, role="the viceroyalty's side", show=True)])
    st.state("route3", line=chain(OUT, TO_AFRICA, V3_COAST, V3_BACK, V3_ATL, MARG_BORB, CARIB_W, TO_ULUA))
    st.state("ulua", active=True, state="contested")
    st.put("hawkins", start=list(RIOHACHA), at=offset(ULUA, east=-4000, north=-2000), move="sail", via=TO_ULUA[1:-1])
    st.put("spain", start=offset(ULUA, east=6000, north=4000), at=offset(ULUA, east=3000, north=1500), move="attack")
    conj(st)

    st.step("aftermath", "Ruin, a pamphlet and the Navy", "1569 to 1587",
            """The Minion limped home with the survivors. The expedition ruined Hawkins as a merchant, so he wrote a short pamphlet on the Spanish attack, and depositions were taken before the High Court of the Admiralty in March and April 1569, which won him compensation. In 1578 he became Treasurer of the Navy. He reformed its accounts, raised pay while saving about 4,000 pounds a year, and redesigned galleons to be longer, faster and better armed. By 1587 the Navy had 23 ships and 18 pinnaces. A royal commission in 1582 cleared him of fraud. The return track is reconstructed.""",
            date=when(1569, end=(1587,)), camera={"center": [-30.0, 40.0], "zoom": 2.8},
            entities=plyents + [ent("William Wynter", "Q8020631", role="rival who accused him"), ent(*ENG, role="his queen")])
    st.state("route3", active=False)
    st.hide("spain")
    st.put("hawkins", start=list(ULUA), at=list(PLY), move="sail", via=HOME3[1:-1])
    conj(st)

    st.step("armada", "Vice-Admiral against the Armada", "1588",
            """In 1588 Hawkins served as a vice-admiral under the English war council, third in command overall, against the Spanish Armada. His influence ran beyond his command, since the faster, heavier-gunned ships he had designed as Treasurer gave the fleet an edge. After the victory he was knighted. Afterwards he urged the seizure of Philip II's colonial treasure to keep Spain from rearming. Here the fleet is shown at Plymouth, the home of his career; the sources do not place him at particular actions within the fight.""",
            date=when(1588, 7, end=(1588, 8)), camera={"center": [-3.0, 49.5], "zoom": 5.0},
            entities=[ent("Spanish Armada", "Q179684", role="the enemy fleet"), ent("Philip II of Spain", "Q34417", role="Spanish king"), ent(*ENG, role="his queen", show=True)])
    st.state("route3", active=False)
    st.state("plymouth", active=True)

    st.step("final", "The last voyage and death near Puerto Rico", "August to November 1595",
            """After the Spanish captured his son Richard in 1593, Hawkins joined Francis Drake to raise a fleet of 27 ships against the Spanish West Indies. They sailed from Plymouth on 29 August 1595. Bad weather and clashes with Spanish ships hampered the effort to free Richard. On 12 November 1595 it was reported that Hawkins had died at sea close to Puerto Rico. The course and the final position are reconstructed from that report; no landfall is recorded here.""",
            date=when(1595, 8, end=(1595, 11)), camera={"center": [-35.0, 36.0], "zoom": 2.7},
            entities=[ent("Francis Drake", "Q36517", role="joint commander"), ent("Richard Hawkins", "Q523616", role="his captured son"), ent("Puerto Rico", "Q1183", role="where he died")])
    st.state("route4", active=True, line=chain(V4))
    st.state("sanjuan", active=True)
    st.put("hawkins", start=list(PLY), at=list(SAN_JUAN_PR), move="sail", via=V4[1:-1])
    conj(st)

    features = [
        city("plymouth", PLY, "Plymouth", name="Plymouth", qid="Q43382", kind="port"),
        city("dakar", DAKAR, "Dakar", name="Dakar", qid="Q3718", kind="port"),
        city("borburata", BORBURATA, "Borburata", name="Borburata", qid="Q592499", kind="port"),
        city("riohacha", RIOHACHA, "Rio de la Hacha", name="Riohacha", qid="Q826566", kind="port"),
        city("sanjuan", SAN_JUAN_PR, "Puerto Rico (death at sea nearby)", name="Puerto Rico", qid="Q1183", kind="port"),
        site("ulua", ULUA, "San Juan de Ulua, 1568", "Battle of San Juan de Ulúa", "Q2889912"),
        site("fortcaroline", FORT_CAROLINE, "Fort Caroline", "Fort Caroline", "Q1438483"),
        city("cacheu", CACHEU, "Cacheu", name="Cacheu", kind="port"),
        city("sierra", SIERRA, "Sierra Leone coast", name="Sierra Leone coast", kind="port"),
        city("hispaniola", PTA_PLATA, "Puerto de Plata", name="Puerto Plata", kind="port"),
        city("margarita", MARGARITA, "Margarita", name="Margarita", kind="port"),
        march("route1", "First voyage, 1562-63", sea_chain(OUT + TO_AFRICA[1:] + GUINEA[1:] + V1_ATL[1:] + V1_COAST[1:] + HOME[1:]), route_kind="voyage"),
        march("route2", "Second voyage, 1564-65", sea_chain(OUT + TO_AFRICA[1:] + GUINEA[1:] + V2_ATL[1:] + CARIB_W[1:] + TO_FLORIDA[1:] + HOME2[1:]), route_kind="voyage"),
        march("route3", "Third voyage, 1567-69", sea_chain(OUT + TO_AFRICA[1:] + V3_COAST[1:] + V3_BACK[1:] + V3_ATL[1:] + MARG_BORB[1:] + CARIB_W[1:] + TO_ULUA[1:]), route_kind="voyage"),
        march("route4", "Last voyage, 1595", sea_chain(V4), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="john-hawkins-naval-commander", kind="exploration",
        entity={"name": "John Hawkins (naval commander)", "wikidata": "Q315490"},
        title="John Hawkins: slaving voyages and the Spanish Main, 1532-1595", date_label="1532-1595", year=1532,
        period={"start": {"year": 1532}, "end": {"year": 1595, "month": 11}},
        camera={"center": [-35.0, 30.0], "zoom": 2.4},
        intro="""John Hawkins of Plymouth (1532-1595) led the first English slaving voyages across the Atlantic. Between 1562 and 1568 he took ships to the Guinea coast, seized or bought several hundred people on each voyage, and forced their sale in Spanish Caribbean ports that were closed to English trade. The first two ventures were very profitable and Queen Elizabeth lent a ship to the second. The third ended in 1568 at San Juan de Ulua, where Spanish forces destroyed most of his fleet. Hawkins went on to modernise the Royal Navy as its Treasurer, served against the Spanish Armada in 1588, and died at sea off Puerto Rico in 1595. This story follows his voyages by sea and tells the suffering of the captives plainly.""",
        outcome="Hawkins opened English participation in the Atlantic slave trade, then rebuilt the navy; he died at sea in 1595 after his last Caribbean venture.",
        uncertainty="""Every sea track is reconstructed: the sources name ports and dates, not courses, so waypoints follow the usual routes by the Canaries, Cape Verde and the trade winds, and the return legs are guessed. The Florida Straits passage to Fort Caroline is plausible, not logged; the Fort Caroline point is the modern memorial. Lovell's 1566 Caribbean landing place is unrecorded, and the marker is conjectural. The 1588 step shows Plymouth only. The 1595 course to Puerto Rico is inferred from a report that he died near the island, and San Juan stands for that place. Sources differ in spelling and details such as Hawkins's birth date.""",
        legend=[{"swatch": "#b91c1c", "label": "Voyage track (reconstructed)", "style": "line"}],
        sources=[{"title": "John Hawkins (naval commander) — Wikipedia", "url": "https://en.wikipedia.org/wiki/John_Hawkins_(naval_commander)", "kind": "web"},
                 {"title": "Battle of San Juan de Ulúa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_San_Juan_de_Ul%C3%BAa", "kind": "web"}],
        sides=[{"id": "eng", "name": "England", "color": "#b91c1c"},
               {"id": "spa", "name": "Spain", "color": "#ca8a04", "polity": {"name": SPAIN[0], "wikidata": SPAIN[1]}}],
        units=[{"id": "hawkins", "side": "eng", "kind": "fleet", "label": "Hawkins's ships"},
               {"id": "lovell", "side": "eng", "kind": "fleet", "label": "John Lovell's ships"},
               {"id": "spain", "side": "spa", "kind": "fleet", "label": "Spanish galleons"}],
        features=features,
    )
