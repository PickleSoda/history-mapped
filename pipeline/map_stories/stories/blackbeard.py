"""Blackbeard (Edward Teach), 1716-1718 - map story builder (schema 3, campaign).
Sources: the Wikipedia article on Blackbeard (sections New Providence, Blackbeard, Enlargement of Teach's fleet,
Blockade of Charles Town, Beaufort Inlet, Pardon, Alexander Spotswood, Last battle), read through `brief`/`research`.
Anchors: Nassau, Charleston, Ocracoke, the Queen Anne's Revenge wreck and the Battle of Ocracoke from their P625.
Reconstructed: every sea leg (the sources name ports and dates, not tracks), the blockade zone, positions of Bonnet
and Hornigold, the Pamlico Sound approach, Maynard's route from the James River."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

NASSAU = (-77.339, 25.078)          # P625
CAPE_CHARLES = (-75.85, 37.0)       # offshore of the cape, conjectural
BEQUIA = (-61.2, 13.0)              # approximate
CRAB_ISLAND = (-63.0, 18.25)        # near Anguilla, approximate
TURNEFFE = (-87.85, 17.35)          # approximate
HONDURAS = (-88.3, 16.0)
CAYMAN = (-81.4, 19.4)
HAVANA = (-82.359, 23.137)          # P625
WRECKS = (-80.2, 27.8)              # off the 1715 fleet wrecks, approximate
CHS_BAR = (-79.8, 32.68)            # Charleston Bar, approximate
CHARLESTON = (-79.932, 32.783)      # P625
BEAUFORT = (-76.669, 34.693)        # QAR wreck P625
OCRACOKE_INLET = (-75.99, 35.07)    # approximate
BATH = (-76.81, 35.47)              # approximate
DELAWARE = (-75.0, 38.8)            # approximate
KECOUGHTAN = (-76.30, 37.03)        # Hampton, approximate
OCRACOKE_FIGHT = (-75.873, 35.150)  # Battle of Ocracoke P625

L1 = [NASSAU, (-79.6, 27.0), (-78.8, 31.0), (-75.3, 35.2), CAPE_CHARLES]
L2 = [CAPE_CHARLES, (-73.0, 32.0), (-66.0, 25.0), (-62.0, 17.0), BEQUIA]
L3 = [BEQUIA, (-62.3, 15.5), CRAB_ISLAND]
L4 = [CRAB_ISLAND, (-70.0, 20.5), (-74.0, 20.2), (-78.0, 18.8), TURNEFFE]
L5 = [TURNEFFE, HONDURAS, CAYMAN]
L6 = [CAYMAN, (-85.3, 22.0), (-84.5, 23.3), HAVANA]
L7 = [HAVANA, (-80.8, 24.2), WRECKS, (-79.5, 30.5), CHS_BAR]
L8 = [CHS_BAR, (-78.5, 33.2), (-77.8, 33.45), (-76.8, 34.4), BEAUFORT]
L9 = [BEAUFORT, (-76.3, 34.85), OCRACOKE_INLET]
L10 = [OCRACOKE_INLET, (-75.3, 36.0), (-74.5, 38.5), DELAWARE]
L11 = [DELAWARE, (-74.5, 38.5), (-75.3, 36.0), OCRACOKE_INLET]
M1 = [KECOUGHTAN, (-76.1, 36.95), (-75.7, 36.0), OCRACOKE_INLET, OCRACOKE_FIGHT]

SC = ("Province of South Carolina", "Q2513167")
VA = ("Colony of Virginia", "Q1070529")
REP = ("Republic of Pirates", "Q18085321")


def mv(st, uid, seg, kind="sail", first=False):
    if first:
        st.put(uid, start=list(seg[0]), at=list(seg[-1]), move=kind, via=[list(p) for p in seg[1:-1]])
    else:
        st.put(uid, at=list(seg[-1]), move=kind, via=[list(p) for p in seg[1:-1]])
    conj(st)


def build() -> dict:
    st = Story()
    # 1
    st.step("nassau", "Nassau and Hornigold's crew", "1716", """Edward Teach comes into the record on New Providence,
        the Bahamian island that had become a haven for privateers turned pirates once the Peace of Utrecht left them
        without employment. Its harbour held hundreds of small ships but was too shallow for the larger Royal Navy
        vessels. Probably in 1716 he joined the crew of Benjamin Hornigold, who gave him command of a sloop taken as
        a prize. Teach's earlier life is nearly blank, so the story opens here, at the so-called Republic of Pirates.""",
            camera={"center": [-77.3, 25.1], "zoom": 8.2}, date=when(1716, 1, end=(1717, 3)),
            entities=[ent(*REP, role="pirate haven", show=True),
                      ent("Nassau", "Q2467", role="base"),
                      ent("Benjamin Hornigold", "Q542786", role="captain, Teach's commander")])
    st.state("nassau", active=True)
    st.state("route", active=True, line=chain([NASSAU, NASSAU]))
    st.put("teach", at=list(NASSAU))
    st.put("hornigold", at=[NASSAU[0] + 0.15, NASSAU[1] + 0.1])

    # 2
    st.step("cruise", "Cruising with Hornigold", "Spring to September 1717", """In early 1717 Hornigold and Teach, each in
        a sloop, set out for the mainland coast. They took a Havana boat carrying flour, a Bermuda sloop with wine and
        a vessel from Madeira; on 29 September off Cape Charles they scuttled the Betty of Virginia after taking only
        her Madeira. A patrol report of the time already names Thatch as master of a six-gun sloop with about seventy
        men. In September Stede Bonnet, a landowner turned pirate whose crew was unhappy, let Teach take command of his
        ship Revenge.""",
            date=when(1717, 3, end=(1717, 9)),
            entities=[ent("Benjamin Hornigold", "Q542786", role="partner"),
                      ent("Stede Bonnet", "Q444908", role="gave up Revenge to Teach")])
    st.state("route", line=chain(L1))
    mv(st, "teach", L1, first=True)
    st.put("hornigold", start=[NASSAU[0] + 0.15, NASSAU[1] + 0.1], at=[CAPE_CHARLES[0] + 0.3, CAPE_CHARLES[1] - 0.2],
           move="sail", via=[list(p) for p in L1[1:-1]])
    conj(st)
    st.put("bonnet", at=[CAPE_CHARLES[0] - 0.4, CAPE_CHARLES[1] - 0.4])   # position conjectural

    # 3
    st.step("revenge", "A flotilla, then a parting", "October to November 1717", """The three ships, Teach in Revenge,
        his old sloop and Hornigold's Ranger, gained a fourth vessel, and on 22 October the sloops Robert and Good
        Intent were stopped and emptied. Hornigold only preyed on his former enemies, and his crew resented British
        ships sailing by unharmed; at the end of 1717 he lost command and soon retired, taking Ranger and one sloop and
        accepting the King's pardon. Teach kept Revenge and the other sloop and turned toward the Windward Islands.""",
            date=when(1717, 10, end=(1717, 11)),
            entities=[ent("Benjamin Hornigold", "Q542786", role="retired and took the pardon")])
    st.state("route", line=chain(L1, L2))
    st.hide("hornigold")
    st.hide("bonnet")
    mv(st, "teach", L2)

    # 4
    st.step("concorde", "La Concorde becomes Queen Anne's Revenge", "28 November 1717", """Off Saint Vincent Teach's two ships
        fired broadsides across the bulwarks of La Concorde, a large French slave ship registered at Saint-Malo, and
        her captain surrendered. The pirates took her south to Bequia, put her crew and captives ashore and gave the
        crew the smaller sloop. Teach renamed the prize Queen Anne's Revenge and mounted forty guns; Richards was
        given Bonnet's former Revenge. Later in the month he forced the large merchantman Great Allen to yield.""",
            date=when(1717, 11, end=(1717, 11)),
            entities=[ent("Queen Anne's Revenge", "Q247567", role="flagship")])
    st.state("route", line=chain(L1, L2))
    st.state("qarwreck", active=False)
    st.state("bequia", active=True)

    # 5
    st.step("leewards", "The Leeward Islands", "December 1717 to February 1718", """On 5 December Teach held the sloop
        Margaret off Crab Island for about eight hours; her captain, Henry Bostock, left the first written description
        of the black beard that gave Teach his nickname. An attack off Sint Eustatius followed, probably his, and
        in February the Royal Navy heard of a 36-gun ship and a sloop cruising the Leewards. Whether these were Teach
        and Bonnet is not confirmed by the sources, though Konstam thinks it very likely.""",
            date=when(1717, 12, end=(1718, 2)),
            entities=[ent("Stede Bonnet", "Q444908", role="consort")])
    st.state("route", line=chain(L1, L2, L3))
    mv(st, "teach", L3)

    # 6
    st.step("honduras", "Turneffe and the Bay of Honduras", "March to April 1718", """Taking on water at Turneffe Island in
        March, Teach and Bonnet stopped the Jamaican logwood sloop Adventure, whose captain accepted an invitation to
        join them; Israel Hands took command of her. In the Bay of Honduras more vessels were added, one ship and four
        sloops, and on 9 April the flotilla looted and burnt the Protestant Caesar. A small turtler was taken at
        Grand Cayman. No source places the exact track between these points.""",
            date=when(1718, 3, end=(1718, 4)),
            entities=[ent("Stede Bonnet", "Q444908", role="consort")])
    st.state("route", line=chain(L1, L2, L3, L4, L5))
    st.state("bequia", active=False)
    mv(st, "teach", L4 + L5[1:])

    # 7
    st.step("florida", "Havana and the 1715 wrecks", "April to May 1718", """Teach probably went on toward Havana, where he may
        have taken a small Spanish vessel, then to the wrecks of the 1715 Spanish treasure fleet on Florida's east
        coast. There he put the Spanish crew ashore before heading north to Charles Town, seizing three vessels on
        the way. By now he styled himself commodore and, with the Queen Anne's Revenge, the Adventure and other
        vessels, held the height of his power.""",
            date=when(1718, 4, end=(1718, 5)))
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7))
    st.state("havana", active=True)
    mv(st, "teach", L6[1:] + L7[1:])

    # 8
    st.step("charleston", "The blockade of Charles Town", "Late May 1718", """Teach's flotilla anchored off Charles Town Bar. For
        five or six days about nine vessels were stopped and plundered, the first being the pilot boat because the
        town had no guard ship. Among the prisoners was the council member Samuel Wragg, aboard the Crowley bound for
        London. Teach demanded a chest of medicines under threat of killing the prisoners; a delayed envoy and two
        drunken pirates stretched the deal out, but the drugs came and the prisoners went free, stripped of valuables.""",
            date=when(1718, 5, end=(1718, 5)),
            entities=[ent(*SC, role="blockaded colony", show=True),
                      ent("Charleston", "Q47716", role="port blockaded")])
    st.state("charleston", active=True, state="contested")
    st.state("blockade", active=True, state="contested")
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7))

    # 9
    st.step("beaufort", "Aground at Beaufort Inlet", "10 June 1718", """Hearing at Charles Town that Woodes Rogers was coming
        out from England with warships, Teach led the fleet north to Beaufort Inlet, then called Topsail Inlet, to
        careen. On 10 June Queen Anne's Revenge struck a sandbar and cracked her mainmast, and Hands's Adventure also
        grounded; both seemed past saving. Whether Teach wrecked her deliberately is argued: Bonnet's boatswain later
        testified that he caused it, while Konstam sees her as a liability he preferred to lose.""",
            camera={"center": [-78.2, 33.8], "zoom": 6.2}, date=when(1718, 6, end=(1718, 6)))
    st.state("blockade", active=False)
    st.state("charleston", state="held")
    st.state("qarwreck", active=True)
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8))
    mv(st, "teach", L8)

    # 10
    st.step("bath", "The pardon at Bath", "June to August 1718", """Teach stripped the Revenge of valuables, marooned about
        25 men on a sandy island and sailed north in a sloop. Bonnet, back from taking the pardon at Bath, found his ship
        looted and could not catch him. In June Teach and his reduced crew themselves received the pardon from
        Governor Charles Eden at Bath, where he lived on Plum Point. Eden allowed him to seek a privateer's commission
        at St Thomas and gave him title to the sloop, now renamed Adventure.""",
            camera={"center": [-76.3, 35.0], "zoom": 7.2}, date=when(1718, 6, end=(1718, 8)),
            entities=[ent("Stede Bonnet", "Q444908", role="pardoned, then robbed by Teach")])
    st.state("bath", active=True)
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9))
    mv(st, "teach", L9)
    st.put("bonnet", at=list(BATH))

    # 11
    st.step("ocracoke", "Back to piracy", "August to October 1718", """By the end of August Teach was again taking ships, and a
        warrant was issued against him in Pennsylvania; he was probably working Delaware Bay. He took two French
        vessels leaving the Caribbean and brought one back to Ocracoke, reporting it to Eden as found abandoned. A
        vice-admiralty court awarded sugar to Eden and Tobias Knight. At Ocracoke he also met the pirate Charles Vane,
        news of whose party worried the governors of Pennsylvania and Virginia.""",
            camera={"center": [-75.3, 37.0], "zoom": 6.0}, date=when(1718, 8, end=(1718, 10)),
            entities=[ent(*VA, role="alarmed neighbour", show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11))
    st.hide("bonnet")
    mv(st, "teach", L10 + L11[1:])
    st.state("ocracoke", active=True)

    # 12
    st.step("spotswood", "Spotswood sends Maynard", "17 November 1718", """Virginia's governor Alexander Spotswood issued a proclamation
        against ex-pirates on 10 July and, after extracting Teach's whereabouts from his quartermaster William Howard,
        financed an expedition himself, possibly believing Teach had a hoard. Captains Gordon and Brand of HMS Pearl and
        HMS Lyme were to march overland to Bath while Lieutenant Robert Maynard took two hired sloops, Jane and Ranger,
        with 57 men. They left Kecoughtan on the James River on 17 November.""",
            camera={"center": [-76.0, 36.0], "zoom": 7.4}, date=when(1718, 11, end=(1718, 11)),
            entities=[ent("Alexander Spotswood", "Q27108", role="governor of Virginia", show=False),
                      ent("Robert Maynard", "Q715110", role="lieutenant in command"),
                      ent(*VA, role="sent the expedition", show=True)])
    st.put("maynard", at=list(KECOUGHTAN))

    # 13
    st.step("battle", "The fight at Ocracoke", "21 to 22 November 1718", """Maynard found Teach anchored inside Ocracoke Island on the
        evening of 21 November and waited for daylight because he did not know the shoals. Teach, with a much-reduced
        crew, had Adventure fire a broadside that killed or wounded about thirty of Maynard's men and put Ranger out of
        the fight. Then Teach boarded Jane, where men hidden below burst out; Teach was shot five times and cut twenty,
        and died. His head was hung from the bowsprit and later displayed at the mouth of the Chesapeake.""",
            camera={"center": [-75.9, 35.1], "zoom": 8.8}, date=when(1718, 11, end=(1718, 11)),
            entities=[ent("Battle of Ocracoke", "Q2890484", role="final battle"),
                      ent("Robert Maynard", "Q715110", role="killed Teach's crew"),
                      ent("Ocracoke", "Q954241", role="place of the fight")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11))
    st.state("fight", active=True, state="contested")
    st.state("mroute", active=True, line=chain(M1))
    mv(st, "maynard", M1, first=False)
    st.put("teach", at=[OCRACOKE_FIGHT[0] - 0.03, OCRACOKE_FIGHT[1] - 0.025])
    st.state("ocracoke", state="held")

    features = [
        city("nassau", NASSAU, "Nassau", name="Nassau", qid="Q2467", kind="port"),
        city("bequia", BEQUIA, "Bequia (conversion of La Concorde)", name="Bequia", kind="site"),
        city("havana", HAVANA, "Havana", name="Havana", kind="port"),
        city("charleston", CHARLESTON, "Charles Town", name="Charleston", qid="Q47716", kind="port"),
        city("bath", BATH, "Bath", name="Bath", kind="town"),
        city("ocracoke", OCRACOKE_INLET, "Ocracoke Inlet", name="Ocracoke", qid="Q954241", kind="port"),
        site("qarwreck", BEAUFORT, "Queen Anne's Revenge aground, 10 June 1718", "Queen Anne's Revenge", "Q247567"),
        site("fight", OCRACOKE_FIGHT, "Battle of Ocracoke, 22 November 1718", "Battle of Ocracoke", "Q2890484"),
        region("blockade", "front", "Charles Town Bar blockade",
               hull(CHS_BAR, (-79.65, 32.55), (-79.65, 32.85), (-79.95, 32.62), km=8), side="pirates"),
        march("route", "Teach's track, 1716-1718", sea_chain(L1 + L2[1:] + L3[1:] + L4[1:] + L5[1:] + L6[1:] + L7[1:]
                                                           + L8[1:] + L9[1:] + L10[1:] + L11[1:]), route_kind="voyage"),
        march("mroute", "Maynard's approach", sea_chain(M1), route_kind="campaign"),
    ]
    return st.doc(
        schema=3, slug="blackbeard", kind="campaign",
        entity={"name": "Blackbeard", "wikidata": "Q213518"},
        title="Blackbeard, 1716-1718", date_label="1716-1718", year=1716,
        period={"start": {"year": 1716, "month": 1}, "end": {"year": 1718, "month": 11}},
        camera={"center": [-75.0, 27.0], "zoom": 3.3},
        intro="""Edward Teach, called Blackbeard, was a pirate for barely two years, yet he is the best known of them.
        He appears on New Providence about 1716 under Benjamin Hornigold, takes command of a sloop, and by late 1717
        captures the French slave ship La Concorde and turns her into the 40-gun Queen Anne's Revenge. With Stede Bonnet
        he raids from the Leeward Islands to Honduras, then blockades Charles Town in May 1718. Grounded at Beaufort Inlet
        in June, he takes the royal pardon at Bath, drifts back to piracy, and is killed at Ocracoke on 22 November 1718 by
        Lieutenant Robert Maynard, sent by Virginia's governor.""",
        outcome="Teach was killed at Ocracoke on 22 November 1718; his crew were taken, and the loss of its best-known captain left pirates fewer havens.",
        uncertainty="""Every sea track is reconstructed: the sources give ports, islands and dates, not courses, so the
            route and unit moves are conjectural, as are the positions of Bonnet and Hornigold in 1717, the blockade zone off
            Charleston Bar, the Pamlico Sound approach and Maynard's path from the James River. Teach's birth and early life
            are unknown, and whether the Leewards raiders of early 1718 were he is inferred. The accounts of the final
            battle differ: who grounded, the casualty count (8 to 11 of Maynard's men, 10 to 12 pirates), and Johnson's lit
            fuses under his hat and the hidden treasure rest on later or legendary tradition, not on the record.""",
        legend=[{"swatch": "#111827", "label": "Teach's track (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Maynard's approach (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Blockade zone", "style": "fill"}],
        sources=[{"title": "Blackbeard - Wikipedia", "url": "https://en.wikipedia.org/wiki/Blackbeard", "kind": "web"}],
        sides=[{"id": "pirates", "name": "Pirates", "color": "#111827"},
               {"id": "crown", "name": "Virginia and Royal Navy", "color": "#1d4ed8"}],
        units=[{"id": "teach", "side": "pirates", "kind": "fleet", "label": "Teach's flotilla"},
               {"id": "hornigold", "side": "pirates", "kind": "ship", "label": "Hornigold's Ranger"},
               {"id": "bonnet", "side": "pirates", "kind": "ship", "label": "Bonnet's Revenge"},
               {"id": "maynard", "side": "crown", "kind": "fleet", "label": "Maynard's sloops Jane and Ranger"}],
        features=features,
    )
