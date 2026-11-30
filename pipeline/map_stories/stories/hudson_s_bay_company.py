"""Hudson's Bay Company, 1670-1870: trading posts from the Bay to the Pacific — map story builder (schema 3, expansion).
Sources: the Wikipedia articles "Hudson's Bay Company", "Battle of Hudson's Bay", "Battle of Seven Oaks", "Pierre de Troyes, Chevalier de Troyes",
"Prince of Wales Fort", read through `brief` and `research`; fort points from Fort Boise, Fort Hall and DuPont P625; Fort Colvile estimated on the Columbia a few miles west of Kettle Falls
(its own P625 is the marker near Colville town).
Anchors: post and town points from Wikidata/OSM P625 (Rupert House from Waskaganish, Fort Simpson from the later Port Simpson point,
Fort Stikine from Wrangell area); reconstructed: every route (supply voyage, canoe brigades, the Pacific express, the steamer's coastal run),
the French raid path of 1686 and the shaded reach areas."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
LONDON = (-0.1275, 51.507)
RUPERT = (-78.75, 51.483)          # Waskaganish P625 (Rupert House / Charles Fort, 1668)
MOOSE = (-80.60, 51.258)           # Moose Factory P625
ALBANY = (-81.60, 52.20)           # Fort Albany (OSM town point, approx.)
SEVERN = (-87.65, 56.02)           # Fort Severn
YORK = (-92.305, 57.003)           # York Factory P625
CHURCHILL = (-94.213, 58.797)      # Prince of Wales Fort P625
MONTREAL = (-73.57, 45.50)
CUMBERLAND = (-102.27, 53.95)
NORWAY = (-97.83, 53.97)
REDRIVER = (-97.13, 49.889)        # Red River Settlement P625
SEVENOAKS = (-97.121, 49.932)      # Battle of Seven Oaks P625
CHIPEWYAN = (-111.15, 58.717)
EDMONTON = (-113.49, 53.546)
VANCOUVER_FT = (-122.6625, 45.6225)  # Fort Vancouver P625
LANGLEY = (-122.58, 49.1685)
VICTORIA = (-123.365, 48.428)
STJAMES = (-124.26, 54.445)
KAMLOOPS = (-120.341, 50.676)
COLVILLE = (-118.12, 48.61)       # Fort Colvile site at Kettle Falls on the Columbia (flooded), approx.; P625 is the marker near Colville town
NEZPERCES = (-118.909, 46.084)     # Fort Nez Percés P625
OKANOGAN = (-119.719, 48.100)      # Fort Okanogan P625
BOISE = (-117.020, 43.824)         # Fort Boise (HBC, 1834) P625, near the Snake River
HALL = (-112.635, 43.020)          # Fort Hall P625
NISQUALLY = (-122.6375, 47.099)    # DuPont P625, the original site (Fort Nisqually P625 is the Tacoma museum)
SIMPSON = (-130.43, 54.55)
MCLOUGHLIN = (-128.145, 52.162)
STIKINE = (-132.377, 56.471)
RUPERT_FT = (-127.41, 50.695)
HUDSON_BAY_BATTLE = (-92.2, 57.1)  # P625 of the 1697 battle

# ── route segments ──
SEA1 = [LONDON, (0.9, 51.5), (2.0, 52.1), (2.2, 52.9), (1.0, 54.5), (-1.0, 56.2), (-1.3, 57.4), (-2.6, 58.6),
        (-2.8, 58.7), (-3.3, 58.715), (-3.55, 58.78), (-3.5, 58.92), (-3.36, 58.935), (-3.3, 58.96),
        (-12.0, 59.5), (-44.0, 59.2), (-56.0, 60.3), (-64.5, 60.6)]   # Thames, North Sea, Pentland Firth, Hoy Sound to Stromness; south of Cape Farewell; Cape Chidley
SEA2 = [(-64.5, 60.6), (-70.0, 61.9), (-72.5, 62.35), (-75.0, 62.95), (-77.0, 62.85), (-78.3, 62.75), (-81.0, 62.3),
        (-84.0, 60.8), (-91.0, 58.2), YORK]       # Hudson Strait mid-channel, between Digges and Nottingham, north of Mansel, across the Bay
SEA3 = [(-84.0, 60.8), (-81.0, 56.0), (-79.5, 53.0), RUPERT]                                    # down James Bay
RAID = [MONTREAL, (-77.0, 46.2), (-79.4, 47.3), (-79.6, 48.9), (-80.3, 50.0), MOOSE]            # Ottawa River, Timiskaming, Abitibi
INL1 = [YORK, (-94.5, 56.3), (-95.3, 54.9), NORWAY, (-99.3, 53.16), (-101.25, 53.82), CUMBERLAND]  # Hayes River, Lake Winnipeg, Saskatchewan
INL2 = [CUMBERLAND, (-105.75, 53.2), (-108.3, 52.77), EDMONTON]
INL3 = [EDMONTON, (-118.2, 52.4), (-118.12, 52.1), (-118.0, 50.3), COLVILLE, (-118.25, 47.95), (-118.98, 47.96), OKANOGAN,
        (-120.31, 47.42), (-119.9, 46.64), (-119.1, 46.23), NEZPERCES, (-119.34, 45.92), (-121.18, 45.6), (-121.89, 45.67), VANCOUVER_FT]  # Athabasca Pass, Boat Encampment, down the Columbia
COAST1 = [VANCOUVER_FT, (-122.9, 46.1), (-122.9, 46.5), NISQUALLY, (-122.55, 47.27), (-122.42, 47.4), (-122.45, 47.6),
          (-122.43, 47.8), (-122.6, 48.0), (-122.72, 48.15), (-122.8, 48.3), (-122.75, 48.45), (-122.78, 48.62), (-122.9, 48.8),
          (-122.95, 49.02), (-122.75, 49.08), LANGLEY]   # Cowlitz Portage to Nisqually, up Puget Sound and Rosario Strait to Boundary Bay, rivers and portage to the Fraser
NORTH = [(-123.8, 49.3), (-124.3, 49.37), (-124.58, 49.6), (-125.0, 49.85), (-125.22, 50.05), (-125.35, 50.15), (-125.45, 50.33),
         (-125.9, 50.42), (-126.4, 50.52), (-126.9, 50.6), (-127.3, 50.75), (-127.6, 50.85)]   # Strait of Georgia west of Texada, Discovery Passage, Johnstone Strait, Queen Charlotte Strait
NORTH2 = [(-128.6, 52.3), (-129.8, 52.8), (-131.0, 53.6), (-131.0, 54.3), (-130.65, 54.45)]          # Milbanke Sound, Hecate Strait, Chatham Sound
NORTH3 = [(-130.75, 54.68), (-131.2, 54.72), (-131.7, 54.8), (-132.0, 55.3), (-132.3, 55.85), (-132.7, 56.05), (-132.6, 56.25)]  # Dixon Entrance, Clarence Strait, Stikine Strait
COAST2 = [LANGLEY] + NORTH + [MCLOUGHLIN] + NORTH2 + [SIMPSON] + NORTH3 + [STIKINE]
COAST3 = [STIKINE] + NORTH3[::-1] + [SIMPSON] + NORTH2[::-1] + [MCLOUGHLIN] + NORTH[::-1] + [(-123.35, 49.05), (-123.05, 48.78), (-123.25, 48.7), (-123.22, 48.5), (-123.3, 48.38), VICTORIA]  # back south, Boundary Pass, Haro Strait to Victoria

BAY_POST = {"hbc": "#b91c1c"}


def build() -> dict:
    st = Story()
    HBC = ("Hudson's Bay Company", "Q76039")
    RL = ("Rupert's Land", "Q738395")

    st.step("charter", "A charter for the Bay", "May 1670",
            """In 1670 King Charles II gave a group of London investors, led by his cousin Prince Rupert, the sole right to trade in every land drained by rivers running into Hudson Bay. The idea came from two French traders, Radisson and Groseilliers, who had learned from the Cree that the best furs lay north and west of Lake Superior. The ship Nonsuch, with Groseilliers aboard, had reached James Bay in 1668 and built Charles Fort, later Rupert House, and carried home furs in 1669 that proved the plan. The territory was named Rupert's Land after Prince Rupert, the company's first governor. Its exact boundaries were unknown at the time.""",
            date=when(1670, 5, end=(1670, 12)), camera={"center": [-50.0, 52.0], "zoom": 2.6},
            entities=[ent(*HBC, role="chartered company", show=True), ent(*RL, role="the chartered territory", show=True),
                      ent("Charles II of England", "Q122553", role="granted the charter"),
                      ent("Prince Rupert of the Rhine", "Q76930", role="first governor"),
                      ent("Pierre-Esprit Radisson", "Q944388", role="trader who proposed the Bay route"),
                      ent("Médard des Groseilliers", "Q1957677", role="trader who proposed the Bay route")])
    st.state("rupert", active=True)
    st.state("london", active=True)
    st.put("ships", start=list(LONDON), at=list(LONDON))

    st.step("bay-factories", "Factories round the shore", "1673 to 1685",
            """The company built its posts at the water's edge, where ships from London could reach them. Moose Factory followed in 1673 and Fort Albany in 1679 on James Bay. York Factory rose in 1684 at the mouth of the Hayes River and New Severn in 1685, both on the western shore of the Bay. Indigenous trappers did most of their hunting in autumn and winter, then came by canoe and on foot to trade pelts for knives, kettles, beads and needles; at first prices varied from post to post. In later years the company's ships called at Stromness in Orkney on the way out from London for water and supplies.""",
            date=when(1673, 6, end=(1685, 9)), camera={"center": [-80.0, 55.0], "zoom": 3.4},
            entities=[ent(*HBC, show=True), ent(*RL, show=True),
                      ent("Moose Factory", "Q3031892", role="founded 1673"),
                      ent("York Factory", "Q1313314", role="founded 1684")])
    st.state("sea", active=True, line=sea_chain(SEA1, SEA2))
    st.state("moose", active=True)
    st.state("albany", active=True)
    st.state("york", active=True)
    st.state("severn", active=True)
    st.put("ships", at=list(YORK), move="sail", via=SEA1[1:] + SEA2[:-1])
    conj(st)

    st.step("french-raids", "The French strike the Bay", "1686 to 1697",
            """In March 1686, before England and France were officially at war, a party of marines and Canadien militia left Montreal under the Chevalier de Troyes, travelled more than 1,300 kilometres by the interior waterways and took Moose Factory, Rupert House and Fort Albany. Pierre Le Moyne d'Iberville, who had stood out in that raid, took Fort Severn in 1690. The company retook Albany in 1693; d'Iberville seized York Factory in 1694, and it was won back a year later. On 5 September 1697 his lone warship Pélican defeated an English squadron of three ships in the Battle of Hudson's Bay, and his squadron then took York Factory. France held every post but Albany until 1713, and the company paid no dividends for more than 20 years.""",
            date=when(1686, 3, end=(1697, 9)), camera={"center": [-85.0, 54.0], "zoom": 3.5},
            entities=[ent(*HBC, show=True), ent("New France", "Q170604", role="launched the raids", show=True),
                      ent("Pierre Le Moyne d'Iberville", "Q55250", role="led the French naval raids"),
                      ent("Battle of Hudson's Bay", "Q2890600", role="1697 naval battle")])
    st.hide("ships")
    st.put("french", start=list(MONTREAL), at=list(MOOSE), move="march", via=RAID[1:-1])
    conj(st)
    st.state("moose", state="captured", by="fr")
    st.state("rupert", state="captured", by="fr")
    st.state("york", state="captured", by="fr")
    st.state("severn", state="captured", by="fr")
    st.state("battle97", active=True)

    st.step("prince-of-wales", "Utrecht and the Churchill post", "1713 to 1717",
            """The Treaty of Utrecht in 1713 made France give up its claims on Hudson Bay, and the posts returned to British hands. In 1717 the company built a log post on the west bank of the Churchill River, renamed Prince of Wales Fort in 1719 and rebuilt in stone from 1731 as a star-shaped bastion fort. Churchill was the sixth post founded since 1668. Still, nothing was yet built inland: Indigenous trappers travelled by canoe and on foot to the posts on the Bay to trade. Much later, in 1782, a French squadron under Lapérouse captured both York Factory and the stone fort and wrecked them.""",
            date=when(1713, 4, end=(1717, 12)), camera={"center": [-88.0, 56.0], "zoom": 3.6},
            entities=[ent(*HBC, show=True), ent(*RL, show=True),
                      ent("Prince of Wales Fort", "Q1143671", role="log post 1717, stone fort from 1731")])
    st.hide("french")
    st.state("moose", state="held", by="hbc")
    st.state("rupert", state="held", by="hbc")
    st.state("severn", state="held", by="hbc")
    st.state("york", state="held", by="hbc")
    st.state("churchill", active=True)
    st.put("ships", start=list(YORK), at=list(YORK))

    st.step("cumberland", "The first inland house", "1774",
            """For about a century the company kept to the coast, while its French rivals had kept inland posts at Indigenous villages and sent traders to live among the peoples there. A few small inland houses did appear, such as Henley House on the Albany River in 1743. In 1774 Samuel Hearne built Cumberland House on the Saskatchewan River, counted as the company's first inland trading post. From then on York Factory was the main post, because it gave easy access to the great waterways of the Saskatchewan and Red rivers. More inland houses followed within a few years, among them Brunswick in 1776 and Gloucester in 1777.""",
            date=when(1774, 6, end=(1774, 10)), camera={"center": [-98.0, 55.5], "zoom": 4.0},
            entities=[ent(*HBC, show=True), ent(*RL, show=True),
                      ent("Samuel Hearne", "Q715285", role="founded Cumberland House")])
    st.hide("ships")
    st.state("inland", active=True, line=chain(INL1))
    st.state("cumberland", active=True)
    st.put("brigade", start=list(YORK), at=list(CUMBERLAND), move="trade", via=INL1[1:-1])
    conj(st)

    st.step("north-west", "Montreal's rival", "1779 to 1816",
            """In 1779 Montreal traders founded the North West Company, which became permanent in 1783 and by 1784 was making serious inroads into HBC profits. Its canoe brigades from Montreal reached as far as the Athabasca country, while the HBC pushed more houses inland. At Red River, Lord Selkirk's colony banned the export of pemmican in 1814, a food the Nor'Westers relied on, and the small Pemmican War followed. On 19 June 1816 at Seven Oaks, Métis and North West men under Cuthbert Grant killed 21 of the colony's party, Governor Robert Semple among them; a royal commissioner later found that one of Semple's men had most likely fired first.""",
            date=when(1779, 6, end=(1816, 6)), camera={"center": [-100.0, 53.0], "zoom": 3.4},
            entities=[ent(*HBC, show=True), ent("North West Company", "Q1142049", role="Montreal rival", show=True),
                      ent("Battle of Seven Oaks", "Q1757487", role="1816 clash at Red River"),
                      ent("Pemmican War", "Q17021072", role="the wider conflict"),
                      ent("Red River Settlement", "Q2032545", role="Selkirk's colony")])
    st.state("inland", line=chain(INL1, INL2))
    st.state("montreal", active=True)
    st.state("chipewyan", active=True, state="contested")
    st.state("redriver", active=True, state="contested")
    st.state("sevenoaks", active=True)
    st.put("brigade", at=list(CUMBERLAND))
    st.put("nwc", start=list(MONTREAL), at=list(CHIPEWYAN), move="trade",
           via=[(-79.4, 47.3), (-89.2, 48.4), (-97.14, 49.9), (-105.0, 53.0), (-111.0, 56.5)])
    conj(st)

    st.step("merger", "Merger and the western licence", "1821 to 1825",
            """In 1821 the British government forced the two companies to merge to end the violent competition; from 1826 George Simpson managed all of the company's operations. Of 175 posts in the field, 68 of them HBC's, only 52 were kept, since the rivalry had left many redundant and unprofitable. A licence added the North-Western Territory, reaching to the Arctic, and the new Columbia Department reached the Pacific. The company took over the North West posts beyond the Rockies, among them Fort St. James and Fort Kamloops, and moved the old North West base at Fort George on the Columbia to Fort Vancouver by 1825. Fort Colvile, built that year on the Columbia, became a stop on the York Factory Express to Hudson Bay.""",
            date=when(1821, 3, end=(1825, 12)), camera={"center": [-112.0, 52.0], "zoom": 3.3},
            entities=[ent(*HBC, show=True), ent(*RL, show=True),
                      ent("George Simpson", "Q325854", role="managed all operations, 1826 to 1860"),
                      ent("Kamloops", "Q473209", role="Fort Shuswap / Fort Kamloops"),
                      ent("Fort Vancouver", "Q1438804", role="Pacific headquarters by 1825")])
    st.hide("nwc")
    st.state("chipewyan", state="held")
    st.state("redriver", state="held")
    st.state("sevenoaks", active=False)
    st.state("inland", line=chain(INL1, INL2, INL3))
    st.state("edmonton", active=True)
    st.state("vancouver-ft", active=True)
    st.state("colville", active=True)
    st.state("norway", active=True)
    st.state("astoria", active=True)
    st.state("kamloops", active=True)
    st.state("stjames", active=True)
    st.state("reach", active=True, area=hull(YORK, CHURCHILL, CHIPEWYAN, EDMONTON, REDRIVER, MOOSE, km=60))
    st.put("brigade", at=list(EDMONTON), move="trade", via=INL2[1:-1])
    st.put("express", start=list(EDMONTON), at=list(VANCOUVER_FT), move="trade", via=INL3[1:-1])
    conj(st)

    st.step("coast", "Fort Langley and the northern coast", "1824 to 1838",
            """The 1818 treaty fixed the 49th parallel only as far as the Rockies, so the company looked for a site further west in case the line was extended. In 1824 James McMillan led three boats from Fort George to the lower Fraser River, and Fort Langley followed in 1827; it soon turned from furs to salmon. Fort Simpson on the Nass came in 1831, Fort McLoughlin in 1833 and the steamship Beaver in 1836, the first on this coast. By one account American competition on the coast was effectively over by 1837, and by 1838 the company had reached as far north as Fort Stikine in the Alaska Panhandle. Its hold on the coast also tightened its grip on the fur-rich New Caledonia district inland.""",
            date=when(1824, 5, end=(1838, 12)), camera={"center": [-126.0, 51.0], "zoom": 4.2},
            entities=[ent(*HBC, show=True), ent("Columbia District", "Q2980922", role="the company's Columbia Department")])
    st.hide("brigade")
    st.hide("express")
    st.state("coast", active=True, line=sea_chain(COAST1, COAST2))
    for fid in ("langley", "simpson", "mcloughlin", "stikine"):
        st.state(fid, active=True)
    st.put("steamer", start=list(LANGLEY), at=list(STIKINE), move="sail", via=COAST2[1:-1])
    conj(st)

    st.step("oregon", "South along the Columbia", "1828 to 1837",
            """From Fort Vancouver the company pushed up and down the Pacific slope. In the mid-1820s Peter Skene Ogden had already led a brigade of over a hundred men south into what is now Utah. Fort Umpqua in southern Oregon and Nisqually House on Puget Sound opened in 1832, the latter growing into Fort Nisqually a few years later. Fort Boise followed in 1834 and the purchase of Fort Hall in 1837, both on the Oregon Trail. Trapping brigades went down the Siskiyou Trail to San Francisco Bay, and from 1828 the company kept a store and merchant shipping in the Hawaiian Islands. Chief Factor John McLoughlin enforced its policy of discouraging American settlement.""",
            date=when(1828, 1, end=(1837, 12)), camera={"center": [-120.0, 45.0], "zoom": 4.5},
            entities=[ent(*HBC, show=True), ent("John McLoughlin", "Q11465249", role="chief factor, Columbia Department"),
                      ent("Peter Skene Ogden", "Q117443", role="led the Utah trapping brigade"),
                      ent("Oregon Trail", "Q862312", role="emigrant route past Forts Boise and Hall")])
    st.state("nisqually", active=True)
    st.state("boise", active=True)
    st.state("hall", active=True)
    st.state("reach", area=hull(YORK, CHURCHILL, CHIPEWYAN, EDMONTON, REDRIVER, MOOSE, km=60))
    st.state("pacific", active=True, area=hull(LANGLEY, STJAMES, KAMLOOPS, COLVILLE, NEZPERCES, VANCOUVER_FT, km=35))
    st.put("steamer", at=list(LANGLEY), move="sail", via=COAST2[1:-1][::-1])
    conj(st)

    st.step("victoria", "Victoria and the border", "1843 to 1849",
            """In 1843 the first large wagon train reached Oregon, and thousands of settlers followed. That year, under American pressure to withdraw north before the border talks, the company built Fort Victoria at the southern end of Vancouver Island, a sheltered harbour that became its new regional headquarters. The Oregon Treaty of 1846 gave the United States full authority south of the 49th parallel, leaving Fort Vancouver on the American side. Forts Hope and Yale were built up the Fraser in 1848, and Fort Rupert on the north of the island opened in 1849 to reach coal. Also in 1849, the Sayer trial at Red River loosened the company's hold on its monopoly.""",
            date=when(1843, 5, end=(1849, 12)), camera={"center": [-124.0, 49.5], "zoom": 4.6},
            entities=[ent(*HBC, show=True), ent("Oregon Treaty", "Q823433", role="1846 border settlement"),
                      ent("Guillaume Sayer", "Q3120179", role="Métis trader tried in 1849")])
    st.state("victoria", active=True)
    st.state("rupert-ft", active=True)
    st.state("coast", line=sea_chain(COAST1, COAST2, COAST3))
    st.put("steamer", at=list(VICTORIA), move="sail", via=[(-123.15, 49.1), (-123.25, 48.7)])  # down the Fraser, Haro Strait
    conj(st)

    st.step("palliser", "The monopoly is questioned", "1857 to 1863",
            """The company had long disputed that the western prairies could be farmed. The Palliser expedition of 1857 to 1860 surveyed the land from Lake Superior to the southern passes of the Rockies and, although it advised against settlement, its report fuelled the debate over the region's farming potential. Then in 1863 the International Financial Society bought a controlling interest in the company. Most of the new shareholders cared less about fur than about land speculation and development in the West. The Society floated 2 million pounds in public shares, using the company's land as collateral.""",
            date=when(1857, 6, end=(1863, 12)), camera={"center": [-108.0, 52.0], "zoom": 3.4},
            entities=[ent(*HBC, show=True), ent(*RL, show=True)])
    st.hide("steamer")
    st.state("reach", area=hull(YORK, CHURCHILL, CHIPEWYAN, EDMONTON, REDRIVER, MOOSE, km=60))

    st.step("surrender", "Rupert's Land passes to Canada", "1869 to 1870",
            """In 1869 the company rejected an American offer of ten million Canadian dollars and agreed to return Rupert's Land to the Crown. Britain passed it to the new Dominion of Canada, which borrowed 300,000 pounds to pay the company. The Deed of Surrender gave the company one twentieth of the fertile land opened for settlement and title to the ground under its posts. It took effect on 15 July 1870, the same day that Manitoba joined Confederation. The trading network went on; the government of the territory did not.""",
            date=when(1869, 11, end=(1870, 7)), camera={"center": [-98.0, 54.0], "zoom": 3.2},
            entities=[ent(*HBC, role="surrendered the charter lands", show=True), ent(*RL, show=True),
                      ent("Canada", "Q16", role="took over the territory", show=True)])
    st.state("reach", area=hull(YORK, CHURCHILL, CHIPEWYAN, EDMONTON, REDRIVER, MOOSE, km=60))
    st.state("redriver", state="held", by="can")

    features = [
        city("london", LONDON, "London", name="London", qid="Q84", kind="port"),
        city("rupert", RUPERT, "Rupert House (1668)", name="Rupert House", qid="Q3566531", kind="port"),
        city("moose", MOOSE, "Moose Factory (1673)", name="Moose Factory", qid="Q3031892", kind="port"),
        city("albany", ALBANY, "Fort Albany (1679)", name="Fort Albany", kind="port"),
        city("york", YORK, "York Factory (1684)", name="York Factory", qid="Q1313314", kind="port"),
        city("severn", SEVERN, "New Severn (1685)", name="Fort Severn", kind="port"),
        city("churchill", CHURCHILL, "Prince of Wales Fort (1717)", name="Prince of Wales Fort", qid="Q1143671", kind="port"),
        city("cumberland", CUMBERLAND, "Cumberland House (1774)", name="Cumberland House", qid="Q5193906", kind="town"),
        city("norway", NORWAY, "Norway House", name="Norway House", kind="town"),
        city("montreal", MONTREAL, "Montreal", name="Montreal", kind="town"),
        city("chipewyan", CHIPEWYAN, "Fort Chipewyan", name="Fort Chipewyan", kind="town"),
        city("redriver", REDRIVER, "Red River Settlement", name="Red River Settlement", qid="Q2032545", kind="town"),
        city("edmonton", EDMONTON, "Fort Edmonton", name="Edmonton", kind="town"),
        city("vancouver-ft", VANCOUVER_FT, "Fort Vancouver (1825)", name="Fort Vancouver", qid="Q1438804", kind="town"),
        city("colville", COLVILLE, "Fort Colvile (1825)", name="Fort Colvile", qid="Q3492561", kind="town"),
        city("astoria", (-123.83, 46.188), "Fort George / Astoria", name="Fort Astoria", kind="town"),
        city("langley", LANGLEY, "Fort Langley (1827)", name="Fort Langley", qid="Q905710", kind="town"),
        city("simpson", SIMPSON, "Fort Simpson (1831)", name="Fort Simpson", kind="town"),
        city("mcloughlin", MCLOUGHLIN, "Fort McLoughlin (1833)", name="Fort McLoughlin", kind="town"),
        city("stikine", STIKINE, "Fort Stikine (1838)", name="Fort Stikine", kind="town"),
        city("kamloops", KAMLOOPS, "Fort Kamloops", name="Kamloops", qid="Q473209", kind="town"),
        city("stjames", STJAMES, "Fort St. James", name="Fort St. James", kind="town"),
        city("nisqually", NISQUALLY, "Nisqually House (1832)", name="Fort Nisqually", kind="town"),
        city("boise", BOISE, "Fort Boise (1834)", name="Fort Boise", qid="Q3077782", kind="town"),
        city("hall", HALL, "Fort Hall (bought 1837)", name="Fort Hall", qid="Q5471267", kind="town"),
        city("victoria", VICTORIA, "Fort Victoria (1843)", name="Fort Victoria", qid="Q5472227", kind="port"),
        city("rupert-ft", RUPERT_FT, "Fort Rupert (1849)", name="Fort Rupert", kind="town"),
        site("battle97", HUDSON_BAY_BATTLE, "Battle of Hudson's Bay, 1697", "Battle of Hudson's Bay", "Q2890600"),
        site("sevenoaks", SEVENOAKS, "Seven Oaks, 1816", "Battle of Seven Oaks", "Q1757487"),
        march("sea", "Supply route from London, 1670s", sea_chain(SEA1, SEA2), route_kind="voyage"),
        march("inland", "Inland and Pacific route", chain(INL1, INL2, INL3), route_kind="trade"),
        march("coast", "Pacific coast run", sea_chain(COAST1, COAST2, COAST3), route_kind="voyage"),
        region("reach", "extent", "Company reach on the prairies and the Bay", hull(YORK, CHURCHILL, MOOSE, km=60), side="hbc"),
        region("pacific", "extent", "Columbia and New Caledonia districts", hull(LANGLEY, STJAMES, KAMLOOPS, COLVILLE, VANCOUVER_FT, km=35), side="hbc"),
    ]
    return st.doc(
        schema=3, slug="hudson-s-bay-company", kind="expansion",
        entity={"name": "Hudson's Bay Company", "wikidata": "Q76039"},
        title="Hudson's Bay Company: from the Bay to the Pacific, 1670-1870", date_label="1670–1870", year=1670,
        period={"start": {"year": 1670, "month": 5}, "end": {"year": 1870, "month": 7}},
        camera={"center": [-95.0, 54.0], "zoom": 3.0},
        intro="""In 1670 a London company received from King Charles II the sole right to trade across the whole drainage of Hudson Bay, a territory called Rupert's Land whose boundaries nobody yet knew. For about a century it kept mainly to a handful of factories on the shore, where Indigenous traders brought the furs, and it lost most of them to French raids until France gave up its claims in 1713. It moved inland in 1774, then fought the Montreal-based North West Company, and after the forced merger of 1821 reached the Pacific, building posts along the Columbia, Fraser and northern coast. In 1869 and 1870 it surrendered its governing rights to Canada. This map follows the posts and the routes that joined them.""",
        outcome="The company gave up Rupert's Land in 1870 but kept its trade, the land under its posts and a twentieth of the fertile land; posts along its rivers grew into cities such as Winnipeg and Edmonton.",
        uncertainty="""Every route here is a reconstruction: the supply voyage from London, the canoe and boat brigades from York Factory to Cumberland House and Edmonton, the Pacific express over Athabasca Pass and down the Columbia, the French raid track of 1686 and the steamer's coastal run. The two shaded reach areas are conjectural hulls round named posts, not boundaries. Rupert House and Fort Albany use town points close to the old sites, Fort Simpson the later Port Simpson point rather than the 1831 Nass River site, Fort Nisqually the DuPont town point at its original site, and Fort Colvile an approximate point on the Columbia at Kettle Falls, now flooded. Fort Stikine's point is approximate. Sources differ on 1697: the company's article calls all three English ships Royal Navy, the battle's article one warship and two company ships. Posts appear from the step in which they enter the story, never before their founding.""",
        legend=[{"swatch": "#b91c1c", "label": "Route (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Company reach (conjectural)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Trading post", "style": "dot"}],
        sources=[{"title": "Hudson's Bay Company — Wikipedia", "url": "https://en.wikipedia.org/wiki/Hudson's_Bay_Company", "kind": "web"},
                 {"title": "Battle of Hudson's Bay — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Hudson's_Bay", "kind": "web"},
                 {"title": "Battle of Seven Oaks — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Seven_Oaks", "kind": "web"},
                 {"title": "Pierre de Troyes, Chevalier de Troyes — Wikipedia", "url": "https://en.wikipedia.org/wiki/Pierre_de_Troyes,_Chevalier_de_Troyes", "kind": "web"},
                 {"title": "Prince of Wales Fort — Wikipedia", "url": "https://en.wikipedia.org/wiki/Prince_of_Wales_Fort", "kind": "web"},
                 {"title": "Fort Colvile — Wikipedia", "url": "https://en.wikipedia.org/wiki/Fort_Colvile", "kind": "web"},
                 {"title": "List of Anglo-French conflicts on Hudson Bay — Wikipedia", "url": "https://en.wikipedia.org/wiki/List_of_Anglo-French_conflicts_on_Hudson_Bay", "kind": "web"}],
        sides=[{"id": "hbc", "name": "Hudson's Bay Company", "color": "#b91c1c", "polity": {"name": HBC[0], "wikidata": HBC[1]}},
               {"id": "fr", "name": "New France", "color": "#1d4ed8", "polity": {"name": "New France", "wikidata": "Q170604"}},
               {"id": "nwc", "name": "North West Company", "color": "#15803d", "polity": {"name": "North West Company", "wikidata": "Q1142049"}},
               {"id": "can", "name": "Canada", "color": "#7c3aed", "polity": {"name": "Canada", "wikidata": "Q16"}}],
        units=[{"id": "ships", "side": "hbc", "kind": "fleet", "label": "Company supply ships"},
               {"id": "french", "side": "fr", "kind": "army", "label": "Raiders from Montreal"},
               {"id": "brigade", "side": "hbc", "kind": "caravan", "label": "Inland canoe and boat brigade"},
               {"id": "nwc", "side": "nwc", "kind": "caravan", "label": "North West canoe brigade"},
               {"id": "express", "side": "hbc", "kind": "caravan", "label": "Express to the Columbia"},
               {"id": "steamer", "side": "hbc", "kind": "merchant_ship", "label": "Steamer Beaver"}],
        features=features,
    )
