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

L_TO_CUBA = [NASSAU, (-77.5, 23.5), (-79.5, 22.6), CUBA_REFIT]
L_HOME = [CUBA_REFIT, (-79.5, 22.6), (-77.5, 23.5), NASSAU]
L_JAM = [NASSAU, (-75.5, 23.5), WINDWARD, JAM_EAST, (-77.2, 18.55), CAPTURE]
L_BARNET = [PORT_ROYAL, (-76.5, 17.75), (-77.7, 17.85), (-78.4, 18.2)]
L_VANE = [NYC_OFF, (-74.5, 33.0), (-77.0, 28.0), NASSAU]

COLONY = ("Colony of Jamaica", "Q2526023")
BAHAMAS = ("Bahamas",)
POP = ("Republic of Pirates", "Q18085321")


def build() -> dict:
    st = Story()
    ra = ent("John Rackham", "Q312905", role="pirate captain")
    an = ent("Anne Bonny", "Q231549", role="crew member")

    st.step("vane", "Vane deposed", "24 November 1718", """The only account of Rackham's rise is Charles Johnson's General History of the Pyrates, a book historians treat with caution. It says Rackham was quartermaster on Charles Vane's brigantine, working out of New Providence after robbing ships off New York. When a big French man-of-war gave chase and Vane ran, the crew voted him out and made Rackham captain. A trial transcript confirms that Vane lost a crew vote, but it never names the quartermaster, so Rackham's part is unproven.""",
            date=when(1718, 11), camera={"center": [-76.0, 31.0], "zoom": 3.4},
            entities=[ra, ent("Charles Vane", "Q739652", role="deposed captain"), ent(*POP, role="the pirate haven at Nassau", show=True)])
    st.put("rackham", start=list(NYC_OFF), at=list(NASSAU), move="sail", via=L_VANE[1:-1])
    conj(st)
    st.state("nassau", active=True)
    st.state("route", active=True, line=chain(L_VANE))

    st.step("pardon", "Pardon from Woodes Rogers", "1719", """Johnson says Rackham came into Nassau in 1719 and took the royal pardon that Governor Woodes Rogers offered to pirates, claiming Vane had forced him into the trade. Rogers hated Vane and chose to believe him. Yet Rackham appears on no surrender list and in no newspaper before August 1720, so this honest interlude may be part of Johnson's telling rather than the record. Nassau, on New Providence, had been a pirate base under Benjamin Hornigold since 1713.""",
            date=when(1719), camera={"center": [-77.3, 24.5], "zoom": 5.5},
            entities=[ra, ent("Woodes Rogers", "Q114206", role="governor"), ent(*BAHAMAS, role="colony of the governor")])
    st.state("nassau", state="held")

    st.step("cuba", "A sloop stolen in Cuba", "1719", """In Johnson's story Rackham took a rich prize, the Kingston, within sight of Port Royal, and bounty hunters hunted him down. He and his men were refitting at a Cuban harbour when a Spanish coast-guard ship came in with a captured English sloop. At night they rowed over, overpowered the guards and slipped out in the prize while the Spaniards shelled their abandoned vessel at dawn. The article notes that the Kingston was really taken by Captain Joseph Thompson, so the tale is shaky.""",
            date=when(1719, end=(1719, 12)), camera={"center": [-79.8, 23.0], "zoom": 4.6},
            entities=[ra, ent("Cuba", "Q241", role="where the escape happened")])
    st.state("route", line=chain(L_VANE, L_TO_CUBA))
    st.put("rackham", start=list(NASSAU), at=list(CUBA_REFIT), move="sail", via=L_TO_CUBA[1:-1])
    conj(st)
    st.state("cubasite", active=True)

    st.step("home", "Back to Nassau", "1719", """After the escape, Johnson has Rackham and his men sail back to Nassau, where they asked Rogers for a pardon and got it. The general account therefore ends 1719 with a pirate legally forgiven and living quietly among a harbour full of former colleagues. The history that can be checked starts only in the next year, when Rackham is named in a theft in the same harbour. Everything before that rests on a single book printed four years afterwards.""",
            date=when(1719, end=(1720, 7)), camera={"center": [-78.5, 23.8], "zoom": 4.6},
            entities=[ra, ent(*BAHAMAS)])
    st.state("route", line=chain(L_VANE, L_TO_CUBA, L_HOME))
    st.put("rackham", at=list(NASSAU), move="sail", via=L_HOME[1:-1])
    conj(st)

    st.step("theft", "The William is taken", "22 August 1720", """On 22 August 1720 Rackham, Anne Bonny and a crew that included Mary Read took the sloop William, owned by the merchant and former pirate John Ham, from Nassau harbour. He got out of the harbour with ease. This is the first point at which Rackham appears in the records, and it begins a career of only 61 days. Johnson links Bonny to him as a lover, but her trial calls her a spinster, so what bound the two is unclear.""",
            date=when(1720, 8), camera={"center": [-77.3, 24.8], "zoom": 6.5},
            entities=[ra, an, ent("Nassau", "Q2467", role="harbour of the theft")])
    st.state("route", active=True, line=chain(L_VANE, L_TO_CUBA, L_HOME))
    st.put("rackham", at=[-77.2, 25.15], move="sail", mlabel="the stolen William")
    conj(st)

    st.step("proclaim", "Declared pirates", "September 1720", """In September Governor Rogers issued a proclamation naming Rackham and his crew pirates, though the American colonies did not see it in print until October. The crew went on cruising regardless. Johnson's route and the later capture imply a passage from the Bahamas through the Windward Passage to the north coast of Jamaica, where they stopped small fishing boats and frightened the fishermen. The exact track is not recorded.""",
            date=when(1720, 9), camera={"center": [-76.5, 21.5], "zoom": 4.2},
            entities=[ra, ent("Woodes Rogers", "Q114206", role="issued the proclamation"), ent(*BAHAMAS)])
    st.state("route", line=chain(L_VANE, L_TO_CUBA, L_HOME))
    st.state("cruise", active=True, line=chain(L_JAM[:4]))
    st.put("rackham", start=[-77.2, 25.15], at=list(JAM_EAST), move="sail", via=L_JAM[1:3])
    conj(st)

    st.step("coast", "Raiding the Jamaican coast", "early October 1720", """Along northern Jamaica the pirates seized small fishing vessels and unsettled the coast, working westward toward Negril, the island's far western tip. They were few and their prizes small: this was a petty cruise, not a fleet action. The authorities in Port Royal were by now alert to the proclamation, and news of the raiders was reaching Jamaican shipowners. The sources give no dated sequence of seizures, so the sailing line here is drawn along the coast only to show direction.""",
            date=when(1720, 10), camera={"center": [-77.2, 18.6], "zoom": 7.0},
            entities=[ra, ent(*COLONY, role="island under attack", show=True)])
    st.state("cruise", line=chain(L_JAM[:5]))
    st.put("rackham", at=[-77.9, 18.55], move="sail", via=[L_JAM[4]])
    conj(st)

    st.step("barnet", "Barnet puts to sea", "mid October 1720", """In mid October Jonathan Barnet, a former privateer, and a captain named Bonadvis left Jamaica in two trading sloops. They were not on a naval mission so much as hunting the pirates the Governor's proclamation had named. The sources do not give their departure port, so Port Royal is a guess and the course west along the south coast is conjectural. The two sloops were heading for the island's western end, where Rackham was believed to be.""",
            date=when(1720, 10), camera={"center": [-77.4, 18.2], "zoom": 7.2},
            entities=[ent(*COLONY, show=True)])
    st.state("barnetroute", active=True, line=chain(L_BARNET))
    st.put("barnet", start=list(PORT_ROYAL), at=[-78.4, 18.2], move="sail", via=L_BARNET[1:-1])
    conj(st)
    st.state("portroyal", active=True)

    st.step("capture", "Taken off Negril", "22 October 1720", """At anchor off Negril on the night of 22 October, Rackham's sloop fired a gun that drew Bonadvis's attention, and Barnet came to look. Hailed at ten o'clock, the answer was 'John Rackham from Cuba'. Told to strike his colours, someone shouted back that they would not, and a swivel gun fired and missed. Barnet's broadside brought down the boom on Rackham's sloop and the crew called for quarter. The fight was brief.""",
            date=when(1720, 10, end=(1720, 10)), camera={"center": [-78.35, 18.3], "zoom": 9.0},
            entities=[ra, ent("Capture of John Rackham", "Q107104697", role="the action"), an])
    st.put("barnet", at=[-78.33, 18.29], move="attack")
    st.state("capturesite", active=True)
    st.put("rackham", at=list(CAPTURE), state="captured", by="j")

    st.step("lucea", "Ashore at Lucea", "late October 1720", """Barnet put the prisoners ashore at Davis's Cove near Lucea. There Major Richard James, a militia officer, took them into custody. Lucea is the nearest recorded town, so the landing is placed beside it. From the north-west of Jamaica the prisoners were then taken across the island towards the capital. The record does not trace their route or its dates, and the overland track is not drawn here.""",
            date=when(1720, 10), camera={"center": [-78.2, 18.4], "zoom": 9.2},
            entities=[ra, ent("Lucea", "Q1632220", role="where the prisoners were held")])
    st.put("rackham", at=[-78.18, 18.47], state="captured", move="sail")
    st.put("barnet", at=[-78.22, 18.5], move="sail")
    st.state("lucea", active=True)

    st.step("trial", "Trial at Spanish Town", "November 1720", """The crew were brought to Spanish Town in November 1720. They were tried for piracy under Governor Sir Nicholas Lawes, convicted, and sentenced to hang. Spanish Town was the island's capital and seat of government. Besides Rackham, the court dealt with the men who had sailed with him: the master George Fetherston, quartermaster Richard Corner, John Davis and John Howell were among those sentenced. The two women pleaded pregnancy once they had been tried.""",
            date=when(1720, 11), camera={"center": [-77.4, 18.2], "zoom": 8.0},
            entities=[ra, ent("Nicholas Lawes", "Q7025754", role="governor of Jamaica"), ent("Spanish Town", "Q846939", role="seat of the trial")])
    st.put("rackham", at=list(SPANISH_TOWN), move="march", via=[(-77.7, 18.3), (-77.2, 18.1)], state="captured", by="j")
    conj(st)
    st.hide("barnet")
    st.state("spanishtown", active=True)

    st.step("hanged", "Execution at Port Royal", "18 November 1720", """Rackham was hanged at Port Royal on 18 November 1720, together with George Fetherston, Richard Corner, John Davis and John Howell. Four more men were hanged at Kingston the next day. According to James Knight his body was gibbeted on a small cay at the harbour entrance, afterwards called Rackham's Cay. Anne Bonny and Mary Read pleaded pregnancy ten days later and were stayed; Read died in April 1721, and no record shows what became of Bonny.""",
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
        outcome="Rackham and several of his crew were hanged in Jamaica in November 1720; Bonny and Read were stayed for pregnancy, and the Bahamas pirates lost another band.",
        uncertainty="Everything before August 1720 rests on Johnson's General History, which the sources call greatly unreliable; Rackham is absent from records before then and the Kingston prize is credited to Joseph Thompson. All sailing lines (Vane's brigantine, Cuban escape, 1720 cruise, Barnet's sloops) are reconstructed, as are the New York offshore point, the Cuban harbour (unplaced in the sources), Barnet's departure from Port Royal and the Davis's Cove landing beside Lucea. The nickname Calico Jack is likely fictional. Cuban birth is unclear: he said he was 'from Cuba'.",
        legend=[{"swatch": "#b91c1c", "label": "Rackham's sailing (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Barnet's sloops (reconstructed)", "style": "line"}],
        sources=[{"title": "John Rackham — Wikipedia", "url": "https://en.wikipedia.org/wiki/John_Rackham", "kind": "web"},
                 {"title": "Capture of John Rackham — Wikipedia", "url": "https://en.wikipedia.org/wiki/Capture_of_John_Rackham", "kind": "web"}],
        sides=[{"id": "p", "name": "Rackham's crew", "color": "#b91c1c", "polity": {"name": POP[0], "wikidata": POP[1]}},
               {"id": "j", "name": "Jamaica", "color": "#1d4ed8", "polity": {"name": COLONY[0], "wikidata": COLONY[1]}}],
        units=[{"id": "rackham", "side": "p", "kind": "ship", "label": "Rackham's sloop"},
               {"id": "barnet", "side": "j", "kind": "ship", "label": "Barnet's sloop"}],
        features=features,
    )
