"""The first voyage round the world, 1519-1522 — map story builder (schema 3, exploration).

Anchors: port and site coordinates from each place's Wikidata P625 via `research`
(Sanlúcar de Barrameda, Puerto San Julián, the Santa Cruz River, Cape Virgenes, Puka-Puka,
Homonhon, Limasawa, Tidore, Praia, the Cape of Good Hope) and the Battle of Mactan's own
P625; harbour points from `places` (OSM: Santa Cruz de Tenerife, Cebu City, Puerto
Princesa, Bandar Seri Begawan, Umatac, Cape Pilar). Facts from the Wikipedia article
"Magellan expedition" (Crossing the Atlantic, Arrival in Brazil, Río de la Plata, Search
for strait, Overwintering, Strait of Magellan, Pacific crossing, Guam and the Philippines,
Moluccas, Return to Spain) and the existing Battle of Mactan map story, read through
`research`. The sea lanes are reconstructions: Pigafetta's and Albo's logs fix landfalls
and dates, not the lines drawn between them. The Pacific crossing is drawn as two
features that meet at 179.5 degrees either side of the antimeridian.
"""

from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
SANLUCAR = (-6.35389, 36.77889)        # P625; mouth of the Guadalquivir
SEVILLE = (-5.995, 37.38861)           # P625
TENERIFE_PORT = (-16.22, 28.46)        # off Santa Cruz de Tenerife (OSM -16.25, 28.47)
CABO_FRIO = (-42.01889, -22.87889)     # P625
RIO_BAY = (-43.15, -22.90)             # Guanabara Bay (Rio P625 -43.206, -22.911)
PLATA = (-56.71361, -34.88306)         # Río de la Plata P625
PLATA_HEAD = (-56.0, -35.05)           # estuary off Montevideo, where the water proved fresh
SAN_JULIAN = (-67.72979, -49.30695)    # Puerto San Julián P625
SAN_JULIAN_BAY = (-67.55, -49.28)      # the bay's entrance (conjectural)
SANTA_CRUZ = (-68.35, -50.13333)       # Santa Cruz River P625
CAPE_VIRGENES = (-68.35417, -52.33333)  # P625
CAPE_PILAR = (-74.68636, -52.71559)    # OSM: the Pacific mouth of the strait
STRAIT_ISLAND = (-72.4, -53.85)        # the island where the fleet split (conjectural)
PUKA_PUKA = (-138.82, -14.82)          # P625; 'San Pablo', identification likely
GUAM = (144.60, 13.25)                 # anchorage off Umatac (OSM 144.66, 13.29); conjectural
HOMONHON = (125.85, 10.72)             # Homonhon P625 125.717, 10.733; anchorage on the east side
LIMASAWA = (125.075, 9.925)            # P625 / OSM
CEBU = (123.93, 10.30)                 # harbour in the Mactan channel (Cebu City 123.90, 10.29)
MACTAN = (124.0151, 10.3106)           # Battle of Mactan P625
PALAWAN = (118.74, 9.74)               # Puerto Princesa (OSM)
BRUNEI = (114.94, 4.89)                # Bandar Seri Begawan (OSM)
BRUNEI_BAY = (115.05, 5.0)             # anchorage (conjectural)
TIDORE = (127.4, 0.68333)              # P625
CAPE_GOOD_HOPE = (18.47194, -34.35806)  # P625
PRAIA = (-23.50916, 14.91772)          # Praia P625 (Santiago island, Cape Verde)

# ── sea lanes, in sailing order ──────────────────────────────────────────────
A1 = [SANLUCAR, (-6.6, 36.4), (-9.5, 33.0), (-13.5, 30.0), TENERIFE_PORT]
A2 = [TENERIFE_PORT, (-17.3, 25.0), (-17.9, 21.0), (-18.0, 14.5), (-17.5, 11.0), (-14.5, 8.0), (-12.0, 4.0), (-20.0, 1.5),
      (-27.0, 0.5), (-31.0, -3.5), (-34.5, -8.5)]
A3 = [(-34.5, -8.5), (-36.5, -12.5), (-38.2, -17.0), (-39.0, -21.0), (-41.5, -23.3), (-43.1, -23.05), RIO_BAY]
P1 = [RIO_BAY, (-43.1, -23.05), (-45.0, -25.2), (-47.0, -26.5), (-48.5, -29.5), (-51.0, -33.0), (-52.0, -33.8), (-53.4, -34.7),
      (-54.8, -35.1), (-55.8, -35.1), PLATA_HEAD]
P2 = [PLATA_HEAD, (-55.0, -36.5), (-58.5, -40.0), (-62.5, -43.0), (-64.0, -45.5), (-65.0, -47.5), (-66.0, -48.2), (-67.1, -49.1),
      SAN_JULIAN_BAY]
P3 = [SAN_JULIAN_BAY, (-67.2, -49.8), (-67.9, -50.15), SANTA_CRUZ]
S1 = [SANTA_CRUZ, (-67.9, -50.7), (-67.6, -51.5), (-67.5, -52.2), (-68.1, -52.4), (-69.0, -52.5), (-69.7, -52.6), (-70.2, -52.9),
      (-70.85, -53.1), (-71.2, -53.7), (-72.4, -53.85), (-73.6, -53.2), (-74.4, -52.7), (-75.3, -52.4)]
PE = [(-75.3, -52.4), (-76.8, -48.0), (-76.3, -42.0), (-75.5, -36.0), (-84.0, -31.0), (-100.0, -26.0), (-118.0, -20.5), PUKA_PUKA,
      (-150.0, -10.5), (-163.0, -6.0), (-174.0, -2.0), (-179.5, 0.5)]
PW = [(179.5, 0.8), (168.0, 4.5), (160.0, 8.0), (152.0, 10.5), (146.5, 12.0), (145.1, 12.9), GUAM]
PH = [GUAM, (141.0, 12.4), (134.0, 11.6), (128.5, 11.2), HOMONHON]
PH2 = [HOMONHON, (126.0, 10.0), LIMASAWA]
PH3 = [LIMASAWA, (124.6, 10.2), (124.2, 10.25), CEBU]
SE1 = [CEBU, (123.98, 10.1), (123.7, 9.0), (122.0, 8.4), (120.0, 9.0), PALAWAN, (116.5, 7.5), BRUNEI_BAY]
SE2 = [BRUNEI_BAY, (117.0, 7.0), (120.5, 7.0), (123.0, 6.3), (125.5, 5.5), (127.0, 3.8), TIDORE]
R1 = [TIDORE, (127.0, -2.0), (126.3, -6.0), (124.0, -8.3), (118.0, -11.5), (105.0, -13.0), (85.0, -22.0), (65.0, -30.0),
      (45.0, -35.0), (30.0, -36.0), (20.0, -35.4), CAPE_GOOD_HOPE]
R2 = [CAPE_GOOD_HOPE, (16.5, -33.5), (15.0, -28.0), (11.0, -17.0), (8.0, -7.0), (3.0, 0.0), (-6.0, 2.0), (-14.0, 6.0), (-17.0, 8.0),
      PRAIA]
R3 = [PRAIA, (-24.0, 20.0), (-22.0, 22.0), (-18.0, 31.0), (-12.0, 36.0), (-8.0, 36.2), (-6.45, 36.7), SANLUCAR]


def _sea(*segments: list) -> list:
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts, sea=True)


SPAIN = ("Spanish Empire", "Q80702")
PORTUGAL = ("Kingdom of Portugal", "Q45670")


def build() -> dict:
    st = Story()

    def conj() -> None:
        st.s["moves"][-1]["conjectural"] = True

    def lane(fid: str, *segments: list) -> None:
        st.state(fid, active=True, line=_sea(*segments))

    # 1 ── 10 August – 3 October 1519
    st.step("sanlucar", "Five ships leave Spain", "10 Aug – 3 Oct 1519", """
        Charles I of Spain paid most of the cost of an armada meant to reach the Spice Islands by sailing west, away from
        the Portuguese route round Africa. Five ships under the Portuguese captain-general Ferdinand Magellan went down the
        Guadalquivir from Seville to Sanlúcar de Barrameda on 10 August 1519 and, after five weeks of waiting, sailed on 20
        September with about 270 men. At Tenerife they took on pitch and vegetables, and Magellan was warned of a plot by
        his Castilian captains. On 3 October he sailed south along the African coast, keeping clear of Portuguese
        caravels sent after him.""",
        date=when(1519, 8, 10, end=(1519, 10, 3)), camera={"center": [-10.0, 33.0], "zoom": 4.6},
        entities=[ent("Ferdinand Magellan", "Q1496", role="captain-general"), ent("Magellan–Elcano expedition", "Q1225170", role="the voyage"),
                  ent("Charles I of Spain", "Q32500", role="funded the armada"), ent(*SPAIN, role="sponsor", show=True),
                  ent(*PORTUGAL, role="held the eastern route", show=True), ent("Sanlúcar de Barrameda", "Q210887", role="port of departure"),
                  ent("Tenerife", "Q40846", role="last call before the crossing")])
    for fid in ("seville", "sanlucar", "tenerife", "atlantic"):
        st.state(fid, active=True)
    lane("atlantic", A1)
    st.put("armada", at=list(SANLUCAR))
    st.put("armada", start=list(SANLUCAR), move="sail", via=A1[1:-1], at=offset(TENERIFE_PORT, east=-9_000, north=0))

    # 2 ── 3 October – 27 December 1519
    st.step("brazil", "Across the Atlantic to Rio", "3 Oct – 27 Dec 1519", """
        Storms and calms off the equator delayed the fleet, and the South Equatorial Current carried it west toward the
        trade winds. On 29 November it reached the latitude of Cape Saint Augustine. The Concepción's pilot João Lopes
        Carvalho, who knew the coast, led the way south, and on 13 December the ships anchored at Rio de Janeiro, where no
        Portuguese ships lay in the bay. They spent thirteen days repairing, taking on yams, cassava and pineapple and
        trading mirrors, combs and knives, and sailed on 27 December.""",
        date=when(1519, 10, 3, end=(1519, 12, 27)), camera={"center": [-30.0, -2.0], "zoom": 2.9},
        entities=[ent("Rio de Janeiro", "Q8678", role="rest stop, 13–27 December"), ent("Antonio Pigafetta", "Q310922", role="the expedition's chronicler")])
    st.state("rio", active=True)
    lane("atlantic", A1, A2, A3)
    st.put("armada", start=A1[-1], move="sail", via=A2[1:] + A3[1:-1], at=list(RIO_BAY))
    st.s["moves"][-1]["conjectural"] = True

    # 3 ── 11 January – 31 March 1520
    st.step("plata", "A river mistaken for the strait", "Jan – Mar 1520", """
        South of Rio the fleet looked for el paso, the passage to the Spice Islands. On 11 January 1520 a headland of three
        hills opened onto a vast water running west, and Magellan sent the Santiago under Juan Serrano to probe it. The
        Santiago reported a river mouth, and fresh water confirmed it: this was the Río de la Plata. The fleet went on south
        through February and March, sailing by day and close inshore so as not to miss an opening, through worsening cold,
        squalls and shoals, until the weather forced a halt.""",
        date=when(1520, 1, 11, end=(1520, 3, 31)), camera={"center": [-58.0, -40.0], "zoom": 4.0},
        entities=[ent("Río de la Plata", "Q35827", role="mistaken for the strait, 11 January")])
    st.state("plata", active=True)
    lane("patagonia", P1, P2)
    st.put("armada", start=RIO_BAY, move="sail", via=P1[1:] + P2[1:-1], at=list(SAN_JULIAN_BAY))
    st.s["moves"][-1]["conjectural"] = True

    # 4 ── 31 March – 11 August 1520
    st.step("mutiny", "Easter mutiny at Port St Julian", "31 Mar – Aug 1520", """
        On 31 March 1520 the fleet found a natural harbour, Port St Julian, and decided to wait out the southern winter. In
        the Easter night of 1 April the Castilian captains Juan de Cartagena, Gaspar de Quesada and Luis de Mendoza seized
        the San Antonio and with it three of the five ships. Magellan, holding the Trinidad and the loyal Santiago, retook
        the Victoria by a ruse in which his alguacil killed Mendoza. Quesada was beheaded on 7 April; Cartagena and a priest
        were marooned on 11 August, and about forty others, Elcano among them, laboured in chains.""",
        date=when(1520, 3, 31, end=(1520, 8, 11)), camera={"center": [-67.7, -49.3], "zoom": 7.0},
        entities=[ent("Puerto San Julián", "Q955668", role="winter harbour"), ent("Ferdinand Magellan", "Q1496", role="put down the mutiny"),
                  ent("Juan Sebastián Elcano", "Q201510", role="a mutineer, later chained")])
    st.state("san-julian", active=True)
    st.state("mutiny-site", active=True, state="contested")
    st.note(offset(SAN_JULIAN_BAY, east=3_000, north=4_000), "Mutiny, 1 April 1520", "clash")

    # 5 ── 3 May – 18 October 1520
    st.step("santa-cruz", "The Santiago lost, the move to Santa Cruz", "May – Oct 1520", """
        In late April Magellan sent the Santiago south under Juan Serrano to scout for a strait. She found the Santa Cruz
        estuary on 3 May, but while leaving it on 22 May a sudden storm drove her onto a sandbar and she capsized. All or
        nearly all of the crew reached the shore, two men walked eleven days back to St Julian, and a rescue party of
        twenty-four brought the others in. After almost five months at St Julian the fleet moved on about 24 August to the
        sheltered estuary, spent six weeks there and left on 18 October.""",
        date=when(1520, 5, 3, end=(1520, 10, 18)), camera={"center": [-68.0, -49.8], "zoom": 6.4},
        entities=[ent("Santa Cruz River", "Q1478566", role="estuary where the Santiago was lost")])
    st.state("santa-cruz", active=True)
    lane("patagonia", P1, P2, P3)
    st.put("santiago", start=SAN_JULIAN_BAY, move="explore", via=P3[1:-1], at=offset(SANTA_CRUZ, east=2_000, north=-1_000))
    st.put("santiago", state="sunk")
    st.put("armada", start=SAN_JULIAN_BAY, move="sail", via=P3[1:-1], at=offset(SANTA_CRUZ, east=-1_500, north=1_500))

    # 6 ── 21 October – 28 November 1520
    st.step("strait", "The strait is found", "21 Oct – 28 Nov 1520", """
        South of Santa Cruz the fleet sighted a headland on 21 October and named it Cape Virgenes. A storm drove the
        Concepción and San Antonio into a passage hidden from the sea; the water stayed salt and deep, and the whole fleet
        followed it, entering on All Saints' Day and calling it the Channel of All Saints. At an island in the strait
        Magellan split the ships to explore. The San Antonio never rejoined: her pilot Estêvão Gomes led a mutiny and took
        her home. The three other ships reached the Pacific by 28 November.""",
        date=when(1520, 10, 21, end=(1520, 11, 28)), camera={"center": [-71.5, -53.0], "zoom": 6.0},
        entities=[ent("Strait of Magellan", "Q48365", role="the passage"), ent("Cape Virgenes", "Q153731", role="eastern entrance"),
                  ent("Ferdinand Magellan", "Q1496", role="led the fleet through")])
    st.hide("santiago")
    st.state("cape-virgenes", active=True)
    st.state("strait-island", active=True)
    lane("strait", S1)
    st.put("armada", start=SANTA_CRUZ, move="explore", via=S1[1:-2], at=list(CAPE_PILAR))
    st.s["moves"][-1]["conjectural"] = True
    st.put("san-antonio", start=STRAIT_ISLAND, at=list(STRAIT_ISLAND), state="ready")

    # 7 ── 28 November 1520 – 13 February 1521
    st.step("pacific-east", "Into the Pacific", "28 Nov 1520 – Feb 1521", """
        Magellan named the calm water the Mar Pacifico. He expected a short crossing; the fleet spent three months and
        twenty days at sea. It went north along the Chilean coast, turned west-north-west in mid-December and met only two
        small uninhabited islands it could not land on, which it called the Unfortunate Islands. The first, sighted on 24
        January, is likely Puka-Puka. Food and water ran short, and the men ate rats, sawdust and softened ox hides. The
        equator was crossed on 13 February. The line stops at 179.5 degrees west and resumes beyond the antimeridian.""",
        date=when(1520, 11, 28, end=(1521, 2, 13)), camera={"center": [-125.0, -22.0], "zoom": 2.6},
        entities=[ent("Pacific Ocean", "Q98", role="named Mar Pacifico"), ent("Puka-Puka", "Q1471237", role="probably San Pablo, 24 January 1521")])
    st.hide("san-antonio")
    st.state("puka-puka", active=True)
    lane("pacific-east", PE)
    st.put("armada", start=CAPE_PILAR, move="explore", via=PE[1:-1], at=list(PE[-1]))
    st.s["moves"][-1]["conjectural"] = True

    # 8 ── 6 – 9 March 1521
    st.step("guam", "Landfall at Guam", "6 – 9 Mar 1521", """
        On 6 March 1521 the fleet reached the Mariana Islands, most likely sighting Rota first, and anchored on Guam. Chamorro
        paddlers in outrigger proas swarmed aboard and carried off rigging, knives and iron, and the flagship's boat. In the
        scuffle at least one Chamorro died. Magellan named the island the Island of Thieves, and the next day sent a raiding
        party that burned forty or fifty houses, killed seven men and recovered the boat. The fleet left on 9 March.
        Of the 166 men who began the crossing, 19 had died.""",
        date=when(1521, 3, 6, end=(1521, 3, 9)), camera={"center": [148.0, 11.0], "zoom": 4.6},
        entities=[ent("Guam", "Q16635", role="landfall, 6 March")])
    st.state("guam", active=True)
    lane("pacific-west", PW)
    st.hide("armada")
    st.put("armada", start=PW[0], move="explore", via=PW[1:-1], at=list(GUAM), state="ready")
    st.s["moves"][-1]["conjectural"] = True

    # 9 ── 16 March – 26 April 1521
    st.step("philippines", "Homonhon, Limasawa and Cebu", "16 Mar – Apr 1521", """
        Seven days from Guam the fleet raised Samar and landed on uninhabited Homonhon to rest. Off Limasawa on 28 March
        Magellan's slave Enrique of Malacca found he could speak Malay with the islanders, a sign that the ships had
        reached waters known from the other side. On Easter Day, 31 March, the first Catholic Mass in the Philippines was
        said, a cross was raised and the archipelago claimed for Spain. On 7 April the fleet landed at Cebu, where Rajah
        Humabon and his family were baptised on 14 April.""",
        date=when(1521, 3, 16, end=(1521, 4, 25)), camera={"center": [124.8, 10.3], "zoom": 6.4},
        entities=[ent("Homonhon", "Q1626237", role="landing, 16 March"), ent("Limasawa", "Q173678", role="first Mass, 31 March"),
                  ent("Rajah Humabon", "Q7285632", role="ruler of Cebu, baptised 14 April")])
    for fid in ("homonhon", "limasawa", "cebu"):
        st.state(fid, active=True)
    lane("philippines", PH, PH2, PH3)
    st.put("armada", start=GUAM, move="sail", via=PH[1:] + PH2[1:] + PH3[1:-1], at=offset(CEBU, east=-2_000, north=0))
    st.s["moves"][-1]["conjectural"] = True

    # 10 ── 26–27 April 1521
    st.step("mactan", "Magellan dies at Mactan", "27 Apr 1521", """
        Lapulapu of Mactan refused to submit to Humabon and the Spanish crown. On 26 April Magellan told his council he
        would bring him to heel by force. Next morning he crossed to Mactan with sixty men, left eleven to guard the boats
        and waded ashore with forty-nine. Pigafetta put the defenders at about fifteen hundred. The ships' guns could not
        reach the beach, the armoured men were overwhelmed, and Magellan fell, with several others. The battle has its
        own map story.""",
        date=when(1521, 4, 26, end=(1521, 4, 27)), camera={"center": [123.97, 10.3], "zoom": 10.5},
        entities=[ent("Battle of Mactan", "Q2091449", role="27 April 1521"), ent("Lapulapu", "Q216275", role="chief of Mactan"),
                  ent("Ferdinand Magellan", "Q1496", role="killed in the battle")])
    st.state("mactan-site", active=True, state="contested")
    st.put("landing", start=CEBU, move="attack", via=[(123.98, 10.29)], at=offset(MACTAN, east=-400, north=-300))
    st.note(MACTAN, "Magellan killed, 27 April", "death")

    # 11 ── 1 May – 31 October 1521
    st.step("southeast-asia", "Massacre at Cebu, search for the Moluccas", "May – Oct 1521", """
        The survivors chose Duarte Barbosa and Juan Serrano as joint commanders. On 1 May Humabon invited the officers to a
        feast; twenty-seven were killed, and the ships left Serrano behind. With 115 men too few for three ships, the
        Concepción was burned on 2 May. The Trinidad and Victoria then wandered through the archipelago for six months,
        calling at Palawan and Brunei and seizing a junk. On 21 September Carvalho was deposed; Elcano took command of the
        Victoria and Gonzalo de Espinosa the Trinidad.""",
        date=when(1521, 5, 1, end=(1521, 10, 31)), camera={"center": [120.0, 7.5], "zoom": 5.0},
        entities=[ent("Juan Sebastián Elcano", "Q201510", role="captain of the Victoria from 21 September"),
                  ent("Palawan", "Q13869", role="call on the way to Brunei")])
    for fid in ("palawan", "brunei"):
        st.state(fid, active=True)
    st.state("cebu", state="contested", label="Cebu (feast massacre, 1 May)")
    st.hide("landing")
    lane("southeast-asia", SE1)
    st.put("armada", start=CEBU, move="sail", via=SE1[1:-1], at=list(BRUNEI_BAY))
    st.s["moves"][-1]["conjectural"] = True

    # 12 ── 8 November – 21 December 1521
    st.step("tidore", "The Spice Islands", "8 Nov – 21 Dec 1521", """
        After more wandering the two ships reached Tidore in the Moluccas on 8 November 1521. Its ruler al-Mansur welcomed
        them and declared loyalty to the king of Spain, and a trading post was set up where the men bought cloves for cloth,
        knives and glassware. Around 15 December they tried to leave, but the Trinidad was found to be taking on water.
        She stayed behind for repairs while the Victoria, under Elcano, loaded cloves for the voyage home.""",
        date=when(1521, 11, 8, end=(1521, 12, 21)), camera={"center": [127.0, 1.5], "zoom": 6.6},
        entities=[ent("Tidore Islands", "Q19153", role="clove port, 8 November"), ent("Sultanate of Tidore", "Q4118614", role="friendly host"),
                  ent("Trinidad", "Q2453459", role="flagship left behind to be repaired")])
    st.state("tidore", active=True)
    lane("southeast-asia", SE1, SE2)
    st.put("armada", start=BRUNEI_BAY, move="sail", via=SE2[1:-1], at=offset(TIDORE, east=-4_000, north=0))
    st.s["moves"][-1]["conjectural"] = True

    # 13 ── 21 December 1521 – 6 May 1522
    st.step("indian-ocean", "The Victoria alone", "21 Dec 1521 – 6 May 1522", """
        On 21 December 1521 the Victoria sailed from Tidore under Elcano with her cargo of cloves, taking the Indian Ocean
        route and keeping well away from Portuguese posts. She rounded the Cape of Good Hope on 6 May 1522 with only rice
        left to eat. The line through the Banda Sea and south of Java is a reconstruction. Twenty men died of hunger on the
        way north.""",
        date=when(1521, 12, 21, end=(1522, 5, 6)), camera={"center": [72.0, -18.0], "zoom": 2.1},
        entities=[ent("Victoria", "Q899710", role="the ship that completed the circuit"), ent("Cape of Good Hope", "Q4092", role="rounded 6 May 1522")])
    st.state("cape-good-hope", active=True)
    st.hide("armada")
    st.put("trinidad", at=list(TIDORE), state="aground")
    lane("return", R1)
    st.put("victoria", start=TIDORE, move="sail", via=R1[1:-1], at=offset(CAPE_GOOD_HOPE, east=-8_000, north=-6_000))
    st.s["moves"][-1]["conjectural"] = True

    # 14 ── 9 – 10 July 1522
    st.step("cape-verde", "Cape Verde and a lost day", "9 – 10 Jul 1522", """
        Starving, the Victoria put in at Portuguese Cape Verde on 9 July 1522. Elcano's careful log said 9 July; ashore it
        was already 10 July. The crew bought food at first by claiming to come from the Americas, but when the Portuguese
        found cloves aboard they seized thirteen men. The Victoria slipped away with her cargo of 26 tons of spices.
        By then twenty men had died of hunger.""",
        date=when(1522, 7, 9, end=(1522, 7, 10)), camera={"center": [-20.0, 14.0], "zoom": 5.4},
        entities=[ent("Praia", "Q3751", role="port in Portuguese Cape Verde"), ent(*PORTUGAL, role="seized thirteen men", show=True),
                  ent("Juan Sebastián Elcano", "Q201510", role="captain of the Victoria")])
    st.hide("trinidad")
    st.state("praia", active=True, state="contested")
    lane("return", R1, R2)
    st.put("victoria", start=CAPE_GOOD_HOPE, move="sail", via=R2[1:-1], at=offset(PRAIA, east=-3_000, north=-1_000))
    st.s["moves"][-1]["conjectural"] = True

    # 15 ── 6 September 1522
    st.step("home", "Home at Sanlúcar", "6 Sep 1522", """
        The Victoria reached Sanlúcar de Barrameda on 6 September 1522, almost three years after leaving. Only eighteen
        men of the original 270 were aboard, along with three Moluccans who had come on at Tidore. They went upriver to
        Seville and then to Valladolid to be received by the emperor. The king pressed Portugal for the twelve men held at
        Cape Verde, who came home in small groups during the following year. The ship was the smallest carrack of the fleet.""",
        date=when(1522, 9, 6), camera={"center": [-12.0, 33.0], "zoom": 4.6},
        entities=[ent("Sanlúcar de Barrameda", "Q210887", role="where the voyage ended"), ent("Seville", "Q8717", role="river port upstream"),
                  ent(*SPAIN, role="the sponsor", show=True), ent("Charles I of Spain", "Q32500", role="received the survivors")])
    st.state("sanlucar", state="founded", label="Sanlúcar de Barrameda (return, 6 Sep 1522)")
    lane("return", R1, R2, R3)
    st.put("victoria", start=PRAIA, move="sail", via=R3[1:-1], at=offset(SANLUCAR, east=-4_000, north=-3_000))

    # ── features
    def port(fid: str, kind: str, at, label: str, name: str | None = None, qid: str | None = None, side: str = "spain", **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": kind, "label": label, "at": list(at), "side": side, "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        return f

    def leg(fid: str, label: str, *segments: list, **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": "voyage", "label": label, "side": "spain", "line": _sea(*segments),
                "active": False, "conjectural": True, **extra}

    features = [
        port("seville", "city", SEVILLE, "Seville", "Seville", "Q8717"),
        port("sanlucar", "port", SANLUCAR, "Sanlúcar de Barrameda", "Sanlúcar de Barrameda", "Q210887"),
        port("tenerife", "port", TENERIFE_PORT, "Tenerife", "Tenerife", "Q40846"),
        port("rio", "port", RIO_BAY, "Rio de Janeiro", "Rio de Janeiro", "Q8678"),
        port("plata", "site", PLATA, "Río de la Plata", "Río de la Plata", "Q35827"),
        port("san-julian", "port", SAN_JULIAN, "Port St Julian", "Puerto San Julián", "Q955668"),
        port("mutiny-site", "site", SAN_JULIAN_BAY, "Mutiny of 1 April", conjectural=True),
        port("santa-cruz", "site", SANTA_CRUZ, "Santa Cruz estuary", "Santa Cruz River", "Q1478566"),
        port("cape-virgenes", "site", CAPE_VIRGENES, "Cape Virgenes", "Cape Virgenes", "Q153731"),
        port("strait-island", "site", STRAIT_ISLAND, "Island where the fleet split", "Strait of Magellan", "Q48365", conjectural=True),
        port("puka-puka", "site", PUKA_PUKA, "San Pablo (probably Puka-Puka)", "Puka-Puka", "Q1471237", conjectural=True),
        port("guam", "site", GUAM, "Guam, Island of Thieves", "Guam", "Q16635", side="local", conjectural=True),
        port("homonhon", "site", HOMONHON, "Homonhon", "Homonhon", "Q1626237", side="local"),
        port("limasawa", "site", LIMASAWA, "Limasawa, first Mass", "Limasawa", "Q173678", side="local"),
        port("cebu", "city", CEBU, "Cebu (Humabon)", side="local"),
        port("mactan-site", "site", MACTAN, "Mactan", "Battle of Mactan", "Q2091449", side="local"),
        port("palawan", "site", PALAWAN, "Palawan", "Palawan", "Q13869", side="local"),
        port("brunei", "port", BRUNEI, "Brunei", side="local"),
        port("tidore", "port", TIDORE, "Tidore, clove island", "Tidore Islands", "Q19153", side="local"),
        port("cape-good-hope", "site", CAPE_GOOD_HOPE, "Cape of Good Hope", "Cape of Good Hope", "Q4092"),
        port("praia", "port", PRAIA, "Praia, Cape Verde", "Praia", "Q3751", side="portugal"),
        leg("atlantic", "Seville to Rio de Janeiro", A1, A2, A3),
        leg("patagonia", "Rio to Port St Julian and Santa Cruz", P1, P2, P3),
        leg("strait", "Through the strait", S1),
        leg("pacific-east", "Pacific crossing, east of the antimeridian", PE),
        leg("pacific-west", "Pacific crossing, west of the antimeridian", PW),
        leg("philippines", "Guam to Cebu", PH, PH2, PH3),
        leg("southeast-asia", "Cebu to Brunei and Tidore", SE1, SE2),
        leg("return", "Tidore round the Cape to Spain", R1, R2, R3, side="spain"),
    ]

    return st.doc(
        schema=3,
        slug="magellan-elcano-circumnavigation",
        kind="exploration",
        entity={"name": "Ferdinand Magellan", "wikidata": "Q1496"},
        title="The first voyage round the world, 1519–1522",
        date_label="1519–1522",
        year=1519,
        period={"start": {"year": 1519, "month": 8}, "end": {"year": 1522, "month": 9}},
        camera={"center": [-30.0, 5.0], "zoom": 2.2},
        intro=(
            "In August 1519 five ships sailed from Seville under the Portuguese captain-general Ferdinand Magellan, in the pay of "
            "Charles I of Spain, to reach the Spice Islands by sailing west. The fleet found the strait at the southern tip of South "
            "America, crossed the Pacific in more than three months, and reached the Philippines, where Magellan was killed at Mactan "
            "in April 1521. The Victoria, under Juan Sebastián Elcano, reached the Moluccas, loaded cloves and sailed home round the "
            "Cape of Good Hope. She anchored at Sanlúcar on 6 September 1522 with eighteen survivors, the first ship to circle the "
            "globe. This map follows the voyage leg by leg, from the Atlantic crossing to the return."
        ),
        outcome="Of five ships and about 270 men, one ship and 18 men came home in September 1522; the route proved too long to be commercially useful.",
        uncertainty=(
            "The expedition's own logs, Pigafetta's journal and Albo's logbook, fix landfalls and dates but not the lines between them, "
            "so every sea lane here is a reconstruction through named capes, straits and islands: the Atlantic crossing, the Patagonian "
            "coast, the Pacific (drawn as two features that meet either side of the antimeridian), the Visayan waters, the Borneo to "
            "Tidore leg and the Victoria's run through the Banda Sea and south of Java. The Pacific islands are uncertain: San Pablo is "
            "probably Puka-Puka, and the second island, Tiburones, is Caroline or Flint Island and is not drawn. The Guam anchorage, the "
            "island where the fleet split in the strait and the bay of St Julian are conjectural. The sources give 270 or 277 men at "
            "departure."
        ),
        legend=[
            {"swatch": "#b91c1c", "label": "Spanish expedition, ships and sea lanes", "style": "line"},
            {"swatch": "#15803d", "label": "Portuguese Cape Verde", "style": "dot"},
            {"swatch": "#7c3aed", "label": "Native rulers and islands met", "style": "dot"},
        ],
        sources=[
            {"title": "Magellan expedition — Wikipedia", "url": "https://en.wikipedia.org/wiki/Magellan_expedition", "kind": "web"},
            {"title": "Battle of Mactan — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Mactan", "kind": "web"},
        ],
        sides=[
            {"id": "spain", "name": "Spanish expedition", "color": "#b91c1c", "polity": {"name": "Spanish Empire", "wikidata": "Q80702"},
             "commanders": [{"name": "Ferdinand Magellan", "wikidata": "Q1496", "role": "captain-general to 27 April 1521"},
                            {"name": "Juan Sebastián Elcano", "wikidata": "Q201510", "role": "captain of the Victoria"}]},
            {"id": "portugal", "name": "Portugal", "color": "#15803d", "polity": {"name": "Kingdom of Portugal", "wikidata": "Q45670"}},
            {"id": "local", "name": "Peoples and rulers met", "color": "#7c3aed"},
        ],
        units=[
            {"id": "armada", "side": "spain", "kind": "fleet", "label": "Magellan's armada"},
            {"id": "santiago", "side": "spain", "kind": "ship", "label": "Santiago"},
            {"id": "san-antonio", "side": "spain", "kind": "ship", "label": "San Antonio"},
            {"id": "landing", "side": "spain", "kind": "group", "label": "Magellan's landing party"},
            {"id": "trinidad", "side": "spain", "kind": "ship", "label": "Trinidad"},
            {"id": "victoria", "side": "spain", "kind": "ship", "label": "Victoria (Elcano)"},
        ],
        features=features,
    )
