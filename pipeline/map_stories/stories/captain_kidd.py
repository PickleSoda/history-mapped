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
CAPE_SEA = (18.3, -34.7)
COMOROS = (43.15, -11.5)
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

LEG0 = [LONDON_GREENWICH, TILBURY, (0.9, 51.5), (1.2, 51.5), (1.6, 51.38), (1.45, 51.0), (0.5, 50.6), (-2.0, 50.2), (-6.0, 49.6),
        (-30.0, 45.0), (-60.0, 40.0), (-73.9, 40.45), (-74.04, 40.6), NEW_YORK]
LEG1 = [NEW_YORK, (-74.04, 40.6), (-73.9, 40.45), (-73.0, 38.0), (-55.0, 28.0), (-28.0, 18.0), (-10.0, -10.0), (5.0, -30.0), CAPE_SEA]
LEG2 = [CAPE_SEA, (20.0, -35.3), (25.0, -34.6), (30.0, -33.5), (38.0, -26.0), (42.0, -18.0), COMOROS]
LEG3 = [COMOROS, (50.0, -4.0), ARABIAN, MALABAR]
LEG4 = [MALABAR, (65.0, 0.0), (56.0, -10.0), STE_MARIE]
LEG5 = [STE_MARIE, (51.0, -23.0), (47.0, -25.6), (45.2, -26.1), (43.4, -24.8), ST_AUGUSTINE]
LEG6 = [ST_AUGUSTINE, (40.0, -27.5), (32.0, -33.5), (25.0, -34.6), (20.0, -35.3), (15.0, -33.0), (0.0, -25.0), (-25.0, -4.0), (-48.0, 8.0),
        (-62.5, 18.6), ANGUILLA]
LEG7 = [ANGUILLA, (-68.0, 26.0), (-72.0, 38.0), (-71.6, 41.0), (-71.8, 41.15), GARDINERS, (-72.21, 41.18), (-72.5, 41.2), (-73.0, 41.1),
        (-73.45, 41.0), (-73.52, 40.95), OYSTER_BAY]
LEG8 = [OYSTER_BAY, (-73.52, 40.95), (-73.0, 41.1), (-72.07, 41.23), (-71.6, 41.27), (-71.2, 41.3), (-70.8, 41.2), (-70.1, 41.18),
        (-69.8, 41.4), (-69.85, 41.75), (-69.9, 42.12), (-70.6, 42.3), BOSTON]
LEG9 = [BOSTON, (-70.6, 42.3), (-66.0, 43.0), (-40.0, 48.0), (-12.0, 49.5), (-6.0, 49.6), (-2.0, 50.2), (0.5, 50.6), (1.45, 51.0),
        (1.6, 51.38), (1.2, 51.5), TILBURY, WAPPING]

ENG = ("Kingdom of England", "Q179876")
NY = ("Province of New York", "Q769668")
MA = ("Province of Massachusetts Bay", "Q2079909")
BELL = ("Richard Coote, Earl of Bellomont", "Q3934786")
KIDD = ("William Kidd", "Q26558")


def build() -> dict:
    st = Story()
    st.step("commission", "A commission to hunt pirates", "December 1695", """In December 1695 the Earl of Bellomont, named governor of New York, Massachusetts and New Hampshire, asked the New York privateer William Kidd to go after the pirates Thomas Tew, John Ireland, Thomas Wake and William Maze, and any French ships. Peers of the realm, among the most powerful men in England, paid four-fifths of the cost, and King William III signed the letter of marque himself; Henry Gilbert's The Book of Pirates suggests the king also fronted some of the money. The letter reserved ten per cent of the loot for the Crown. Kidd sold his own ship, the Antigua, to raise funds, and sailed in a new vessel, the Adventure Galley, well suited to catching pirates, with 34 cannon, oars and 150 men.""",
            date=when(1695, 12, end=(1696, 3)), camera={"center": [-3.0, 50.0], "zoom": 4.6},
            entities=[ent(*ENG, role="issued the letter of marque", show=True), ent(*BELL, role="governor who commissioned him"),
                      ent(*KIDD, role="privateer captain")])
    st.state("london", active=True)
    st.put("ship", start=list(LONDON_GREENWICH), at=list(LONDON_GREENWICH))
    st.step("thames", "Impressed crew and the Atlantic crossing", "1696", """Sailing down the Thames, Kidd failed to salute a Navy yacht off Greenwich, and its captain answered by pressing many of his men into naval service. Short of hands, he crossed the Atlantic to New York, taking a French vessel on the way, which his commission allowed. In New York he picked up replacement crew, the vast majority of them known and hardened criminals, some likely former pirates. His quartermaster was Hendrick van der Heul, described by a contemporary as a small black man.""",
            date=when(1696, 4, end=(1696, 7)), camera={"center": [-30.0, 46.0], "zoom": 3.0},
            entities=[ent(*ENG, show=True), ent(*NY, role="where he recruited and sailed", show=True), ent("Hendrick van der Heul", "Q20642322", role="quartermaster")])
    st.state("route", active=True, line=chain(LEG0))
    st.state("newyork", active=True)
    st.put("ship", at=list(NEW_YORK), move="sail", via=LEG0[1:-1])
    conj(st)
    st.step("depart", "Setting course for the Cape", "September 1696", """In September 1696 Kidd weighed anchor at New York and set a course for the Cape of Good Hope in southern Africa, bound for the Indian Ocean and the pirates he expected to find off Madagascar.""",
            date=when(1696, 9, end=(1696, 12)), camera={"center": [-25.0, -2.0], "zoom": 2.4},
            entities=[ent(*NY, role="port of departure", show=True)])
    st.state("route", line=chain(LEG0, LEG1))
    st.state("cape", active=True)
    st.put("ship", at=list(CAPE_SEA), move="sail", via=LEG1[1:-1])
    conj(st)
    st.step("comoros", "Cholera in the Comoros", "1696-1697", """A third of Kidd's crew died of cholera on the Comoros. The new ship developed many leaks, and he failed to find the pirates he expected off Madagascar. With the venture failing, he grew desperate to cover its costs, yet he passed up several ships, among them a Dutch ship and a New York privateer, both outside his commission. Some men deserted the next time the ship anchored offshore, and those who stayed made constant open threats of mutiny.""",
            date=when(1697, 1, end=(1697, 8)), camera={"center": [45.0, -12.0], "zoom": 4.0},
            entities=[ent(*KIDD, role="captain")])
    st.state("route", line=chain(LEG0, LEG1, LEG2))
    st.state("comoros", active=True, state="infected")
    st.put("ship", at=list(COMOROS), move="sail", via=LEG2[1:-1])
    conj(st)
    st.step("moore", "The gunner William Moore", "30 October 1697", """With the voyage failing, a Dutch ship appeared on 30 October 1697. Gunner William Moore urged Kidd to attack it, an act that would have been considered piratical, since the Dutch were not at war with England, and also certain to anger the Dutch-born King William. Kidd refused and called Moore a lousy dog. Moore answered that Kidd had made him one, and Kidd reportedly dropped an iron-bound bucket on him, fracturing his skull. Moore died the next day. Kidd told the surgeon he had good friends in England who would bring him off. The killing would later be charged as murder.""",
            date=when(1697, 10, end=(1697, 10)), camera={"center": [62.0, 4.0], "zoom": 3.4},
            entities=[ent(*KIDD, role="captain")])
    st.state("route", line=chain(LEG0, LEG1, LEG2, LEG3[:3]))
    st.put("ship", at=list(ARABIAN), move="sail", via=[LEG3[1]])
    conj(st)
    st.note(ARABIAN, "Moore struck down", "death", conjectural=True)
    st.step("quedagh", "The Quedagh Merchant", "30 January 1698", """On 30 January 1698 Kidd raised French colours and took his greatest prize, the 400-ton Quedagh Merchant, an Indian ship hired by Armenian merchants and loaded with silks, muslins, gold and silver. Her English captain, Wright, had bought passes from the French East India Company promising him the protection of the French Crown. When word reached England, officials classified Kidd as a pirate. He kept the passes and the ship, perhaps hoping the passes would give him legal cover to keep her and her cargo, and renamed her Adventure Prize.""",
            date=when(1698, 1, end=(1698, 1)), camera={"center": [66.0, 8.0], "zoom": 3.6},
            entities=[ent(*KIDD, role="captor"), ent(*ENG, show=True)])
    st.state("route", line=chain(LEG0, LEG1, LEG2, LEG3))
    st.state("prize", active=True, state="captured", by="kidd")
    st.put("ship", at=list(MALABAR), move="sail", via=[(66.0, 11.5)])
    conj(st)
    st.step("madagascar", "Culliford and the mutiny", "April 1698", """On 1 April 1698 Kidd reached Madagascar, met the trader Tempest Rogers, and found his first pirate, Robert Culliford, who had once stolen Kidd's ship at Antigua. Accounts differ. A General History of the Pyrates, published more than 25 years later, has Kidd drink Culliford's health and give him an anchor and some guns; Richard Zacks, in a 2002 book that cites no source for this, has him order an attack that his crew refused, threatening to shoot him instead. Both agree that most of his men went over to Culliford and only thirteen stayed.""",
            date=when(1698, 4, end=(1698, 5)), camera={"center": [52.0, -15.0], "zoom": 4.4},
            entities=[ent(*KIDD, role="captain")])
    st.state("route", line=chain(LEG0, LEG1, LEG2, LEG3, LEG4))
    st.state("stemarie", active=True)
    st.put("ship", at=list(STE_MARIE), move="sail", via=LEG4[1:-1])
    conj(st)
    st.step("burn", "Burning the Adventure Galley", "After 1 April 1698", """Deciding to go home, Kidd had the worm-eaten Adventure Galley burned after stripping her of every scrap of metal, even the hinges. With the loyal remnant of the crew he sailed in the Adventure Prize, calling first at St. Augustine's Bay for repairs. Some of his men found their own way back to North America as passengers on Giles Shelley's ship Nassau.""",
            date=when(1698, 6, end=(1698, 9)), camera={"center": [48.0, -20.0], "zoom": 4.6},
            entities=[ent(*KIDD, role="captain")])
    st.state("route", line=chain(LEG0, LEG1, LEG2, LEG3, LEG4, LEG5))
    st.state("augustine", active=True)
    st.put("ship", at=list(ST_AUGUSTINE), move="sail", via=LEG5[1:-1], label="Adventure Prize")
    conj(st)
    st.step("anguilla", "Learning he was wanted", "1698-1699", """Kidd sailed back to the Caribbean. At Anguilla, the first port he reached, he learned that he was a wanted man. The Act of Grace of 1698 offered pardon to pirates in the Indian Ocean but specifically exempted Kidd, because of his association with prominent Whig statesmen, and Henry Every. His ship was now a marked vessel, so he hid it in the Caribbean and sold off the remaining goods through the fence William Burke before continuing north in a sloop.""",
            date=when(1699, 4, end=(1699, 6)), camera={"center": [-30.0, 0.0], "zoom": 2.4},
            entities=[ent(*ENG, show=True)])
    st.state("route", line=chain(LEG0, LEG1, LEG2, LEG3, LEG4, LEG5, LEG6))
    st.state("anguilla", active=True)
    st.put("ship", at=list(ANGUILLA), move="sail", via=LEG6[1:-1])
    conj(st)
    st.step("gardiners", "Gardiners Island and Oyster Bay", "June 1699", """To avoid mutinous men gathered in New York, Kidd took the sloop around the eastern tip of Long Island and back along the Sound to Oyster Bay, judged safer than the crowded Narrows. He left some of his treasure on Gardiners Island, hoping that knowing where it lay would give him something to bargain with. Governor Bellomont, who had invested in the voyage, was away in Boston.""",
            date=when(1699, 6, end=(1699, 6)), camera={"center": [-72.5, 41.2], "zoom": 6.4},
            entities=[ent(*NY, show=True), ent("Long Island", "Q18438", role="route around its tip")])
    st.state("route", line=chain(LEG0, LEG1, LEG2, LEG3, LEG4, LEG5, LEG6, LEG7))
    st.state("gardiners", active=True)
    st.put("ship", at=list(OYSTER_BAY), move="sail", via=LEG7[1:-1], label="Kidd's sloop")
    conj(st)
    st.step("arrest", "Arrest in Boston", "6 July 1699", """Bellomont feared being implicated himself and decided that handing Kidd over in chains was his best hope. He lured Kidd to Boston with false promises of clemency and had him arrested on 6 July 1699. Kidd was held in Stone Prison, mostly in solitary, and his wife Sarah was jailed too. Conditions were so harsh that they were said to have driven him at least temporarily insane.""",
            date=when(1699, 7, end=(1699, 7)), camera={"center": [-71.5, 41.8], "zoom": 6.0},
            entities=[ent(*BELL, role="arrested him"), ent(*MA, role="colony where he was jailed", show=True)])
    st.state("route", line=chain(LEG0, LEG1, LEG2, LEG3, LEG4, LEG5, LEG6, LEG7, LEG8))
    st.state("boston", active=True)
    st.put("ship", at=list(BOSTON), move="sail", via=LEG8[1:-1])
    conj(st)
    st.step("london", "Trial and the gallows at Wapping", "May 1701", """The new Tory ministry hoped Kidd would damage the Whigs, but he would not talk, and he was shipped to London to face the High Court of Admiralty on piracy and the killing of William Moore. He was held in Newgate Prison to await trial. The money set aside for his defence was misplaced until just before the trial, and he had no lawyers until the morning it began. He was shocked to learn that he was charged with murder. He was convicted of murder and five counts of piracy and hanged at Execution Dock, Wapping, on 23 May 1701. The rope broke at the first attempt. His body hung in a gibbet at Tilbury Point for three years.""",
            date=when(1700, 4, end=(1701, 5)), camera={"center": [-30.0, 47.0], "zoom": 2.9},
            entities=[ent(*ENG, role="tried and executed him", show=True), ent("Wapping", "Q124046", role="Execution Dock")])
    st.state("route2", active=True, line=chain(LEG9))
    st.state("wapping", active=True)
    st.state("tilbury", active=True)
    st.hide("ship")
    st.put("captive", start=list(BOSTON), at=list(WAPPING), move="sail", via=LEG9[1:-1])
    conj(st)

    features = [
        city("london", LONDON_GREENWICH, "Greenwich", name="Greenwich", kind="port"),
        city("newyork", NEW_YORK, "New York", name="New York City", kind="port"),
        site("cape", CAPE, "Cape of Good Hope", "Cape of Good Hope", None),
        site("comoros", COMOROS, "Comoros (approximate)", "Comoros", None, conjectural=True),
        site("prize", MALABAR, "Quedagh Merchant taken (approx.)", "Quedagh Merchant", None, conjectural=True),
        site("stemarie", STE_MARIE, "Madagascar meeting (approx.)", "Sainte-Marie", None, conjectural=True),
        site("augustine", ST_AUGUSTINE, "St. Augustine's Bay", "St. Augustine's Bay", None, conjectural=True),
        site("anguilla", ANGUILLA, "Anguilla", "Anguilla", None),
        site("gardiners", GARDINERS, "Gardiners Island cache", "Gardiners Island", None),
        city("boston", BOSTON, "Boston", name="Boston", qid="Q100", kind="port"),
        city("wapping", WAPPING, "Wapping, Execution Dock", name="Wapping", qid="Q124046", kind="port"),
        site("tilbury", TILBURY, "Tilbury Point gibbet", "Tilbury", None),
        march("route", "Kidd's voyage, 1696-99", sea_chain(LEG0, LEG1, LEG2, LEG3, LEG4, LEG5, LEG6, LEG7, LEG8), route_kind="voyage"),
        march("route2", "Kidd's passage to London as a prisoner, 1700", sea_chain(LEG9), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="captain-kidd", kind="exploration",
        entity={"name": "William Kidd", "wikidata": "Q26558"},
        title="Captain Kidd's voyage, 1696-1701", date_label="1695-1701", year=1695,
        period={"start": {"year": 1695, "month": 12}, "end": {"year": 1701, "month": 5}},
        camera={"center": [-20.0, 20.0], "zoom": 1.9},
        intro="""William Kidd, a Scottish-born ship captain settled in New York, was commissioned in 1695 to hunt pirates and French ships in the Indian Ocean. Peers of the realm paid four-fifths of the cost. The venture went wrong: cholera, a leaky ship and a restless crew, few targets and a killing aboard. In January 1698 he took the Quedagh Merchant, a ship with French passes, and English officials classified him as a pirate. Most of his men deserted at Madagascar. He sailed home to the Caribbean and Long Island, was lured to Boston and arrested in July 1699, tried in London and hanged at Wapping in May 1701. This story follows that voyage and its end.""",
        outcome="Kidd was hanged at Execution Dock, Wapping, on 23 May 1701. French passes found in the early twentieth century cast doubt on the extent of his guilt.",
        uncertainty="Every sea route is a reconstruction through guessed waypoints, including the Atlantic run south past the Cape Verde region, the passages round southern Africa, the return to the Caribbean and the passage from Oyster Bay to Boston. The Comoros point, the place of Moore's death, the capture point of the Quedagh Merchant off the Malabar coast, Sainte-Marie as the Madagascar meeting place and St. Augustine's Bay are placed conjecturally. Accounts of the meeting with Culliford conflict: A General History of the Pyrates, published more than 25 years after the event by an author whose identity is disputed, has a friendly greeting; Richard Zacks has a refused attack and cites no source for it. Bellomont is described as already governing New York, Massachusetts and New Hampshire when he approached Kidd in December 1695, but his commissions as governor were not finalized until 1 June 1697, and he reached New York only on 2 April 1698. Kidd is said to have been held in Newgate for almost two years before his trial, yet he was shipped to London only in April 1700 and was hanged on 23 May 1701. Van der Heul may have been African or of Dutch descent; his known ancestry is Dutch, and the contemporary phrase “small black Man” may simply describe swarthy skin or black hair. Dates between the dated events (September 1696, 30 October 1697, 30 January 1698, 1 April 1698, June 1699 and 6 July 1699) are approximate.",
        legend=[{"swatch": "#b45309", "label": "Voyage (reconstructed)", "style": "line"}],
        sources=[{"title": "William Kidd — Wikipedia", "url": "https://en.wikipedia.org/wiki/William_Kidd", "kind": "web"}],
        sides=[{"id": "kidd", "name": "Kidd's expedition", "color": "#b45309", "polity": {"name": ENG[0], "wikidata": ENG[1]}}],
        units=[{"id": "ship", "side": "kidd", "kind": "ship", "label": "Adventure Galley / Adventure Prize"},
               {"id": "captive", "side": "kidd", "kind": "group", "label": "Kidd, prisoner"}],
        features=features,
    )
