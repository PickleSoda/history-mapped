"""La Salle's descent of the Mississippi and the failed Texas colony, 1669-1687 — map story builder (schema 3, exploration).
Sources: Wikipedia, René-Robert Cavelier, Sieur de La Salle (sections Expeditions, Place names), read through `brief` and `research`.
Anchors: Fort Frontenac, Fort Miami, Fort Crèvecoeur, Green Bay from P625 (brief); other towns from `places`.
Reconstructed: every river and lake line, the Atlantic and Caribbean crossing, the Texas fort site, the treks and the death site.
Left out: nothing; the story stays in the Atlantic world."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain, site

MONTREAL = (-73.57, 45.50)
LACHINE = (-73.68, 45.435)
IRONDEQUOIT = (-77.529, 43.207)
FRONTENAC = (-76.479, 44.233)
LEWISTON = (-79.036, 43.173)
CAYUGA = (-78.96, 43.05)
GREENBAY = (-88.013, 44.513)
MACKINAC = (-84.73, 45.86)
FORTMIAMI = (-86.482, 42.111)
SOUTHBEND = (-86.25, 41.676)
CREVECOEUR = (-89.607, 40.649)
STARVED = (-88.99, 41.321)
MEMPHIS = (-90.052, 35.146)
MOUTH = (-89.2, 29.0)
LAROCHELLE = (-1.152, 46.16)
MATAGORDA = (-96.35, 28.35)
FORTSTLOUIS = (-96.70, 28.77)
NAVASOTA = (-96.088, 30.389)
DEATH = (-96.0, 30.45)

L1 = [LACHINE, (-74.9, 45.0), FRONTENAC, (-76.9, 43.5), IRONDEQUOIT]
L2 = [FRONTENAC, (-77.5, 43.6), (-79.06, 43.26), LEWISTON, CAYUGA]
L3 = [CAYUGA, (-78.9, 42.85), (-81.0, 42.4), (-83.05, 42.33), (-82.4, 43.0), (-82.2, 44.5), (-83.0, 45.6), MACKINAC,
      (-85.5, 45.85), (-86.3, 45.35), (-86.98, 45.3), (-87.25, 45.25), (-87.45, 45.1), (-87.7, 44.85), (-87.9, 44.65), GREENBAY]
L4 = [GREENBAY, (-87.9, 44.65), (-87.7, 44.85), (-87.45, 45.1), (-87.25, 45.25), (-86.98, 45.3), (-86.85, 45.2), (-87.05, 44.85),
      (-87.3, 44.5), (-87.5, 43.8), (-87.8, 43.0), (-87.5, 41.9), (-87.1, 41.85), FORTMIAMI]
L5 = [FORTMIAMI, SOUTHBEND, (-86.9, 41.4), (-87.8, 41.2), (-88.25, 41.38), STARVED, CREVECOEUR]
M1 = [CREVECOEUR, (-90.4, 39.9), (-90.43, 38.97), (-90.18, 38.63), (-89.82, 37.9), (-89.52, 37.3), (-89.2, 37.0), MEMPHIS]
M2 = [MEMPHIS, (-91.1, 33.9), (-91.4, 31.56), (-91.2, 30.45), (-90.1, 29.95), (-89.25, 29.15), MOUTH]
S1 = [LAROCHELLE, (-12.0, 44.0), (-40.0, 33.0), (-62.0, 24.0), (-73.8, 20.0), (-79.5, 23.6), (-82.5, 24.0), (-86.0, 25.0),
      (-91.0, 26.5), (-95.5, 27.8), MATAGORDA]
T1 = [FORTSTLOUIS, (-96.5, 29.6), NAVASOTA, DEATH]

FRANCE = ("Kingdom of France", "Q70972")
NF = ("New France", "Q170604")
LA = ("Louisiana", "Q658054")
TX = ("Texas",)
LOUIS = ("Louis XIV of France", "Q7742")
FRONT = ("Louis de Buade de Frontenac", "Q125029")
TONTI = ("Henri de Tonti", "Q2711731")


def build() -> dict:
    st = Story()

    st.step("ohio", "Up the St. Lawrence", "July–September 1669", """La Salle sold his Lachine holdings to pay for a search for a western passage to China, a plan fed by Seneca talk of a great river flowing to a Vermilion Sea. With permission from Governor Courcelle and Intendant Talon, he left Lachine on 6 July 1669 with nine canoes and 24 men, among them two Sulpician priests. After 35 days on the St. Lawrence and Lake Ontario they reached Irondequoit Bay. The Seneca tried to talk them out of entering enemy country, and finding a guide cost a month.""",
            date=when(1669, 7, end=(1669, 9)), camera={"center": [-76.0, 44.5], "zoom": 5.0},
            entities=[ent(*NF, role="home colony", show=True)])
    st.state("route-lakes", active=True, line=chain(L1))
    st.state("lachine", active=True)
    st.state("irondequoit", active=True)
    st.put("canoes", start=list(LACHINE), at=list(IRONDEQUOIT), move="explore", via=L1[1:-1])
    conj(st)

    st.step("fever", "Fever and obscurity", "September 1669 – 1670", """In September 1669, at a Native village, La Salle fell to a violent fever and said he meant to go back to Ville-Marie. He parted from his companions, who went on to upper Lake Erie. After that the documented record stops. The next certain sighting is by Nicolas Perrot on the Ottawa River in early summer 1670. La Salle's own journal was lost in 1756, so claims that he reached the Ohio rest on later reports and are doubted.""",
            date=when(1669, 9, end=(1670, 6)), camera={"center": [-76.0, 44.5], "zoom": 5.0},
            entities=[ent(*NF, show=True), ent("Fort Ville-Marie", "Q1438794", role="Montreal, where he meant to return")])
    st.put("canoes", start=list(IRONDEQUOIT), at=list(LACHINE), move="retreat", via=list(reversed(L1[1:-1])))
    conj(st)

    st.step("frontenac", "Fort Cataraqui", "July 1673", """On 12 July 1673 Governor Frontenac met the Five Nations at the mouth of the Cataraqui River, and while gifts were exchanged his men, led by La Salle, threw up a rough wooden palisade. It became Fort Frontenac and was meant to control the Great Lakes fur trade and block English and Dutch rivals. La Salle was left in command. A voyage to France in 1674 to 1675 won him the fort as a grant and letters of nobility, and he rebuilt it in stone.""",
            date=when(1673, 7), camera={"center": [-76.5, 44.2], "zoom": 6.0},
            entities=[ent(*NF, show=True), ent(*FRONT, role="governor and patron")])
    st.state("frontenac", active=True, state="founded")
    st.put("canoes", start=list(LACHINE), at=list(FRONTENAC), move="march", via=[(-74.9, 45.0)])
    conj(st)

    st.step("niagara", "Niagara and the Griffon", "December 1678 – August 1679", """From Fort Frontenac La Salle and his lieutenant Tonti went to Niagara, where in December 1678 they were the first Europeans on record to see the falls, and built Fort Conti at the river's mouth. Supplies went up the Niagara by small boat to the Iroquois portage at Lewiston. His first vessel, the Frontenac, was lost in January 1679. Le Griffon, a 45-ton barque, was launched on 7 August 1679 near Cayuga Creek on the upper river.""",
            date=when(1678, 12, end=(1679, 8)), camera={"center": [-78.0, 43.6], "zoom": 6.5},
            entities=[ent(*FRANCE, show=True), ent(*TONTI, role="lieutenant")])
    st.state("route-lakes", line=chain(L1, L2))
    st.state("fortconti", active=True, state="founded")
    st.state("lewiston", active=True)
    st.put("canoes", start=list(FRONTENAC), at=list(CAYUGA), move="explore", via=L2[1:-1])
    conj(st)

    st.step("griffon", "Up the lakes to Green Bay", "August–September 1679", """La Salle sailed the Griffon up Lake Erie into Lake Huron, then to Michilimackinac and on to Green Bay. There the ship was loaded with furs and sent back toward Niagara. She was never seen again. La Salle, with his men, went on by canoe. The exact track through the Detroit River, Lake St. Clair and the Straits of Mackinac is reconstructed.""",
            date=when(1679, 8, end=(1679, 9)), camera={"center": [-83.5, 44.0], "zoom": 4.6},
            entities=[ent(*NF, show=True)])
    st.state("route-lakes", line=chain(L1, L2, L3))
    st.state("mackinac", active=True)
    st.state("greenbay", active=True)
    st.put("canoes", start=list(CAYUGA), at=list(GREENBAY), move="sail", via=L3[1:-1])
    conj(st)

    st.step("miami", "Fort Miami", "October–November 1679", """La Salle continued by canoe down the western shore of Lake Michigan, rounded its southern end and reached the mouth of the St. Joseph River, then called the Miami. In November 1679 his party built a stockade there, Fort Miami, and waited for Tonti and his group, who had crossed the Lower Peninsula of Michigan on foot. It was set up as a mission and a trading outpost with the Native peoples.""",
            date=when(1679, 10, end=(1679, 11)), camera={"center": [-87.0, 43.0], "zoom": 5.4},
            entities=[ent(*NF, show=True), ent("Fort Miami", "Q430020", role="stockade"), ent(*TONTI, role="lieutenant")])
    st.state("route-lakes", line=chain(L1, L2, L3, L4))
    st.state("fortmiami", active=True, state="founded")
    st.put("canoes", start=list(GREENBAY), at=list(FORTMIAMI), move="explore", via=L4[1:-1])
    conj(st)

    st.step("crevecoeur", "Fort Crèvecoeur", "December 1679 – January 1680", """On 3 December 1679 La Salle and Tonti set out south from Fort Miami with a party of 40. They canoed up the St. Joseph to a portage near present South Bend, crossed to the Kankakee River and followed it to the Illinois. In January 1680, near modern Peoria, they built a stockade, Fort Crèvecoeur, to help the local Peoria people defend themselves against the Iroquois. The exact stretches of river are inferred from the places named.""",
            date=when(1679, 12, end=(1680, 1)), camera={"center": [-88.0, 41.2], "zoom": 5.8},
            entities=[ent(*NF, show=True), ent("South Bend", "Q486877", role="portage"), ent("Fort Crèvecoeur", "Q3077830", role="stockade")])
    st.state("route-lakes", line=chain(L1, L2, L3, L4, L5))
    st.state("crevecoeur", active=True, state="founded")
    st.put("canoes", start=list(FORTMIAMI), at=list(CREVECOEUR), move="explore", via=L5[1:-1])
    conj(st)

    st.step("mutiny", "Mutiny and return", "March–April 1680", """In March 1680 La Salle set off on foot for Fort Frontenac to fetch supplies. When he got there he learned that about a month after he left, soldiers at Fort Crèvecoeur under Martin Chartier had mutinied and destroyed the fort, which he had left in Tonti's charge. The venture's first base in the Illinois country had lasted only a few months.""",
            date=when(1680, 3, end=(1680, 4)), camera={"center": [-82.0, 43.0], "zoom": 4.3},
            entities=[ent(*NF, show=True), ent(*TONTI, role="left in charge of the fort")])
    st.state("crevecoeur", state="destroyed")
    st.put("canoes", start=list(CREVECOEUR), at=list(FRONTENAC), move="march", via=[(-87.0, 41.5), (-83.0, 42.3), (-79.5, 43.0)])
    conj(st)

    st.step("mississippi", "Down the Mississippi", "February–April 1682", """La Salle's party traveled along the Illinois River and came to the Mississippi in February 1682, where they built canoes. They went south to the area of modern Memphis, where in late February La Salle had a small fort built, Fort Prudhomme, while the party searched for a man lost on a hunt. From there the river carried them on to the Gulf of Mexico.""",
            date=when(1682, 2, end=(1682, 3)), camera={"center": [-90.0, 34.5], "zoom": 4.6},
            entities=[ent(*NF, show=True)])
    st.state("route-miss", active=True, line=chain(M1))
    st.state("memphis", active=True, state="founded")
    st.put("canoes", start=list(FRONTENAC), at=list(MEMPHIS), move="explore",
           via=[(-79.5, 43.0), (-83.0, 42.3), (-87.0, 41.5), (-88.25, 41.38), STARVED] + M1[:-1])
    conj(st)

    st.step("gulf", "Louisiana claimed", "9 April 1682", """In April 1682 the expedition reached the Gulf of Mexico. On 9 April La Salle named the whole Mississippi basin La Louisiane, in honor of Louis XIV and Saint Louis, and claimed it for France. It was a vast claim covering the lands drained by the river and its tributaries, and it later underpinned the French colony of Louisiana. What he had completed was the descent from the Illinois to the river's mouth, building on Jolliet and Marquette's earlier trip to the upper river.""",
            date=when(1682, 4, 9), camera={"center": [-90.5, 31.5], "zoom": 4.8},
            entities=[ent(*FRANCE, show=True), ent(*LA, role="named for the king", show=True), ent(*LOUIS, role="honored by the name")])
    st.state("route-miss", line=chain(M1, M2))
    st.state("mouth", active=True, state="captured", by="fr")
    st.put("canoes", start=list(MEMPHIS), at=list(MOUTH), move="explore", via=M2[1:-1])
    conj(st)

    st.step("starved", "Fort Saint-Louis", "1682–1683", """In 1682 and 1683 La Salle and Tonti established Fort Saint-Louis of Illinois at Starved Rock on the Illinois River, to hold the region for France. La Salle then returned to Montreal and later went on to France.""",
            date=when(1682, 12, end=(1683, 12)), camera={"center": [-89.5, 38.0], "zoom": 4.6},
            entities=[ent(*NF, show=True), ent(*TONTI, role="co-founder")])
    st.state("starved", active=True, state="founded")
    st.put("canoes", start=list(MOUTH), at=list(STARVED), move="march", via=[(-89.25, 29.15), (-90.1, 29.95), (-91.2, 30.45), (-91.4, 31.56), (-91.1, 33.9), MEMPHIS, (-89.2, 37.0), (-89.52, 37.3), (-89.82, 37.9), (-90.18, 38.63), (-90.43, 38.97), (-90.4, 39.9), CREVECOEUR])
    conj(st)

    st.step("sail", "Sailing for the Gulf", "July 1684 – January 1685", """On 24 July 1684 La Salle left La Rochelle with four ships and 300 colonists, intending to found a French colony at the mouth of the Mississippi. The voyage went badly: pirates took one ship in the West Indies, and poor navigation carried the fleet past its target. The three remaining ships left Santo Domingo in late November and entered the Gulf of Mexico on 18 December 1684.""",
            date=when(1684, 7, end=(1685, 1)), camera={"center": [-45.0, 30.0], "zoom": 2.7},
            entities=[ent(*FRANCE, role="sponsor", show=True)])
    st.hide("canoes")
    st.state("larochelle", active=True)
    st.state("route-sea", active=True, line=sea_chain(S1[:6]))
    st.put("fleet", start=list(LAROCHELLE), at=list(S1[5]), move="sail", via=S1[1:5])
    conj(st)

    st.step("matagorda", "Landfall in Texas", "February 1685", """The fleet missed the Mississippi by hundreds of miles to the west. One ship sank in the inlets of Matagorda Bay, and La Belle made landfall in February 1685. The colonists founded a settlement near the Bay of Saint Louis on Garcitas Creek, in the vicinity of present-day Victoria, Texas. The place chosen was on the coast of Spanish-claimed territory. The expedition later gave the United States a putative claim to Texas when it bought the Louisiana Territory from France in 1803.""",
            date=when(1685, 2), camera={"center": [-93.0, 27.5], "zoom": 5.2},
            entities=[ent(*FRANCE, show=True), ent(*TX, role="where the colony landed", show=True)])
    st.state("route-sea", line=sea_chain(S1))
    st.state("fortstlouis", active=True, state="founded")
    st.put("fleet", at=list(MATAGORDA), move="sail", via=S1[6:-1])
    conj(st)

    st.step("treks", "Searching for the river", "1685 onward", """From the settlement La Salle led parties eastward on foot three times, hoping to find the mouth of the Mississippi. Meanwhile the flagship La Belle, the colony's last ship, ran aground and sank in the mud, stranding the settlers on the coast.""",
            date=when(1685, 6, end=(1686, 12)), camera={"center": [-95.5, 29.6], "zoom": 6.2},
            entities=[ent(*TX, show=True)])
    st.hide("fleet")
    st.state("route-tx", active=True, line=chain(T1[:3]))
    st.put("colony", start=list(FORTSTLOUIS), at=list(NAVASOTA), move="explore", via=[(-96.5, 29.6)])
    conj(st)

    st.step("death", "Death on the trail", "19 March 1687", """Some of La Salle's men mutinied near the site of present-day Navasota, where the party had camped. On 19 March 1687 La Salle was shot dead by Pierre Duhaut in an ambush, while talking to Duhaut's decoy, Jean L'Archevêque. They were about six leagues from the westernmost village of the Hasinai, or Tejas, people. Duhaut was later killed by James Hiems to avenge La Salle, and over the following week others died amid confusion about who had killed whom. The exact spot is not known.""",
            date=when(1687, 3, 19), camera={"center": [-95.8, 30.4], "zoom": 6.6},
            entities=[ent(*TX, show=True)])
    st.state("route-tx", line=chain(T1))
    st.state("death", active=True)
    st.put("colony", at=list(DEATH), move="explore")
    conj(st)

    st.step("end", "The colony ends", "1688–1689", """The colony lasted only until 1688, when Karankawa-speaking people killed the 20 adults who remained and took five children captive. Tonti, learning of the fate of the colonists, sent a search party in 1689, but it ran out of supplies in northern Texas and never reached the site. Only 15 of about 180 settlers at the fort are now known to have survived: five children taken captive and ten adults, later released by the Spanish. Six eventually made it to Canada and then to France.""",
            date=when(1688, 1, end=(1689, 12)), camera={"center": [-96.5, 29.5], "zoom": 6.0},
            entities=[ent(*TX, show=True), ent(*TONTI, role="sent a search party")])
    st.state("fortstlouis", state="destroyed")
    st.hide("colony")

    features = [
        city("lachine", LACHINE, "Lachine", name="Lachine", kind="town"),
        site("irondequoit", IRONDEQUOIT, "Irondequoit Bay landing, 1669", "Irondequoit Bay", None),
        site("frontenac", FRONTENAC, "Fort Frontenac, 1673", "Fort Frontenac", "Q515965"),
        site("fortconti", (-79.06, 43.26), "Fort Conti, 1679", "Fort Conti", None),
        city("lewiston", LEWISTON, "Lewiston portage", name="Lewiston", kind="town"),
        city("mackinac", MACKINAC, "Michilimackinac", name="Michilimackinac", kind="town"),
        city("greenbay", GREENBAY, "Green Bay", name="Green Bay", qid="Q47430", kind="town"),
        site("fortmiami", FORTMIAMI, "Fort Miami, 1679", "Fort Miami", "Q430020"),
        site("crevecoeur", CREVECOEUR, "Fort Crèvecoeur, 1680", "Fort Crèvecoeur", "Q3077830"),
        site("memphis", MEMPHIS, "Fort Prudhomme, 1682", "Fort Prudhomme", "Q3077992"),
        site("mouth", MOUTH, "Mouth of the Mississippi, 1682", "Mississippi delta", None),
        site("starved", STARVED, "Fort Saint-Louis, Starved Rock", "Fort Saint-Louis of Illinois", None),
        city("larochelle", LAROCHELLE, "La Rochelle", name="La Rochelle", kind="port"),
        site("fortstlouis", FORTSTLOUIS, "Fort Saint-Louis, Garcitas Creek", "Fort Saint-Louis (Texas)", "Q4374532"),
        site("death", DEATH, "La Salle killed, 1687", "Death of La Salle", None),
        march("route-lakes", "Great Lakes route, 1669-80", sea_chain(L1 + L2 + L3 + L4), route_kind="campaign"),
        march("route-miss", "Mississippi descent, 1682", chain(M1 + M2), route_kind="campaign"),
        march("route-sea", "Atlantic crossing, 1684-85", sea_chain(S1), route_kind="voyage"),
        march("route-tx", "Texas treks, 1685-87", chain(T1), route_kind="campaign"),
    ]
    return st.doc(
        schema=3, slug="rene-robert-cavelier-sieur-de-la-salle", kind="exploration",
        entity={"name": "René-Robert Cavelier, Sieur de La Salle", "wikidata": "Q298156"},
        title="La Salle: the Mississippi to the Gulf, and the Texas colony, 1669–1687",
        date_label="1669–1687", year=1669,
        period={"start": {"year": 1669, "month": 7}, "end": {"year": 1689, "month": 12}},
        camera={"center": [-87.0, 38.0], "zoom": 3.9},
        intro="René-Robert Cavelier, Sieur de La Salle, was a French fur trader and explorer who spent two decades pushing New France's reach west and south from the St. Lawrence. This story follows him from his first western venture in 1669, through Fort Frontenac and the Great Lakes forts, to the 1682 canoe journey down the Mississippi and his claim of the whole river basin for Louis XIV. It then follows his ill-fated 1684 attempt to found a colony at the river's mouth, which missed it by hundreds of miles, landed on the Texas coast, and ended with his murder in 1687. Much of the early record is thin or disputed, and his routes are reconstructed from the places named.",
        outcome="La Salle claimed the Mississippi basin as Louisiana for France, but his Texas colony failed and he was killed in 1687.",
        uncertainty="Every river and lake route, the Atlantic and Caribbean course, the 1680 walk back to Fort Frontenac, the Texas treks and the site of his death are reconstructed from the places named, not traced. La Salle's own journal of 1669 is lost, so the claims that he reached the Ohio are left out; only the documented Lake Ontario landing is kept. Accounts of the 1680 mutiny differ: in one, the mutineers drove Tonti out of Fort Crèvecoeur; in another, Tonti had already left on 15 April 1680, on La Salle's instructions, to begin fortifying Starved Rock, and the seven men left behind under Martin Chartier destroyed the fort the next day. Fort Prudhomme's exact site is unknown: it stood on one of the four Chickasaw Bluffs, and only some accounts put it at present-day Memphis. Accounts of the Texas treks also differ: one has La Salle leading three parties eastward; another has him going west to the Rio Grande from January to March 1686, then east into what is now eastern Texas until August 1686, before setting out for the Illinois Country in January 1687. One account calls Duhaut a \"disenchanted follower\". Historians long debated the site of the Texas settlement; excavations on Garcitas Creek from 1996 settled it, a league and a half from the creek's mouth. Dates inside 1682 to 1683 are loose.",
        legend=[{"swatch": "#1d4ed8", "label": "La Salle's routes (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Forts and sites", "style": "dot"}],
        sources=[{"title": "René-Robert Cavelier, Sieur de La Salle — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ren%C3%A9-Robert_Cavelier,_Sieur_de_La_Salle", "kind": "web"},
                 {"title": "Fort Crevecoeur — Wikipedia", "url": "https://en.wikipedia.org/wiki/Fort_Crevecoeur", "kind": "web"},
                 {"title": "Fort Prudhomme — Wikipedia", "url": "https://en.wikipedia.org/wiki/Fort_Prudhomme", "kind": "web"},
                 {"title": "Fort Saint-Louis (Texas) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Fort_Saint-Louis_(Texas)", "kind": "web"},
                 {"title": "La Belle (ship) — Wikipedia", "url": "https://en.wikipedia.org/wiki/La_Belle_(ship)", "kind": "web"}],
        sides=[{"id": "fr", "name": "France", "color": "#1d4ed8", "polity": {"name": FRANCE[0], "wikidata": FRANCE[1]}}],
        units=[{"id": "canoes", "side": "fr", "kind": "expedition", "label": "La Salle's party"},
               {"id": "fleet", "side": "fr", "kind": "fleet", "label": "La Salle's four ships"},
               {"id": "colony", "side": "fr", "kind": "group", "label": "La Salle's Texas party"}],
        features=features,
    )
