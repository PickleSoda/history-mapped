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
PEI = (37.8, -46.75)
KERG = (69.3, -48.35)
TAS = (147.37, -43.36)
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
UNIMAK = (-164.6, 54.2)
NEWENHAM = (-162.4, 58.45)
STMATT = (-171.9, 60.5)
CPW = (-168.092, 65.596)
LAWRENCE = (-171.0, 65.6)
ICE = (-163.0, 70.1)
UNALASKA = (-166.533, 53.874)
MAUI = (-156.25, 21.1)
KUMUKAHI = (-154.76, 19.52)
SOUTHPT = (-155.68, 18.86)
KEALAKEKUA = (-155.927, 19.477)
KAAWALOA = (-155.921, 19.478)
AWATSKA = (158.6, 52.95)
MACAO = (113.551, 22.176)
SUNDA = (105.6, -6.2)
SIMONS = (18.43, -34.19)
STROMNESS = (-3.299, 58.961)
NORE = (0.8, 51.48)
CPW_SEA = (-168.45, 65.5)
STRAIT = (-169.35, 65.95)

LEG_OUT1 = [PLY, (-8.5, 46.0), (-12.0, 38.0), TEN]
LEG_OUT2 = [TEN, (-16.15, 28.35), (-16.3, 27.85), (-22.3, 16.1), (-23.0, 0.0), (-28.0, -12.0), (-15.0, -28.0), (4.0, -34.0), CAPETOWN]
LEG_IND = [CAPETOWN, (18.33, -33.87), (18.15, -34.05), (18.45, -34.6), (28.0, -42.0), PEI, (55.0, -48.0), KERG, (110.0, -47.0),
           (146.5, -44.0), (147.5, -43.6), TAS, (148.2, -43.45), (160.0, -42.0), (171.8, -40.2), (174.25, -40.55), (174.42, -41.03), QCS]
LEG_COOK = [QCS, (174.42, -41.03), (174.6, -41.45), (175.5, -41.85), (178.9, -39.6), (179.5, -37.4), (-178.0, -33.0), (-166.0, -26.0), MANGAIA, ATIU]
LEG_TONGA = [ATIU, (-166.0, -19.5), LIFUKA]
LEG_TAH = [LIFUKA, (-165.0, -23.0), (-156.0, -24.5), TUBUAI, TAHITI]
LEG_SOC = [TAHITI, MOOREA, HUAHINE, RAIATEA, BORABORA]
LEG_XMAS = [BORABORA, (-153.0, -10.0), (-156.0, -3.0), KIRI]
LEG_HAW1 = [KIRI, (-157.0, 10.0), (-158.0, 16.0), WAIMEA, NIIHAU]
LEG_NW = [NIIHAU, (-150.0, 30.0), (-135.0, 38.0), FOULW, NOOTKA]
LEG_AK1 = [NOOTKA, (-131.0, 50.5), (-134.0, 52.8), (-136.3, 57.0), (-142.0, 59.2), (-145.5, 59.6), (-146.75, 60.15), (-146.85, 60.4), PWS,
           (-146.85, 60.4), (-146.75, 60.15), (-147.8, 59.6), (-150.0, 59.25), (-151.3, 58.95), (-152.0, 59.0), (-152.15, 59.6), COOKINLET]
LEG_AK2 = [COOKINLET, (-152.15, 59.6), (-152.0, 59.0), (-151.5, 58.3), (-151.9, 57.2), (-153.6, 56.3), (-158.5, 54.6), (-163.0, 54.1),
           UNIMAK, (-166.15, 53.9), (-166.2, 54.15), (-163.5, 57.5), NEWENHAM, STMATT, (-168.3, 63.0), (-168.6, 64.3), CPW_SEA]
LEG_ARC = [CPW_SEA, (-170.3, 65.5), LAWRENCE, (-170.3, 65.5), STRAIT, (-168.9, 66.6), (-167.0, 68.5), ICE]
LEG_UNA = [ICE, (-175.0, 68.3), (-172.0, 67.3), (-169.5, 66.45), STRAIT, (-169.9, 65.3), (-168.6, 64.3), (-168.3, 63.0), (-168.8, 60.0),
           (-166.55, 54.1), UNALASKA]
LEG_HAW2 = [UNALASKA, (-166.55, 54.1), (-166.15, 54.02), (-165.95, 53.8), (-162.0, 45.0), (-158.0, 30.0), MAUI]
LEG_HAW3 = [MAUI, (-155.0, 20.2), KUMUKAHI, (-155.0, 19.15), SOUTHPT, (-155.95, 19.1), KEALAKEKUA]
LEG_KAM = [KEALAKEKUA, (-157.5, 21.0), WAIMEA, (-159.95, 21.85), (-166.0, 28.0), (-176.0, 38.0), (176.0, 42.0), (166.0, 48.0), AWATSKA]
KAM_OUT = [AWATSKA, (158.9, 52.8), (160.6, 52.9), (161.6, 54.0), (164.5, 56.0), (166.0, 58.3), (172.5, 59.8), (179.4, 62.0), (-178.5, 63.0),
           (-172.6, 63.95), (-169.9, 65.3), STRAIT]
LEG_ARC2 = KAM_OUT + [(-169.5, 66.45), (-171.5, 67.5), (-166.8, 69.2)]
LEG_BACK = [(-166.8, 69.2), (-174.0, 68.4), (-171.8, 67.3), (-169.5, 66.45)] + KAM_OUT[::-1]
LEG_ASIA = [AWATSKA, (158.9, 52.8), (159.5, 52.0), (157.5, 50.2), (153.0, 46.0), (146.5, 42.0), (143.0, 40.0), (141.8, 35.5), (137.0, 31.5), (124.0, 22.5), (121.0, 21.3),
            (116.0, 21.5), MACAO]
LEG_HOME1 = [MACAO, (108.0, 8.0), (107.2, -2.8), (106.3, -5.3), (105.95, -5.85), SUNDA, (104.5, -7.5), (60.0, -26.0), (30.0, -35.0), (20.0, -35.1),
             (18.7, -34.45), SIMONS]
LEG_HOME2 = [SIMONS, (18.6, -34.3), (18.55, -34.55), (8.0, -25.0), (-10.0, 0.0), (-20.0, 8.0), (-21.5, 20.0), (-18.5, 31.0), (-14.0, 46.0), (-11.0, 53.5), (-10.5, 55.8),
             (-6.5, 59.3), (-3.45, 58.94), STROMNESS, (-3.45, 58.94), (-3.3, 59.4), (-2.0, 59.6), (1.5, 56.0), (2.3, 53.0), (1.9, 51.8), NORE]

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
            """Cook, restless as a captain of Greenwich Hospital, took the Resolution out of Plymouth on 12 July 1776. The stated aim was to carry the Raiatean Omai home; the Admiralty's real aim was to look for a Northwest Passage from the Pacific side, with a £20,000 prize in prospect. The Discovery, under Charles Clerke, lagged behind: Clerke was held in a debtors' prison over his brother's debts until the end of July, then hurried to Plymouth to follow. The two ships would meet again at the Cape.""",
            date=when(1776, 7), camera={"center": [-5.0, 48.0], "zoom": 4.2},
            entities=[ent(*GB, role="sponsor of the voyage", show=True), cook, clerke,
                      ent("Omai", "Q457143", role="Raiatean carried home"), ent("Plymouth", "Q43382", role="port of departure")])
    st.state("plymouth", active=True)
    st.put("fleet", start=list(PLY), at=list(PLY))

    st.step("cape", "Tenerife and the Cape", "August to December 1776",
            """Cook called at Tenerife for fodder, leaving on 4 August, then ran south of the equator, west toward Brazil and east to the Cape, which he reached on 17 October, twelve days sooner than on his previous voyage; he anchored in Table Bay the next day. He was well received at Cape Town. Clerke's Discovery arrived on 10 November after being blown off course near the port for a week. The two ships sailed together from the Cape on 1 December.""",
            date=when(1776, 8, end=(1776, 12)), camera={"center": [0.0, 5.0], "zoom": 2.1},
            entities=[cook, clerke, ent("Cape Town", "Q5465", role="refit stop")])
    st.state("tenerife", active=True)
    st.state("capetown", active=True)
    route(LEG_OUT1, LEG_OUT2)
    go(LEG_OUT1, LEG_OUT2)

    st.step("indian", "Kerguelen and Tasmania", "December 1776 to February 1777",
            """From the Cape the ships ran east in strong westerlies. On 13 December they found and named the Prince Edward Islands, and twelve days later they reached Kerguelen, which Cook had missed on his second voyage. They watered and wooded in Van Diemen's Land (Tasmania) on 26 January 1777 and anchored in Queen Charlotte Sound, New Zealand, on 12 February. Cook refused to take revenge for the earlier Grass Cove attack.""",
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
            """The passage from Tonga took four weeks. In early August 1777 Cook discovered Tubuai in the Austral group but did not land, and he reached Tahiti on the 12th. Omai was welcomed by his sister, but his countrymen were more interested in his goods than in him. The ships moved on through the Society Islands, where Omai was settled on Huahine, and reached Raiatea on 3 November. There deserters were hunted down on Tupai. After a brief call at Borabora to recover a lost anchor, they sailed north.""",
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
            """Sailing north, the ships sighted an island on 18 January 1778, the first recorded European contact with the Hawaiian archipelago. They approached Kauai on the 19th and anchored in Waimea Bay, where islanders prostrated themselves before Cook, though a man had been shot dead in a confused encounter while a boat party scouted for water. Bad weather drove them to Niihau, where a shore party was stranded two nights. Water was scarce. Cook named the group the Sandwich Islands and left on 2 February, heading northeast.""",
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
            """Cook regained the coast in early May and spent ten days feeling north through islands and channels. Against his orders, which forbade exploring inlets before 65 degrees north, he put into the Gulf of Alaska at 61 degrees north on a hopeful bay and on 20 May decided to repair the leak there. He judged it no passage and named it Prince William Sound. In late May Gore's optimism swayed him into another inlet, now Cook Inlet, where a futile search cost sixteen days; no passage existed there.""",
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
            """Cook anchored in Lawrence Bay on the Chukchi Peninsula to trade with the Chukchi, and two days later crossed the Bering Strait into the Arctic Ocean. On 17 August, at about 70 degrees north, a wall of pack ice stopped the ships. The crew hunted walrus, whose meat they found foul, and a standoff followed over eating it. Cook pushed north and west along the ice edge for days before admitting the sea could not be passed that year and turning south to regroup.""",
            date=when(1778, 8), camera={"center": [-168.0, 67.5], "zoom": 5.0},
            entities=[cook, ent("Chukchi people", "Q106991", role="traders at Lawrence Bay")])
    st.state("ice", active=True)
    st.state("lawrence", active=True)
    route(LEG_ARC)
    go(LEG_ARC)

    st.step("unalaska", "Unalaska and the turn to Hawaii", "October to November 1778",
            """Cook withdrew to Unalaska. There he corrected Russian maps, took on supplies, met the islanders and Russian officials, and gave the Russians a letter for the Admiralty, saying he doubted a passage could be found in the open sea. Rather than winter in Kamchatka, he chose to survey the Sandwich Islands properly, believing it a better use of the months. He marked his fiftieth birthday quietly at sea near Unalaska on 27 October, and on 26 November the ships sighted Maui.""",
            date=when(1778, 10, end=(1778, 11)), camera={"center": [-160.0, 38.0], "zoom": 3.2},
            entities=[cook, ent(*RU, role="officials at Unalaska", show=True)])
    st.state("unalaska", active=True)
    route(LEG_UNA, LEG_HAW2)
    go(LEG_UNA, LEG_HAW2)

    st.step("round-hawaii", "Round the island of Hawaii", "December 1778 to January 1779",
            """A day after Maui, Cook saw the island of Hawaii for the first time, and the ships spent seven weeks in the eastern islands, surveying and trading as they worked clockwise round Hawaii. A sweet sugar-cane drink issued in place of grog nearly caused a mutiny in December, until the intervention of Gore and James King seemed to change his mind. Off Cape Kumukahi the Resolution was parted from the Discovery for the first time, until 6 January. On 17 January 1779 both ships entered Kealakekua Bay, in the season of the Makahiki festival, and were welcomed warmly.""",
            date=when(1778, 11, end=(1779, 1)), camera={"center": [-155.3, 19.9], "zoom": 6.4},
            entities=[cook, ent("James King", "Q3161205", role="lieutenant"), ent("Kealakekua Bay", "Q2879655", role="harbour")])
    st.state("kealakekua", active=True)
    route(LEG_HAW3)
    go(LEG_HAW3)

    st.step("death", "Death at Kealakekua Bay", "14 February 1779",
            """After a month the ships sailed, but the Resolution's foremast broke and they returned to the bay to a cooler welcome. Thefts grew. When the Discovery's cutter was taken, Cook went ashore at Kaawaloa on the 14th with Lieutenant Phillips and nine marines to take the king, Kalaniʻōpuʻu (Terreeoboo), hostage. A crowd gathered, and news that a chief had been killed at the blockade across the bay turned it to anger. As the crowd pressed on Cook's party at the water's edge, Cook shot a man dead and the marines fired, but Lieutenant Williamson misread Cook's signal and pulled the boats back. Cook was clubbed and stabbed to death, with several marines. The Hawaiians lost at least seventeen people. Some of Cook's remains were returned and were buried at sea on 21 February.""",
            date=when(1779, 2, end=(1779, 2)), camera={"center": [-155.93, 19.48], "zoom": 8.0},
            entities=[cook, ent("Molesworth Phillips", "Q21786411", role="marine officer with Cook"),
                      ent("Kalaniʻōpuʻu", "Q13605720", role="king Cook tried to take hostage"),
                      ent("Kealakekua Bay", "Q2879655", role="place of his death")])
    st.state("cookdeath", active=True)

    st.step("kamchatka", "Clerke takes command: Kamchatka", "February to May 1779",
            """Clerke, already ill, took command of the expedition and the Resolution, Gore took the Discovery and King became first lieutenant of the Resolution. The ships left Kealakekua Bay in late February and called at Kauai, where King faced extortion and a stolen sword. They then left the islands, steering north-west across the Pacific. The Resolution leaked badly. On 29 April they entered Awatska Bay in Kamchatka, where they were received cautiously until a party travelled by boat and sledge to Bolcheretsk, where the governor, Major Behm, welcomed them and supplied the ships.""",
            date=when(1779, 2, end=(1779, 5)), camera={"center": [-178.0, 40.0], "zoom": 2.6},
            entities=[ent("Charles Clerke", "Q1063966", role="commander after Cook's death"), ent("James King", "Q3161205", role="first lieutenant"),
                      ent(*RU, role="host at Kamchatka", show=True)])
    st.state("petropavlovsk", active=True)
    route(LEG_KAM)
    go(LEG_KAM)

    st.step("second-arctic", "A second try and Clerke's death", "June to August 1779",
            """Clerke sailed from Awatska on 13 June 1779 to try the ice again, working north along the Asian coast through fog, ice and a volcanic ash fall. On 13 July they crossed to the American side but, blocked by ice, made little progress beyond the previous year's latitude, and the Asian side was no better. Clerke, his health failing, turned back for Awatska on 27 July. By 10 August he had handed command to King, and he died of tuberculosis on 22 August, just short of harbour. He was buried on 29 August with honours from both crews and the Russian garrison.""",
            date=when(1779, 6, end=(1779, 8)), camera={"center": [180.0, 58.0], "zoom": 2.6},
            entities=[ent("Charles Clerke", "Q1063966", role="commander until his death"), ent("John Gore", "Q1700246", role="took the Resolution"), ent("James King", "Q3161205", role="took the Discovery")])
    route(LEG_ARC2, LEG_BACK)
    go(LEG_ARC2, LEG_BACK)

    st.step("homeward", "Macao, the Cape and home", "October 1779 to October 1780",
            """The ships left Awatska on 9 October 1779; the officers had agreed that, with the ships in poor condition and short of stores, they should attempt no more exploration and go home. They passed the Kurils and saw northern Japan without contact, then reached Macao on 1 December, where the crews sold furs and learned of war between Britain and France. They sailed on 13 January 1780 by Sunda Strait and Simon's Bay, then north past Ireland to Stromness, and reached the Nore on 4 October 1780, absent for over four years.""",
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
        city("lifuka", LIFUKA, "Tonga (Friendly Islands)", name="Lifuka", kind="port"),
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
        region("ice", "front", "Pack ice, August 1778", hull((-170.0, 69.4), (-162.3, 70.75), (-160.8, 71.0), (-166.0, 69.9), km=40), side="gb"),
        march("route", "Resolution and Discovery, 1776-80", sea_chain(LEG_OUT1, LEG_OUT2, LEG_IND, LEG_COOK, LEG_TONGA, LEG_TAH, LEG_SOC, LEG_XMAS, LEG_HAW1, LEG_NW, LEG_AK1, LEG_AK2, LEG_ARC, LEG_UNA, LEG_HAW2, LEG_HAW3, LEG_KAM, LEG_ARC2, LEG_BACK, LEG_ASIA, LEG_HOME1, LEG_HOME2), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="third-voyage-of-james-cook", kind="exploration",
        entity={"name": "Third voyage of James Cook", "wikidata": "Q2750283"},
        title="Third voyage of James Cook, 1776-1780", date_label="1776–1780", year=1776,
        period={"start": {"year": 1776, "month": 7}, "end": {"year": 1780, "month": 10}},
        camera={"center": [-150.0, 25.0], "zoom": 1.6},
        intro="""On 12 July 1776 James Cook left Plymouth in HMS Resolution, with Charles Clerke following in the Discovery, on his last voyage. The public purpose was to take the Raiatean Omai home. The Admiralty's purpose was to find a Northwest Passage from the Pacific side. The ships crossed the Indian Ocean and the South Pacific, reached Hawaii in January 1778, charted the coast from Oregon to the Bering Strait and were stopped by ice at about 70 degrees north. Cook returned to Hawaii for the winter and was killed at Kealakekua Bay on 14 February 1779. Clerke died that August, and the ships reached England in October 1780.""",
        outcome="No passage was found and Cook died at Kealakekua Bay, but the voyage charted most of the north-west coast of North America for the first time and brought the Hawaiian Islands to European knowledge; the ships sailed home under Gore and King.",
        uncertainty="Only landfalls and dates are recorded; the tracks between them are approximate, above all the Atlantic legs, the Indian Ocean run, the passage between Tonga and the Society Islands, the Gulf of Alaska and Alaska Peninsula legs, the crossing to Kamchatka, the second Arctic attempt and the return from Macao. So are the edge of the pack ice in August 1778 and the spot at Kaawaloa where Cook died. The ice limit of 1778 is given as 70 degrees north in one account and 70°41′N in another. Accounts of Cook's death differ: in one, Lieutenant Williamson misread Cook's signal and pulled the boats back, and Cook was clubbed from behind and stabbed in the shoulder, then killed in the water; many of the sailors blamed Williamson. In another, Cook was stabbed through the chest by a chief with an iron dagger as his men tried to retreat. The British dead are given as Cook and several marines, or Cook and four marines. The ships' return to Kealakekua Bay is dated 11 February in one account and 12 February in another. One account has them leaving the bay on 22 February and the islands on 16 March; another has 23 February and 1 April, after five weeks charting the islands. The return to England is dated 4 October 1780, at the Nore, in two accounts and August 1780 in a third.",
        legend=[{"swatch": "#1d4ed8", "label": "Route of the ships (reconstructed)", "style": "line"},
                {"swatch": "#93c5fd", "label": "Pack ice edge, 1778", "style": "fill"}],
        sources=[{"title": "Third voyage of James Cook — Wikipedia", "url": "https://en.wikipedia.org/wiki/Third_voyage_of_James_Cook", "kind": "web"}],
        sides=[{"id": "gb", "name": "Britain", "color": "#1d4ed8", "polity": {"name": GB[0], "wikidata": GB[1]}}],
        units=[{"id": "fleet", "side": "gb", "kind": "fleet", "label": "Resolution and Discovery"}],
        features=features,
    )
