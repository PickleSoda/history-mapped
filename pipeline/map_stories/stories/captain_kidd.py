"""Captain Kidd's privateering voyage, 1695-1701 — map story builder (schema 3, exploration).
Sources: the Wikipedia article William Kidd (Q26558), read through `brief` and `research`.
Anchors: New York, Boston, Wapping, Tilbury, Anguilla, Gardiners Island, Marie-Galante, Cape of Good Hope from their
own coordinates or the places tool; reconstructed: every sea route (waypoints are mainstream guesses), the Comoros point,
the site of the Quedagh Merchant capture and of Moore's death, St. Augustine's Bay. No leg crosses the 180th meridian."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain, site

LONDON_GREENWICH = (0.0, 51.48)
NEW_YORK = (-74.006, 40.713)
CAPE = (18.472, -34.358)
COMOROS = (43.3, -11.7)
ARABIAN = (56.0, 12.0)
MALABAR = (74.5, 10.5)
STE_MARIE = (49.9, -16.9)
ST_AUGUSTINE = (43.67, -23.35)
ANGUILLA = (-63.075, 18.196)
GARDINERS = (-72.094, 41.084)
OYSTER_BAY = (-73.53, 40.87)
BOSTON = (-71.058, 42.360)
WAPPING = (-0.061, 51.507)
TILBURY = (0.364, 51.462)

LEG0 = [LONDON_GREENWICH, (1.4, 51.2), (-5.0, 49.7), (-30.0, 45.0), (-60.0, 40.0), (-73.9, 40.45), NEW_YORK]
LEG1 = [NEW_YORK, (-73.0, 38.0), (-55.0, 28.0), (-28.0, 18.0), (-10.0, -10.0), (5.0, -30.0), CAPE]
LEG2 = [CAPE, (30.0, -33.5), (38.0, -26.0), (42.0, -18.0), COMOROS]
LEG3 = [COMOROS, (50.0, -4.0), ARABIAN, MALABAR]
LEG4 = [MALABAR, (65.0, 0.0), (56.0, -10.0), STE_MARIE]
LEG5 = [STE_MARIE, (51.0, -23.0), (46.0, -25.7), ST_AUGUSTINE]
LEG6 = [ST_AUGUSTINE, (36.0, -30.0), (19.0, -35.5), (0.0, -25.0), (-25.0, -4.0), (-48.0, 8.0), ANGUILLA]
LEG7 = [ANGUILLA, (-68.0, 26.0), (-72.0, 38.0), (-71.6, 41.0), GARDINERS, (-72.4, 41.15), (-73.0, 41.1), (-73.4, 40.95), OYSTER_BAY]
LEG8 = [OYSTER_BAY, (-72.6, 41.1), (-71.2, 41.3), (-70.2, 41.7), (-70.6, 42.2), BOSTON]
LEG9 = [BOSTON, (-66.0, 43.0), (-40.0, 48.0), (-12.0, 50.5), (1.2, 51.5), TILBURY, WAPPING]

ENG = ("Kingdom of England", "Q179876")
NY = ("Province of New York", "Q769668")
MA = ("Province of Massachusetts Bay", "Q2079909")
BELL = ("Richard Coote, Earl of Bellomont", "Q3934786")
KIDD = ("William Kidd", "Q26558")
MAD = ("Madagascar", "Q1019")


def build() -> dict:
    st = Story()
    st.step("commission", "A commission to hunt pirates", "December 1695", """In December 1695 the Earl of Bellomont, governor of New York, Massachusetts and New Hampshire, asked the New York shipowner William Kidd to go after the pirates Thomas Tew, John Ireland, Thomas Wake and William Maze, and any French ships. Most of the money came from powerful men in England, and the king signed the letter of marque himself. The Crown kept ten per cent of whatever was taken. Kidd sold his own ship to help pay and was fitted with a new vessel, the Adventure Galley, built for hunting pirates, with thirty-four guns, oars and room for a crew of 150.""",
            date=when(1695, 12, end=(1696, 3)), camera={"center": [-3.0, 50.0], "zoom": 4.6},
            entities=[ent(*ENG, role="issued the letter of marque", show=True), ent(*BELL, role="governor who commissioned him"),
                      ent(*KIDD, role="privateer captain")])
    st.state("london", active=True)
    st.put("ship", start=list(LONDON_GREENWICH), at=list(LONDON_GREENWICH))
    st.step("thames", "Impressed crew and the Atlantic crossing", "1696", """Sailing down the Thames, Kidd failed to salute a Navy yacht off Greenwich, and its captain answered by pressing many of his men into naval service. Short of hands, he crossed the Atlantic to New York, taking a French vessel on the way, which his commission allowed. In New York he filled the gaps in the crew with whoever he could find, mostly hardened men and some probably former pirates. His quartermaster was Hendrick van der Heul, described by a contemporary as a small black man.""",
            date=when(1696, 4, end=(1696, 7)), camera={"center": [-30.0, 46.0], "zoom": 3.0},
            entities=[ent(*ENG, show=True), ent(*NY, role="where he recruited and sailed", show=True), ent("Hendrick van der Heul", "Q20642322", role="quartermaster")])
    st.state("route", active=True, line=chain(LEG0))
    st.state("newyork", active=True)
    st.put("ship", at=list(NEW_YORK), move="sail", via=LEG0[1:-1])
    conj(st)
    st.step("depart", "Setting course for the Cape", "September 1696", """In September 1696 Kidd weighed anchor at New York and set a course for the Cape of Good Hope, heading for the pirates' haunts around Madagascar. The route is not traced in the article and is drawn as a typical Atlantic run south past the Cape Verde region. He carried about 150 men and a ship that soon proved leaky. Colonial backing was strong at home, but the venture had to pay for itself, so it needed prizes.""",
            date=when(1696, 9, end=(1696, 12)), camera={"center": [-25.0, -2.0], "zoom": 2.4},
            entities=[ent(*NY, show=True), ent(*MA, show=True)])
    st.state("route", line=chain(LEG0, LEG1))
    st.state("cape", active=True)
    st.put("ship", at=list(CAPE), move="sail", via=LEG1[1:-1])
    conj(st)
    st.step("comoros", "Cholera in the Comoros", "1697", """Reaching the western Indian Ocean, Kidd lost about a third of his crew to cholera in the Comoros. The new ship had developed many leaks, and he found none of the pirates he expected off Madagascar. Some men deserted when the ship next anchored, and those who stayed muttered openly of mutiny. He also passed up a Dutch ship and a New York privateer, both outside his commission. The Comoros point on the map is a rough island-group centre and stands for the stay.""",
            date=when(1697, 1, end=(1697, 8)), camera={"center": [45.0, -12.0], "zoom": 4.0},
            entities=[ent(*MAD, role="the pirates' hunting ground")])
    st.state("route", line=chain(LEG0, LEG1, LEG2))
    st.state("comoros", active=True, state="infected")
    st.put("ship", at=list(COMOROS), move="sail", via=LEG2[1:-1])
    conj(st)
    st.step("moore", "The gunner William Moore", "30 October 1697", """With the voyage failing, a Dutch ship appeared on 30 October 1697. Gunner William Moore urged Kidd to attack it. Since the Dutch were not at war with England and the king was Dutch-born, Kidd refused and called Moore a lousy dog. Moore answered that Kidd had made him one, and Kidd reportedly dropped an iron-bound bucket on his head. Moore died the next day. Kidd told the surgeon he had friends in England who would bring him off. The killing would later be charged as murder. The place at sea is not recorded.""",
            date=when(1697, 10, end=(1697, 10)), camera={"center": [62.0, 4.0], "zoom": 3.4},
            entities=[ent(*KIDD, role="captain")])
    st.state("route", line=chain(LEG0, LEG1, LEG2, LEG3))
    st.put("ship", at=list(ARABIAN), move="sail", via=[LEG3[1]])
    conj(st)
    st.note(ARABIAN, "Moore struck down; place unknown", "death", conjectural=True)
    st.step("quedagh", "The Quedagh Merchant", "30 January 1698", """On 30 January 1698 Kidd raised French colours and took his greatest prize, the 400-ton Quedagh Merchant, an Indian ship hired by Armenian merchants and loaded with silks, muslins, gold and silver. Her English captain, Wright, carried passes from the French East India Company. When word reached England, officials began to treat Kidd as a pirate. He kept the passes, hoping they would justify the seizure, and renamed the ship Adventure Prize. The capture point is placed off the Malabar coast, a guess.""",
            date=when(1698, 1, end=(1698, 1)), camera={"center": [66.0, 8.0], "zoom": 3.6},
            entities=[ent(*KIDD, role="captor"), ent(*ENG, show=True)])
    st.state("route", line=chain(LEG0, LEG1, LEG2, LEG3))
    st.state("prize", active=True, state="captured", by="kidd")
    st.put("ship", at=list(MALABAR), move="sail", via=[(66.0, 11.5)])
    conj(st)
    st.step("madagascar", "Culliford and the mutiny", "April 1698", """On 1 April 1698 Kidd reached Madagascar, met the trader Tempest Rogers, and found his first pirate, Robert Culliford, who had once stolen Kidd's ship at Antigua. Accounts differ. One has Kidd drink Culliford's health and give him gifts; the other, by Richard Zacks, has him order an attack that his crew refused, threatening to shoot him. Both agree that most of his men went over to Culliford and only thirteen stayed. Sainte-Marie is a mainstream choice for the meeting place; the article does not name it.""",
            date=when(1698, 4, end=(1698, 5)), camera={"center": [52.0, -15.0], "zoom": 4.4},
            entities=[ent(*MAD, role="pirate base"), ent(*KIDD, role="captain")])
    st.state("route", line=chain(LEG0, LEG1, LEG2, LEG3, LEG4))
    st.state("stemarie", active=True)
    st.put("ship", at=list(STE_MARIE), move="sail", via=LEG4[1:-1])
    conj(st)
    st.step("burn", "Burning the Adventure Galley", "Mid-1698", """Deciding to go home, Kidd had the worm-eaten Adventure Galley burned after stripping her of every scrap of metal, even the hinges. With the loyal remnant of the crew he sailed in the Adventure Prize, calling first at St. Augustine's Bay for repairs. Some of his men found their own way back to North America as passengers on Giles Shelley's ship Nassau. The map puts the bay on Madagascar's southwest coast and marks the sailing round the island as a guess.""",
            date=when(1698, 6, end=(1698, 9)), camera={"center": [48.0, -20.0], "zoom": 4.6},
            entities=[ent(*MAD, role="island of departure")])
    st.state("route", line=chain(LEG0, LEG1, LEG2, LEG3, LEG4, LEG5))
    st.state("augustine", active=True)
    st.put("ship", at=list(ST_AUGUSTINE), move="sail", via=LEG5[1:-1])
    conj(st)
    st.step("anguilla", "Learning he was wanted", "1699", """Kidd crossed back to the Caribbean, and the long run past the Cape is not documented, so the line is a plain guess. At Anguilla, the first port he reached, he learned that he was a wanted man. The Act of Grace of 1698 offered pardon to pirates in the Indian Ocean but exempted Kidd, who had powerful Whig backers, along with Henry Every. His ship was now a marked vessel, so he hid it in the Caribbean and sold off the remaining goods through the fence William Burke before continuing north in a sloop.""",
            date=when(1699, 4, end=(1699, 6)), camera={"center": [-30.0, 0.0], "zoom": 2.4},
            entities=[ent(*ENG, show=True)])
    st.state("route", line=chain(LEG0, LEG1, LEG2, LEG3, LEG4, LEG5, LEG6))
    st.state("anguilla", active=True)
    st.put("ship", at=list(ANGUILLA), move="sail", via=LEG6[1:-1])
    conj(st)
    st.step("gardiners", "Gardiners Island and Oyster Bay", "June 1699", """To avoid mutinous men gathered in New York, Kidd took the sloop around the eastern tip of Long Island and back along the Sound to Oyster Bay, judged safer than the crowded Narrows. He left some of his treasure on Gardiners Island, hoping that knowing where it lay would give him something to bargain with. Governor Bellomont, who had invested in the voyage, was away in Boston. The waypoints between Anguilla and Long Island are guesses and stand for the coastal passage.""",
            date=when(1699, 6, end=(1699, 6)), camera={"center": [-72.5, 41.2], "zoom": 6.4},
            entities=[ent(*NY, show=True), ent("Long Island", "Q18438", role="route around its tip")])
    st.state("route", line=chain(LEG0, LEG1, LEG2, LEG3, LEG4, LEG5, LEG6, LEG7))
    st.state("gardiners", active=True)
    st.put("ship", at=list(OYSTER_BAY), move="sail", via=LEG7[1:-1])
    conj(st)
    st.step("arrest", "Arrest in Boston", "6 July 1699", """Bellomont feared being implicated himself and decided that handing Kidd over in chains was his best hope. He lured Kidd to Boston with promises of clemency and had him arrested on 6 July 1699. Kidd was held in Stone Prison, mostly in solitary, and his wife Sarah was jailed too. Conditions were so harsh that they were said to have unsettled his mind. Pressed to name his Whig patrons, he refused. The way from Oyster Bay to Boston is not given in the article, so the track is a guess.""",
            date=when(1699, 7, end=(1699, 7)), camera={"center": [-71.5, 41.8], "zoom": 6.0},
            entities=[ent(*BELL, role="arrested him"), ent(*MA, role="colony where he was jailed", show=True)])
    st.state("route", line=chain(LEG0, LEG1, LEG2, LEG3, LEG4, LEG5, LEG6, LEG7, LEG8))
    st.state("boston", active=True, state="captured", by="kidd")
    st.put("ship", at=list(BOSTON), move="sail", via=LEG8[1:-1])
    conj(st)
    st.step("london", "Trial and the gallows at Wapping", "May 1701", """The new Tory ministry hoped Kidd would damage the Whigs, but he would not talk, and he was shipped to London to face the High Court of Admiralty on piracy and the killing of William Moore. He spent almost two years in Newgate. His defence money went missing until the morning of the trial, and he was shocked by the murder charge. He was convicted of murder and five counts of piracy and hanged at Execution Dock, Wapping, on 23 May 1701. The rope broke at the first attempt. His body hung in a gibbet at Tilbury Point for three years.""",
            date=when(1700, 2, end=(1701, 5)), camera={"center": [-30.0, 47.0], "zoom": 2.9},
            entities=[ent(*ENG, role="tried and executed him", show=True), ent("Wapping", "Q124046", role="Execution Dock")])
    st.state("route2", active=True, line=chain(LEG9))
    st.state("wapping", active=True, state="founded")
    st.state("tilbury", active=True)
    st.hide("ship")
    st.put("captive", start=list(BOSTON), at=list(WAPPING), move="sail", via=LEG9[1:-1])
    conj(st)

    features = [
        city("london", LONDON_GREENWICH, "Greenwich", name="Greenwich", kind="port"),
        city("newyork", NEW_YORK, "New York", name="New York City", kind="port"),
        site("cape", CAPE, "Cape of Good Hope", "Cape of Good Hope", None),
        site("comoros", COMOROS, "Comoros (approximate)", "Comoros", None, conjectural=True),
        site("prize", (66.0, 11.5), "Quedagh Merchant taken (approx.)", "Quedagh Merchant", None, conjectural=True),
        site("stemarie", STE_MARIE, "Madagascar meeting (approx.)", "Sainte-Marie", None, conjectural=True),
        site("augustine", ST_AUGUSTINE, "St. Augustine's Bay", "St. Augustine's Bay", None, conjectural=True),
        site("anguilla", ANGUILLA, "Anguilla", "Anguilla", None),
        site("gardiners", GARDINERS, "Gardiners Island cache", "Gardiners Island", None),
        city("boston", BOSTON, "Boston", name="Boston", qid="Q100", kind="port"),
        city("wapping", WAPPING, "Wapping, Execution Dock", name="Wapping", qid="Q124046", kind="port"),
        site("tilbury", TILBURY, "Tilbury Point gibbet", "Tilbury", None),
        march("route", "Adventure Galley and Adventure Prize, 1696-99", sea_chain(LEG0, LEG1, LEG2, LEG3, LEG4, LEG5, LEG6, LEG7, LEG8), route_kind="voyage"),
        march("route2", "Kidd's passage to London, 1700", sea_chain(LEG9), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="captain-kidd", kind="exploration",
        entity={"name": "William Kidd", "wikidata": "Q26558"},
        title="Captain Kidd's voyage, 1696-1701", date_label="1695-1701", year=1695,
        period={"start": {"year": 1695, "month": 12}, "end": {"year": 1701, "month": 5}},
        camera={"center": [-20.0, 20.0], "zoom": 1.9},
        intro="""William Kidd, a Scottish-born ship captain settled in New York, was commissioned in 1695 to hunt pirates and French ships in the Indian Ocean. Rich backers, among them peers and the king, paid most of the cost. The venture went wrong: cholera, a leaky ship and a restless crew, few targets and a killing aboard. In January 1698 he took the Quedagh Merchant, a ship with French passes, and the Crown began to call him a pirate. Most of his men deserted at Madagascar. He sailed home to the Caribbean and Long Island, was lured to Boston and arrested in July 1699, tried in London and hanged at Wapping in May 1701. This story follows that voyage and its end.""",
        outcome="Kidd was hanged at Execution Dock, Wapping, on 23 May 1701. French passes found in the early twentieth century cast doubt on the extent of his guilt.",
        uncertainty="Every sea route is a reconstruction through guessed waypoints: the article gives no track. The Comoros, the Malabar-coast capture point of the Quedagh Merchant, Sainte-Marie as the Madagascar meeting place, St. Augustine's Bay, the place of Moore's death and the Boston passage are placed conjecturally. Accounts of the meeting with Culliford conflict: A General History of the Pyrates has a friendly greeting, Zacks a refused attack. Dates between milestone events are approximate.",
        legend=[{"swatch": "#b45309", "label": "Voyage (reconstructed)", "style": "line"}],
        sources=[{"title": "William Kidd — Wikipedia", "url": "https://en.wikipedia.org/wiki/William_Kidd", "kind": "web"}],
        sides=[{"id": "kidd", "name": "Kidd's expedition", "color": "#b45309", "polity": {"name": ENG[0], "wikidata": ENG[1]}}],
        units=[{"id": "ship", "side": "kidd", "kind": "ship", "label": "Adventure Galley / Adventure Prize"},
               {"id": "captive", "side": "kidd", "kind": "group", "label": "Kidd, prisoner"}],
        features=features,
    )
