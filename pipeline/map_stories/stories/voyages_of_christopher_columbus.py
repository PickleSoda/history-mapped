"""The voyages of Christopher Columbus, 1492-1504 — map story builder (schema 3, exploration).

Sources, read through `research`: Wikipedia "Voyages of Christopher Columbus"
(First voyage, First landing in the Americas, Exploration through the Antilles,
First return, Second voyage, Lesser Antilles and Puerto Rico, Hispaniola and
Jamaica, Third voyage, Bobadilla's inquiry, Trial in Spain), "Fourth voyage of
Columbus" (Background, Mainland, Antilles, Aftermath) and "Christopher Columbus"
(the four voyage sections).

Anchors: towns, ports and islands use their own Wikidata P625 or `places` hits
(Palos, Sanlúcar, Cádiz, La Gomera, San Salvador, La Navidad, La Isabela, Santo
Domingo, Saint Ann's Bay, Paria, Margarita, Cabo Gracias a Dios, Portobelo,
Guanaja, Lisbon, Santa Maria in the Azores). Sea routes are RECONSTRUCTED: the
sources give landfalls, dates and a few capes, so each line joins them through
named capes and passages (Cape St Vincent, Maisí, the Windward and Mona
passages, Icacos, Chacachacare) and is drawn conjectural. Santa María de Belén
and the Cuban landfall of 28 October 1492 are approximate (the Wikidata point of
the Belén River lies inland of the coast the narrative requires).
"""

from pipeline.map_stories.geo import hull_region
from pipeline.map_stories.layout import Story, ent, route, when

# ── anchors (lon, lat) ──────────────────────────────────────────────────────
PALOS = (-6.89323, 37.22777)
SANLUCAR = (-6.35389, 36.77889)
CADIZ = (-6.2975, 36.535)
GOMERA = (-17.11, 28.09222)
SAN_SALVADOR = (-74.4975, 24.035)
NAVIDAD = (-72.01583, 19.69056)
ISABELA = (-71.07852, 19.88998)
SANTO_DOMINGO = (-69.93611, 18.4625)
SAINT_ANNS = (-77.20167, 18.435)
AZORES_SANTA_MARIA = (-25.0945, 36.9732)
LISBON = (-9.13902, 38.70804)
GUANAJA = (-85.87722, 16.47194)
CAXINAS = (-85.95, 15.92)
GRACIAS = (-83.13012, 15.00649)
LIMON = (-83.08404, 10.00222)
PORTOBELO = (-79.655, 9.55444)
BELEN = (-81.45, 8.93)  # approximate, conjectural
PARIA = (-62.5, 10.7)
TRINIDAD = (-61.24861, 10.46056)
MARGARITA = (-63.93556, 10.98694)
CAYMAN = (-80.0, 19.68)
SAMANA = (-69.42123, 19.25022)

# offshore anchorages so that sea lines do not start on land
P_MOUTH = (-6.85, 37.10)
CADIZ_OFF = (-6.45, 36.45)
SANLUCAR_OFF = (-6.5, 36.7)

# ── voyage 1 (1492-1493), in segments each starting where the last ended ────
V1_CANARIES = [P_MOUTH, (-7.1, 36.65), (-9.5, 34.0), (-13.0, 30.6), (-15.4, 28.3), (-15.3, 28.0), (-15.45, 27.65), (-16.6, 27.7), (-17.0, 28.05)]
V1_CROSSING = [(-17.0, 28.05), (-17.25, 27.95), (-30.0, 27.9), (-45.0, 27.0), (-58.0, 25.5), (-70.0, 24.4), (-74.3, 24.1)]
V1_CUBA = [(-74.3, 24.1), (-74.7, 23.0), (-74.5, 22.3), (-75.4, 21.7), (-75.9, 21.4), (-75.2, 21.0), (-74.5, 20.6), (-74.0, 20.4),
           (-73.4, 20.05), (-72.1, 19.95)]
V1_HOME_A = [(-72.1, 19.95), (-70.7, 20.1), (-69.4, 19.55), (-66.0, 23.5), (-55.0, 31.0), (-42.0, 36.0), (-30.0, 37.2), (-25.3, 36.95)]
V1_HOME_B = [(-25.3, 36.95), (-15.0, 37.8), (-9.5, 38.65)]
V1_HOME_C = [(-9.5, 38.65), (-9.75, 37.6), (-9.3, 36.85), (-8.0, 36.85), (-6.85, 37.05), P_MOUTH]

# ── voyage 2 (1493-1496) ────────────────────────────────────────────────────
# the fleet called at the Canaries and sailed again on 7 October (Columbus article)
V2_OUT = [CADIZ_OFF, (-9.6, 34.5), (-13.0, 30.6), (-16.0, 28.3), (-16.6, 27.85), (-17.0, 28.0), (-20.0, 27.0), (-40.0, 20.5), (-55.0, 17.0), (-61.1, 15.45)]
V2_ANTILLES = [(-61.1, 15.45), (-61.2, 15.75), (-61.75, 15.8), (-61.85, 16.1), (-62.05, 16.8), (-62.0, 17.1), (-63.3, 17.8), (-64.55, 17.85), (-64.3, 18.6),
               (-65.3, 17.85), (-66.5, 17.75), (-67.4, 17.9), (-67.4, 18.3)]
V2_HISPANIOLA = [(-67.4, 18.3), (-68.2, 19.0), (-69.3, 19.55), (-70.4, 20.1), (-71.6, 20.0), (-72.05, 19.9), (-71.1, 20.05)]
V2_CUBA = [(-71.1, 20.05), (-72.7, 20.35), (-73.4, 20.05), (-74.0, 19.95), (-74.5, 20.0), (-75.1, 19.7), (-75.9, 19.75), (-76.8, 19.6),
           (-77.4, 18.65), (-78.0, 19.5), (-79.2, 20.3), (-81.0, 21.2), (-82.2, 21.9), (-80.0, 19.4), (-78.6, 18.1), (-77.8, 17.75), (-77.0, 17.6),
           (-76.1, 17.75), (-71.45, 17.45),
           # back to La Isabela: unrecorded, drawn round the east end of Hispaniola
           (-70.3, 17.8), (-68.9, 17.65), (-68.1, 18.4), (-68.2, 19.0), (-69.3, 19.55), (-70.4, 20.1), (-71.1, 20.05)]
V2_HOME = [(-71.1, 20.05), (-69.4, 19.55), (-68.3, 19.25), (-66.2, 19.4), (-64.0, 19.3), (-62.3, 18.5), (-61.4, 17.2), (-61.1, 16.4),
           (-55.0, 21.0), (-42.0, 29.0), (-28.0, 34.0), (-16.0, 36.0), (-9.0, 37.55), (-9.3, 36.85), (-8.0, 36.85), (-6.7, 36.65), CADIZ_OFF]

# ── voyage 3 (1498-1500) ────────────────────────────────────────────────────
V3_OUT = [SANLUCAR_OFF, (-9.2, 35.8), (-13.5, 33.5), (-16.15, 33.05), (-16.9, 32.55), (-17.1, 27.9), (-23.05, 14.8), (-27.0, 10.5),
          (-30.0, 9.5), (-45.0, 9.2), (-55.0, 9.5), (-60.65, 10.0)]
V3_TRINIDAD = [(-60.65, 10.0), (-61.3, 9.95), (-61.8, 9.93), (-61.9, 9.98)]
V3_PARIA = [(-61.9, 9.98), (-62.25, 10.25), (-62.45, 10.52), (-62.2, 10.5), (-61.95, 10.58), (-61.85, 10.72), (-61.9, 10.9), (-62.8, 11.05),
            (-63.85, 11.3)]
V3_TO_HISPANIOLA = [(-63.85, 11.3), (-65.8, 14.5), (-68.0, 16.8), (-68.9, 17.65), (-69.9, 18.2)]
V3_CHAINS = [(-69.9, 18.2), (-68.9, 17.7), (-67.9, 18.45), (-66.8, 19.7), (-55.0, 26.5), (-35.0, 34.5), (-15.0, 36.6), (-9.3, 36.6), CADIZ_OFF]

# ── voyage 4 (1502-1504) ────────────────────────────────────────────────────
V4_OUT = [CADIZ_OFF, (-6.2, 35.5), (-10.5, 31.5), (-15.4, 28.3), (-30.0, 23.0), (-45.0, 18.0), (-58.0, 15.1), (-60.7, 14.7)]
V4_TO_SD = [(-60.7, 14.7), (-64.0, 16.0), (-67.0, 17.4), (-68.9, 17.65), (-69.9, 18.2)]
V4_TO_HONDURAS = [(-69.9, 18.2), (-71.6, 17.3), (-74.0, 17.4), (-77.0, 17.65), (-79.5, 17.0), (-82.5, 16.7), (-85.55, 16.55), (-85.8, 16.12)]
V4_COAST = [(-85.8, 16.12), (-84.2, 16.4), (-82.8, 15.0), (-83.0, 13.5), (-82.85, 12.0), (-82.85, 10.15), (-82.5, 9.7), (-82.1, 9.45),
            (-81.3, 9.2), (-80.5, 9.6), (-79.65, 9.75), (-80.5, 9.6), (-81.3, 9.2)]
V4_BACK = [(-81.3, 9.2), (-80.5, 9.65), (-79.65, 9.75), (-77.9, 9.9), (-77.6, 9.3), (-78.5, 13.0), (-80.3, 16.5), (-80.3, 19.2),
           (-79.2, 20.3), (-78.0, 19.3), (-77.5, 18.75), (-77.2, 18.58)]
V4_RESCUE = [(-77.2, 18.58), (-76.3, 18.5), (-75.8, 17.6), (-74.6, 17.7), (-73.0, 17.6), (-71.8, 17.4), (-71.3, 17.45), (-70.3, 17.8), (-69.9, 18.2)]
V4_HOME = [(-69.9, 18.2), (-68.9, 17.7), (-67.9, 18.45), (-66.8, 19.7), (-55.0, 26.0), (-35.0, 34.0), (-15.0, 36.5), (-9.3, 36.6),
           (-7.5, 36.6), SANLUCAR_OFF]

CROWN = ("Crown of Castile", "Q217196")


def _sea(*segments: list) -> list:
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts, sea=True)


def _hull(*pts, km: float = 30) -> list:
    return hull_region(list(pts), km, max_points=32)


def crown(role: str | None = None) -> list[dict]:
    return [ent(*CROWN, role=role, show=True)]


def build() -> dict:
    st = Story()

    def conj() -> None:
        st.s["moves"][-1]["conjectural"] = True

    def sail(uid: str, seg: list, label: str | None = None, start: bool = False, **extra) -> None:
        kw = {"start": list(seg[0])} if start else {}
        st.put(uid, move="sail", via=[list(p) for p in seg[1:-1]], at=list(seg[-1]), mlabel=label, **kw, **extra)
        conj()

    # 1 ── 3 August – 6 September 1492
    st.step("palos-canaries", "Palos to La Gomera", "3 August – 6 September 1492", """
        The enterprise sailed from the port of Palos on 3 August 1492 with three ships: the nao Santa María, which
        Columbus commanded, and the caravels Pinta and Niña, piloted by the brothers Martín Alonso and Vicente Yáñez
        Pinzón. Three days out the Pinta's rudder broke, and the fleet limped to the Canary Islands on 9 August. At
        Gran Canaria the rudder was replaced; by 2 September the ships met again at La Gomera, where the Niña's
        lateen sails were rigged square. On 6 September they left La Gomera for the open ocean.""",
        date=when(1492, 8, 3, end=(1492, 9, 6)), camera={"center": [-11.0, 32.0], "zoom": 4.6},
        entities=crown("sponsor of the voyage")
        + [ent("Voyages of Christopher Columbus", "Q18578423", role="1492–1504"), ent("Christopher Columbus", "Q7322", role="admiral"),
           ent("Palos de la Frontera", "Q622030", role="port of departure"), ent("San Sebastián de La Gomera", "Q512009", role="last stop before the Atlantic"),
           ent("Santa Maria", "Q107900", role="Columbus's flagship"), ent("Martín Alonso Pinzón", "Q505653", role="captain of the Pinta")])
    for fid in ("palos", "gomera", "v1"):
        st.state(fid, active=True)
    st.state("v1", line=_sea(V1_CANARIES))
    sail("fleet-1492", V1_CANARIES, "Santa María, Pinta and Niña", start=True)

    # 2 ── 6 September – 12 October 1492
    st.step("crossing", "Five weeks across the Atlantic", "6 September – 12 October 1492", """
        On 13 September Columbus noticed that his compass no longer pointed at the Pole Star. After twenty-nine days
        out of sight of land, on 7 October, flocks of birds led him to change course. On the 10th he faced down
        a mutiny of sailors who wanted to turn back. Near two in the morning of 12 October a lookout on the Pinta,
        Rodrigo de Triana, sighted land, and that morning Columbus went ashore with the royal banner on an island he
        named San Salvador and the people there called Guanahani. He met Lucayan and Taíno people, and wrote that they
        would make good servants and would very easily become Christians.""",
        date=when(1492, 9, 6, end=(1492, 10, 12)), camera={"center": [-45.0, 27.0], "zoom": 3.4},
        entities=crown() + [ent("San Salvador Island", "Q845540", role="the likeliest Guanahani"), ent("Christopher Columbus", "Q7322", role="admiral")])
    for fid in ("san-salvador",):
        st.state(fid, active=True)
    st.state("v1", line=_sea(V1_CANARIES, V1_CROSSING))
    sail("fleet-1492", V1_CROSSING, "first landfall, 12 October")

    # 3 ── 28 October 1492 – 6 January 1493
    st.step("cuba-hispaniola", "Cuba, Hispaniola and the wreck of the Santa María", "28 October 1492 – 6 January 1493", """
        From San Salvador the ships threaded the Bahamas and reached the northeast coast of Cuba, which Columbus
        named Juana, on 28 October. In late November Martín Alonso Pinzón took the Pinta away east toward an island
        called Babeque, for reasons still disputed. Columbus coasted on to Hispaniola, sighted on 5 or 6
        December. On Christmas Day the Santa María ran aground on a sandbank and was lost. The cacique Guacanagarix
        helped him save her crew and cargo, and Columbus built Fort Navidad from her remains and left 39 men in it.
        On 6 January 1493 he found the Pinta again.""",
        date=when(1492, 10, 28, end=(1493, 1, 6)), camera={"center": [-73.5, 21.5], "zoom": 5.4},
        entities=crown() + [ent("La Navidad", "Q1798978", role="fort begun 26 December 1492"), ent("Santa Maria", "Q107900", role="wrecked 25 December"),
                            ent("Martín Alonso Pinzón", "Q505653", role="parted with the Pinta, November 1492")])
    for fid in ("navidad",):
        st.state(fid, active=True)
    st.state("v1", line=_sea(V1_CANARIES, V1_CROSSING, V1_CUBA))
    sail("fleet-1492", V1_CUBA, "Niña, with the Pinta from 6 January")
    st.put("navidad-garrison", at=[-72.0, 19.72])
    st.note((-72.2, 20.15), "Santa María aground, 25 December", "event")

    # 4 ── 16 January – 15 March 1493
    st.step("first-return", "Home by way of the Azores and Lisbon", "13 January – 15 March 1493", """
        On 13 January 1493, at the last stop of the voyage in the Americas, the Bay of Rincón on the Samaná Peninsula,
        the Spaniards clashed with the Ciguayos, the only people on this voyage to offer violent resistance, and Columbus named the
        inlet the Bay of Arrows. The ships began the voyage home on 16 January. A great storm parted the Niña and the
        Pinta on the night of 13 February. The Niña made Santa Maria in the Azores, where the island's captain held
        part of the crew for two days. A second storm drove her into Lisbon on 4 March, and John II of Portugal received
        Columbus and told him he believed the voyage violated the 1479 Treaty of Alcáçovas. Columbus came back to Palos
        on 15 March 1493.""",
        date=when(1493, 1, 13, end=(1493, 3, 15)), camera={"center": [-38.0, 33.0], "zoom": 3.1},
        entities=crown() + [ent("Santa Maria Island", "Q217262", role="first landfall in the Azores"), ent("Lisbon", "Q597", role="forced stop, 4 March"),
                            ent("Palos de la Frontera", "Q622030", role="return, 15 March"), ent("Isabella I of Castile", "Q45859", role="received Columbus"),
                            ent("Ferdinand II of Aragon", "Q12860", role="received Columbus")])
    for fid in ("azores", "lisbon"):
        st.state(fid, active=True)
    st.state("v1", line=_sea(V1_CANARIES, V1_CROSSING, V1_CUBA, V1_HOME_A, V1_HOME_B, V1_HOME_C))
    sail("fleet-1492", V1_HOME_A + V1_HOME_B[1:] + V1_HOME_C[1:], "Niña")
    st.note((-69.2, 19.6), "Bay of Arrows: the one armed clash", "clash")

    # 5 ── 25 September – 22 November 1493
    st.step("second-antilles", "A fleet of seventeen reaches the Antilles", "25 September – 22 November 1493", """
        The second voyage was a colonising fleet of two carracks and fifteen caravels, which left Cádiz in late
        September 1493, took on supplies in the Canary Islands and sailed again on 7 October. On 3 November Columbus
        sighted Dominica and named it, then Marie-Galante, and explored
        Guadeloupe until the 10th. He turned north through the Lesser Antilles, naming Montserrat, Antigua, Santa Cruz
        and the Virgin Islands; the exact course is debated. He sighted Puerto Rico on 17 November, landed at the Bay of
        Añasco on the 19th and called the island San Juan Bautista.""",
        date=when(1493, 9, 25, end=(1493, 11, 22)), camera={"center": [-62.0, 17.5], "zoom": 5.3},
        entities=crown("sent the fleet") + [ent("Voyages of Christopher Columbus", "Q18578423", role="second voyage")]
        + [ent("Cádiz", "Q15682", role="port of departure")])
    for fid in ("cadiz", "v2"):
        st.state(fid, active=True)
    st.state("v1", active=False)
    st.state("v2", line=_sea(V2_OUT, V2_ANTILLES))
    st.hide("fleet-1492")
    st.hide("navidad-garrison")
    sail("fleet-1493", V2_OUT + V2_ANTILLES[1:], "17 ships from Cádiz", start=True)

    # 6 ── 22 November 1493 – 2 January 1494
    st.step("isabela", "Navidad destroyed; La Isabela founded", "22 November 1493 – 2 January 1494", """
        On 22 November Columbus crossed to Hispaniola. At Monte Cristi his men found decomposing bodies, and on the
        night of 27 November no one answered the signal guns at La Navidad. They found the fort burned and its garrison
        dead. A cousin of Guacanagarix said Caonabo had wiped them out, and it emerged that two of the Spaniards had
        formed a murderous gang in search of gold and women, prompting Caonabo's wrath. Fighting the winds, the fleet
        covered 32 miles in 25 days and reached a plain on the north coast on 2 January 1494, where it founded La
        Isabela, the first stable Spanish town in the Americas. Columbus then sought gold in the interior.""",
        date=when(1493, 11, 22, end=(1494, 1, 2)), camera={"center": [-71.0, 19.6], "zoom": 6.3},
        entities=crown() + [ent("La Navidad", "Q1798978", role="found burned, November 1493"), ent("La Isabela", "Q1543031", role="founded late 1493 or early 1494")])
    st.state("navidad", state="destroyed")
    st.state("isabela", active=True, state="founded")
    st.state("v2", line=_sea(V2_OUT, V2_ANTILLES, V2_HISPANIOLA))
    sail("fleet-1493", V2_HISPANIOLA, "fleet at La Isabela")

    # 7 ── 24 April – 20 August 1494
    st.step("cuba-jamaica-1494", "Cuba and Jamaica", "24 April – 20 August 1494", """
        Before sailing, Columbus ordered a large body of men under Pedro Margarit to enforce Spanish control across
        Hispaniola. He left on 24 April 1494 and reached Cuba on 30 April, then Discovery Bay on Jamaica on 5 May. He
        explored the south coast of Cuba, which he believed was a peninsula of China, with several islands including
        La Evangelista, today the Isla de la Juventud, and returned to Hispaniola on 20 August. In his absence
        Margarit's men raped women, took men captive and stole from the island's people; by the end of 1494 disease
        and famine had killed two-thirds of the Spanish settlers. After his return Columbus made war on the Taíno of
        Hispaniola until they surrendered and agreed to pay tribute.""",
        date=when(1494, 4, 24, end=(1494, 8, 20)), camera={"center": [-76.0, 19.8], "zoom": 5.0},
        entities=crown() + [ent("La Isabela", "Q1543031", role="base of the colony")])
    st.state("v2", line=_sea(V2_OUT, V2_ANTILLES, V2_HISPANIOLA, V2_CUBA))
    sail("fleet-1493", V2_CUBA, "south coast of Cuba and Jamaica, back to Hispaniola")

    # 8 ── 10 March – 11 June 1496
    st.step("second-return", "The long way home from La Isabela", "10 March – 11 June 1496", """
        The fleet left La Isabela on 10 March 1496 and fought the trade winds so long that supplies ran low; on 10
        April Columbus asked the people of Guadeloupe for food, and when the landing party was ambushed with arrows
        the Spaniards destroyed some huts and held thirteen women and children until they sold cassava. The Niña and the India,
        a ship built in the Americas, left Guadeloupe on 20 April. They landed in Portugal near Odemira on 8 June and
        came into the Bay of Cádiz on 11 June 1496.""",
        date=when(1496, 3, 10, end=(1496, 6, 11)), camera={"center": [-35.0, 28.0], "zoom": 3.2},
        entities=crown() + [ent("Cádiz", "Q15682", role="arrival, 11 June")])
    st.state("v2", line=_sea(V2_OUT, V2_ANTILLES, V2_HISPANIOLA, V2_CUBA, V2_HOME))
    sail("fleet-1493", V2_HOME, "Niña and India")

    # 9 ── 30 May – 31 July 1498
    st.step("third-trinidad", "To the south of the Caribbean", "30 May – 31 July 1498", """
        On 30 May 1498 Columbus left Sanlúcar with six ships. Three sailed straight to Hispaniola with supplies and
        colonists; he took the other three by Madeira, the Canaries and the Cape Verde Islands to look for the land to
        the south-west that King John of Portugal was said to know. In mid-July the fleet lay becalmed in the doldrums
        and the heat spoiled water and stores. An easterly then carried it west. On 31 July it sighted Trinidad from the
        south-east and rounded the south coast to anchor near the south-west point.""",
        date=when(1498, 5, 30, end=(1498, 7, 31)), camera={"center": [-38.0, 20.0], "zoom": 3.1},
        entities=crown() + [ent("Voyages of Christopher Columbus", "Q18578423", role="third voyage"), ent("Trinidad", "Q128323", role="sighted 31 July"),
                            ent("Sanlúcar de Barrameda", "Q210887", role="port of departure")])
    for fid in ("sanlucar", "trinidad", "v3"):
        st.state(fid, active=True)
    st.state("v2", active=False)
    st.hide("fleet-1493")
    st.state("v3", line=_sea(V3_OUT, V3_TRINIDAD))
    sail("fleet-1498", V3_OUT + V3_TRINIDAD[1:], "three ships for the south", start=True)

    # 10 ── 1–19 August 1498
    st.step("third-paria", "The mainland at Paria", "1–19 August 1498", """
        On 1 August Columbus reached land near the mouth of the Orinoco and recognised from its topography that it
        was a continental mainland, an otro mundo, though he still took it for Asia, perhaps the Earthly Paradise. On
        2 August he landed at Icacos Point on Trinidad, and on 5 August his men went ashore on the Paria Peninsula, the
        first recorded European landing on the South American mainland. Pearls drew him west along the coast. He passed
        Chacachacare, reached Margarita on 14 August, and, in poor health, turned north-west to Hispaniola, where he
        arrived on 19 August.""",
        date=when(1498, 8, 1, end=(1498, 8, 19)), camera={"center": [-66.5, 14.5], "zoom": 4.7},
        entities=crown() + [ent("Paria Peninsula", "Q1668558", role="mainland landing, 5 August"), ent("Margarita Island", "Q334738", role="reached 14 August"),
                            ent("Santo Domingo", "Q34820", role="founded by Bartholomew Columbus, 1496–1498")])
    for fid in ("paria", "margarita"):
        st.state(fid, active=True)
    st.state("v3", line=_sea(V3_OUT, V3_TRINIDAD, V3_PARIA, V3_TO_HISPANIOLA))
    sail("fleet-1498", V3_TRINIDAD + V3_PARIA[1:] + V3_TO_HISPANIOLA[1:], "Gulf of Paria, Margarita, Hispaniola")

    # 11 ── 19 August 1498 – 12 December 1500
    st.step("third-arrest", "Rebellion, Bobadilla and chains", "19 August 1498 – 12 December 1500", """
        On Hispaniola the settlers were in revolt. Francisco Roldán held the region of Xaraguá, and Columbus had to
        make peace on humiliating terms. Complaints reached the court, and the crown sent Francisco de Bobadilla,
        who reached Santo Domingo in August 1500, heard complaints that seven Spaniards had been hanged that week, took
        control and in the autumn had Columbus put in chains. Columbus asked to keep the chains
        for the voyage to Cádiz. He spent six weeks in jail before the Catholic Monarchs ordered his release and
        received him at the Alhambra in Granada in December 1500; he kept his titles but not the governorship.""",
        date=when(1498, 8, 19, end=(1500, 12, 12)), camera={"center": [-38.0, 28.0], "zoom": 3.0},
        entities=crown("recalled Columbus as governor") + [ent("Francisco de Bobadilla", "Q545606", role="sent to inquire; arrested Columbus"),
                            ent("Santo Domingo", "Q34820", role="where he was arrested"), ent("Cádiz", "Q15682", role="arrival in chains, late 1500"),
                            ent("Isabella I of Castile", "Q45859", role="freed him"), ent("Ferdinand II of Aragon", "Q12860", role="freed him")])
    st.state("santo-domingo", active=True)
    st.state("spanish-hispaniola", active=True)
    st.state("v3", line=_sea(V3_OUT, V3_TRINIDAD, V3_PARIA, V3_TO_HISPANIOLA, V3_CHAINS))
    sail("fleet-1498", V3_CHAINS, "Columbus in chains, autumn 1500")
    st.note((-69.4, 17.7), "Arrested by Bobadilla, autumn 1500", "capture")

    # 12 ── 9 May – 30 July 1502
    st.step("fourth-out", "The last voyage: Cádiz to Honduras", "9 May – 30 July 1502", """
        Granted a fourth voyage, Columbus left Cádiz on 9 May 1502 with four ships and about 140 men, among them his
        brother Bartholomew and his son Fernando. He looked in at Asilah on the Moroccan coast and went on to the
        Canaries and to Martinique on 15 June. The governor at Santo Domingo refused him harbour and ignored his warning
        of a hurricane; the first treasure fleet sailed into the storm and about twenty ships were lost, while Columbus's
        four, sheltered at the mouth of the Jaina, survived. After a brief stop at Jamaica he sighted the Bay Islands off
        Honduras on 30 July.""",
        date=when(1502, 5, 9, end=(1502, 7, 30)), camera={"center": [-52.0, 22.0], "zoom": 3.1},
        entities=crown() + [ent("Fourth voyage of Christopher Columbus", "Q5793320", role="1502–1504"), ent("Bartholomew Columbus", "Q186138", role="second in command"),
                            ent("Guanaja", "Q1552720", role="Isla de Pinos, sighted 30 July")])
    for fid in ("guanaja", "v4"):
        st.state(fid, active=True)
    st.state("v3", active=False)
    st.hide("fleet-1498")
    st.state("v4", line=_sea(V4_OUT, V4_TO_SD, V4_TO_HONDURAS))
    sail("fleet-1502", V4_OUT + V4_TO_SD[1:] + V4_TO_HONDURAS[1:], "four ships, c. 140 men", start=True)

    # 13 ── 30 July 1502 – 1 May 1503
    st.step("fourth-coast", "Down the coast, looking for a strait", "30 July 1502 – 1 May 1503", """
        Columbus met a laden trading canoe off Guanaja, probably Maya, and landed at Punta Caxinas on the Honduran
        mainland. He fought headwinds to Cabo Gracias a Dios, rounded on 14 September, and followed Nicaragua, Costa
        Rica and Panama south, seeking a strait, and found people wearing gold ornaments at Almirante Bay in October.
        After a storm had driven him east past Portobelo to Nombre de Dios, he went back to the Belén River in January
        1503 and planted a settlement. Relations with the local people soured into open hostility; the Spaniards seized
        the cacique Quibían, who escaped and attacked them, and twelve of Columbus's men were killed. On 16 April
        Columbus abandoned the post and sailed east.""",
        date=when(1502, 7, 30, end=(1503, 5, 1)), camera={"center": [-82.0, 12.5], "zoom": 5.0},
        entities=crown() + [ent("Cabo Gracias a Dios", "Q1024890", role="rounded 14 September"), ent("Portobelo", "Q797147", role="reached in the storm")])
    for fid in ("caxinas", "gracias", "limon", "portobelo", "belen"):
        st.state(fid, active=True)
    st.state("v4", line=_sea(V4_OUT, V4_TO_SD, V4_TO_HONDURAS, V4_COAST))
    sail("fleet-1502", V4_COAST, "Honduras to Panama")

    # 14 ── 1 May – 25 June 1503
    st.step("fourth-jamaica", "Beached at Saint Ann's Bay", "1 May – 25 June 1503", """
        With two worm-eaten caravels left, one scuttled at Portobelo and another abandoned at Belén, Columbus sailed
        north from the Gulf of Darien on 1 May 1503. He sighted the Cayman Islands on 10 May and called them Las
        Tortugas, and on 12 May anchored off the Jardines de la Reina south of Cuba. The leaking ships reached Saint
        Ann's Bay on Jamaica on 25 June, and Columbus had them beached and broken up. He and the rest of his company,
        116 men by one count, were marooned.""",
        date=when(1503, 5, 1, end=(1503, 6, 25)), camera={"center": [-79.0, 15.5], "zoom": 5.0},
        entities=crown() + [ent("Saint Ann's Bay", "Q630692", role="where the ships were beached")])
    for fid in ("saint-anns", "cayman"):
        st.state(fid, active=True)
    st.state("v4", line=_sea(V4_OUT, V4_TO_SD, V4_TO_HONDURAS, V4_COAST, V4_BACK))
    sail("fleet-1502", V4_BACK, "two caravels, beached on arrival")

    # 15 ── 25 June 1503 – 7 November 1504
    st.step("fourth-rescue", "A year on Jamaica and home", "25 June 1503 – 7 November 1504", """
        In July 1503 Diego Méndez and Bartolomeo Fieschi set out in canoes with Taíno rowers, and reached Hispaniola
        by way of Navassa Island, only to be held by the governor Ovando. On 2 January 1504 the Porras brothers led
        forty-eight men in mutiny. Columbus used the total lunar eclipse of 29 February to persuade the Taíno chiefs
        to keep feeding his men, and beat the mutineers when they came back. A rescue caravel arrived at the end of
        June 1504. Columbus left Santo Domingo in September and reached Sanlúcar on 7 November.""",
        date=when(1503, 6, 25, end=(1504, 11, 7)), camera={"center": [-38.0, 26.0], "zoom": 3.0},
        entities=crown() + [ent("Nicolás de Ovando", "Q720589", role="governor who delayed the rescue"),
                            ent("Sanlúcar de Barrameda", "Q210887", role="arrival, 7 November 1504"), ent("Santo Domingo", "Q34820", role="left September 1504")])
    for fid in ("sanlucar",):
        st.state(fid, active=True)
    st.state("v4", line=_sea(V4_OUT, V4_TO_SD, V4_TO_HONDURAS, V4_COAST, V4_BACK, V4_RESCUE, V4_HOME))
    st.put("crew-jamaica", at=[-77.2, 18.5])
    st.hide("fleet-1502")
    st.put("canoes-1503", start=[-76.9, 18.52], move="sail", via=[[-76.0, 18.7], [-75.0, 18.55]], at=[-74.2, 18.45], mlabel="Méndez and Fieschi in canoes")
    conj()
    st.note((-75.0, 18.65), "Canoe party via Navassa, July 1503", "event")

    # ── features ────────────────────────────────────────────────────────────
    def place(fid: str, kind: str, at, label: str, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": kind, "label": label, "at": list(at), "side": "spain", "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        return f

    def voyage(fid: str, label: str, line: list) -> dict:
        return {"id": fid, "kind": "route", "route_kind": "voyage", "label": label, "side": "spain", "line": line, "active": False, "conjectural": True}

    features = [
        place("palos", "port", PALOS, "Palos", "Palos de la Frontera", "Q622030"),
        place("gomera", "port", GOMERA, "La Gomera", "San Sebastián de La Gomera", "Q512009"),
        place("san-salvador", "site", SAN_SALVADOR, "Guanahani / San Salvador, 12 Oct 1492", "San Salvador Island", "Q845540", conjectural=True),
        place("navidad", "site", NAVIDAD, "La Navidad, 1492", "La Navidad", "Q1798978"),
        place("azores", "site", AZORES_SANTA_MARIA, "Santa Maria, Azores", "Santa Maria Island", "Q217262"),
        place("lisbon", "city", LISBON, "Lisbon", "Lisbon", "Q597"),
        place("cadiz", "port", CADIZ, "Cádiz", "Cádiz", "Q15682"),
        place("isabela", "city", ISABELA, "La Isabela", "La Isabela", "Q1543031"),
        place("sanlucar", "port", SANLUCAR, "Sanlúcar de Barrameda", "Sanlúcar de Barrameda", "Q210887"),
        place("trinidad", "site", TRINIDAD, "Trinidad, sighted 31 July 1498", "Trinidad", "Q128323"),
        place("paria", "site", PARIA, "Paria, mainland landing 5 Aug 1498", "Paria Peninsula", "Q1668558"),
        place("margarita", "site", MARGARITA, "Margarita", "Margarita Island", "Q334738"),
        place("santo-domingo", "city", SANTO_DOMINGO, "Santo Domingo", "Santo Domingo", "Q34820"),
        place("guanaja", "site", GUANAJA, "Guanaja (Isla de Pinos)", "Guanaja", "Q1552720"),
        place("caxinas", "site", CAXINAS, "Punta Caxinas, mainland landing, 14 Aug 1502", None, None, conjectural=True),
        place("gracias", "site", GRACIAS, "Cabo Gracias a Dios", "Cabo Gracias a Dios", "Q1024890"),
        place("limon", "site", LIMON, "Limón harbour, 25 Sept 1502"),
        place("portobelo", "port", PORTOBELO, "Portobelo", "Portobelo", "Q797147"),
        place("belen", "site", BELEN, "Santa María de Belén (site approximate)", None, None, conjectural=True),
        place("cayman", "site", CAYMAN, "Las Tortugas (Cayman Islands)"),
        place("saint-anns", "port", SAINT_ANNS, "Saint Ann's Bay, 25 June 1503", "Saint Ann's Bay", "Q630692"),
        {"id": "spanish-hispaniola", "kind": "region", "region_kind": "extent", "label": "Spanish-held Hispaniola, c. 1500", "side": "spain",
         "area": _hull(ISABELA, SANTO_DOMINGO, km=30), "active": False, "conjectural": True},
        voyage("v1", "First voyage, 1492–1493", _sea(V1_CANARIES, V1_CROSSING, V1_CUBA, V1_HOME_A, V1_HOME_B, V1_HOME_C)),
        voyage("v2", "Second voyage, 1493–1496", _sea(V2_OUT, V2_ANTILLES, V2_HISPANIOLA, V2_CUBA, V2_HOME)),
        voyage("v3", "Third voyage, 1498–1500", _sea(V3_OUT, V3_TRINIDAD, V3_PARIA, V3_TO_HISPANIOLA, V3_CHAINS)),
        voyage("v4", "Fourth voyage, 1502–1504", _sea(V4_OUT, V4_TO_SD, V4_TO_HONDURAS, V4_COAST, V4_BACK, V4_RESCUE, V4_HOME)),
    ]

    return st.doc(
        schema=3,
        slug="voyages-of-christopher-columbus",
        kind="exploration",
        entity={"name": "Christopher Columbus", "wikidata": "Q7322"},
        title="The voyages of Christopher Columbus, 1492–1504",
        date_label="1492–1504",
        year=1492,
        period={"start": {"year": 1492, "month": 8, "day": 3}, "end": {"year": 1504, "month": 11, "day": 7}},
        camera={"center": [-40.0, 28.0], "zoom": 3.0},
        intro=(
            "Between 1492 and 1504 the Genoese navigator Christopher Columbus made four voyages from Spain across the Atlantic, "
            "sponsored by the Crown of Castile and sent to find a western sea road to the Indies. The first, with three ships, "
            "found the Bahamas, Cuba and Hispaniola, where the Santa María was wrecked and a fort left behind. The second, a fleet "
            "of seventeen ships, planted the colony of La Isabela. On the third he reached Trinidad and the South American mainland "
            "at Paria and was then arrested on Hispaniola and sent home in chains. On the fourth he coasted Central America, lost "
            "all four of his ships and spent a year stranded on Jamaica. The routes between the recorded landfalls are "
            "reconstructed."
        ),
        outcome="Columbus never found a way to Asia, but his voyages opened the Americas to Spanish colonisation, with lasting harm to the Taíno and other Indigenous peoples; he died in 1506 still holding the title of Admiral.",
        uncertainty=(
            "All four sea routes are reconstructed from recorded landfalls, dates and a few capes; the courses between them are "
            "schematic, and the 1494 return to La Isabela round the east of Hispaniola is a guess. Guanahani is most likely San "
            "Salvador Island; Santa María de la Concepción has been placed at Rum Cay (Samuel Morison) or Samana Cay (more recent "
            "studies). The Cuban landfall of 28 October 1492, Pinzón's track after parting, the 1493 course through the Lesser "
            "Antilles and the Belén site are uncertain. Accounts differ: departure from Palos on the morning or evening of 3 August "
            "1492; Pinzón's parting on 21 or 26 November; 39 men left at La Navidad, or three officers over a fortress of 36; the "
            "second sailing on 24 or 25 September 1493; La Navidad found burned on 27 November or the day after; La Isabela founded "
            "in late December 1493 or early January 1494; Columbus arrested in September or October 1500, with Diego, Bartholomew or "
            "both; a summons to Granada on 12 December, with release from jail dated 17 December in one account; the governor who refused "
            "him port in 1502, Bobadilla in one account, \"the new governor\" in another, Ovando having reached Santo Domingo in April; "
            "the 1502 flagship the Santa María or the Capitana, its crew about 140 or 147; Almirante Bay on 5 or 16 October 1502; "
            "116 or 230 men marooned; twenty Taíno rowers or six Native people in the canoes; the rescue on 28 or 29 June 1504; "
            "departure from Santo Domingo on 11 or 12 September 1504."
        ),
        legend=[
            {"swatch": "#b45309", "label": "Voyage route (reconstructed)", "style": "line"},
            {"swatch": "#b45309", "label": "Landfall, port or settlement", "style": "dot"},
        ],
        sources=[
            {"title": "Voyages of Christopher Columbus — Wikipedia", "url": "https://en.wikipedia.org/wiki/Voyages_of_Christopher_Columbus", "kind": "web"},
            {"title": "Fourth voyage of Columbus — Wikipedia", "url": "https://en.wikipedia.org/wiki/Fourth_voyage_of_Columbus", "kind": "web"},
            {"title": "Christopher Columbus — Wikipedia", "url": "https://en.wikipedia.org/wiki/Christopher_Columbus", "kind": "web"},
        ],
        sides=[
            {"id": "spain", "name": "Crown of Castile", "color": "#b45309", "polity": {"name": "Crown of Castile", "wikidata": "Q217196"},
             "commanders": [{"name": "Christopher Columbus", "wikidata": "Q7322", "role": "Admiral of the Ocean Sea"}]},
        ],
        units=[
            {"id": "fleet-1492", "side": "spain", "kind": "fleet", "label": "Santa María, Pinta and Niña"},
            {"id": "navidad-garrison", "side": "spain", "kind": "group", "label": "39 men left at La Navidad"},
            {"id": "fleet-1493", "side": "spain", "kind": "fleet", "label": "Second-voyage fleet"},
            {"id": "fleet-1498", "side": "spain", "kind": "fleet", "label": "Columbus's three ships"},
            {"id": "fleet-1502", "side": "spain", "kind": "fleet", "label": "Fourth-voyage fleet"},
            {"id": "crew-jamaica", "side": "spain", "kind": "group", "label": "Crew marooned on Jamaica"},
            {"id": "canoes-1503", "side": "spain", "kind": "expedition", "label": "Méndez and Fieschi's canoes"},
        ],
        features=features,
    )
