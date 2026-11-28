"""Second voyage of James Cook, 1772-1775 — map story builder (schema 3, exploration).
Sources: the Wikipedia article "Second voyage of James Cook" (sections on the Antarctic crossings,
New Zealand, Tahiti, the Society Islands and Tonga, Easter Island and the New Hebrides, the homeward
voyage), read through `brief` and `research`.
Anchors: island points from Wikidata P625 (the brief); bays, coves and capes are hand-placed by name.
Reconstructed (conjectural): every sailing line between the dated positions the source gives
(first Antarctic Circle crossing 66 36 S 39 35 E; 71 10 S 106 54 W; 51 30 S at 180 degrees; 59 18 S 11 09 E),
the Adventure's track home, and the two regions of ocean swept for a southern continent."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain
from pipeline.map_stories.geo import offset

# ── places (lon, lat) ──
PLYMOUTH = (-4.14, 50.37)
CAPE_TOWN = (18.42, -33.92)
DUSKY = (166.62, -45.75)
SHIP_COVE = (174.25, -41.09)
ADV_BAY = (147.35, -43.35)
VAITEPIHA = (-149.15, -17.75)
MATAVAI = (-149.45, -17.5)
HUAHINE = (-151.04, -16.71)
RAIATEA = (-151.42, -16.8)
EUA = (-174.95, -21.38)
TONGATAPU = (-175.2, -21.14)
EASTER = (-109.35, -27.12)
VAITAHU = (-139.1, -9.93)
NOMUKA = (-174.8, -20.27)
MALEKULA = (167.8, -16.45)
EROMANGA = (169.1, -18.75)
TANNA = (169.5, -19.52)
NEW_CAL = (164.45, -20.3)
NORFOLK = (167.95, -29.03)
ST_GEORGIA = (-36.65, -54.32)
CAPE_HORN = (-67.27, -55.98)
ST_HELENA = (-5.72, -15.95)
ASCENSION = (-14.36, -7.94)
HORTA = (-28.63, 38.53)
SPITHEAD = (-1.1, 50.76)
GRASS_COVE = (174.15, -41.12)

# ── sea segments; each begins where the last ended ──
S_PLY = (-4.2, 50.3)
S_CT = (18.3, -33.75)
S_DUSKY = (166.5, -45.78)
S_COVE = (174.27, -41.06)
S_ADVB = (147.6, -43.4)
S_TAH = (-149.05, -17.78)
S_MAT = (-149.45, -17.46)
S_RAI = (-151.5, -16.78)
S_TONGA = (-175.18, -21.08)
S_EASTER = (-109.5, -27.14)
S_VAIT = (-139.15, -9.93)
S_NOM = (-174.85, -20.35)
S_SEP = (95.0, -61.5)
S_ICE2 = (-106.9, -71.17)
S_SG = (-37.0, -53.7)
S_SPIT = (-1.1, 50.74)

R1 = [S_PLY, (-9.5, 45.0), (-14.0, 36.0), (-16.9, 32.5), (-26.0, 12.0), (-20.0, -5.0), (-5.0, -22.0), (8.0, -32.0), S_CT]
R2 = [S_CT, (8.0, -45.0), (10.0, -54.9), (11.15, -59.3), (25.0, -61.0), (39.6, -66.6)]
R3 = [(39.6, -66.6), (42.0, -67.2), (55.0, -58.0), (70.0, -52.0), (85.0, -57.0), S_SEP]
R4 = [S_SEP, (110.0, -60.0), (130.0, -58.0), (150.0, -53.0), (160.0, -49.0), (166.0, -46.0), S_DUSKY]
R5 = [S_DUSKY, (166.0, -45.5), (168.0, -43.8), (170.6, -41.9), (172.4, -40.2), (173.4, -40.2), (174.4, -40.9), S_COVE]
A3 = [S_SEP, (115.0, -54.0), (135.0, -52.0), S_ADVB]
A4 = [S_ADVB, (148.8, -41.3), (149.0, -39.8), (160.0, -39.5), (172.0, -39.6), (174.0, -40.4), S_COVE]
R6 = [S_COVE, (174.9, -41.5), (176.5, -42.5), (179.5, -45.5), (-175.0, -47.0), (-165.0, -46.5), (-150.0, -44.0), (-133.5, -40.0),
      (-135.0, -33.0), (-141.0, -25.0), (-144.0, -18.5), S_TAH]
R7 = [S_TAH, (-148.7, -17.45), S_MAT, (-150.5, -16.7), (-151.05, -16.72), S_RAI]
R7B = [S_RAI, (-160.0, -19.0), (-168.0, -20.8), (-174.85, -21.3), S_TONGA]
R8 = [S_TONGA, (-178.0, -27.0), (179.0, -33.0), (178.3, -39.3), (177.4, -39.8), (176.9, -40.8), (175.5, -41.9), (174.7, -41.55), S_COVE]
A8 = [S_TONGA, (-178.0, -27.0), (179.0, -33.0), (178.3, -39.3), (177.4, -39.8), (176.9, -40.8), (175.5, -41.9)]
R9 = [S_COVE, (174.7, -41.55), (175.3, -41.8), (178.5, -47.0), (179.9, -51.5), (-179.5, -51.6), (-170.0, -56.0), (-155.0, -62.0),
      (-150.0, -62.5), (-138.0, -65.0), (-136.0, -57.0), (-125.0, -61.0), (-114.0, -66.0), S_ICE2]
A10 = [(175.5, -41.9), (174.7, -41.55), S_COVE, (174.7, -41.55), (178.0, -46.0), (-175.0, -52.0), (-145.0, -54.0), (-100.0, -56.0),
       (-72.0, -57.0), (-67.27, -56.5), (-30.0, -45.0), (10.0, -37.0), S_CT, (10.0, -25.0), (-14.5, -7.9), (-25.0, 20.0),
       (-20.0, 43.0), (-9.0, 47.5), (-5.0, 49.8), S_SPIT]
R10 = [S_ICE2, (-108.0, -60.0), (-110.0, -45.0), (-109.6, -31.5), S_EASTER]
R11 = [S_EASTER, (-120.0, -24.0), (-128.0, -17.0), (-136.0, -11.0), S_VAIT]
R12 = [S_VAIT, (-141.0, -14.5), (-145.0, -15.2), (-147.5, -17.0), S_MAT, (-150.5, -16.7), S_RAI, (-160.0, -18.5), (-170.0, -20.0), S_NOM]
R13 = [S_NOM, (-178.5, -20.0), (179.0, -19.0), (172.0, -17.0), (167.9, -16.45), (169.05, -18.85), (169.5, -19.55), (166.0, -20.0),
       (164.4, -20.2), (167.5, -22.65), (167.95, -28.95), (170.5, -35.0), (173.4, -40.2), (174.4, -40.9), S_COVE]
R14 = [S_COVE, (174.7, -41.55), (176.0, -43.0), (-179.0, -50.0), (-160.0, -54.0), (-135.0, -55.0), (-105.0, -55.0), (-80.0, -56.0),
       (-72.0, -57.0), (-67.27, -56.5), (-55.0, -55.0), (-40.0, -54.5), S_SG]
R15 = [S_SG, (-33.0, -57.5), (-27.5, -59.0), (-20.0, -58.0), (-8.0, -56.0), (3.0, -55.2), (8.0, -48.0), (14.0, -39.0), S_CT]
R16 = [S_CT, (10.0, -25.0), (-5.78, -15.92), (-8.0, -12.0), (-14.4, -7.92), (-28.0, -3.0), (-30.0, 5.0), (-29.0, 20.0), (-28.7, 38.55),
       (-20.0, 43.0), (-9.0, 47.5), (-5.0, 49.8), S_SPIT]

COOK = ("James Cook", "Q7324")
JRF = ("Johann Reinhold Forster", "Q213570")
GF = ("Georg Forster", "Q58062")
WALES = ("William Wales", "Q432189")


def go(st, uid, seg, **kw):
    st.put(uid, at=list(seg[-1]), move="sail", via=list(seg[1:-1]), **kw)


def build() -> dict:
    st = Story()

    # 1 ─────────────────────────────────────────────────────────
    st.step("departure", "Plymouth to the Cape", "July–November 1772", """The Admiralty and the Royal Society sent two refitted Whitby colliers, Resolution under Cook and Adventure under Tobias Furneaux, to settle whether a great southern continent existed. Botanist Joseph Banks had demanded changes to the ship that proved unworkable, and the delay ended with his withdrawal and the Forsters taking the scientific places. The ships left Plymouth in July 1772, called at Madeira and then ran down the Atlantic to Cape Town, where they refitted and provisioned before the plunge south. Aboard was Larcum Kendall's copy of Harrison's chronometer, on trial.""",
            date=when(1772, 7, end=(1772, 11)), camera={"center": [5.0, 8.0], "zoom": 1.9},
            entities=[ent(*COOK, role="commander of the Resolution"), ent("Joseph Banks", "Q153408", role="withdrew before sailing"),
                      ent("Larcum Kendall", "Q1805890", role="maker of the K1 chronometer"), ent(*JRF, role="naturalist"),
                      ent("Alexander Dalrymple", "Q550966", role="advocate of a southern continent")])
    st.state("resroute", active=True, line=chain(R1))
    for f in ("plymouth", "madeira", "capetown"):
        st.state(f, active=True)
    st.put("resolution", start=list(S_PLY), at=list(S_CT), move="sail", via=R1[1:-1])
    st.put("adventure", start=list(S_PLY), at=list(S_CT), move="sail", via=R1[1:-1])
    conj(st)

    # 2 ─────────────────────────────────────────────────────────
    st.step("circle1", "First across the Antarctic Circle", "December 1772 – January 1773", """Leaving the Cape in late 1772, the ships met their first large iceberg near 51 degrees south on 10 December and were stopped by pack ice at about 55 degrees. Cook then went looking for Bouvet's Cape Circumcision and on 3 January, near 59 degrees south and 11 degrees east, concluded it was only ice, not land. Turning east, on 17 January 1773 at 66 degrees 36 minutes south and 39 degrees east he became the first to cross the Antarctic Circle. Pack ice then blocked the way south, and fresh water came from melted ice.""",
            date=when(1772, 12, end=(1773, 1)), camera={"center": [25.0, -55.0], "zoom": 3.0},
            entities=[ent(*COOK, role="first across the Circle"), ent("Terra Australis", "Q323750", role="the continent sought")])
    st.state("resroute", line=chain(R1, R2))
    st.state("bouvet", active=True)
    go(st, "resolution", R2)
    go(st, "adventure", R2)
    conj(st)
    st.note((39.6, -66.6), "Circle crossed, 17 Jan 1773", "event")

    # 3 ─────────────────────────────────────────────────────────
    st.step("separation", "Lost in the fog", "January–March 1773", """Cook turned north-east to hunt for the land Kerguelen had reported in 1771 and spread his ships to widen the search, but found nothing. On 8 February thick fog separated Resolution and Adventure, and two days of searching and gunfire brought no reunion, so each kept to the agreed rendezvous at Queen Charlotte Sound. Furneaux sailed on about 52 degrees south, reached Van Diemen's Land on 9 March and anchored in what he named Adventure Bay. He wrongly judged the island joined to New Holland, and left on 19 March for New Zealand.""",
            date=when(1773, 1, end=(1773, 3)), camera={"center": [120.0, -52.0], "zoom": 2.4},
            entities=[ent(*COOK, role="searched for Kerguelen's land"), ent("James Burney", "Q615435", role="landed at Adventure Bay")])
    st.state("resroute", line=chain(R1, R2, R3))
    st.state("advroute", active=True, line=chain(A3))
    st.state("sweep1", active=True)
    st.state("adventurebay", active=True)
    go(st, "resolution", R3)
    go(st, "adventure", A3)
    conj(st)
    st.note(S_SEP, "Ships part in fog, 8 Feb", "event")

    # 4 ─────────────────────────────────────────────────────────
    st.step("dusky", "Dusky Sound", "March–May 1773", """After fifteen weeks of ice with no scurvy, Resolution sighted New Zealand's south-western cape on 26 March 1773. Cook ventured into Dusky Sound for shelter and found fresh water, timber and fish, and the crew built an observatory and workshops; Mr Bayly's observations suggested his earlier longitudes were slightly off. Meanwhile Adventure had come up the east coast of Van Diemen's Land and across the Tasman Sea to Ship Cove, which she reached on 7 April, finding the Resolution gone elsewhere. The Maori at Dusky were cautious but curious.""",
            date=when(1773, 3, end=(1773, 5)), camera={"center": [158.0, -45.0], "zoom": 4.0},
            entities=[ent(*COOK, role="wintered in Dusky Sound"), ent("New Zealand", "Q664", role="landfall")])
    st.state("resroute", line=chain(R1, R2, R3, R4))
    st.state("advroute", line=chain(A3, A4))
    st.state("dusky", active=True)
    st.state("shipcove", active=True)
    go(st, "resolution", R4)
    go(st, "adventure", A4)
    conj(st)

    # 5 ─────────────────────────────────────────────────────────
    st.step("reunion", "Reunion at Queen Charlotte Sound", "May–June 1773", """Resolution left Dusky Sound and worked north along the west coast, meeting a waterspout on 17 May that passed within fifty feet of her stern. Passing Cape Farewell and Cape Jackson, Cook heard two guns from Adventure and the ships met again in Ship Cove. Cook planted gardens, set goats loose and ordered a winter sweep of the unexplored east, giving Furneaux written orders to reach 140 or 135 degrees west between 41 and 46 degrees south, then Tahiti. Both ships sailed on 7 June.""",
            date=when(1773, 5, end=(1773, 6)), camera={"center": [172.0, -42.0], "zoom": 5.0},
            entities=[ent(*COOK, role="gave Furneaux his orders"), ent("Joseph Gilbert", "Q18917593", role="master of the Resolution")])
    st.state("resroute", line=chain(R1, R2, R3, R4, R5))
    go(st, "resolution", R5)
    conj(st)

    # 6 ─────────────────────────────────────────────────────────
    st.step("tahiti1", "Across the empty Pacific to Tahiti", "June–September 1773", """From Ship Cove the ships ran east between 41 and 47 degrees south, in gales but without ice, and on 17 July crossed the fortieth parallel at about 133 degrees west without sighting a continent. Scurvy broke out on Adventure and her cook died on 23 July. Cook turned for Tahiti and raised the Tuamotus on 11 August; near Vaitepiha Bay a navigational error and a calm put Resolution on the reef, saved by cutting away an anchor. Tahiti had just been through a civil war; Cook met the young Otoo and sailed on 3 September, taking Porio aboard.""",
            date=when(1773, 6, end=(1773, 9)), camera={"center": [-170.0, -33.0], "zoom": 3.0},
            entities=[ent("Tahiti", "Q42000", role="landfall"), ent("Society Islands", "Q118920", role="archipelago"), ent("scurvy", "Q163865", role="struck Adventure")])
    st.state("resroute", line=chain(R1, R2, R3, R4, R5, R6))
    st.state("advroute", line=chain(A3, A4, R6))
    st.state("tahiti", active=True)
    go(st, "resolution", R6)
    go(st, "adventure", R6)
    conj(st)

    # 7 ─────────────────────────────────────────────────────────
    st.step("tonga1", "Huahine, Raiatea and the Friendly Islands", "September–October 1773", """At Huahine and Raiatea trade in hogs was brisk, but islanders attacked Sparrman and threatened George Forster, and Johann Forster quarrelled openly with Cook over protecting the naturalists; Omai joined Adventure at Raiatea. Cook then steered west for the islands Tasman had seen, reaching Eua and Tongatapu about two weeks later. The Tongans greeted the English by rubbing noses and traded food; Cook punished theft harshly, yet called the group the Friendly Archipelago. On 8 October both ships sailed for New Zealand.""",
            date=when(1773, 9, end=(1773, 10)), camera={"center": [-162.0, -19.0], "zoom": 4.0},
            entities=[ent(*JRF, role="clashed with Cook"), ent(*GF, role="naturalist and artist's companion")])
    st.state("resroute", line=chain(R1, R2, R3, R4, R5, R6, R7, R7B))
    st.state("advroute", line=chain(A3, A4, R6, R7, R7B))
    for f in ("huahine", "raiatea", "tongatapu"):
        st.state(f, active=True)
    go(st, "resolution", R7 + R7B[1:])
    go(st, "adventure", R7 + R7B[1:])
    conj(st)

    # 8 ─────────────────────────────────────────────────────────
    st.step("nzstorm", "Storms and the last parting", "October–November 1773", """Table Cape came into sight on 21 October, and Cook gave the chief north of Cape Kidnappers pigs, fowls and seeds. A gale struck on 22 October and wrecked the Resolution's fore topgallant mast; on 30 October the ships parted for good. Resolution reached Ship Cove on 3 November, repaired, and buried a bottle with a message under a marked tree on 24 November. She sailed on 25 November after a search along the coast. Adventure, battered, reached Ship Cove on 30 November, too late.""",
            date=when(1773, 10, end=(1773, 11)), camera={"center": [176.0, -40.0], "zoom": 5.0},
            entities=[ent(*COOK, role="left a message for Furneaux")])
    st.state("resroute", line=chain(R1, R2, R3, R4, R5, R6, R7, R7B, R8))
    st.state("advroute", line=chain(A3, A4, R6, R7, R7B, A8))
    go(st, "resolution", R8)
    go(st, "adventure", A8)
    conj(st)

    # 9 ─────────────────────────────────────────────────────────
    st.step("circle2", "Second sweep of the ice", "November 1773 – January 1774", """Leaving Cape Palliser on 26 November, Resolution ran south-east and on 7 December was at 51 degrees 30 minutes south and 180 degrees, opposite London. She crossed the Antarctic Circle again around Christmas and then turned north to 57 south, 136 west; rotten biscuit nearly caused mutiny on 17 January. After a third crossing on 26 January she was stopped on 30 January by an ice wall at 71 degrees 10 minutes south, 106 degrees 54 minutes west, then the farthest south reached in the Pacific. Cook concluded no continent lay between there and Cape Horn.""",
            date=when(1773, 11, end=(1774, 1)), camera={"center": [-160.0, -60.0], "zoom": 2.6},
            entities=[ent(*COOK, role="farthest south, 71 10 S"), ent(*WALES, role="astronomer")])
    st.state("resroute", line=chain(R1, R2, R3, R4, R5, R6, R7, R7B, R8, R9))
    st.state("sweep2", active=True)
    go(st, "resolution", R9)
    conj(st)
    st.note(S_ICE2, "71 10 S: ice wall, 30 Jan 1774", "event")

    # 10 ────────────────────────────────────────────────────────
    st.step("adventurehome", "Adventure goes home", "November 1773 – July 1774", """At Ship Cove Furneaux found Cook's message with no fixed rendezvous, and with a battered ship he gave up the Antarctic. On 17 December a cutter under Mr Rowe failed to return from Grass Cove; Burney found shoes, a hand and baskets of roasted flesh, and the boat's crew had been killed and eaten. Adventure sailed on 22 December 1773, rounded Cape Horn and reached England on 14 July 1774.""",
            date=when(1773, 11, end=(1774, 7)), camera={"center": [-60.0, -10.0], "zoom": 1.6},
            entities=[ent("James Burney", "Q615435", role="found the remains at Grass Cove")])
    st.state("advroute", line=chain(A3, A4, R6, R7, R7B, A8, A10))
    st.state("grasscove", active=True)
    go(st, "adventure", A10)
    conj(st)
    st.note(GRASS_COVE, "Grass Cove, 17 Dec 1773", "death")

    # 11 ────────────────────────────────────────────────────────
    st.step("easter", "Easter Island and the Marquesas", "March–April 1774", """After the ice Cook fell gravely ill and Forster sacrificed his Tahitian dog for the captain's broth. On 11 March 1774, after three months without land, Resolution raised Easter Island. Cook recognised it and its moai from afar. Sailing northwest and detouring to find the Marquesas, first seen by Mendana in 1595, she reached them in early April and anchored at Vaitahu Bay on Tahuata. A theft led to a shooting and the death of a local man; Cook confirmed Mendana's discoveries and corrected their positions.""",
            date=when(1774, 3, end=(1774, 4)), camera={"center": [-125.0, -20.0], "zoom": 4.0},
            entities=[ent("Easter Island", "Q14452", role="landfall"), ent("Marquesas Islands", "Q172697", role="rediscovered")])
    st.state("resroute", line=chain(R1, R2, R3, R4, R5, R6, R7, R7B, R8, R9, R10, R11))
    st.hide("adventure")
    st.state("easter", active=True)
    st.state("marquesas", active=True)
    go(st, "resolution", R10 + R11[1:])
    conj(st)

    # 12 ────────────────────────────────────────────────────────
    st.step("tahiti2", "Through the Tuamotus to Tahiti and Tonga", "April–July 1774", """Crossing the Tuamotus, Cook passed Takaroa and Takapoto and anchored in Matavai Bay on 22 April 1774, scurvy gone, so that Wales could test the chronometer. After about three weeks he sailed to Raiatea with arioi performers, and left it in early June for Nomuka, which he called Rotterdam, reaching it late that month. At Nomuka he used force to recover stolen goods and then traded in peace. Cook had meanwhile heard rumours of other European ships, which briefly changed his plans, but he held to his course for the New Hebrides.""",
            date=when(1774, 4, end=(1774, 7)), camera={"center": [-158.0, -16.0], "zoom": 4.0},
            entities=[ent(*WALES, role="tested the chronometer")])
    st.state("resroute", line=chain(R1, R2, R3, R4, R5, R6, R7, R7B, R8, R9, R10, R11, R12))
    go(st, "resolution", R12)
    conj(st)

    # 13 ────────────────────────────────────────────────────────
    st.step("hebrides", "The New Hebrides and New Caledonia", "July–October 1774", """Sailing west across the date line, Cook reached Malekula, whose people were friendly but gave little food, then Eromanga, where a landing turned to bloodshed, and Tanna, where the volcano drew the naturalists and he stayed over two weeks. East of Australia he found a large island, which he named New Caledonia, then the Isle of Pines and Norfolk Island, noting its fine timber, before returning to Queen Charlotte Sound. There he found Adventure had gone, but was assured by the Maori that all was well.""",
            date=when(1774, 7, end=(1774, 10)), camera={"center": [176.0, -22.0], "zoom": 2.8},
            entities=[ent("New Hebrides", "Q752431", role="explored"), ent("New Caledonia", "Q33788", role="named by Cook"), ent("Norfolk Island", "Q31057", role="discovered")])
    st.state("resroute", line=chain(R1, R2, R3, R4, R5, R6, R7, R7B, R8, R9, R10, R11, R12, R13))
    for f in ("newcaledonia", "norfolk", "tanna"):
        st.state(f, active=True)
    go(st, "resolution", R13)
    conj(st)

    # 14 ────────────────────────────────────────────────────────
    st.step("horn", "Cape Horn and South Georgia", "November 1774 – January 1775", """On 10 November Resolution left Cook Strait for home. Cook crossed the South Pacific and rounded Cape Horn at the end of December, then turned into the South Atlantic to search the last place Dalrymple had marked for the southern continent. He sailed straight through the supposed Gulf of St Sebastian and found it did not exist. In icy fog he sighted land and J. R. Forster named it South Georgia: a rugged island with seals, penguins and sparse vegetation, no continent. He left on 20 January 1775.""",
            date=when(1774, 11, end=(1775, 1)), camera={"center": [-90.0, -52.0], "zoom": 2.4},
            entities=[ent("South Georgia", "Q1137202", role="charted"), ent("Alexander Dalrymple", "Q550966", role="source of the St Sebastian chart")])
    st.state("resroute", line=chain(R1, R2, R3, R4, R5, R6, R7, R7B, R8, R9, R10, R11, R12, R13, R14))
    st.state("southgeorgia", active=True)
    go(st, "resolution", R14)
    conj(st)

    # 15 ────────────────────────────────────────────────────────
    st.step("capeback", "Bouvet's land and the Cape", "January–April 1775", """After South Georgia Cook explored bleak islands to the south-east and named them for his officers. He crossed the Greenwich meridian in February still hunting for Bouvet's land, and concluded it was either nonexistent or a small island. On 16 March the Resolution met two ships, the first since the loss of Adventure, and heard of the killing of Furneaux's men in New Zealand. Late in March she anchored in Table Bay for repairs, and Cook praised the chronometer's performance. There he read Furneaux's letter and let Sparrman leave to continue his botanising.""",
            date=when(1775, 1, end=(1775, 4)), camera={"center": [-5.0, -50.0], "zoom": 3.0},
            entities=[ent(*COOK, role="found no southern continent")])
    st.state("resroute", line=chain(R1, R2, R3, R4, R5, R6, R7, R7B, R8, R9, R10, R11, R12, R13, R14, R15))
    go(st, "resolution", R15)
    conj(st)

    # 16 ────────────────────────────────────────────────────────
    st.step("home", "Home to Spithead", "April–July 1775", """After five weeks of repairs Resolution left Cape Town with the Dutton, called at St Helena, where Cook met John Skottowe, and parted from her at Ascension. Cook made a last navigational check near Brazil and headed through the Azores to England. She anchored at Spithead on 30 July 1775, ending a voyage of over three years. Cook's reports ended the myth of Terra Australis, his charts, fixed by Kendall's K1, were used into the mid twentieth century, and he was made a captain and a Fellow of the Royal Society.""",
            date=when(1775, 4, end=(1775, 7)), camera={"center": [-15.0, 15.0], "zoom": 2.4},
            entities=[ent("Larcum Kendall", "Q1805890", role="chronometer used for longitude"), ent(*COOK, role="promoted captain")])
    st.state("resroute", line=chain(R1, R2, R3, R4, R5, R6, R7, R7B, R8, R9, R10, R11, R12, R13, R14, R15, R16))
    for f in ("sthelena", "spithead"):
        st.state(f, active=True)
    go(st, "resolution", R16)
    conj(st)

    ALL_RES = [R1, R2, R3, R4, R5, R6, R7, R7B, R8, R9, R10, R11, R12, R13, R14, R15, R16]
    ALL_ADV = [A3, A4, R6, R7, R7B, A8, A10]
    features = [
        city("plymouth", PLYMOUTH, "Plymouth", name="Plymouth", kind="port"),
        city("madeira", (-16.9, 32.65), "Madeira", name="Madeira", qid="Q26253", kind="port"),
        city("capetown", CAPE_TOWN, "Cape Town", name="Cape Town", kind="port"),
        city("bouvet", (3.4, -54.4), "Cape Circumcision (Bouvet's land)", name="Cape Circumcision", kind="site"),
        city("adventurebay", ADV_BAY, "Adventure Bay", name="Adventure Bay", kind="site"),
        city("dusky", DUSKY, "Dusky Sound", name="Dusky Sound", kind="site"),
        city("shipcove", SHIP_COVE, "Ship Cove, Queen Charlotte Sound", name="Ship Cove", kind="port"),
        city("tahiti", VAITEPIHA, "Tahiti (Vaitepiha, Matavai)", name="Tahiti", qid="Q42000", kind="port"),
        city("huahine", HUAHINE, "Huahine", name="Huahine", kind="port"),
        city("raiatea", RAIATEA, "Raiatea", name="Raiatea", kind="port"),
        city("tongatapu", TONGATAPU, "Tongatapu and Eua", name="Tongatapu", kind="port"),
        city("grasscove", GRASS_COVE, "Grass Cove", name="Grass Cove", kind="site"),
        city("easter", EASTER, "Easter Island", name="Easter Island", qid="Q14452", kind="port"),
        city("marquesas", VAITAHU, "Vaitahu Bay, Tahuata", name="Marquesas Islands", qid="Q172697", kind="port"),
        city("tanna", TANNA, "Tanna (Port Resolution)", name="Tanna", kind="site"),
        city("newcaledonia", NEW_CAL, "New Caledonia", name="New Caledonia", qid="Q33788", kind="port"),
        city("norfolk", NORFOLK, "Norfolk Island", name="Norfolk Island", qid="Q31057", kind="port"),
        city("southgeorgia", ST_GEORGIA, "South Georgia", name="South Georgia", qid="Q1137202", kind="port"),
        city("sthelena", ST_HELENA, "St Helena", name="St Helena", kind="port"),
        city("spithead", SPITHEAD, "Spithead", name="Spithead", kind="port"),
        march("resroute", "Resolution's track (reconstructed)", sea_chain(*ALL_RES), route_kind="voyage"),
        march("advroute", "Adventure's track (reconstructed)", sea_chain(*ALL_ADV), route_kind="voyage"),
        region("sweep1", "extent", "Southern Indian Ocean searched, 1773", hull((11.15, -59.3), (39.6, -66.6), S_SEP, (70.0, -52.0), km=100), side="crown"),
        region("sweep2", "extent", "South Pacific searched, 1773-74", hull((-136.0, -57.0), S_ICE2, (-150.0, -62.5), (-125.0, -61.0), km=100), side="crown"),
    ]
    return st.doc(
        schema=3, slug="second-voyage-of-james-cook", kind="exploration",
        entity={"name": "Second voyage of James Cook", "wikidata": "Q2881842"},
        title="Second voyage of James Cook, 1772–1775", date_label="1772–1775", year=1772,
        period={"start": {"year": 1772, "month": 7}, "end": {"year": 1775, "month": 7}},
        camera={"center": [0.0, -30.0], "zoom": 1.4},
        intro="From July 1772 to July 1775 HMS Resolution under James Cook, with Adventure under Tobias Furneaux until the two parted in 1773, sailed around the world as far south as ice allowed. The aim was to test the old belief in a southern continent, Terra Australis, that Alexander Dalrymple and others still held. Resolution crossed the Antarctic Circle three times, reached 71 degrees 10 minutes south, and charted from Dusky Sound to Easter Island, Tonga, the New Hebrides, New Caledonia and South Georgia. Larcum Kendall's copy of Harrison's chronometer let Cook fix longitude with unprecedented accuracy, and the Forsters and William Hodges recorded the peoples and lands encountered.",
        outcome="No southern continent was found. Cook's charts, fixed by chronometer, stayed in use for more than a century and a half, and he was promoted captain and elected to the Royal Society.",
        uncertainty="Every sailing line is reconstructed from dated latitudes and longitudes the article gives (66 36 S 39 35 E; 59 18 S 11 09 E; 51 30 S 180; 71 10 S 106 54 W) and from the named landfalls; legs between them are conjectural, as is the Resolution's track in January to February 1773 and the Adventure's track home. The two shaded regions are rough hulls of ocean searched, not surveyed areas. Bays and harbours (Vaitepiha, Matavai, Port Resolution, Ship Cove) are placed from general knowledge and may be some kilometres off. Months for the 1774 New Hebrides and Norfolk Island visits follow the mainstream chronology, not the article's text.",
        legend=[{"swatch": "#1d4ed8", "label": "Resolution (reconstructed)", "style": "line"},
                {"swatch": "#dc2626", "label": "Adventure (reconstructed)", "style": "line"},
                {"swatch": "#38bdf8", "label": "Ocean searched for a continent", "style": "fill"}],
        sources=[{"title": "Second voyage of James Cook — Wikipedia", "url": "https://en.wikipedia.org/wiki/Second_voyage_of_James_Cook", "kind": "web"}],
        sides=[{"id": "crown", "name": "Royal Navy expedition", "color": "#1d4ed8"}],
        units=[{"id": "resolution", "side": "crown", "kind": "ship", "label": "HMS Resolution"},
               {"id": "adventure", "side": "crown", "kind": "ship", "label": "HMS Adventure"}],
        features=features,
    )
