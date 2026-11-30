"""Vasco da Gama's voyage to India, 1497-1499 — map story builder (schema 3, exploration).

Anchors: town, cape and island points are the Wikidata P625 of Lisbon, Santiago
(Cape Verde), Cape of Good Hope, St Helena Bay, Mossel Bay, Great Fish River,
Island of Mozambique, Mombasa, Malindi, Mogadishu, Kozhikode, Anjediva and
Angra do Heroismo, read through `research`. Dates and facts from the Wikipedia
article "Vasco da Gama" (First voyage: Journey to the Cape, Mozambique,
Mombasa, Malindi, Kozhikode, Return; Exploration before da Gama; Rewards),
"Mossel Bay" (History) and "Portuguese India Armadas" (Timing).

The sea lanes are reconstructions: the sources name the stops and some dates,
not the courses steered, so every route is `conjectural` and drawn through
named capes and coasts. The 4 November 1497 landfall is not placed by the
sources read; the St Helena Bay article puts da Gama's first landing there on
7 November 1497.
"""

from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
LISBON = (-9.13902, 38.70804)          # P625
TENERIFE = (-16.55, 28.3)              # island named in the source; approximate
SANTIAGO = (-23.62472, 15.07778)       # island of Santiago, Cape Verde, P625
SIERRA_LEONE = (-13.23, 8.48)          # coast named in the source; Freetown area
ST_HELENA_BAY = (18.02778, -32.75833)  # P625 (town); landfall site conjectural
CAPE_GH = (18.47194, -34.35806)        # Cape of Good Hope P625
MOSSEL_BAY = (22.13333, -34.18333)     # P625 (Aguada de Sao Bras)
GREAT_FISH = (27.13111, -33.49278)     # Great Fish River P625
NATAL_COAST = (31.2, -29.9)            # "Natal" coast, named with Christmas pending, Dec 1497 (approximate)
MOZAMBIQUE = (40.73278, -15.03667)     # Island of Mozambique P625
MOMBASA = (39.66667, -4.05)            # P625
MALINDI = (40.11667, -3.21944)         # P625
MOGADISHU = (45.34194, 2.03917)        # P625
KOZHIKODE = (75.78028, 11.24778)       # P625
ANJEDIVA = (74.1125, 14.75667)         # P625
ANGRA = (-27.21528, 38.65583)          # Angra do Heroismo P625

# ── sea anchors (offshore points beside the ports) ──────────────────────────
LISBON_SEA = (-9.3, 38.67)
CV_SEA = (-23.5, 14.8)
HELENA_SEA = (17.7, -32.8)
MOSSEL_SEA = (22.15, -34.27)
MOZ_SEA = (40.9, -15.0)
MOMBASA_SEA = (39.9, -4.1)
MALINDI_SEA = (40.25, -3.15)
KOZ_SEA = (75.6, 11.25)
ANJ_SEA = (74.0, 14.75)
MOG_SEA = (45.5, 2.0)

# ── sailing segments in order (each starts where the last ended) ────────────
OUT_COAST = [LISBON_SEA, (-10.0, 37.3), (-11.5, 34.0), (-14.5, 30.0), (-16.05, 28.35), (-19.5, 22.0), (-21.6, 15.2), CV_SEA]
OUT_GUINEA = [CV_SEA, (-21.0, 11.0), (-18.5, 8.5), (-14.2, 7.8)]
OUT_ARC = [(-14.2, 7.8), (-17.0, 2.0), (-23.0, -6.0), (-27.0, -16.0), (-27.0, -26.0), (-20.0, -33.0), (-8.0, -36.5),
           (5.0, -36.0), (14.0, -34.2), HELENA_SEA]
OUT_CAPE = [HELENA_SEA, (17.9, -33.9), (18.4, -34.5), (20.0, -35.2), (21.5, -34.8), MOSSEL_SEA]
OUT_NATAL = [MOSSEL_SEA, (24.5, -34.5), (26.0, -34.3), (27.5, -33.8), (29.8, -32.0), (32.0, -29.5)]
OUT_MOZ = [(32.0, -29.5), (33.5, -26.0), (36.8, -23.5), (36.5, -20.0), (38.2, -18.0), (38.8, -17.7), (40.5, -16.3), MOZ_SEA]
OUT_SWAHILI = [MOZ_SEA, (41.5, -10.6), (40.6, -8.0), (40.3, -6.0), (40.2, -4.5), MOMBASA_SEA, MALINDI_SEA]
OUT_CROSSING = [MALINDI_SEA, (45.0, 0.0), (55.0, 4.5), (65.0, 8.5), (72.0, 10.3), KOZ_SEA]

BACK_INDIA = [KOZ_SEA, (74.6, 12.6), ANJ_SEA]
BACK_CROSSING = [ANJ_SEA, (70.0, 12.0), (62.0, 8.0), (54.0, 5.0), (47.0, 2.8), MOG_SEA]
BACK_SOMALI = [MOG_SEA, (44.7, 0.6), (43.2, -1.0), (41.8, -2.3), MALINDI_SEA]
BACK_DOWN = OUT_SWAHILI[::-1][1:]  # Malindi -> Mombasa -> Mozambique (reuses the outward points)
BACK_MOZ_CAPE = OUT_MOZ[::-1] + OUT_NATAL[::-1][1:] + OUT_CAPE[::-1][1:]
BACK_ATLANTIC = [HELENA_SEA, (14.0, -33.0), (12.0, -28.0), (8.0, -20.0), (2.0, -11.0), (-8.0, -2.0), (-18.0, 8.0), (-22.0, 13.0), CV_SEA]
BACK_HOME = OUT_COAST[::-1]
AZORES_LEG = [CV_SEA, (-24.1, 15.0), (-23.6, 16.5), (-24.5, 18.0), (-26.5, 28.0), (-27.4, 38.5)]
AZORES_HOME = [(-27.4, 38.5), (-20.0, 38.4), (-13.0, 38.5), LISBON_SEA]




def _sea(*segments: list) -> list:
    """Join waypoint segments (each starting where the last ended) into one sea route."""
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts, sea=True)


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    PORTUGAL = ("Kingdom of Portugal", "Q45670")
    CALICUT = ("Kingdom of Calicut", "Q130261957")

    def portugal(role: str | None = None) -> list[dict]:
        return [ent(*PORTUGAL, role=role, show=True)]

    # 1 ── 8 July 1497
    st.step("lisbon", "Four ships leave Lisbon", "8 July 1497", """
        By the 1480s King John II wanted a sea road to the spice markets of Asia, which Venice reached
        overland, and Bartolomeu Dias had rounded the southern tip of Africa in 1488 and found the coast
        turning northeast. Two spies had meanwhile gone east by land. The link between the two was still
        missing, and Manuel I gave it to Vasco da Gama. On 8 July 1497 he left Lisbon with four ships and
        about 170 men: the carracks Sao Gabriel and Sao Rafael, the caravel Berrio and a storage ship.""",
        date=when(1497, 7, 8), camera={"center": [-8.0, 36.0], "zoom": 4.6},
        entities=portugal("sponsor of the voyage") + [
            ent("Vasco da Gama", "Q7328", role="captain-major of the fleet"),
            ent("Manuel I of Portugal", "Q191231", role="king who sent the fleet"),
            ent("Bartolomeu Dias", "Q130377", role="rounded the Cape in 1488"),
            ent("Lisbon", "Q597", role="port of departure")])
    st.state("lisbon", active=True)
    st.state("outward", active=True, line=_sea(OUT_COAST[:2]))
    st.put("armada", at=list(LISBON_SEA))

    # 2 ── July–August 1497 (dates of the stops are not in the sources used; the open-ocean
    # passage of "over three months" ending 4 November means the coast was left by early August)
    st.step("cape-verde", "By the Canaries and Cape Verde", "From 8 July 1497", """
        The fleet followed the track earlier Portuguese captains had worn along the Atlantic coast of
        Africa, by way of Tenerife and the Cape Verde Islands, then reached the coast of present-day
        Sierra Leone. This was familiar water, and the real gamble lay ahead: from here da Gama turned
        away from the land and stood out into the open ocean, to find the westerly winds of the South
        Atlantic that Dias had found in 1487.""",
        date=when(1497, 7, 8, end=(1497, 8)), camera={"center": [-17.0, 20.0], "zoom": 3.8},
        entities=portugal())
    st.state("tenerife", active=True)
    st.state("santiago", active=True)
    st.state("outward", line=_sea(OUT_COAST, OUT_GUINEA))
    st.put("armada", move="sail", via=OUT_COAST[1:] + OUT_GUINEA[1:-1], at=list(OUT_GUINEA[-1]))
    conj()

    # 3 ── to 4 November 1497 (landfall); ashore at St Helena Bay 7 November
    st.step("great-arc", "The great arc through the South Atlantic", "To 7 November 1497", """
        From the coast of present-day Sierra Leone da Gama took a course south into the open ocean,
        crossed the equator and went in search of the South Atlantic westerlies, which would carry him
        east to Africa. The fleet spent more than three months out of sight of land and covered over
        10,000 kilometres, by far the longest passage without landfall made up to then. On 4 November
        1497 it made landfall on the African coast, and on 7 November da Gama first set foot in South
        Africa at St Helena Bay, north of the Cape, where a skirmish with the Khoikhoi left him wounded
        in the thigh.""",
        date=when(1497, 8, end=(1497, 11, 7)), camera={"center": [-5.0, -12.0], "zoom": 3.3},
        entities=portugal() + [ent("St Helena Bay", "Q2656096", role="da Gama first ashore in South Africa, 7 Nov 1497")])
    st.state("st-helena-bay", active=True)
    st.state("outward", line=_sea(OUT_COAST, OUT_GUINEA, OUT_ARC))
    st.put("armada", move="sail", via=OUT_ARC[1:-1], at=list(HELENA_SEA))
    conj()
    st.note(offset(HELENA_SEA, east=-250_000, north=40_000), "Landfall, 4 Nov 1497", "label")

    # 4 ── November–early December 1497
    st.step("cape", "The Cape and Mossel Bay", "November–December 1497", """
        From St Helena Bay the fleet stood round the Cape of Good Hope, which Dias is credited with naming
        the Cape of Storms before John II renamed it, and followed the south coast east to a bay that
        charts called Aguada de Sao Bras, the Watering Place of St Blaise, today Mossel Bay. There the
        storage ship was scuttled, as planned, and da Gama traded for cattle with the
        Khoikhoi, usually counted the first commerce between Europeans and the peoples of South Africa.""",
        date=when(1497, 11, 7, end=(1497, 12, 15)), camera={"center": [20.0, -33.5], "zoom": 5.6},
        entities=portugal() + [ent("Cape of Good Hope", "Q4092", role="rounded after the landfall"),
                               ent("Mossel Bay", "Q995615", role="watering place; storage ship scuttled")])
    st.state("cape-good-hope", active=True)
    st.state("mossel-bay", active=True)
    st.state("outward", line=_sea(OUT_COAST, OUT_GUINEA, OUT_ARC, OUT_CAPE))
    st.put("armada", move="sail", via=OUT_CAPE[1:-1], at=list(MOSSEL_SEA), label="Armada: 3 ships")
    conj()
    st.note(offset(MOSSEL_SEA, east=-5_000, north=-45_000), "Storage ship scuttled", "event")

    # 5 ── 16–25 December 1497
    st.step("natal", "Past the Fish River into unknown water", "December 1497", """
        By 16 December the ships had passed the Great Fish River, where Dias had anchored, and entered
        waters no European had sailed. As Christmas drew near the crew named the coast Natal, a Portuguese
        word that recalls the birth of Christ. The fleet now ran northeast along the shore of present-day
        South Africa and Mozambique, with the monsoon calendar of the Indian Ocean still ahead of it.""",
        date=when(1497, 12, 16, end=(1497, 12, 25)), camera={"center": [32.0, -27.0], "zoom": 5.0},
        entities=portugal() + [ent("Great Fish River", "Q1130009", role="where Dias had anchored; passed by 16 Dec")])
    st.state("great-fish", active=True)
    st.state("natal", active=True)
    st.state("outward", line=_sea(OUT_COAST, OUT_GUINEA, OUT_ARC, OUT_CAPE, OUT_NATAL))
    st.put("armada", move="sail", via=OUT_NATAL[1:-1], at=list(OUT_NATAL[-1]))
    conj()

    # 6 ── 2–29 March 1498
    st.step("mozambique", "Mozambique: a Muslim sultan, a hostile crowd", "2–29 March 1498", """
        Da Gama spent 2 to 29 March 1498 near Mozambique Island, a port in the Arab-controlled trade of the
        East African coast. Fearing hostility to Christians, he passed himself off as a Muslim and was
        received by the sultan. His trade goods were too poor to make a fitting gift, the townspeople grew
        suspicious, and a hostile crowd forced the Portuguese to leave. Leaving the harbour, da Gama fired
        his cannon into the town.""",
        date=when(1498, 3, 2, end=(1498, 3, 29)), camera={"center": [38.0, -17.5], "zoom": 5.0},
        entities=portugal() + [ent("Mozambique Island", "Q331099", role="Swahili port, 2-29 Mar 1498")])
    st.state("mozambique", active=True)
    st.state("outward", line=_sea(OUT_COAST, OUT_GUINEA, OUT_ARC, OUT_CAPE, OUT_NATAL, OUT_MOZ))
    st.put("armada", move="sail", via=OUT_MOZ[1:-1], at=list(MOZ_SEA))
    conj()

    # 7 ── 7–13 April 1498
    st.step("mombasa", "Mombasa: piracy and a cold welcome", "7–13 April 1498", """
        Sailing north along what is now Kenya, the Portuguese looted Arab merchant ships, mostly
        unarmed trading vessels with no heavy guns. From 7 to 13 April 1498 they lay off Mombasa, the
        first known visit by Europeans, but the town received them with hostility and they soon left.
        The coast was a patchwork of rival port towns, and da Gama needed one that would help him
        rather than fight him.""",
        date=when(1498, 4, 7, end=(1498, 4, 13)), camera={"center": [41.0, -7.0], "zoom": 5.3},
        entities=portugal() + [ent("Mombasa", "Q225641", role="hostile Swahili port, 7-13 Apr 1498")])
    st.state("mombasa", active=True)
    st.state("outward", line=_sea(OUT_COAST, OUT_GUINEA, OUT_ARC, OUT_CAPE, OUT_NATAL, OUT_MOZ, OUT_SWAHILI[:-1]))
    st.put("armada", move="sail", via=OUT_SWAHILI[1:-2], at=list(MOMBASA_SEA))
    conj()

    # 8 ── 14–24 April 1498
    st.step("malindi", "Malindi and the pilot", "14–24 April 1498", """
        On 14 April the fleet came to Malindi, whose rulers were at odds with Mombasa and welcomed the
        strangers. There da Gama hired a Gujarati pilot who knew how to use the monsoon winds to reach
        Kozhikode on India's southwest coast. A now discredited tale names the pilot as the famed navigator Ibn Majid,
        but other contemporary accounts put him elsewhere, and at seventy-seven he was too old. The fleet left
        Malindi on 24 April 1498.""",
        date=when(1498, 4, 14, end=(1498, 4, 24)), camera={"center": [41.5, -3.5], "zoom": 6.0},
        entities=portugal() + [ent("Malindi", "Q271411", role="friendly port; the pilot joined here")])
    st.state("malindi", active=True)
    st.state("outward", line=_sea(OUT_COAST, OUT_GUINEA, OUT_ARC, OUT_CAPE, OUT_NATAL, OUT_MOZ, OUT_SWAHILI))
    st.put("armada", move="sail", via=[(40.1, -3.8)], at=list(MALINDI_SEA))
    conj()

    # 9 ── 24 April – 20 May 1498
    st.step("crossing", "Across the Indian Ocean on the monsoon", "24 April–20 May 1498", """
        With the pilot aboard and the summer monsoon at their backs, the Portuguese struck out across the
        Indian Ocean from Malindi. The crossing took only 23 days. On 20 May 1498 the fleet anchored at
        Kappadu, near Kozhikode, on the Malabar coast of present-day Kerala. It had accomplished what
        sailors had been trying to do for decades.""",
        date=when(1498, 4, 24, end=(1498, 5, 20)), camera={"center": [58.0, 6.0], "zoom": 3.9},
        entities=portugal() + [ent("Kozhikode", "Q28729", role="reached 20 May 1498")])
    st.state("kozhikode", active=True)
    st.state("outward", line=_sea(OUT_COAST, OUT_GUINEA, OUT_ARC, OUT_CAPE, OUT_NATAL, OUT_MOZ, OUT_SWAHILI, OUT_CROSSING))
    st.put("armada", move="sail", via=OUT_CROSSING[1:-1], at=list(KOZ_SEA))
    conj()

    # 10 ── 20 May – 29 August 1498
    st.step("calicut", "Calicut: poor gifts, no treaty", "20 May–29 August 1498", """
        The Zamorin of Kozhikode, then at his second capital of Ponnani, came back to receive the
        visitors, and a procession of at least 3,000 armed Nairs met da Gama. The meeting settled nothing.
        The gifts from Manuel I, cloth, hats, coral and sugar among them, struck the court as trivial,
        Muslim merchants painted the Portuguese as mere pirates, and the Zamorin demanded customs duty,
        preferably in gold. Refused leave to put a factor ashore, da Gama sailed off with a few Nairs and
        sixteen fishermen taken by force.""",
        date=when(1498, 5, 20, end=(1498, 8, 29)), camera={"center": [74.0, 12.0], "zoom": 5.8},
        entities=portugal() + [ent("Kingdom of Calicut", "Q130261957", role="ruled by the Zamorin", show=True),
                               ent("Zamorin of Calicut", "Q2122988", role="received da Gama, 1498")])
    st.put("armada", at=offset(KOZ_SEA, east=-8_000, north=6_000))

    # 11 ── 29 August – 3 October 1498
    st.step("anjediva", "Leaving Kozhikode, waiting at Anjediva", "29 August–3 October 1498", """
        Da Gama sailed from Kozhikode on 29 August 1498, eager to be home, and ignored local knowledge of
        the winds: the monsoon was still blowing toward the shore. The fleet crept north along the Indian
        coast and anchored at the island of Anjediva, which da Gama claimed for the Portuguese crown on
        24 September. It started across the ocean only on 3 October, with
        the winter monsoon not yet in place, and that choice would cost the expedition dear.""",
        date=when(1498, 8, 29, end=(1498, 10, 3)), camera={"center": [73.5, 13.0], "zoom": 6.0},
        entities=portugal() + [ent("Anjidiv Island", "Q3777329", role="anchorage until 3 Oct 1498")])
    st.state("anjediva", active=True)
    st.state("homeward", active=True, line=_sea(BACK_INDIA))
    st.put("armada", move="sail", via=BACK_INDIA[1:-1], at=list(ANJ_SEA))
    conj()

    # 12 ── 3 October 1498 – 2 January 1499
    st.step("scurvy-crossing", "More than ninety days against the wind", "3 October 1498–2 January 1499", """
        The westward crossing was a different voyage from the outward one. With the summer monsoon the
        fleet had made the passage in 23 days; now, sailing against the wind before the winter monsoon
        had set in, it took more than 90.
        Land appeared again only on 2 January 1499, when the ships passed Mogadishu, a large city under
        the influence of the Ajuran Empire, whose four- and five-storey houses, palaces and cylindrical
        minarets the expedition's anonymous diarist noted. The fleet did not stop.""",
        date=when(1498, 10, 3, end=(1499, 1, 2)), camera={"center": [60.0, 8.0], "zoom": 3.9},
        entities=portugal() + [ent("Mogadishu", "Q2449", role="passed 2 Jan 1499")])
    st.state("mogadishu", active=True)
    st.state("homeward", line=_sea(BACK_INDIA, BACK_CROSSING))
    st.put("armada", move="sail", via=BACK_CROSSING[1:-1], at=list(MOG_SEA))
    conj()

    # 13 ── 7 January 1499
    st.step("malindi-again", "Malindi again, and a ship scuttled", "7 January 1499", """
        The fleet reached Malindi on 7 January 1499 in a terrible state. About half the crew had died on
        the crossing and many survivors had scurvy. With too few men left to sail three ships, da Gama had
        the Sao Rafael, his brother Paulo's ship, scuttled off the East African coast and shared out the
        crew between the Sao Gabriel and the Berrio. The sultan allowed him to raise a stone pillar, and
        the Vasco da Gama Pillar is still known locally, the only one of his padroes said to survive.""",
        date=when(1499, 1, 7), camera={"center": [42.5, -2.0], "zoom": 6.0},
        entities=portugal() + [ent("Malindi", "Q271411", role="refuge; pillar raised here")])
    st.state("homeward", line=_sea(BACK_INDIA, BACK_CROSSING, BACK_SOMALI))
    st.put("armada", move="sail", via=BACK_SOMALI[1:-1], at=list(MALINDI_SEA), label="Armada: 2 ships")
    conj()
    st.note(offset(MALINDI_SEA, east=-5_000, north=-50_000), "Sao Rafael scuttled (site approximate)", "event")

    # 14 ── January–April 1499
    st.step("return-cape", "Back round the Cape", "January–April 1499", """
        After Malindi the passage was easier. By early March 1499 the two ships were at Mossel Bay again,
        and on 20 March they doubled the Cape of Good Hope in the opposite direction, reaching the west
        coast of Africa by 25 April. The diary of the expedition ends abruptly at about this point, so the
        rest of the homecoming is pieced together from other sources.""",
        date=when(1499, 1, 7, end=(1499, 4, 25)), camera={"center": [22.0, -22.0], "zoom": 3.8},
        entities=portugal() + [ent("Cape of Good Hope", "Q4092", role="doubled homeward, 20 Mar 1499"),
                               ent("Mossel Bay", "Q995615", role="reached by early March 1499")])
    st.state("homeward", line=_sea(BACK_INDIA, BACK_CROSSING, BACK_SOMALI, BACK_DOWN, BACK_MOZ_CAPE, BACK_ATLANTIC[:4]))
    st.put("armada", move="sail", via=BACK_DOWN[1:] + BACK_MOZ_CAPE[1:] + BACK_ATLANTIC[1:3], at=list(BACK_ATLANTIC[3]))
    conj()

    # 15 ── April–July 1499
    st.step("split-at-cape-verde", "The ships part at Cape Verde", "April–August 1499", """
        Pieced together from other accounts, the fleet seems to have reached Cape Verde, where the Berrio under
        Nicolau Coelho went ahead alone and reached Lisbon on 10 July 1499, bringing Manuel I the news at
        Sintra. Paulo da Gama had fallen gravely ill, and Vasco stayed with him on Santiago, giving the
        Sao Gabriel to his clerk Joao de Sa, who reached Lisbon in late July or early August. The two
        brothers took a Guinea caravel; Paulo died on the way and was buried at Angra, in the Azores.""",
        date=when(1499, 4, 25, end=(1499, 8)), camera={"center": [-18.0, 28.0], "zoom": 3.9},
        entities=portugal() + [ent("Santiago", "Q108448", role="where the fleet split"),
                               ent("Angra do Heroísmo", "Q193677", role="Paulo da Gama buried here")])
    st.state("angra", active=True)
    st.state("homeward", line=_sea(BACK_INDIA, BACK_CROSSING, BACK_SOMALI, BACK_DOWN, BACK_MOZ_CAPE, BACK_ATLANTIC, BACK_HOME))
    st.hide("armada")
    st.put("berrio", start=CV_SEA, move="sail", via=BACK_HOME[1:-1], at=offset(LISBON_SEA, east=-8_000, north=-6_000))
    conj()
    st.put("sao-gabriel", start=CV_SEA, move="sail", via=BACK_HOME[1:-1], at=offset(LISBON_SEA, east=-4_000, north=2_000))
    conj()
    st.put("gama-party", start=CV_SEA, move="sail", via=AZORES_LEG[1:-1], at=offset(ANGRA, east=-10_000, north=-8_000))
    conj()

    # 16 ── 29 August 1499 and after
    st.step("homecoming", "Da Gama home in Lisbon", "Late August or September 1499", """
        After lingering at Angra in mourning, da Gama took passage on an Azorean caravel. He reached
        Lisbon on 29 August 1499 by Barros's account, others give 8 or 18 September, and was welcomed as
        a hero with a procession and festivities. The cost was heavy: two of four ships
        and more than half the men were lost, and the main goal of a trade treaty with Kozhikode had
        failed. But the few spices brought home showed what a direct sea route could earn, and yearly
        Portuguese India fleets followed.""",
        date=when(1499, 8, 29, end=(1499, 9, 18)), camera={"center": [-12.0, 37.0], "zoom": 4.8},
        entities=portugal("home port") + [ent("Lisbon", "Q597", role="da Gama's arrival, 29 Aug (Barros) or Sep 1499"),
                                          ent("Portuguese India Armadas", "Q3286250", role="followed each year")])
    st.put("gama-party", move="sail", via=AZORES_HOME[1:-1], at=offset(LISBON_SEA, east=-2_000, north=-5_000),
           label="Vasco da Gama")
    conj()

    def port(fid: str, at, label: str, name: str | None = None, qid: str | None = None, kind: str = "port",
             side: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": kind, "label": label, "at": list(at), "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        if side:
            f["side"] = side
        return f

    def lane(fid: str, label: str, side: str, line: list, **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": "voyage", "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        port("lisbon", LISBON, "Lisbon", "Lisbon", "Q597", kind="city", side="portugal"),
        port("tenerife", TENERIFE, "Tenerife", kind="site", side="portugal"),
        port("santiago", SANTIAGO, "Santiago, Cape Verde", "Santiago", "Q108448", side="portugal"),
        port("st-helena-bay", ST_HELENA_BAY, "St Helena Bay (ashore 7 Nov 1497)", "St Helena Bay", "Q2656096", kind="site",
             side="portugal"),
        port("cape-good-hope", CAPE_GH, "Cape of Good Hope", "Cape of Good Hope", "Q4092", kind="site", side="portugal"),
        port("mossel-bay", MOSSEL_BAY, "Mossel Bay (Sao Bras)", "Mossel Bay", "Q995615", kind="site", side="portugal"),
        port("great-fish", GREAT_FISH, "Great Fish River", "Great Fish River", "Q1130009", kind="site", side="portugal"),
        port("natal", NATAL_COAST, "Natal coast (named near Christmas 1497)", kind="site", side="portugal", conjectural=True),
        port("mozambique", MOZAMBIQUE, "Mozambique Island", "Mozambique Island", "Q331099", side="swahili"),
        port("mombasa", MOMBASA, "Mombasa", "Mombasa", "Q225641", side="swahili"),
        port("malindi", MALINDI, "Malindi", "Malindi", "Q271411", side="swahili"),
        port("mogadishu", MOGADISHU, "Mogadishu", "Mogadishu", "Q2449", side="swahili"),
        port("kozhikode", KOZHIKODE, "Kozhikode (Calicut)", "Kozhikode", "Q28729", kind="city", side="calicut"),
        port("anjediva", ANJEDIVA, "Anjediva", "Anjidiv Island", "Q3777329", kind="site"),
        port("angra", ANGRA, "Angra, Azores", "Angra do Heroísmo", "Q193677", side="portugal"),
        lane("outward", "Outward voyage, 1497-98", "portugal", _sea(OUT_COAST[:2])),
        lane("homeward", "Homeward voyage, 1498-99", "portugal", _sea(BACK_INDIA)),
    ]


    return st.doc(
        schema=3,
        slug="voyage-of-vasco-da-gama",
        kind="exploration",
        entity={"name": "Vasco da Gama", "wikidata": "Q7328"},
        title="Vasco da Gama's voyage to India, 1497–1499",
        date_label="July 1497 – September 1499",
        year=1497,
        period={"start": {"year": 1497, "month": 7, "day": 8}, "end": {"year": 1499, "month": 9, "day": 30}},
        camera={"center": [20.0, 8.0], "zoom": 2.6},
        intro=(
            "In July 1497 Vasco da Gama sailed from Lisbon with four ships and about 170 men to find a sea road to India. "
            "Bartolomeu Dias had rounded the southern tip of Africa in 1488 and found the coast turning northeast; "
            "da Gama's task was to carry that finding across the Indian Ocean. He swung far out into the South Atlantic to catch "
            "the westerlies, spent more than three months out of sight of land, rounded the Cape, took a pilot at Malindi on the "
            "East African coast and crossed to Kozhikode in 23 days. The return was an ordeal: more than 90 days against the "
            "wind, scurvy, two ships and more than half the men lost. The round trip, to India and back, was longer than the "
            "equator."
        ),
        outcome=("Two of the four ships came home, the Berrio on 10 July 1499 and the Sao Gabriel in late July or early "
                 "August; da Gama himself reached Lisbon on 29 August by Barros's account, or in early September, having "
                 "opened a direct sea route to Asia round Africa."),
        uncertainty=(
            "The tracks between named capes, islands and coasts are reconstructions, and the arc through the South Atlantic "
            "is schematic. Placing the 4 November 1497 landfall at St Helena Bay, where da Gama's first landing in South "
            "Africa is recorded on 7 November, is a reconstruction. The site where the Sao Rafael was scuttled, off the East "
            "African coast, and the position of the Natal coast are approximate. The outward Indian Ocean crossing is given "
            "as 23 days; the departure from Malindi is dated 24 April and the arrival near Kozhikode 20 May 1498. Dias's "
            "rounding of the Cape is dated 1488, and in one account 1487. Accounts of Dias's turning point in 1488 differ: "
            "in one he explored as far as the Great Fish River and anchored there, in another his expedition reached its "
            "furthest point at Kwaaihoek, near the mouth of the Boesmans River, on 12 March 1488. The Vasco da Gama Pillar at Malindi is placed on the return "
            "visit of January 1499 in one account and on the first visit of 1498 in another. Da Gama's arrival at Lisbon is "
            "given as 29 August by Barros and as 8 or 18 September by other sources."
        ),
        legend=[
            {"swatch": "#1d4ed8", "label": "Portuguese fleet and route", "style": "line"},
            {"swatch": "#b45309", "label": "East African coast ports", "style": "dot"},
            {"swatch": "#047857", "label": "Calicut and Malabar coast", "style": "dot"},
        ],
        sources=[
            {"title": "Vasco da Gama — Wikipedia", "url": "https://en.wikipedia.org/wiki/Vasco_da_Gama", "kind": "web"},
            {"title": "Mossel Bay — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mossel_Bay", "kind": "web"},
            {"title": "Portuguese India Armadas — Wikipedia", "url": "https://en.wikipedia.org/wiki/Portuguese_India_Armadas", "kind": "web"},
            {"title": "St Helena Bay — Wikipedia", "url": "https://en.wikipedia.org/wiki/St_Helena_Bay", "kind": "web"},
            {"title": "Cape of Good Hope — Wikipedia", "url": "https://en.wikipedia.org/wiki/Cape_of_Good_Hope", "kind": "web"},
            {"title": "Bartolomeu Dias — Wikipedia", "url": "https://en.wikipedia.org/wiki/Bartolomeu_Dias", "kind": "web"},
            {"title": "Malindi — Wikipedia", "url": "https://en.wikipedia.org/wiki/Malindi", "kind": "web"},
            {"title": "Anjediva Island — Wikipedia", "url": "https://en.wikipedia.org/wiki/Anjediva_Island", "kind": "web"},
        ],
        sides=[
            {"id": "portugal", "name": "Portuguese armada", "color": "#1d4ed8", "polity": {"name": "Kingdom of Portugal", "wikidata": "Q45670"},
             "commanders": [{"name": "Vasco da Gama", "wikidata": "Q7328", "role": "captain-major"}],
             "strength": "4 ships, about 170 men", "losses": "2 ships, over half the men"},
            {"id": "swahili", "name": "East African coast ports", "color": "#b45309"},
            {"id": "calicut", "name": "Kingdom of Calicut", "color": "#047857", "polity": {"name": "Kingdom of Calicut", "wikidata": "Q130261957"}},
        ],
        units=[
            {"id": "armada", "side": "portugal", "kind": "fleet", "label": "Armada: 4 ships", "strength": "4 ships, about 170 men"},
            {"id": "berrio", "side": "portugal", "kind": "ship", "label": "Berrio (N. Coelho)"},
            {"id": "sao-gabriel", "side": "portugal", "kind": "ship", "label": "Sao Gabriel (J. de Sa)"},
            {"id": "gama-party", "side": "portugal", "kind": "expedition", "label": "Vasco and Paulo da Gama"},
        ],
        features=features,
    )
