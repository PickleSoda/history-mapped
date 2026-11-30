"""Samuel Bellamy, 1715-1717 (and the wreck's rediscovery) - map story builder (schema 3, campaign).
Sources: Wikipedia 'Samuel Bellamy', 'Paulsgrave Williams' (read through brief/research).
Anchors: town points from OSM/Wikidata via places; reconstructed: all sea legs, the 1715 fleet site, the wreck position."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain, site

CAPECOD = (-70.03, 41.93)      # Wellfleet
EASTHAM = (-69.974, 41.831)
BARNSTABLE = (-70.304, 41.702)
BLOCKISLAND = (-71.575, 41.175)  # between the two Block Island lights (DB points)
BLOCK_ANCH = (-71.53, 41.17)    # conjectural: off Block Island's east shore
MAINE = (-69.0, 43.5)           # conjectural: the meeting place off Maine
NASSAU = (-77.338, 25.078)
BOSTON = (-71.058, 42.359)
FLORIDA = (-80.4, 27.6)        # conjectural: east Florida coast, 1715 fleet wreck zone
WINDWARD = (-73.81, 19.95)
WRECK = (-69.96, 41.89)        # conjectural: sand bar off Wellfleet
HITTIS = (-3.798, 50.741)

L1 = [CAPECOD, (-70.12, 42.0), (-70.3, 42.09), (-70.2, 42.17), (-69.9, 42.1), (-68.5, 39.0), (-73.0, 35.0), (-77.0, 31.5), FLORIDA]
L2 = [FLORIDA, (-79.0, 26.5), NASSAU]
L3 = [NASSAU, (-76.0, 23.0), (-74.5, 21.0), WINDWARD]
L4 = [WINDWARD, (-75.5, 26.0), (-76.0, 33.0), (-73.0, 38.5), (-70.0, 40.5), (-69.85, 41.85), WRECK]
SOUTH = [MAINE, (-69.7, 41.0), (-73.0, 35.0), (-76.0, 30.0), (-76.6, 26.5), (-76.9, 25.7), (-77.36, 25.12)]

ENG = ("Kingdom of Great Britain", "Q161885")
MASS = ("Province of Massachusetts Bay", "Q2079909")

def build() -> dict:
    st = Story()
    st.step("capecod", "Cape Cod, about 1715", "About 1715", """Bellamy's birthplace is uncertain: Hittisleigh in Devon by one account, London by his own claim, as a sailor he captured testified in 1716. He went to sea young and served in the Royal Navy. About 1715 he reached Cape Cod, perhaps to find relatives. Local lore ties him to Goody Hallett, the "Witch of Wellfleet", though her age and marital status remain much debated.""",
            date=when(1715), camera={"center": [-70.0, 41.9], "zoom": 6.0},
            entities=[ent(*ENG, role="his homeland", show=True), ent(*MASS, role="colony of Cape Cod", show=True)])
    st.state("eastham", active=True); st.state("wellfleet", active=True)
    st.put("bellamy", start=list(CAPECOD), at=list(CAPECOD))

    st.step("treasure", "Hunting the Spanish treasure", "Early 1716", """Early in 1716 Bellamy left the Cape with a group of men to look for the 1715 Spanish treasure fleet, wrecked the summer before in a hurricane off Florida's east coast. A wealthy jeweler, Palgrave Williams, son of Rhode Island's attorney general, joined and paid for the venture. In local lore Hallett, left behind, was found to be pregnant, and the tale has a grim end.""",
            date=when(1716, 1, end=(1716, 5)), camera={"center": [-74.0, 34.0], "zoom": 4.2},
            entities=[ent("Palgrave Williams", "Q39088373", role="financier")])
    st.state("route", active=True, line=chain(L1)); st.state("florida", active=True)
    st.put("bellamy", at=list(FLORIDA), move="sail", via=L1[1:-1]); conj(st)

    st.step("bahamas", "Turning to piracy", "1716", """The treasure hunters had little luck and joined the pirate Benjamin Hornigold, whose ship Marianne had Edward Teach, soon known as Blackbeard, as first mate. The base was the Bahamas, with Nassau at its centre. Hornigold would not attack English ships, which set the crew against him.""",
            date=when(1716, 5, end=(1716, 6)), camera={"center": [-77.5, 26.5], "zoom": 5.0},
            entities=[ent("Benjamin Hornygold", "Q542786", role="captain"), ent("Blackbeard", "Q213518", role="first mate"), ent("Republic of Pirates", "Q18085321", role="pirate haven at Nassau")])
    st.state("route", line=chain(L1, L2)); st.state("nassau", active=True)
    st.put("bellamy", at=list(NASSAU), move="sail", via=L2[1:-1]); conj(st)

    st.step("elected", "Bellamy elected captain", "Summer 1716", """By crew vote in the summer of 1716 Hornigold was deposed, and he left with loyalists including Teach. The remaining 90-man crew elected Bellamy. In December 1716, near the Virgin Islands, they took the Sultana; she became Bellamy's galley, and Williams took command of the Marianne. Olivier Levasseur sailed with them briefly, then left early in 1717 to raid South America.""",
            date=when(1716, 6, end=(1716, 9)),
            entities=[ent("Olivier Levasseur", "Q1798655", role="sailed alongside")])
    st.state("mariannesite", active=True)
    st.put("williams", start=list(NASSAU), at=list(NASSAU))

    st.step("windward", "The Whydah taken", "Spring 1717", """In spring 1717 Bellamy sighted the Whydah Gally in the Windward Passage between Hispaniola and Cuba. The new English slave ship, with 18 guns, had just sold 312 captives and carried gold, indigo, ivory and other goods. After a three-day chase and one shot, Captain Lawrence Prince struck his flag. Bellamy gave him the Sultana in exchange and refitted the Whydah with 28 guns.""",
            date=when(1717, 2, end=(1717, 3)), camera={"center": [-74.5, 22.0], "zoom": 5.4},
            entities=[ent("Atlantic slave trade", "Q10701282", role="trade the ship served")])
    st.state("route", line=chain(L1, L2, L3)); st.state("windwardsite", active=True, state="captured", by="p")
    st.state("mariannesite", active=False)
    st.put("bellamy", at=list(WINDWARD), move="sail", via=L3[1:-1]); conj(st)
    st.put("williams", at=[-73.6, 20.15], move="sail", via=L3[1:-1]); conj(st)

    st.step("north", "North along the coast", "March-April 1717", """With his new flagship Bellamy turned north along the Carolina coast toward New England, Williams in the Marianne with him, and they took ships on the way; fog and storms parted them off Virginia, but they soon met again. Johnson's General History tells of the Whydah taking Captain Beer's sloop and gives "Captain Bellamy" a famous speech, without naming Samuel; Philip Gosse and other writers give the speech to Charles Bellamy, a separate pirate. The two worked the same waters at the same time, and their deeds are often conflated.""",
            date=when(1717, 3, end=(1717, 4)), camera={"center": [-72.0, 33.0], "zoom": 4.2})
    st.state("route", line=chain(L1, L2, L3, L4[:4]))
    st.put("bellamy", at=[-73.0, 38.5], move="sail", via=L4[1:3]); conj(st)
    st.put("williams", at=[-72.8, 38.2], move="sail", via=L4[1:3]); conj(st)

    st.step("split", "Williams goes to Rhode Island", "April 1717", """Near Cape Cod Williams asked to visit his family in Rhode Island, and the two agreed to meet again off Maine; in mid-April Williams put in at Block Island. Bellamy took several small vessels in the area, among them the Anne Galley, which he gave to his quartermaster Richard Noland to command. If Bellamy meant to see Hallett again, he never did.""",
            date=when(1717, 4, end=(1717, 4)), camera={"center": [-70.5, 41.6], "zoom": 6.4},
            entities=[ent("Colony of Rhode Island and Providence Plantations", "Q2335224", role="Williams's family home")])
    st.state("route", line=chain(L1, L2, L3, L4[:5]))
    st.state("blockisland", active=True)
    st.put("bellamy", at=[-70.0, 40.5], move="sail", via=[L4[3]]); conj(st)
    st.put("williams", at=list(BLOCK_ANCH), move="sail", via=[(-70.3, 40.6)]); conj(st)
    st.put("noland", start=[-69.8, 40.7], at=[-69.8, 40.7])

    st.step("wreck", "The wreck, 26 April 1717", "26 April 1717", """At midnight on 26 April a nor'easter drove the Whydah onto a sand bar some 500 feet off what is now Wellfleet. Her masts snapped and she capsized in about 30 feet of water. Of 146 aboard only two lived. A second ship, the Mary Anne, was also wrecked that night several miles south, leaving seven more survivors.""",
            date=when(1717, 4, end=(1717, 4)), camera={"center": [-70.0, 41.9], "zoom": 8.0})
    st.state("route", line=chain(L1, L2, L3, L4))
    st.put("bellamy", at=list(WRECK), move="sail", via=[L4[5]]); conj(st)
    st.state("wreck", active=True, state="destroyed")

    st.step("aftermath", "Williams and Noland", "Summer 1717", """Williams waited off Maine; when Bellamy never came to the meeting, he realized what had happened and took the Marianne south to Nassau. Noland searched off Maine, then sailed the Anne Galley south, raiding on the way, and accepted a pardon in the Bahamas.""",
            date=when(1717, 5, end=(1717, 8)), camera={"center": [-72.0, 33.0], "zoom": 4.0})
    st.hide("bellamy")
    st.put("williams", start=list(BLOCK_ANCH), at=list(NASSAU), move="sail", via=[(-71.0, 41.05), (-69.8, 41.15), (-69.6, 42.3), *SOUTH]); conj(st)
    st.put("noland", start=[-69.8, 40.7], at=list(NASSAU), move="sail", via=[(-69.6, 42.3), *SOUTH]); conj(st)

    st.step("trial", "Trial in Boston", "Autumn 1717", """Nine survivors from the two wrecks were taken and tried for piracy in Boston. Six were convicted on 22 October 1717 and hanged on 15 November. A royal pardon had been issued on 5 September, but reportedly arrived too late. Two were freed after claiming they had been forced into piracy. The last, John Julian, a 16-year-old Miskito, was said to be sold into slavery.""",
            date=when(1717, 10, end=(1717, 11)), camera={"center": [-70.5, 42.0], "zoom": 7.0},
            entities=[ent("John Julian", "Q4160544", role="survivor"), ent("Boston", "Q100", role="trial city")])
    st.state("boston", active=True, state="held"); st.hide("noland"); st.hide("williams")
    st.put("bellamy", start=list(WRECK), at=list(WRECK)); st.hide("bellamy")

    st.step("discovery", "The wreck found, 1982-1985", "1982-1985", """Diver Barry Clifford's crew found the wreck in 1982, under about 14 feet of water and 5 feet of sand. It was announced in July 1984. In 1985 he recovered a bell lettered THE WHYDAH GALLY 1716, the first firm proof. It was the first authenticated pirate ship wreck found in North America, and some 200,000 artifacts have since been recovered, with a museum built around them on Cape Cod.""",
            date=when(1982, end=(1985,)), camera={"center": [-70.0, 41.9], "zoom": 8.0})
    st.state("wreck", state="founded")

    features = [
        city("eastham", EASTHAM, "Eastham", name="Eastham", kind="town"),
        city("wellfleet", CAPECOD, "Wellfleet", name="Wellfleet", kind="town"),
        city("nassau", NASSAU, "Nassau", name="Nassau", qid="Q2467", kind="port"),
        city("blockisland", BLOCKISLAND, "Block Island", name="Block Island", kind="port"),
        city("boston", BOSTON, "Boston", name="Boston", qid="Q100", kind="port"),
        site("florida", FLORIDA, "1715 treasure fleet wreck zone (approx.)", "1715 Treasure Fleet", None),
        site("windwardsite", WINDWARD, "Windward Passage", "Windward Passage", None),
        site("wreck", WRECK, "Whydah Gally wreck (approx.)", "Wreck of the Whydah", None),
        site("mariannesite", NASSAU, "Marianne, Bellamy's consort", "Marianne", None),
        march("route", "Bellamy's course, 1716-17", sea_chain(L1), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="samuel-bellamy", kind="campaign",
        entity={"name": "Samuel Bellamy", "wikidata": "Q352478"},
        title="Samuel Bellamy and the Whydah, 1715-1717", date_label="1715-1717", year=1715,
        period={"start": {"year": 1715}, "end": {"year": 1985}},
        camera={"center": [-73.0, 33.0], "zoom": 3.8},
        intro="""Samuel Bellamy, born in 1689, went to sea as a boy and served in the Royal Navy. Around 1715 he came to Cape Cod. In 1716 he sailed south for the wrecked Spanish treasure fleet, turned pirate in the Bahamas, and was elected captain by the crew. His known career as captain lasted little over a year, yet he and his crew took at least fifty-three ships, and he became one of the richest pirates of the Golden Age. In spring 1717 he took the slave ship Whydah Gally in the Windward Passage and sailed north. A nor'easter wrecked her off Wellfleet on 26 April 1717. The wreck was found in 1982.""",
        outcome="Bellamy and nearly all his crew died in the wreck; the 1982 discovery gave the first authenticated pirate shipwreck in North America.",
        uncertainty="""Every sea leg, the 1715 fleet position and the meeting place off Maine are reconstructed; only the general course north along the Carolinas to New England, with the parting off Virginia, is described. The wreck position is approximate. Bellamy's birthplace (Devon or London) and Hallett's story are doubtful, as is the Beer speech, which Philip Gosse gives to Charles Bellamy. The vote that removed Hornigold is dated to the summer of 1716 in two accounts and to spring in a third; the Whydah's capture to the early spring of 1717 in one and to February 1717 in another. Other dates in 1716-1717, besides the wreck, the trial and the discovery, are loose. All nine survivors are said to have been tried for piracy, yet John Julian is also said to have been captured but not indicted. The wreck was found in 1982 and announced in July 1984; one account dates the discovery itself to 1984. Bones found near the wreck in February 2018 and thought to be Bellamy's were shown by tests in May 2018 not to be his.""",
        legend=[{"swatch": "#1d4ed8", "label": "Course (reconstructed)", "style": "line"}],
        sources=[{"title": "Samuel Bellamy - Wikipedia", "url": "https://en.wikipedia.org/wiki/Samuel_Bellamy", "kind": "web"},
                 {"title": "Paulsgrave Williams - Wikipedia", "url": "https://en.wikipedia.org/wiki/Paulsgrave_Williams", "kind": "web"}],
        sides=[{"id": "p", "name": "Bellamy's crew", "color": "#111827"}, {"id": "w", "name": "Williams's Marianne", "color": "#b91c1c"}],
        units=[{"id": "bellamy", "side": "p", "kind": "ship", "label": "Bellamy's ship"},
               {"id": "williams", "side": "w", "kind": "ship", "label": "Marianne"},
               {"id": "noland", "side": "p", "kind": "ship", "label": "Anne Galley"}],
        features=features,
    )
