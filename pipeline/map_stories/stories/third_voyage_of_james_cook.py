"""Third voyage of James Cook, 1776-1780 — map story builder (schema 3, exploration).
Sources: the Wikipedia article "Third voyage of James Cook", read through `brief` and `research`
(sections on the outward passage, Tonga, Tahiti, Christmas Island, Hawaii, the Northwest passage search,
the return to Hawaii and the homeward voyage).
Anchors: ports, bays and capes from OpenStreetMap/Wikidata points (places tool); Kealakekua Bay from its P625.
Reconstructed: every sea track (only landfalls and dates are in the sources), the ice limit of 1778 and the
site of Cook's death on the north shore of Kealakekua Bay."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

PLY = (-4.142, 50.371)
TEN = (-16.251, 28.467)
CAPETOWN = (18.417, -33.929)
PEI = (37.75, -46.9)
KERG = (69.5, -49.3)
TAS = (147.33, -43.35)
QCS = (174.273, -41.142)
MANGAIA = (-157.93, -21.93)
ATIU = (-158.12, -19.99)
LIFUKA = (-174.345, -19.799)
TUBUAI = (-149.45, -23.37)
TAHITI = (-149.50, -17.52)
MOOREA = (-149.85, -17.53)
HUAHINE = (-151.01, -16.73)
RAIATEA = (-151.448, -16.819)
BORABORA = (-151.74, -16.5)
KIRI = (-157.384, 1.872)
WAIMEA = (-159.672, 21.953)
NIIHAU = (-160.152, 21.892)
FOULW = (-124.076, 44.772)
NOOTKA = (-126.602, 49.587)
PWS = (-147.168, 60.615)
COOKINLET = (-151.4, 60.9)
UNIMAK = (-164.8, 54.4)
NEWENHAM = (-162.2, 58.65)
STMATT = (-172.7, 60.4)
CPW = (-168.092, 65.596)
LAWRENCE = (-171.0, 65.6)
ICE = (-163.0, 70.1)
UNALASKA = (-166.533, 53.874)
MAUI = (-156.3, 20.8)
KUMUKAHI = (-154.81, 19.52)
SOUTHPT = (-155.68, 18.91)
KEALAKEKUA = (-155.927, 19.477)
KAAWALOA = (-155.921, 19.478)
AWATSKA = (158.6, 52.95)
MACAO = (113.551, 22.176)
SUNDA = (105.2, -6.6)
SIMONS = (18.43, -34.19)
STROMNESS = (-3.299, 58.961)
NORE = (0.8, 51.48)

LEG_OUT1 = [PLY, (-8.5, 46.0), (-12.0, 38.0), TEN]
LEG_OUT2 = [TEN, (-24.0, 16.0), (-23.0, 0.0), (-28.0, -12.0), (-15.0, -28.0), (4.0, -34.0), CAPETOWN]
LEG_IND = [CAPETOWN, (28.0, -42.0), PEI, (55.0, -48.0), KERG, (110.0, -47.0), TAS, (160.0, -43.0), QCS]
LEG_COOK = [QCS, (178.0, -36.0), (-178.0, -33.0), (-166.0, -26.0), MANGAIA, ATIU]
LEG_TONGA = [ATIU, (-166.0, -19.5), LIFUKA]
LEG_TAH = [LIFUKA, (-165.0, -23.0), (-156.0, -24.5), TUBUAI, TAHITI]
LEG_SOC = [TAHITI, MOOREA, HUAHINE, RAIATEA, BORABORA]
LEG_XMAS = [BORABORA, (-153.0, -10.0), (-156.0, -3.0), KIRI]
LEG_HAW1 = [KIRI, (-157.0, 10.0), (-158.0, 16.0), WAIMEA, NIIHAU]
LEG_NW = [NIIHAU, (-150.0, 30.0), (-135.0, 38.0), FOULW, NOOTKA]
LEG_AK1 = [NOOTKA, (-131.0, 50.5), (-136.0, 57.0), (-142.0, 59.2), PWS, COOKINLET]
LEG_AK2 = [COOKINLET, (-152.4, 57.8), (-160.0, 55.5), UNIMAK, (-165.0, 56.5), NEWENHAM, STMATT, CPW, LAWRENCE]
LEG_ARC = [LAWRENCE, (-169.0, 66.5), (-167.0, 68.5), ICE]
LEG_UNA = [ICE, (-172.0, 68.0), (-168.5, 63.0), (-166.0, 58.0), UNALASKA]
LEG_HAW2 = [UNALASKA, (-162.0, 45.0), (-158.0, 30.0), MAUI]
LEG_HAW3 = [MAUI, (-155.0, 20.2), KUMUKAHI, SOUTHPT, (-155.95, 19.1), KEALAKEKUA]
LEG_KAM = [KEALAKEKUA, (-157.5, 21.0), WAIMEA, (-166.0, 28.0), (-176.0, 38.0), (176.0, 42.0), (166.0, 48.0), AWATSKA]
LEG_ARC2 = [AWATSKA, (163.0, 57.0), (172.0, 60.0), (179.5, 62.3), (-179.5, 63.8), (-175.0, 65.0), (-169.0, 66.5), (-167.0, 69.0)]
LEG_BACK = [(-167.0, 69.0), (-178.0, 64.5), (173.0, 61.0), (165.0, 56.0), AWATSKA]
LEG_ASIA = [AWATSKA, (153.0, 46.0), (142.0, 43.0), (128.0, 30.0), MACAO]
LEG_HOME1 = [MACAO, (108.0, 8.0), SUNDA, (60.0, -26.0), (30.0, -35.0), SIMONS]
LEG_HOME2 = [SIMONS, (8.0, -25.0), (-10.0, 0.0), (-18.0, 30.0), (-14.0, 46.0), (-10.5, 53.0), STROMNESS, (1.5, 56.0), NORE]

GB = ("Kingdom of Great Britain", "Q161885")
RU = ("Russian Empire", "Q34266")


def build() -> dict:
    st = Story()
    state_legs = []

    def go(*legs):
        pts = []
        for lg in legs:
            pts += list(lg) if not pts else list(lg)[1:]
        st.put("fleet", at=list(pts[-1]), move="sail", via=[list(p) for p in pts[1:-1]])
        conj(st)

    def route(*legs):
        state_legs.extend(legs)
        st.state("route", active=True, line=chain(*state_legs))

    cook = ent("James Cook", "Q7324", role="commander of the Resolution")
    clerke = ent("Charles Clerke", "Q1063966", role="commander of the Discovery")

    st.step("plymouth", "Out of Plymouth", "July 1776",
            """Cook, forty-seven and settled at Greenwich Hospital, took the Resolution out of Plymouth on 12 July 1776. The stated aim was to carry the Raiatean Omai home; the Admiralty's real aim was to look for a Northwest Passage from the Pacific side, with a £20,000 prize in prospect. The Discovery, under Charles Clerke, lagged behind: Clerke was in a debtors' prison until the end of July and followed in August. Both ships were meant to meet again at the Cape.""",
            date=when(1776, 7), camera={"center": [-5.0, 48.0], "zoom": 4.2},
            entities=[ent(*GB, role="sponsor of the voyage", show=True), cook, clerke,
                      ent("Omai", "Q457143", role="Raiatean carried home"), ent("Plymouth", "Q43382", role="port of departure")])
    st.state("plymouth", active=True)
    st.put("fleet", start=list(PLY), at=list(PLY))

    st.step("cape", "Tenerife and the Cape", "August to December 1776",
            """Cook called at Tenerife for fodder, leaving on 4 August, then ran south of the equator, west toward Brazil and east to Table Bay, which he reached on 17 October, twelve days faster than in 1772. He was well received at Cape Town. Clerke's Discovery arrived on 10 November after being blown off the coast for a week. The two ships sailed together from the Cape on 1 December.""",
            date=when(1776, 8, end=(1776, 12)), camera={"center": [0.0, 5.0], "zoom": 2.1},
            entities=[cook, clerke, ent("Cape Town", "Q5465", role="refit stop")])
    st.state("tenerife", active=True)
    st.state("capetown", active=True)
    route(LEG_OUT1, LEG_OUT2)
    go(LEG_OUT1, LEG_OUT2)

    st.step("indian", "Kerguelen and Tasmania", "December 1776 to February 1777",
            """From the Cape the ships ran east in strong westerlies. On 13 December they found and named the Prince Edward Islands, and twelve days later they reached Kerguelen, which Cook had missed on his second voyage. They watered and wooded in Van Diemen's Land (Tasmania) on 26 January 1777 and anchored in Queen Charlotte Sound, New Zealand, on 12 February. Cook refused to take revenge for the earlier Grass Cove killings.""",
            date=when(1776, 12, end=(1777, 2)), camera={"center": [105.0, -44.0], "zoom": 2.4},
            entities=[cook, clerke])
    st.state("queen-charlotte", active=True)
    route(LEG_IND)
    go(LEG_IND)

    st.step("cook-tonga", "Cook Islands and Tonga", "March to July 1777",
            """Leaving New Zealand at the end of February, the ships were slowed by head winds and short of water and fodder. In late March they sighted Mangaia, which reefs and a wary people put out of reach, then tried Atiu, again with little result. With supplies running down, Cook turned to Tonga, where the ships stayed eleven weeks from late April. Officers noted harsher floggings and punishments for theft there, and some discontent with the long stay.""",
            date=when(1777, 3, end=(1777, 7)), camera={"center": [-168.0, -22.0], "zoom": 3.2},
            entities=[cook, clerke])
    st.state("lifuka", active=True)
    route(LEG_COOK, LEG_TONGA)
    go(LEG_COOK, LEG_TONGA)

    st.step("society", "Tahiti and the Society Islands", "August to December 1777",
            """Four weeks from Tonga, Cook touched at Tubuai in the Austral group and reached Tahiti on 12 August 1777. Omai was received coldly by Tahitians more interested in his goods than in him. The ships moved on through the Society Islands, where Omai was settled on Huahine, and reached Raiatea on 3 November. There deserters were hunted down on Tupai. After a brief call at Borabora to recover a lost anchor, they sailed north.""",
            date=when(1777, 8, end=(1777, 12)), camera={"center": [-152.0, -18.0], "zoom": 5.0},
            entities=[cook, ent("Omai", "Q457143", role="returned home"), ent("Raiatea", "Q847008", role="Omai's home island")])
    st.state("tahiti", active=True)
    st.state("raiatea", active=True)
    route(LEG_TAH, LEG_SOC)
    go(LEG_TAH, LEG_SOC)

    st.step("christmas", "Christmas Island", "December 1777 to January 1778",
            """Cook had to be on the American coast near 65 degrees north by June, with easterly winds against a direct passage. He sailed north to find the westerlies, crossed the equator on the night of 22 December near 156 degrees 45 minutes west and sighted a large atoll on the 24th. They stayed until 2 January, taking some 300 turtles and observing an eclipse on 30 December. Cook left a sealed bottle claiming the island for Britain.""",
            date=when(1777, 12, end=(1778, 1)), camera={"center": [-156.0, -4.0], "zoom": 4.0},
            entities=[cook, clerke])
    st.state("kiritimati", active=True)
    route(LEG_XMAS)
    go(LEG_XMAS)

    st.step("hawaii1", "Landfall at Kauai", "January to February 1778",
            """Sailing north, the ships sighted an island on 18 January 1778, the first European contact with the Hawaiian archipelago. They anchored at Waimea Bay, Kauai, on the 19th, where islanders prostrated themselves before Cook, though a man was shot dead in an early confusion. Bad weather drove them to Niihau, where a shore party was stranded two nights. Water was scarce. Cook named the group the Sandwich Islands and left on 2 February, heading northeast.""",
            date=when(1778, 1, end=(1778, 2)), camera={"center": [-159.0, 22.0], "zoom": 5.4},
            entities=[cook, ent("Kauaʻi", "Q201026", role="first Hawaiian landfall"), ent("Hawaiian Islands", "Q192626", role="archipelago reached")])
    st.state("kauai", active=True)
    route(LEG_HAW1)
    go(LEG_HAW1)

    st.step("nootka", "The coast of New Albion and Nootka Sound", "March to April 1778",
            """Cook raised the Oregon coast on 7 March 1778 and named Cape Foulweather for the weather. Gales drove him south and he passed the opening of Juan de Fuca Strait at night, dismissing it. On 29 March he found shelter at Nootka Sound on Vancouver Island, where he repaired the ships and traded with the local people until 26 April. A five-day hurricane then sprang a leak in the Resolution and took the ships out of sight of land.""",
            date=when(1778, 3, end=(1778, 4)), camera={"center": [-130.0, 46.5], "zoom": 4.4},
            entities=[cook, ent("George Vancouver", "Q205485", role="young midshipman on the Discovery"), ent("William Bligh", "Q294147", role="master of the Resolution")])
    st.state("nootka", active=True)
    route(LEG_NW)
    go(LEG_NW)

    st.step("alaska", "Prince William Sound and Cook Inlet", "May to June 1778",
            """Cook regained the coast in early May and spent ten days feeling north through islands and channels. Against his orders, which forbade exploring inlets before 65 degrees north, he put into the Gulf of Alaska at 61 degrees north on a hopeful bay and on 20 May decided to repair the leak there. He judged it no passage and named it Prince William Sound. In late May the ships entered another inlet, now Cook Inlet, where Gore's optimism kept the search going for about two weeks before a dead end.""",
            date=when(1778, 5, end=(1778, 6)), camera={"center": [-148.0, 59.0], "zoom": 5.0},
            entities=[cook, ent("John Gore", "Q1700246", role="first lieutenant, urged the inlet search"),
                      ent("Northwest Passage", "Q81136", role="the goal")])
    st.state("pws", active=True)
    st.state("cookinlet", active=True)
    route(LEG_AK1)
    go(LEG_AK1)

    st.step("alaska-peninsula", "Along the Alaska Peninsula", "June to August 1778",
            """The coast led south-west, away from the Arctic, through fog and shoals. In the fog Cook missed a ten-mile-wide opening off Unimak Island that would have given access to the Bering Sea, and on another day sailed at speed in near-zero visibility and nearly grounded. On 16 July a landing party claimed Cape Newenham. The surgeon William Anderson died on 3 August. On 9 August the fog lifted at Cape Prince of Wales and open water lay ahead.""",
            date=when(1778, 6, end=(1778, 8)), camera={"center": [-160.0, 58.0], "zoom": 3.4},
            entities=[cook, ent("William Anderson", "Q3568393", role="surgeon, died 3 August"),
                      ent("Aleutian Islands", "Q119285", role="chain Cook passed")])
    st.state("cpw", active=True)
    route(LEG_AK2)
    go(LEG_AK2)

    st.step("arctic", "Through the Bering Strait to the ice", "August 1778",
            """Cook anchored in Lawrence Bay on the Chukchi Peninsula to trade, then on 11 August crossed the Bering Strait into the Arctic Ocean. On 17 August, at about 70 degrees north, a wall of pack ice stopped the ships. The crew hunted walrus, whose meat they found foul, and a standoff followed over eating it. Cook pushed north and west along the ice edge for days before admitting the sea could not be passed that year and turning south to regroup.""",
            date=when(1778, 8), camera={"center": [-168.0, 67.5], "zoom": 5.0},
            entities=[cook, ent(*RU, role="Siberian shore", show=True)])
    st.state("ice", active=True)
    st.state("lawrence", active=True)
    route(LEG_ARC)
    go(LEG_ARC)

    st.step("unalaska", "Unalaska and the turn to Hawaii", "October to November 1778",
            """Cook withdrew to Unalaska, where he spent time in late October, marking his fiftieth birthday on the 27th. He corrected Russian maps, met Russian traders and gave them a letter for the Admiralty, saying he doubted a passage could be found in the open sea. Rather than winter in Kamchatka, he chose to survey the Sandwich Islands properly, believing it a better use of the months. The ships sailed south, and on 26 November sighted Maui.""",
            date=when(1778, 10, end=(1778, 11)), camera={"center": [-160.0, 38.0], "zoom": 3.2},
            entities=[cook, ent(*RU, role="traders at Unalaska", show=True)])
    st.state("unalaska", active=True)
    route(LEG_UNA, LEG_HAW2)
    go(LEG_UNA, LEG_HAW2)

    st.step("round-hawaii", "Round the island of Hawaii", "December 1778 to January 1779",
            """Cook sighted the island of Hawaii on 27 November and spent seven weeks beating around it clockwise. A sweet cane drink issued in place of grog nearly caused a mutiny in December before Gore and James King helped change his mind. Off Cape Kumukahi the Resolution was parted from the Discovery for the first time, until 6 January. On 17 January 1779 both ships entered Kealakekua Bay, in the season of the Makahiki festival, and were welcomed warmly.""",
            date=when(1778, 11, end=(1779, 1)), camera={"center": [-155.3, 19.9], "zoom": 6.4},
            entities=[cook, ent("James King", "Q3161205", role="lieutenant"), ent("Kealakekua Bay", "Q2879655", role="harbour")])
    st.state("kealakekua", active=True)
    route(LEG_HAW3)
    go(LEG_HAW3)

    st.step("death", "Death at Kealakekua Bay", "14 February 1779",
            """After a month the ships sailed, but a broken foremast brought them back on the 11th to a cooler welcome. Thefts grew. When the Discovery's cutter was taken, Cook went ashore on the 14th at Kaawaloa to take the king, Terreeoboo, hostage. A crowd gathered, a chief was killed at the blockade across the bay, and a scuffle broke out. Cook was clubbed and stabbed to death at the water's edge, with several marines. The Hawaiians lost at least seventeen people. His remains were returned and buried at sea on 21 February.""",
            date=when(1779, 2, end=(1779, 2)), camera={"center": [-155.93, 19.48], "zoom": 8.0},
            entities=[cook, ent("Molesworth Phillips", "Q21786411", role="marine officer with Cook"),
                      ent("Kealakekua Bay", "Q2879655", role="place of his death")])
    st.state("cookdeath", active=True)

    st.step("kamchatka", "Clerke takes command: Kamchatka", "February to May 1779",
            """Clerke, already ill, took command of the Resolution, Gore the Discovery and King became first lieutenant. The ships left Kealakekua on 22 February and called at Kauai, where King faced extortion and a stolen sword. They quit the islands on 16 March, steering north-west across the Pacific. The Resolution leaked badly, and on 29 April they reached Awatska Bay in Kamchatka, where a cautious Russian governor, Major Behm, finally supplied them.""",
            date=when(1779, 2, end=(1779, 5)), camera={"center": [-178.0, 40.0], "zoom": 2.6},
            entities=[clerke, ent("James King", "Q3161205", role="first lieutenant"), ent(*RU, role="host at Kamchatka", show=True)])
    st.state("petropavlovsk", active=True)
    route(LEG_KAM)
    go(LEG_KAM)

    st.step("second-arctic", "A second try and Clerke's death", "June to August 1779",
            """Clerke sailed from Awatska on 13 June 1779 to try the ice again, working north along the Asian coast through fog, ice and a volcanic ash fall. On 13 July they crossed to the American side but made no more progress than the year before. Clerke, his health failing, turned back on 27 July. He gave up command to King on 10 August and died on 22 August, just short of harbour. He was buried on 29 August with the Russian garrison present.""",
            date=when(1779, 6, end=(1779, 8)), camera={"center": [180.0, 58.0], "zoom": 2.6},
            entities=[clerke, ent("John Gore", "Q1700246", role="took the Resolution"), ent("James King", "Q3161205", role="took the Discovery")])
    route(LEG_ARC2, LEG_BACK)
    go(LEG_ARC2, LEG_BACK)

    st.step("homeward", "Macao, the Cape and home", "October 1779 to October 1780",
            """The ships left Awatska on 9 October 1779. The officers had agreed that no more exploring could be done in such poor condition. They passed the Kurils and saw northern Japan without contact, then reached Macao on 1 December, where the crews sold sea-otter furs and learned that war had broken out with France. They sailed on 13 January 1780 by Sunda Strait and Simon's Bay, then north past Ireland to Stromness in Orkney, and reached the Nore on 4 October 1780, absent for over four years.""",
            date=when(1779, 10, end=(1780, 10)), camera={"center": [60.0, 10.0], "zoom": 1.9},
            entities=[ent("James King", "Q3161205", role="carried the news to the Admiralty"), ent(*GB, role="home port", show=True)])
    st.state("macao", active=True)
    st.state("stromness", active=True)
    route(LEG_ASIA, LEG_HOME1, LEG_HOME2)
    go(LEG_ASIA, LEG_HOME1, LEG_HOME2)

    features = [
        city("plymouth", PLY, "Plymouth", name="Plymouth", qid="Q43382", kind="port"),
        city("tenerife", TEN, "Tenerife", name="Santa Cruz de Tenerife", kind="port"),
        city("capetown", CAPETOWN, "Cape Town", name="Cape Town", qid="Q5465", kind="port"),
        city("queen-charlotte", QCS, "Queen Charlotte Sound", name="Queen Charlotte Sound", kind="port"),
        city("lifuka", LIFUKA, "Lifuka, Tonga", name="Lifuka", kind="port"),
        city("tahiti", TAHITI, "Tahiti", name="Tahiti", kind="port"),
        city("raiatea", RAIATEA, "Raiatea", name="Raiatea", qid="Q847008", kind="port"),
        city("kiritimati", KIRI, "Christmas Island", name="Kiritimati", kind="site"),
        city("kauai", WAIMEA, "Waimea Bay, Kauai", name="Kauaʻi", qid="Q201026", kind="port"),
        city("nootka", NOOTKA, "Nootka Sound", name="Nootka Sound", kind="port"),
        city("pws", PWS, "Prince William Sound", name="Prince William Sound", kind="site"),
        city("cookinlet", COOKINLET, "Cook Inlet", name="Cook Inlet", kind="site"),
        city("cpw", CPW, "Cape Prince of Wales", name="Cape Prince of Wales", kind="site"),
        city("lawrence", LAWRENCE, "Lawrence Bay", name="Lawrence Bay", kind="site"),
        city("unalaska", UNALASKA, "Unalaska", name="Unalaska", kind="port"),
        city("kealakekua", KEALAKEKUA, "Kealakekua Bay", name="Kealakekua Bay", qid="Q2879655", kind="port"),
        city("petropavlovsk", AWATSKA, "Awatska Bay (Petropavlovsk)", name="Petropavlovsk-Kamchatsky", kind="port"),
        city("macao", MACAO, "Macao", name="Macau", kind="port"),
        city("stromness", STROMNESS, "Stromness", name="Stromness", kind="port"),
        site("cookdeath", KAAWALOA, "Where Cook was killed, 14 February 1779", "Death of James Cook", None, conjectural=True),
        region("ice", "front", "Pack ice, August 1778", hull((-170.0, 69.0), (-162.0, 70.6), (-160.0, 70.0), (-166.0, 69.2), km=40), side="gb"),
        march("route", "Resolution and Discovery, 1776-80", sea_chain(LEG_OUT1, LEG_OUT2, LEG_IND, LEG_COOK, LEG_TONGA, LEG_TAH, LEG_SOC, LEG_XMAS, LEG_HAW1, LEG_NW, LEG_AK1, LEG_AK2, LEG_ARC, LEG_UNA, LEG_HAW2, LEG_HAW3, LEG_KAM, LEG_ARC2, LEG_BACK, LEG_ASIA, LEG_HOME1, LEG_HOME2), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="third-voyage-of-james-cook", kind="exploration",
        entity={"name": "Third voyage of James Cook", "wikidata": "Q2750283"},
        title="Third voyage of James Cook, 1776-1780", date_label="1776–1780", year=1776,
        period={"start": {"year": 1776, "month": 7}, "end": {"year": 1780, "month": 10}},
        camera={"center": [-150.0, 25.0], "zoom": 1.6},
        intro="""On 12 July 1776 James Cook left Plymouth in HMS Resolution, with Charles Clerke following in the Discovery, on his last voyage. The public purpose was to take the Raiatean Omai home. The Admiralty's purpose was to find a Northwest Passage from the Pacific side. The ships crossed the Indian Ocean and the South Pacific, reached Hawaii in January 1778, charted the coast from Oregon to the Bering Strait and were stopped by ice at 70 degrees north. Cook returned to Hawaii for the winter and was killed at Kealakekua Bay on 14 February 1779. Clerke died that August, and the ships reached England in October 1780.""",
        outcome="No passage was found and Cook died at Kealakekua Bay, but the voyage charted the North Pacific coast, the Hawaiian Islands and the Bering Strait; the ships sailed home under Gore and King.",
        uncertainty="Every sea track is reconstructed from landfalls and dates in the narrative, not from logs, and is marked conjectural: the Atlantic legs, the Indian Ocean run, the passage between Tonga and the Society Islands, the Gulf of Alaska and Alaska Peninsula legs, the track to Kamchatka across the date line, the second Arctic try and the return from Macao. The pack-ice front of August 1778 and the spot of Cook's death at Kaawaloa are approximate. Accounts of his final hours differ, and the sources disagree on who was to blame. Dates are those of the Wikipedia account.",
        legend=[{"swatch": "#1d4ed8", "label": "Route of the ships (reconstructed)", "style": "line"},
                {"swatch": "#93c5fd", "label": "Pack ice edge, 1778", "style": "fill"}],
        sources=[{"title": "Third voyage of James Cook — Wikipedia", "url": "https://en.wikipedia.org/wiki/Third_voyage_of_James_Cook", "kind": "web"}],
        sides=[{"id": "gb", "name": "Britain", "color": "#1d4ed8", "polity": {"name": GB[0], "wikidata": GB[1]}}],
        units=[{"id": "fleet", "side": "gb", "kind": "fleet", "label": "Resolution and Discovery"}],
        features=features,
    )
