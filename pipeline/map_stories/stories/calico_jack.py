"""Calico Jack (John Rackham), 1718-1720 — map story builder (schema 3, campaign).
Sources: Wikipedia 'John Rackham' and 'Capture of John Rackham', read through `brief` and `research`.
Anchors: Nassau, Port Royal, Spanish Town, Lucea and the capture site from their P625 (brief).
Reconstructed: every sailing route, the Cuban refit site (Isle of Pines side, no coordinate in the sources), the New York offshore
position of Vane's brigantine, Barnet's departure port, and the Davis's Cove landing (placed beside Lucea)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain, site

NASSAU = (-77.339, 25.078)      # P625
PORT_ROYAL = (-76.841, 17.9375)  # P625
SPANISH_TOWN = (-76.955, 17.996)  # P625
LUCEA = (-78.174, 18.451)       # P625
CAPTURE = (-78.35, 18.316)      # P625 of the capture article
NYC_OFF = (-73.6, 40.2)         # conjectural: "outside New York City"
CUBA_REFIT = (-82.0, 22.0)      # conjectural: a Cuban harbour, Isle of Pines area per Johnson
WINDWARD = (-73.8, 20.2)        # Windward Passage waypoint
JAM_EAST = (-76.2, 18.45)       # north-east Jamaica waypoint

# Johnson: the Kingston taken within sight of Port Royal, then Isla de los Pinos and a Cuban harbour;
# so the line runs by the Windward Passage, south of Jamaica, and up to the Gulf of Batabano.
L_TO_CUBA = [NASSAU, (-75.5, 23.5), WINDWARD, (-75.6, 18.6), (-76.0, 17.75), (-76.8, 17.75), (-77.2, 17.6),
             (-78.0, 17.85), (-78.6, 18.2), (-80.5, 21.4), CUBA_REFIT]
L_HOME = list(reversed(L_TO_CUBA))
L_JAM = [NASSAU, (-75.5, 23.5), WINDWARD, JAM_EAST, (-77.2, 18.55), (-77.9, 18.57), (-78.25, 18.56), (-78.45, 18.4), CAPTURE]
L_BARNET = [PORT_ROYAL, (-76.85, 17.82), (-77.2, 17.6), (-77.75, 17.78), (-78.05, 18.0), (-78.45, 18.2)]
L_VANE = [NYC_OFF, (-74.5, 33.0), (-76.3, 27.0), (-76.6, 25.85), NASSAU]

COLONY = ("Colony of Jamaica", "Q2526023")
BAHAMAS = ("Bahamas",)


def build() -> dict:
    st = Story()
    ra = ent("John Rackham", "Q312905", role="pirate captain")
    an = ent("Anne Bonny", "Q231549", role="crew member")

    st.step("vane", "Vane deposed", "24 November 1718", """The only account of Rackham's rise is Charles Johnson's General History of the Pyrates, a book historians treat with caution. It says Rackham was quartermaster on Charles Vane's brigantine Ranger, operating out of New Providence. After robbing several ships off New York they met a large French man-of-war; when it gave chase and Vane ordered a retreat, the crew voted him out and made Rackham captain. A trial transcript confirms that Vane lost a crew vote, but it never names the quartermaster, so Rackham's part is unproven.""",
            date=when(1718, 11), camera={"center": [-76.0, 31.0], "zoom": 3.4},
            entities=[ra, ent("Charles Vane", "Q739652", role="deposed captain")])
    st.put("rackham", at=list(NYC_OFF))
    st.state("nassau", active=True)

    st.step("pardon", "Pardon from Woodes Rogers", "1719", """Johnson says Rackham sailed into Nassau in 1719 and, under a general amnesty for pirates, obtained a royal pardon and commission from Governor Woodes Rogers, who had been sent to the Bahamas to deal with the pirates attacking British ships. Yet Rackham's name is not on Vincent Pearse's list of pirates who surrendered for a pardon, no newspaper names him, and he appears in no record before August 1720, so this honest interlude may be part of Johnson's telling rather than the record. Nassau, on New Providence, had been a pirate base under Benjamin Hornigold since 1713.""",
            date=when(1719), camera={"center": [-76.0, 31.0], "zoom": 3.4},
            entities=[ra, ent("Woodes Rogers", "Q114206", role="governor"), ent(*BAHAMAS, role="colony of the governor")])
    st.put("rackham", start=list(NYC_OFF), at=list(NASSAU), move="sail", via=L_VANE[1:-1])
    conj(st)
    st.state("route", active=True, line=chain(L_VANE))
    st.state("nassau", state="held")

    st.step("cuba", "A sloop stolen in Cuba", "1719", """In Johnson's story Rackham took a rich prize, the Kingston, within sight of Port Royal, and the outraged merchants there fitted out bounty hunters to go after him. They caught up with him at Isla de los Pinos off Cuba and took his ship and the Kingston while he and most of his men hid ashore in the woods. Later, as they refitted a small sloop at a town in Cuba, a Spanish warship patrolling the coast came into the harbour with a captured English sloop. At night they rowed over, overpowered the Spanish guards and slipped out in the prize at dawn while the warship fired on their empty old vessel. In reality the Kingston was taken by Captain Joseph Thompson, not by Rackham.""",
            date=when(1719, end=(1719, 12)), camera={"center": [-78.5, 21.3], "zoom": 4.4},
            entities=[ra, ent("Captaincy General of Cuba", "Q2039931", role="Spanish Cuba, where the escape happened")])
    st.state("route", line=chain(L_VANE, L_TO_CUBA))
    st.put("rackham", start=list(NASSAU), at=list(CUBA_REFIT), move="sail", via=L_TO_CUBA[1:-1])
    conj(st)
    st.state("cubasite", active=True)

    st.step("home", "Back to Nassau", "1719", """After the escape, Johnson has Rackham and his men make their way back to Nassau, where they asked Governor Rogers for the royal pardon, claiming that Vane had forced them to become pirates. Rogers hated Vane and chose to believe them, granting the pardon and letting them stay; in Johnson's telling their time as honest men did not last long. The history that can be checked starts only in August 1720, when Rackham is named in a theft in the same harbour. Everything before that rests on a single book printed four years afterwards.""",
            date=when(1719, end=(1720, 7)), camera={"center": [-78.5, 21.3], "zoom": 4.4},
            entities=[ra, ent(*BAHAMAS)])
    st.state("route", line=chain(L_VANE, L_TO_CUBA, L_HOME))
    st.put("rackham", at=list(NASSAU), move="sail", via=L_HOME[1:-1])
    conj(st)

    st.step("theft", "The William is taken", "22 August 1720", """On 22 August 1720 Rackham, Anne Bonny and a crew that included Mary Read took the sloop William, owned by the merchant and former pirate John Ham, from Nassau harbour. He got out of the harbour with ease. This is the first point at which Rackham appears in the records, and it begins a career of only 61 days. Johnson says Bonny had come to Nassau with her husband and began an affair with Rackham after his pardon, but her trial calls her a spinster, which makes that unlikely; what bound the two is unclear.""",
            date=when(1720, 8), camera={"center": [-77.3, 24.8], "zoom": 6.5},
            entities=[ra, an, ent("Nassau", "Q2467", role="harbour of the theft")])
    st.state("route", active=True, line=chain(L_VANE, L_TO_CUBA, L_HOME))
    st.put("rackham", at=[-77.2, 25.15], move="sail", mlabel="the stolen William")
    conj(st)

    st.step("proclaim", "Declared pirates", "September 1720", """In September Governor Rogers issued a proclamation declaring Rackham and his crew pirates, though it was not published in the American colonies until October. Rogers sent pirate hunters after them, to no avail, and the crew went on plundering across the Caribbean for two months. Their track from the Bahamas is not recorded; after the proclamation they were capturing small fishing vessels and terrorising fishermen along the north coast of Jamaica.""",
            date=when(1720, 9), camera={"center": [-76.5, 21.5], "zoom": 4.2},
            entities=[ra, ent("Woodes Rogers", "Q114206", role="issued the proclamation"), ent(*BAHAMAS)])
    st.state("route", line=chain(L_VANE, L_TO_CUBA, L_HOME))
    st.state("cruise", active=True, line=chain(L_JAM[:4]))
    st.put("rackham", start=[-77.2, 25.15], at=list(JAM_EAST), move="sail", via=L_JAM[1:3])
    conj(st)

    st.step("coast", "Raiding the Jamaican coast", "early October 1720", """Along northern Jamaica the pirates captured numerous small fishing vessels and terrorised fishermen, sailing west toward Negril. Their ship was the William, a small but fast twelve-ton sloop armed with four cannons and two swivel guns. Over the whole cruise they took fishing boats, sloops and a schooner, only a handful of ships in all. The order and dates of the seizures are not recorded.""",
            date=when(1720, 10), camera={"center": [-77.2, 18.6], "zoom": 7.0},
            entities=[ra, ent(*COLONY, role="island under attack", show=True)])
    st.state("cruise", line=chain(L_JAM[:6]))
    st.put("rackham", at=list(L_JAM[5]), move="sail", via=[L_JAM[4]])
    conj(st)

    st.step("barnet", "Barnet puts to sea", "mid October 1720", """In mid October Jonathan Barnet, a former English privateer, sailed from Jamaica in a trading sloop, alongside a second sloop under a captain named Bonadvis. Neither their port of departure nor their course is recorded. By then Rackham and his crew were sailing west along the north coast towards Negril.""",
            date=when(1720, 10), camera={"center": [-77.4, 18.2], "zoom": 7.2},
            entities=[ent(*COLONY, show=True)])
    st.state("barnetroute", active=True, line=chain(L_BARNET))
    st.put("barnet", start=list(PORT_ROYAL), at=list(L_BARNET[-1]), move="sail", via=L_BARNET[1:-1])
    conj(st)
    st.state("portroyal", active=True)

    st.step("capture", "Taken off Negril", "22 October 1720", """At anchor off Negril on the night of 22 October, Rackham's sloop fired a gun that drew Bonadvis's attention, and Barnet came to look. Hailed at ten o'clock, the answer was 'John Rackham from Cuba'. Told to strike his colours, someone shouted back that they would not, and a swivel gun fired and missed. Barnet's broadside brought down the boom on Rackham's sloop and the crew called for quarter. The fight was brief.""",
            date=when(1720, 10, end=(1720, 10)), camera={"center": [-78.35, 18.3], "zoom": 9.0},
            entities=[ra, ent("Capture of John Rackham", "Q107104697", role="the action"), an])
    st.put("barnet", at=[-78.40, 18.31], move="attack", via=[(-78.46, 18.26)])
    st.state("capturesite", active=True)
    st.state("cruise", line=chain(L_JAM))
    st.put("rackham", at=list(CAPTURE), move="sail", via=L_JAM[6:8], state="captured", by="j")

    st.step("lucea", "Ashore at Lucea", "late October 1720", """Barnet put the prisoners ashore at Davis's Cove near Lucea. There Major Richard James, a militia officer, placed them under arrest. From the north-west of Jamaica the prisoners were then taken across the island to the capital. Neither their route nor its dates are recorded.""",
            date=when(1720, 10), camera={"center": [-78.2, 18.4], "zoom": 9.2},
            entities=[ra, ent("Lucea", "Q1632220", role="town near Davis's Cove, where the prisoners were arrested")])
    st.put("rackham", at=[-78.18, 18.47], state="captured", move="sail", via=[(-78.42, 18.40), (-78.25, 18.52)])
    st.put("barnet", at=[-78.22, 18.5], move="sail", via=[(-78.45, 18.38), (-78.28, 18.54)])
    st.state("lucea", active=True)

    st.step("trial", "Trial at Spanish Town", "November 1720", """The crew were brought to Spanish Town in November 1720. They were tried for piracy under Governor Sir Nicholas Lawes, convicted, and sentenced to hang. Spanish Town was then the island's capital. Besides Rackham, the court dealt with the men who had sailed with him: the master George Fetherston, quartermaster Richard Corner, John Davis and John Howell were among those sentenced. Anne Bonny and Mary Read came to trial later, ten days after Rackham's execution.""",
            date=when(1720, 11), camera={"center": [-77.4, 18.2], "zoom": 8.0},
            entities=[ra, ent("Nicholas Lawes", "Q7025754", role="governor of Jamaica"), ent("Spanish Town", "Q846939", role="seat of the trial")])
    st.put("rackham", at=list(SPANISH_TOWN), move="march", via=[(-77.7, 18.3), (-77.2, 18.1)], state="captured", by="j")
    conj(st)
    st.hide("barnet")
    st.state("spanishtown", active=True)

    st.step("hanged", "Execution at Port Royal", "18 November 1720", """Rackham was hanged at Port Royal on 18 November 1720, together with George Fetherston, Richard Corner, John Davis and John Howell. Four more men were hanged at Kingston the next day. According to the writer James Knight, Rackham was beheaded and his head gibbeted on a very small cay at the main entrance to Port Royal, Plumb-Point, which by the 1750s was known as Rackham's Cay. Anne Bonny and Mary Read, tried ten days later, both claimed to be pregnant and were given a temporary stay; Read died in late April 1721, and there is no record of Bonny's release or execution.""",
            date=when(1720, 11), camera={"center": [-76.9, 17.95], "zoom": 10.0},
            entities=[ra, ent("Port Royal", "Q685357", role="place of execution"), ent(*COLONY, show=True)])
    st.put("rackham", at=list(PORT_ROYAL), move="march", via=[(-76.9, 17.97)], state="killed")
    st.state("portroyal", state="held")

    features = [
        city("nassau", NASSAU, "Nassau", name="Nassau", qid="Q2467", kind="port"),
        city("portroyal", PORT_ROYAL, "Port Royal", name="Port Royal", qid="Q685357", kind="port"),
        city("spanishtown", SPANISH_TOWN, "Spanish Town", name="Spanish Town", qid="Q846939", kind="city"),
        city("lucea", LUCEA, "Lucea", name="Lucea", qid="Q1632220", kind="town"),
        site("capturesite", CAPTURE, "Capture off Negril, 22 Oct 1720", "Capture of John Rackham", "Q107104697"),
        site("cubasite", CUBA_REFIT, "Cuban harbour (unlocated)", "Cuban harbour", None, conjectural=True),
        march("route", "Rackham's early cruises (Johnson)", sea_chain(L_VANE, L_TO_CUBA, L_HOME), route_kind="voyage"),
        march("cruise", "The cruise of 1720 to Jamaica", sea_chain(L_JAM), route_kind="voyage"),
        march("barnetroute", "Barnet's sloops", sea_chain(L_BARNET), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="calico-jack", kind="campaign",
        entity={"name": "John Rackham", "wikidata": "Q312905"},
        title="Calico Jack's cruise, 1718–1720", date_label="1718–1720", year=1718,
        period={"start": {"year": 1718, "month": 11}, "end": {"year": 1720, "month": 11}},
        camera={"center": [-77.5, 22.5], "zoom": 4.2},
        intro="""John Rackham, remembered as Calico Jack, was an English pirate of the Bahamas and Jamaica at the end of the Golden Age of Piracy. He is famed for the two women in his crew, Anne Bonny and Mary Read. The record is thin. Almost all of his earlier life comes from Charles Johnson's General History of 1724, a book of doubtful reliability, and Rackham first shows up in documents in August 1720, when he stole a sloop from Nassau harbour. Sixty-one days later Jonathan Barnet took him off Negril. A Jamaican court tried him at Spanish Town and he was hanged at Port Royal on 18 November 1720. This story separates Johnson's tale from the documented final cruise.""",
        outcome="Rackham and several of his crew were hanged in Jamaica in November 1720; Bonny and Read claimed to be pregnant and were given a temporary stay.",
        uncertainty="Everything before August 1720 rests on Johnson's General History, a greatly unreliable series of pirate biographies; Rackham is absent from records before then, and the Kingston was in reality taken by Joseph Thompson. The dates of this tale do not agree: the Kingston is taken in a December after the 1719 pardon, yet the bounty hunters catch Rackham at Isla de los Pinos in February 1719. None of the courses sailed is recorded (Vane's brigantine, the Cuban escape, the 1720 cruise, Barnet's sloops), and neither are the position off New York, the Cuban harbour, Barnet's port of departure or the exact place of Davis's Cove near Lucea. The nickname Calico Jack is likely fictional. His origins are uncertain: Johnson calls him English, and he may be the John Rackham born at Linstead Parva in 1673, but he answered Barnet 'from Cuba', which could mean born in, living in or simply sailing from Cuba.",
        legend=[{"swatch": "#b91c1c", "label": "Rackham's sailing (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Barnet's sloops (reconstructed)", "style": "line"}],
        sources=[{"title": "John Rackham — Wikipedia", "url": "https://en.wikipedia.org/wiki/John_Rackham", "kind": "web"},
                 {"title": "Capture of John Rackham — Wikipedia", "url": "https://en.wikipedia.org/wiki/Capture_of_John_Rackham", "kind": "web"}],
        sides=[{"id": "p", "name": "Rackham's crew", "color": "#b91c1c"},
               {"id": "j", "name": "Jamaica", "color": "#1d4ed8", "polity": {"name": COLONY[0], "wikidata": COLONY[1]}}],
        units=[{"id": "rackham", "side": "p", "kind": "ship", "label": "Rackham's sloop"},
               {"id": "barnet", "side": "j", "kind": "ship", "label": "Barnet's sloop"}],
        features=features,
    )
