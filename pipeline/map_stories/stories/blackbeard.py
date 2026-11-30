"""Blackbeard (Edward Teach), 1716-1718 - map story builder (schema 3, campaign).
Sources: the Wikipedia article on Blackbeard (sections New Providence, Blackbeard, Enlargement of Teach's fleet,
Blockade of Charles Town, Beaufort Inlet, Pardon, Alexander Spotswood, Last battle), read through `brief`/`research`.
Anchors: Nassau, Charleston and the Queen Anne's Revenge wreck from their P625; Ocracoke Inlet from OSM; the fight
placed on the inner side of the island by the inlet (the Battle of Ocracoke P625 lies mid-island on land).
Reconstructed: every sea leg (the sources name ports and dates, not tracks), the blockade zone, positions of Bonnet
and Hornigold, Maynard's route by sea from the James River and in through Ocracoke Inlet."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

NASSAU = (-77.339, 25.078)          # P625
CAPE_CHARLES = (-75.85, 37.0)       # offshore of the cape, conjectural
BEQUIA = (-61.255, 13.005)          # off Admiralty Bay, Bequia, approximate
CRAB_ISLAND = (-62.88, 18.24)       # off Anguilla, approximate
TURNEFFE = (-87.85, 17.35)          # approximate
HONDURAS = (-88.3, 16.0)
CAYMAN = (-81.4, 19.4)
HAVANA = (-82.359, 23.137)          # P625
WRECKS = (-80.2, 27.8)              # off the 1715 fleet wrecks, approximate
CHS_BAR = (-79.8, 32.68)            # Charleston Bar, approximate
CHARLESTON = (-79.932, 32.783)      # P625
BEAUFORT = (-76.669, 34.693)        # QAR wreck P625
OCRACOKE_INLET = (-76.027, 35.063)  # the inlet channel (OSM strait)
BATH = (-76.81, 35.47)              # approximate
DELAWARE = (-75.0, 38.8)            # approximate
KECOUGHTAN = (-76.30, 37.03)        # Hampton, approximate
OCRACOKE_FIGHT = (-76.003, 35.103)  # inner side of the island by the inlet; the P625 (-75.873, 35.150) is mid-island on land

L1 = [NASSAU, (-79.6, 27.0), (-78.8, 31.0), (-75.3, 35.2), CAPE_CHARLES]
L2 = [CAPE_CHARLES, (-73.0, 32.0), (-66.0, 25.0), (-62.0, 17.0), (-61.45, 13.3), BEQUIA]
L3 = [BEQUIA, (-62.3, 15.5), (-62.0, 16.75), (-62.25, 17.45), (-62.65, 18.05), CRAB_ISLAND]
L4 = [CRAB_ISLAND, (-62.9, 18.45), (-70.0, 20.5), (-73.8, 20.0), (-78.0, 18.8), TURNEFFE]
L5 = [TURNEFFE, HONDURAS, CAYMAN]
L6 = [CAYMAN, (-85.3, 22.0), (-84.5, 23.3), HAVANA]
L7 = [HAVANA, (-80.9, 24.25), (-80.0, 25.0), (-79.9, 26.0), (-79.95, 27.0), WRECKS, (-79.5, 30.5), CHS_BAR]
L8 = [CHS_BAR, (-78.5, 33.2), (-77.8, 33.45), (-76.8, 34.4), BEAUFORT]
L9 = [BEAUFORT, (-76.68, 34.6), (-76.45, 34.45), (-76.0, 34.85), (-75.95, 35.0), OCRACOKE_INLET]
L10 = [OCRACOKE_INLET, (-75.95, 35.0), (-75.45, 35.1), (-75.3, 35.5), (-75.3, 36.0), (-74.5, 38.5), DELAWARE]
L11 = list(reversed(L10))
M1 = [KECOUGHTAN, (-76.2, 36.99), (-75.98, 36.97), (-75.82, 36.75), (-75.72, 36.3), (-75.5, 35.95), (-75.35, 35.45),
      (-75.45, 35.1), (-75.85, 35.0), OCRACOKE_INLET, OCRACOKE_FIGHT]   # outside the banks, in through the inlet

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
    st.step("nassau", "Nassau and Hornigold's crew", "1716", """Edward Teach's career as a pirate begins on New
        Providence, the Bahamian island that had become a haven for privateers turned pirates once the Peace of Utrecht
        left them without employment. Its harbour could hold hundreds of ships but was too shallow for the larger Royal
        Navy vessels. Possibly about 1716 he joined the crew of Benjamin Hornigold, who in 1716 gave him command of a
        sloop taken as a prize. Little is known of Teach's earlier life; Nassau was known as the Republic of
        Pirates.""",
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
        her Madeira. The earliest known report of Teach, made by Captain Mathew Munthe on an anti-piracy patrol for
        North Carolina, describes "Thatch" with a sloop of six guns and about seventy men. In September Stede Bonnet, a landowner turned pirate whose crew was unhappy, let Teach take command of his
        ship Revenge.""",
            date=when(1717, 3, end=(1717, 9)),
            entities=[ent("Benjamin Hornigold", "Q542786", role="partner"),
                      ent("Stede Bonnet", "Q444908", role="gave up Revenge to Teach")])
    st.state("route", line=chain(L1))
    mv(st, "teach", L1, first=True)
    st.put("hornigold", start=[NASSAU[0] + 0.15, NASSAU[1] + 0.1], at=[CAPE_CHARLES[0] + 0.3, CAPE_CHARLES[1] - 0.2],
           move="sail", via=[list(p) for p in L1[1:-1]])
    conj(st)
    st.put("bonnet", start=[-77.25, 25.2], at=[-75.7, 37.2], move="sail",   # met at Nassau, then north; conjectural
           via=[list(p) for p in L1[1:-1]])
    conj(st)

    # 3
    st.step("revenge", "A flotilla, then a parting", "October to November 1717", """The three ships, Teach in Revenge,
        his old sloop and Hornigold's Ranger, gained a fourth vessel, and on 22 October the sloops Robert and Good
        Intent were stopped and emptied. Hornigold only preyed on his former enemies, and his crew resented British
        ships sailing by unharmed; toward the end of 1717 he was demoted and soon retired, taking Ranger and one sloop and
        accepting the King's pardon. Teach kept Revenge and the other sloop.""",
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
        of the black beard that gave Teach his nickname. He and Bonnet were probably behind an attack off Sint
        Eustatius in December, and on 6 February Captain Hume of HMS Scarborough reported a pirate ship of 36 guns and a
        sloop cruising among the Leeward Islands. No confirmation exists that these were Teach and Bonnet, though the
        author Angus Konstam believes it very likely.""",
            date=when(1717, 12, end=(1718, 2)),
            entities=[ent("Stede Bonnet", "Q444908", role="consort")])
    st.state("route", line=chain(L1, L2, L3))
    mv(st, "teach", L3)

    # 6
    st.step("honduras", "Turneffe and the Bay of Honduras", "March to April 1718", """Taking on water at Turneffe Island, east
        of Belize, in March, the pirates stopped the Jamaican logwood sloop Adventure, whose captain, Harriot, accepted
        an invitation to join them; Teach sent a crew aboard and made Israel Hands her captain. In the Bay of Honduras
        another ship and four sloops were added, and on 9 April the fleet looted and burnt the Protestant Caesar. A
        small turtler was taken at Grand Cayman.""",
            date=when(1718, 3, end=(1718, 4)),
            entities=[ent("Stede Bonnet", "Q444908", role="his crew went over to Teach; a guest aboard Queen Anne's Revenge")])
    st.state("route", line=chain(L1, L2, L3, L4, L5))
    st.state("bequia", active=False)
    mv(st, "teach", L4 + L5[1:])

    # 7
    st.step("florida", "Havana and the 1715 wrecks", "April to May 1718", """Teach probably went on toward Havana, where he may
        have taken a small Spanish vessel, then to the wrecks of the 1715 Spanish treasure fleet on Florida's east
        coast. There he put the Spanish crew ashore before heading north to Charles Town, attacking three vessels on
        the way. By now he styled himself commodore and, with the Queen Anne's Revenge, the Adventure and other
        vessels, held the height of his power.""",
            date=when(1718, 4, end=(1718, 5)))
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7))
    st.state("havana", active=True)
    mv(st, "teach", L6 + L7[1:])

    # 8
    st.step("charleston", "The blockade of Charles Town", "Late May 1718", """Teach's flotilla anchored off Charles Town Bar. For
        five or six days about nine vessels were stopped and plundered, the first being the pilot boat because the
        town had no guard ship. Among the prisoners was the council member Samuel Wragg, aboard the Crowley bound for
        London. Teach demanded medical supplies from the colony's government, threatening to execute the prisoners; a delayed envoy and two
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
        grounded; both seemed past saving. Teach may have wrecked her on purpose: Revenge's boatswain, Ignatius Pell,
        later testified that Teach caused it; the author Robert Lee surmised that Teach and Hands ran the ships aground
        to cut the crew sharing the spoils; and Angus Konstam suggests Teach had come to see her as a liability.""",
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
        Governor Charles Eden at Bath, and Teach settled there at Plum Point, near Eden's home. Eden allowed him to seek a privateer's commission
        at St Thomas and gave him title to the sloop, now renamed Adventure.""",
            camera={"center": [-76.3, 35.0], "zoom": 7.2}, date=when(1718, 6, end=(1718, 8)),
            entities=[ent("Stede Bonnet", "Q444908", role="pardoned, then robbed by Teach")])
    st.state("bath", active=True)
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9))
    mv(st, "teach", L9)
    st.put("bonnet", at=[-76.70, 34.68])   # Revenge left at Beaufort Inlet

    # 11
    st.step("ocracoke", "Back to piracy", "August to October 1718", """By the end of August Teach was again taking ships, and a
        warrant was issued against him in Pennsylvania; he was probably working Delaware Bay. He took two French
        vessels leaving the Caribbean and brought one back to Ocracoke, reporting it to Eden as found abandoned. A
        vice-admiralty court awarded sugar to Eden and Tobias Knight. At Ocracoke he also met the pirate Charles Vane;
        news of their party worried the governor of Pennsylvania, and Virginia's governor was concerned that Teach and
        his crew were living nearby in North Carolina.""",
            camera={"center": [-75.3, 37.0], "zoom": 6.0}, date=when(1718, 8, end=(1718, 10)),
            entities=[ent(*VA, role="alarmed neighbour", show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11))
    st.hide("bonnet")
    mv(st, "teach", L10 + L11[1:])
    st.state("ocracoke", active=True)

    # 12
    st.step("spotswood", "Spotswood sends Maynard", "17 November 1718", """Virginia's governor Alexander Spotswood issued a proclamation
        against ex-pirates on 10 July and, after obtaining information on Teach's whereabouts from his former quartermaster William Howard,
        financed an expedition himself, possibly believing Teach had a hoard. Captains Gordon and Brand of HMS Pearl and
        HMS Lyme were to march overland to Bath while Lieutenant Robert Maynard took two commandeered sloops, Jane and Ranger,
        with 57 men. They left Kecoughtan on the James River on 17 November.""",
            camera={"center": [-76.0, 36.0], "zoom": 7.4}, date=when(1718, 11, end=(1718, 11)),
            entities=[ent("Alexander Spotswood", "Q27108", role="governor of Virginia", show=False),
                      ent("Robert Maynard", "Q715110", role="lieutenant in command"),
                      ent(*VA, role="sent the expedition", show=True)])
    st.put("maynard", at=list(KECOUGHTAN))

    # 13
    st.step("battle", "The fight at Ocracoke", "21 to 22 November 1718", """Maynard found Teach anchored inside Ocracoke Island on the
        evening of 21 November and waited for daylight because he did not know the shoals. Teach, with a much-reduced
        crew, had Adventure fire a broadside that killed or wounded about 20 men on Jane and 9 on Ranger, as much
        as a third of Maynard's force, and put Ranger out of the fight. Then Teach boarded Jane, where men hidden below burst out; Teach was shot five times and cut twenty,
        and died. His head was hung from the bowsprit and later displayed at the mouth of the Chesapeake.""",
            camera={"center": [-75.9, 35.1], "zoom": 8.8}, date=when(1718, 11, end=(1718, 11)),
            entities=[ent("Battle of Ocracoke", "Q2890484", role="final battle"),
                      ent("Robert Maynard", "Q715110", role="commanded the attack"),
                      ent("Ocracoke", "Q954241", role="place of the fight")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11))
    st.state("fight", active=True, state="contested")
    st.state("mroute", active=True, line=chain(M1))
    mv(st, "maynard", M1, first=False)
    st.put("teach", at=[-76.012, 35.108])   # anchored on the inner side of the island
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
        intro="""Edward Teach, called Blackbeard, remains one of history's most well-known pirates. He joins
        Benjamin Hornigold on New Providence about 1716, takes command of a sloop, and by late 1717 captures the French
        slave ship La Concorde and turns her into the 40-gun Queen Anne's Revenge. At times with Stede Bonnet he raids
        from the Leeward Islands to Honduras, then blockades Charles Town in May 1718. Grounded at Beaufort Inlet
        in June, he takes the royal pardon at Bath, drifts back to piracy, and is killed at Ocracoke on 22 November 1718 by
        sailors under Lieutenant Robert Maynard, sent by Virginia's governor.""",
        outcome=("Teach was killed at Ocracoke on 22 November 1718 and the surviving pirates surrendered; at Williamsburg on "
                 "12 March 1719, 14 of the 16 accused were found guilty."),
        uncertainty="""Every sea track is reconstructed from recorded ports, islands and dates, as are the positions of
            Bonnet and Hornigold in 1717, the blockade zone off Charleston Bar and Maynard's track to Ocracoke Inlet; whether
            the Leewards raiders of early 1718 were Teach and Bonnet is inferred. One account of Bonnet dates La Concorde's
            capture to 17 rather than 28 November, has him part from Teach after 19 December and rejoin him at Turneffe,
            where his crew went over to Teach and Richards got Revenge, and has the two take the pardon at Bath together,
            with 17 rather than about 25 men marooned. Hornigold is also said to have been replaced as captain of the
            Marianne in summer 1716, over the same refusal to attack British ships. Maynard is also said to have
            sailed from Hampton on 19 November rather than 17 November, and Teach's head to have been shown near the mouth
            of the Hampton River, not at the entrance to Chesapeake Bay. At Ocracoke Johnson has Adventure run aground;
            another version has Jane and Ranger grounded, which Maynard's log does not mention. Maynard reported 8 of his
            men and 12 pirates killed, Brand 11 and 10, Spotswood ten each; an unattributed figure gives the crown's dead
            as 11 to 20. Johnson's 1724 picture of lit slow matches under Teach's hat may be embellished, and nothing found
            is tied to his rumoured hoard.""",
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
