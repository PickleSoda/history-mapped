"""The Darien scheme, 1698-1700 - map story builder (schema 3, expansion).
Sources: Wikipedia, Darien scheme (read through brief and research).
Anchors: Leith, Madeira, Port Royal, New York and the colony from their P625 or the article's named places;
reconstructed: every sea route, the colony area, the Spanish approach. The 1699 sailing from the Clyde and the
Spanish advance are placed where the mainstream account implies. No leg crosses the antimeridian."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

LEITH = (-3.170, 55.980)
EDINBURGH = (-3.189, 55.953)
CLYDE_START = (-4.95, 55.55)  # open water in the outer Firth of Clyde; the port is reconstructed
MADEIRA = (-16.9, 32.65)
VIEQUES = (-65.45, 18.12)
CALEDONIA = (-77.633, 8.834)
PORT_ROYAL = (-76.841, 17.937)
NEW_YORK = (-74.0, 40.71)
TOUBACANTI = (-77.71, 8.76)  # conjectural: inland of the colony, site not located in the sources

NORTH_ABOUT = [LEITH, (-2.9, 56.08), (-2.45, 56.15), (-1.6, 56.9), (-1.4, 57.6), (-1.8, 57.8), (-3.1, 58.8), (-5.1, 58.8),
               (-6.4, 58.75), (-7.8, 58.6), (-8.5, 57.5), (-11.5, 54.5), (-13.5, 47.0), (-14.5, 38.5), MADEIRA]
ATLANTIC = [MADEIRA, (-30.0, 26.0), (-50.0, 20.0), (-62.0, 18.5), VIEQUES]
CARIB = [VIEQUES, (-70.0, 15.5), (-74.0, 12.0), CALEDONIA]
# second fleet: no ports of call in the sources, so the track keeps off the first fleet's named stops
CLYDE = [CLYDE_START, (-5.0, 55.3), (-5.35, 55.0), (-5.15, 54.45), (-5.4, 53.5), (-5.8, 52.15), (-7.5, 51.1),
         (-12.0, 46.0), (-20.0, 36.0), (-30.0, 26.0), (-50.0, 20.0), (-62.0, 18.5), (-65.3, 17.95),
         (-70.0, 15.5), (-74.0, 12.0), CALEDONIA]
TO_NY = [CALEDONIA, (-77.0, 13.0), (-73.8, 19.9), (-72.5, 29.0), (-73.5, 37.5), NEW_YORK]
TO_JAMAICA = [CALEDONIA, (-77.5, 13.0), PORT_ROYAL]
NY_SLOOP = [NEW_YORK, (-73.5, 37.5), (-72.5, 29.0), (-73.8, 19.9), (-77.0, 13.0), CALEDONIA]

SCOT = ("Kingdom of Scotland", "Q230791")
COMPANY = ("Company of Scotland", "Q2990278")
SPAIN = ("Spanish Empire", "Q80702")
PATERSON = ("William Paterson", "Q1381719")
WILLIAM = ("William III of England", "Q129987")


def build() -> dict:
    st = Story()

    st.step("subscription", "Edinburgh's gamble", "By 1698", """In the hungry 1690s the Company of Scotland, chartered by Parliament in June 1695, raised its 400,000 pounds sterling at home in 1696, once English and Dutch investors had been forced out: about a fifth of the kingdom's wealth. William Paterson's plan was a colony on the isthmus of Panama, a gateway between two oceans. King William gave only lukewarm backing, since England did not want to offend Spain, which claimed the territory. Former officers and soldiers with little hope of other work joined the first expedition, several of them, such as Thomas Drummond, notorious for their part in the Massacre of Glencoe.""",
            date=when(1698, 1, end=(1698, 6)), camera={"center": [-3.2, 56.0], "zoom": 5.0},
            entities=[ent(*SCOT, role="home of the company", show=True), ent(*COMPANY, role="promoter"),
                      ent(*PATERSON, role="author of the plan"), ent(*WILLIAM, role="lukewarm sovereign")])
    st.state("edinburgh", active=True)
    st.state("leith", active=True)

    st.step("sail-leith", "Leaving Leith", "July 1698", """Five ships, the Saint Andrew, Caledonia, Unicorn, Dolphin and Endeavour, carried about 1,200 people out of Leith in July 1698. They sailed from the east coast so as to slip past the Royal Navy, which meant going round the north of Scotland. Some colonists later rated that stretch below decks as bad as anything in Darien. The orders were to make for the Golden Island, a few leagues to leeward of the mouth of the great river of Darien, and settle on the mainland.""",
            date=when(1698, 7, end=(1698, 8)), camera={"center": [-10.0, 45.0], "zoom": 3.3},
            entities=[ent(*COMPANY, role="owner of the fleet"), ent(*SCOT, show=True)])
    st.state("route1", active=True, line=chain(NORTH_ABOUT))
    st.put("fleet1", start=list(LEITH), at=list(MADEIRA), move="sail", via=NORTH_ABOUT[1:-1])
    conj(st)

    st.step("atlantic", "Madeira and Crab Isle", "Autumn 1698", """The fleet called at Madeira and then crossed to the West Indies. There the expedition took possession of Crab Isle, today Vieques, a short-lived claim; the island was taken by the Danes after the colony failed. The former pirate Robert Allison was employed as the fleet's pilot.""",
            date=when(1698, 9, end=(1698, 11)), camera={"center": [-45.0, 24.0], "zoom": 3.0},
            entities=[ent(*SCOT, show=True)])
    st.state("route1", line=chain(NORTH_ABOUT, ATLANTIC, CARIB))
    st.state("madeira", active=True)
    st.state("vieques", active=True)
    st.put("fleet1", at=list(VIEQUES), move="sail", via=ATLANTIC[1:-1])
    conj(st)

    st.step("landfall", "Caledonia Bay", "November 1698", """The fleet reached the coast of Darien on 2 November 1698, and in Caledonia Bay the settlers named their new home Caledonia. Under Thomas Drummond they cut a ditch across the neck of land by the harbour and built Fort St Andrew with fifty cannon, though it had no fresh water. Huts for New Edinburgh went up beside it, and land was cleared to plant yams and maize. The site lay only about 80 km from the Pacific, but the ground between was close to impassable, and the harbour tides could wreck ships trying to leave.""",
            date=when(1698, 11, end=(1698, 12)), camera={"center": [-77.6, 9.0], "zoom": 7.5},
            entities=[ent(*SPAIN, role="claimant of the coast", show=True),
                      ent(*SCOT, show=True)])
    st.put("fleet1", at=list(CALEDONIA), move="sail", via=[(-70.0, 15.5), (-74.0, 12.0)])
    conj(st)
    st.state("colony", active=True, state="founded", area=hull((-77.60, 8.80), (-77.68, 8.88), (-77.66, 8.78), km=12))
    st.state("newedinburgh", active=True, state="founded")
    st.state("route1", line=chain(NORTH_ABOUT, ATLANTIC, CARIB))

    st.step("fever", "Hunger and fever", "Early 1699", """The colony could not feed itself or pay its way. The local people, hostile to Spain, would not trade for combs and trinkets, and almost no passing merchant bought anything. King William told the English and Dutch colonies in America not to supply the Scots. Food rotted from bad stowage, drink became the only reward the council could give, and with the summer yellow fever and malaria killed up to ten settlers a day. Cheerful letters home meanwhile left Scotland unready for what followed.""",
            date=when(1699, 1, end=(1699, 6)), camera={"center": [-77.6, 9.0], "zoom": 7.5},
            entities=[ent(*WILLIAM, role="barred colonial help"), ent(*SCOT, show=True)])

    st.step("abandon", "Flight from New Edinburgh", "July-August 1699", """After eight months the colony was abandoned in July 1699, bar six men too weak to move. Deaths went on aboard the ships, and only about 300 of the 1,200 settlers survived. A struggling ship sought refuge at Port Royal in Jamaica and was refused on English orders, for fear of offending Spain. The Caledonia, carrying some 250 survivors including Paterson and the Drummond brothers, reached New York on 10 August; the Unicorn followed four days later. Only one ship got home to Scotland.""",
            date=when(1699, 7, end=(1699, 8)), camera={"center": [-74.0, 24.0], "zoom": 3.2},
            entities=[ent(*SCOT, show=True), ent(*PATERSON, role="survivor")])
    st.state("routeny", active=True, line=chain(TO_NY))
    st.state("routejam", active=True, line=chain(TO_JAMAICA))
    st.state("newedinburgh", state="abandoned")
    st.state("colony", state="abandoned")
    st.state("portroyal", active=True)
    st.state("newyork", active=True)
    st.hide("fleet1")
    st.put("refugees", start=list(CALEDONIA), at=list(NEW_YORK), move="sail", via=TO_NY[1:-1])
    st.put("jamaicaship", start=list(CALEDONIA), at=list(PORT_ROYAL), move="sail", via=[(-77.5, 13.0)])
    conj(st)

    st.step("resupply", "Relief arrives too late", "August-September 1699", """Unaware of the collapse, the Olive Branch and Hopeful Beginning reached Darien in August 1699 with 300 settlers and found ruined huts and about 400 overgrown graves. The Olive Branch was then destroyed by an accidental fire, and the survivors fled in the Hopeful Beginning to Port Royal, where they were not allowed ashore. On 20 September Thomas Drummond left New York in the sloop Ann of Caledonia, picked up the Society on the way, and found only the burnt timbers of the Olive Branch on the shore.""",
            date=when(1699, 8, end=(1699, 10)), camera={"center": [-48.0, 28.0], "zoom": 2.4},
            entities=[ent(*SCOT, show=True), ent(*SPAIN, role="claimant of the coast")])
    st.state("routesloop", active=True, line=chain(NY_SLOOP))
    st.put("relief", start=list(NEW_YORK), at=list(CALEDONIA), move="sail", via=NY_SLOOP[1:-1])
    conj(st)
    st.hide("jamaicaship")

    st.step("second-fleet", "The second fleet sails", "Autumn 1699", """Word of the first expedition's fate did not reach Scotland in time to prevent a second voyage of more than 1,000 people. Paterson had begged the directors to send the next fleet from the Clyde, for the passage north about, he wrote, was worse than the whole voyage to the Indies. The new company flagship Rising Sun, with 38 cannon, was supported by the Duke of Hamilton, the Hope of Bo'ness and a smaller Hope. The Church of Scotland blessed the expedition and appointed Alexander Shields the senior of its four ministers, who sailed in the Rising Sun on 24 September 1699.""",
            date=when(1699, 9, end=(1699, 11)), camera={"center": [-40.0, 28.0], "zoom": 2.8},
            entities=[ent(*COMPANY, role="sender"), ent("Alexander Shields", "Q4720083", role="senior minister")])
    st.state("route2", active=True, line=chain(CLYDE))
    st.hide("refugees")
    st.put("fleet2", start=list(CLYDE_START), at=list(CALEDONIA), move="sail", via=CLYDE[1:-1])
    conj(st)

    st.step("second-landing", "A divided second colony", "30 November 1699", """The second fleet reached Caledonia Bay on 30 November 1699 and found Drummond's New York sloops there. Some men were sent ashore to rebuild the huts, and others complained that they had come to join a settlement, not to build one. Drummond insisted the fort be rebuilt before a Spanish attack, and clashed with the merchant James Byres, who had him arrested and began expelling those he suspected of being offensively minded or loyal to Drummond. Byres, arguing that all war was un-Christian, then deserted in a sloop. The colony sank into apathy.""",
            date=when(1699, 11, end=(1699, 12)), camera={"center": [-77.6, 9.0], "zoom": 7.5},
            entities=[ent(*SCOT, show=True), ent(*SPAIN, role="expected attacker", show=True)])
    st.state("newedinburgh", state="founded")
    st.state("colony", state="held")

    st.step("toubacanti", "Fonab's attack at Toubacanti", "January 1700", """Alexander Campbell of Fonab, sent by the company to organise a defence, arrived and gave the leadership that had been missing. In January 1700 he led a frontal attack that drove the Spanish from their stockade at Toubacanti. He was wounded in the attack and then incapacitated by a fever. The Spanish force, also suffering serious losses from fever, then approached Fort St Andrew.""",
            date=when(1700, 1), camera={"center": [-77.5, 9.0], "zoom": 8.0},
            entities=[ent(*SPAIN, role="opponent", show=True), ent(*SCOT, show=True)])
    st.put("spanish", at=list(TOUBACANTI))
    st.state("toubacanti", active=True, state="captured", by="s")

    st.step("siege", "Siege and surrender", "February-March 1700", """Spanish forces under Juan Pimienta besieged Fort St Andrew for about a month and warned that no quarter would be given if the Scots would not yield before a final assault. Spanish records found in the 21st century suggest that the Spanish would have launched a stronger campaign had this one failed. After negotiation the Scots were allowed to leave with their guns. In March 1700 the colony was abandoned for the last time.""",
            date=when(1700, 2, end=(1700, 3)), camera={"center": [-77.6, 9.0], "zoom": 8.0},
            entities=[ent(*SPAIN, role="victor", show=True), ent(*SCOT, show=True)])
    st.put("spanish", at=list(CALEDONIA), move="advance")
    conj(st)
    st.state("colony", state="abandoned")
    st.state("newedinburgh", state="abandoned")
    st.put("fleet2", at=[-77.9, 9.6], move="sail", via=[(-77.8, 9.2)])
    conj(st)

    st.step("aftermath", "The cost at home", "1700", """Of some 2,500 original settlers, only a few hundred survived, and only a handful of the second wave returned to Scotland. The company had been backed by about a fifth of all the money circulating in Scotland, and its failure left the Lowlands in financial ruin; discontent ran through them, for almost every family had been affected. William declined to reclaim Darien, since it would mean war with Spain. Later writers have tied the disaster to Scotland's acceptance of union with England in 1707.""",
            date=when(1700, 3, end=(1700, 12)), camera={"center": [-3.5, 56.0], "zoom": 5.0},
            entities=[ent(*SCOT, show=True), ent(*WILLIAM, role="refused to reclaim the colony")])
    st.hide("spanish")
    st.hide("fleet2")
    st.hide("relief")

    features = [
        city("edinburgh", EDINBURGH, "Edinburgh", name="Edinburgh", qid="Q23436", kind="city"),
        city("leith", LEITH, "Leith", name="Leith", qid="Q1018540", kind="port"),
        city("madeira", MADEIRA, "Madeira", name="Madeira", qid="Q26253", kind="port"),
        city("vieques", VIEQUES, "Crab Isle (Vieques)", name="Vieques", kind="port"),
        city("portroyal", PORT_ROYAL, "Port Royal", name="Port Royal", qid="Q685357", kind="port"),
        city("newyork", NEW_YORK, "New York", name="New York City", kind="port"),
        city("newedinburgh", CALEDONIA, "New Edinburgh", name="New Edinburgh", kind="town"),
        site("toubacanti", TOUBACANTI, "Toubacanti, 1700", "Toubacanti", None),
        march("route1", "First fleet, 1698", sea_chain(NORTH_ABOUT + ATLANTIC[1:] + CARIB[1:]), route_kind="voyage"),
        march("route2", "Second fleet, 1699", sea_chain(CLYDE), route_kind="voyage"),
        march("routeny", "Survivors to New York", sea_chain(TO_NY), route_kind="voyage"),
        march("routejam", "Refused at Port Royal", sea_chain(TO_JAMAICA), route_kind="voyage"),
        march("routesloop", "Drummond's relief sloops", sea_chain(NY_SLOOP), route_kind="voyage"),
        region("colony", "extent", "Caledonia, the colony", hull((-77.60, 8.80), (-77.68, 8.88), (-77.66, 8.78), km=12), side="s"),
    ]
    return st.doc(
        schema=3, slug="darien-scheme", kind="expansion",
        entity={"name": "Darien scheme", "wikidata": "Q1166080"},
        title="The Darien scheme, 1698-1700", date_label="1698-1700", year=1698,
        period={"start": {"year": 1698, "month": 1}, "end": {"year": 1700, "month": 12}},
        camera={"center": [-40.0, 30.0], "zoom": 2.4},
        intro="""In the 1690s Scotland, cold, hungry and hemmed in by English trade laws, put a fifth of its wealth into a colony on the Gulf of Darien, in present-day Panama. The Company of Scotland, chartered in 1695 and funded from Scotland alone once English and Dutch investors were forced out, followed William Paterson's idea that the isthmus could link the Atlantic and Pacific trades. Two fleets sailed, the first from Leith in 1698 and the second in 1699. The colony of Caledonia, with its New Edinburgh and Fort St Andrew, was left twice, to fever, hunger, a lack of trade, English hostility and finally a Spanish siege in 1700. Of some 2,500 settlers only a few hundred lived.""",
        outcome="""The colony fell in March 1700 after two attempts and the loss of most of its 2,500 settlers. Its ruin has been cited as one of the motivations for Scotland's union with England in 1707.""",
        uncertainty="""The second fleet's passage, its port of departure included, is a reconstruction: it starts in the Firth of Clyde, from which Paterson had urged the directors to send the next fleet. Every other sea route (north about from Leith, the Caribbean approach, the retreats to New York and Jamaica and the New York sloops) is reconstructed from named stops only. The colony area, the Toubacanti stockade site and the Spanish approach to Fort St Andrew are conjectural. The first fleet carried about 1,200 people, of whom only 300 survived; of some 2,500 settlers in all only a few hundred survived, and more than 80 percent of all who took part died within a year. Scotland's stake is given as about a fifth of the country's wealth, or approximately 20 percent of all the money circulating in Scotland; estimates put the sum invested at 15 to 40 percent of all the actual capital in Scotland, and the drain on the country at a quarter of its liquid assets.""",
        legend=[{"swatch": "#1d4ed8", "label": "Scottish voyage (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Spanish forces", "style": "dot"},
                {"swatch": "#1d4ed8", "label": "Caledonia (approximate)", "style": "fill"}],
        sources=[{"title": "Darien scheme - Wikipedia", "url": "https://en.wikipedia.org/wiki/Darien_scheme", "kind": "web"},
                 {"title": "Company of Scotland - Wikipedia", "url": "https://en.wikipedia.org/wiki/Company_of_Scotland", "kind": "web"},
                 {"title": "Alexander Shields - Wikipedia", "url": "https://en.wikipedia.org/wiki/Alexander_Shields", "kind": "web"}],
        sides=[{"id": "s", "name": "Scotland", "color": "#1d4ed8", "polity": {"name": SCOT[0], "wikidata": SCOT[1]}},
               {"id": "e", "name": "Spain", "color": "#b91c1c", "polity": {"name": SPAIN[0], "wikidata": SPAIN[1]}}],
        units=[{"id": "fleet1", "side": "s", "kind": "fleet", "label": "First fleet, five ships"},
               {"id": "refugees", "side": "s", "kind": "ship", "label": "Caledonia and Unicorn"},
               {"id": "jamaicaship", "side": "s", "kind": "ship", "label": "Refused at Port Royal"},
               {"id": "relief", "side": "s", "kind": "ship", "label": "Drummond's sloops"},
               {"id": "fleet2", "side": "s", "kind": "fleet", "label": "Second fleet"},
               {"id": "spanish", "side": "e", "kind": "army", "label": "Spanish force"}],
        features=features,
    )
