"""The Lewis and Clark Expedition, 1804-1806 -- map story builder (schema 3, exploration).

The Corps of Discovery from Camp Dubois up the Missouri, over the Rockies to the
Pacific at Fort Clatsop, and home to St. Louis, with the split of summer 1806.

Sources: the Wikipedia articles "Lewis and Clark Expedition", "Fort Mandan",
"Great Falls Portage", "Lolo Pass (Idaho-Montana)", "Travelers' Rest (Lolo,
Montana)" and "Lemhi Pass", read through `brief` and `research`.
Anchors: Camp Dubois, Fort Mandan, Fort Clatsop, Lemhi Pass, Lolo Pass,
Travelers' Rest, the Great Falls Portage and St. Charles from their Wikidata
P625; Fort Pierre, Great Falls, Three Forks, Weippe, Lewiston, Astoria and Cape
Disappointment from OSM through `places`. Reconstructed (conjectural): every
river and trail line (drawn through named towns and passes on today's rivers),
the Two Medicine fight site, Dismal Nitch, Camp Chopunnish, the Yellowstone
confluence point, the unit positions and the two shaded areas.
"""

from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# ── places (lon, lat) ────────────────────────────────────────────────────────
CAMP_DUBOIS = (-90.10125, 38.80272)    # Camp Dubois P625
MISSOURI_MOUTH = (-90.12, 38.83)       # conjectural: the Missouri's mouth, just downstream
ST_CHARLES = (-90.51167, 38.78861)     # St. Charles P625
ST_LOUIS = (-90.19944, 38.62639)       # St. Louis P625
HERMANN = (-91.44, 38.71)              # river town (waypoint)
JEFFERSON_CITY = (-92.17, 38.57)       # waypoint
BOONVILLE = (-92.74, 38.97)            # waypoint
KANSAS_CITY = (-94.57814, 39.1001)     # OSM
ST_JOSEPH = (-94.85, 39.77)            # waypoint
OMAHA = (-95.93838, 41.25875)          # OSM
SIOUX_CITY = (-96.40588, 42.49668)     # OSM; Sergeant Floyd's grave stands on the bluff here
YANKTON = (-97.39, 42.87)              # waypoint
CHAMBERLAIN = (-99.33, 43.81)          # waypoint
FORT_PIERRE = (-100.37382, 44.35353)   # OSM; the Bad River meeting with the Lakota
MOBRIDGE = (-100.43, 45.54)            # waypoint
BISMARCK = (-100.78374, 46.80833)      # OSM
FORT_MANDAN = (-101.28599, 47.29611)   # Fort Mandan P625
YELLOWSTONE_MOUTH = (-104.04, 47.99)   # conjectural: the Missouri-Yellowstone confluence
FORT_PECK = (-106.4, 48.0)             # waypoint
MARIAS_MOUTH = (-110.52, 47.82)        # conjectural: the Marias confluence (OSM stream hit nearby)
GREAT_FALLS = (-111.15139, 47.53111)   # Great Falls Portage P625
THREE_FORKS = (-111.55145, 45.89261)   # OSM
DILLON = (-112.64, 45.22)              # waypoint on the Beaverhead
LEMHI_PASS = (-113.445, 44.97417)      # Lemhi Pass P625
LOST_TRAIL = (-113.95, 45.69)          # waypoint (Lost Trail Pass)
TRAVELERS_REST = (-114.08056, 46.73889)  # Travelers' Rest P625
LOLO_PASS = (-114.5803, 46.6354)       # Lolo Pass P625
WEIPPE = (-115.93819, 46.37601)        # OSM
KAMIAH = (-116.03, 46.23)              # waypoint; Camp Chopunnish lay on the Clearwater near here (conjectural)
LEWISTON = (-117.02161, 46.41959)      # OSM
WALLULA = (-118.93, 46.07)             # waypoint on the Columbia
CELILO = (-121.0, 45.65)               # OSM Celilo Falls (cliff) ~ Dalles area
PORTLAND = (-122.67, 45.55)            # waypoint (the Willamette confluence)
CATHLAMET = (-123.38, 46.2)            # waypoint
DISMAL_NITCH = (-123.87, 46.25)        # conjectural: north shore of the estuary
CAPE_DISAPPOINTMENT = (-124.06221, 46.28869)  # OSM
FORT_CLATSOP = (-123.88028, 46.13361)  # Fort Clatsop P625
ASTORIA = (-123.83198, 46.1882)        # OSM
TWO_MEDICINE = (-112.3, 48.5)          # conjectural: the Two Medicine fight site on the Marias headwaters
LEWIS_PASS = (-112.46, 47.03)          # conjectural: Lewis's crossing of the divide
LIVINGSTON = (-110.56, 45.66)          # waypoint on the Yellowstone
BILLINGS = (-108.5, 45.78)             # waypoint
POMPEYS_PILLAR = (-107.95205, 45.99136)  # OSM
MILES_CITY = (-105.84, 46.41)          # waypoint
GLENDIVE = (-104.7, 47.1)              # waypoint

# ── routes: segments of waypoints, joined step by step ──────────────────────
O_START = [CAMP_DUBOIS, MISSOURI_MOUTH, (-90.3, 38.82), ST_CHARLES]
O_LOWER = [ST_CHARLES, HERMANN, JEFFERSON_CITY, BOONVILLE, KANSAS_CITY, ST_JOSEPH, OMAHA, SIOUX_CITY]
O_PLAINS = [SIOUX_CITY, YANKTON, CHAMBERLAIN, FORT_PIERRE]
O_MANDAN = [FORT_PIERRE, MOBRIDGE, (-100.7, 46.4), BISMARCK, FORT_MANDAN]
O_FALLS = [FORT_MANDAN, (-101.8, 47.55), (-102.9, 47.65), YELLOWSTONE_MOUTH, FORT_PECK, (-108.9, 47.75), MARIAS_MOUTH, GREAT_FALLS]
O_DIVIDE = [GREAT_FALLS, (-111.5, 47.2), (-111.9, 46.9), (-111.8, 46.4), THREE_FORKS, (-112.3, 45.5), DILLON, (-112.85, 45.0), LEMHI_PASS]
O_BITTERROOT = [LEMHI_PASS, (-113.7, 45.1), LOST_TRAIL, (-114.05, 46.0), (-114.15, 46.25), TRAVELERS_REST]
O_LOLO = [TRAVELERS_REST, LOLO_PASS, (-115.3, 46.5), WEIPPE]
O_CLEARWATER = [WEIPPE, KAMIAH, (-116.55, 46.48), LEWISTON]
O_COLUMBIA = [LEWISTON, (-117.4, 46.2), WALLULA, (-120.0, 45.75), CELILO, (-121.9, 45.7), PORTLAND, (-122.95, 46.14), CATHLAMET]
O_COAST = [CATHLAMET, DISMAL_NITCH, CAPE_DISAPPOINTMENT, FORT_CLATSOP]

R_COLUMBIA = [FORT_CLATSOP, CATHLAMET, PORTLAND, CELILO, (-119.9, 45.75), WALLULA, (-118.0, 46.2), KAMIAH]
R_LOLO = [KAMIAH, WEIPPE, (-115.3, 46.5), LOLO_PASS, TRAVELERS_REST]
L_FALLS = [TRAVELERS_REST, (-113.2, 46.95), LEWIS_PASS, GREAT_FALLS]
L_MARIAS = [GREAT_FALLS, (-111.5, 48.0), (-112.0, 48.3), TWO_MEDICINE]
L_HOME = [TWO_MEDICINE, (-111.5, 48.0), MARIAS_MOUTH, (-108.9, 47.75), FORT_PECK, YELLOWSTONE_MOUTH]
C_SOUTH = [TRAVELERS_REST, (-114.15, 46.25), (-114.05, 46.0), LOST_TRAIL, DILLON, (-112.3, 45.5), THREE_FORKS]
C_YELLOWSTONE = [THREE_FORKS, (-111.0, 45.7), LIVINGSTON, BILLINGS, POMPEYS_PILLAR, MILES_CITY, GLENDIVE, YELLOWSTONE_MOUTH]
HOME = [YELLOWSTONE_MOUTH, FORT_MANDAN, BISMARCK, FORT_PIERRE, SIOUX_CITY, OMAHA, KANSAS_CITY, JEFFERSON_CITY, ST_CHARLES, ST_LOUIS]

OUT = [O_START, O_LOWER, O_PLAINS, O_MANDAN, O_FALLS, O_DIVIDE, O_BITTERROOT, O_LOLO, O_CLEARWATER, O_COLUMBIA, O_COAST]

# ── shaded areas (schematic hulls around named places) ──────────────────────
MISSOURI_COUNTRY = hull((-91.5, 40.2), (-96.0, 48.5), (-104.0, 48.8), (-104.0, 40.5), (-95.0, 38.2), (-91.0, 38.5), km=50)
FAR_WEST = hull(LEMHI_PASS, TRAVELERS_REST, LEWISTON, CELILO, FORT_CLATSOP, WEIPPE, km=30)

US = ("United States", "Q30")


def build() -> dict:
    st = Story()

    def polity(role: str | None = None) -> dict:
        return ent(*US, role=role, show=True)

    def route_to(n: int) -> list:
        return chain(*[seg for group in OUT[:n] for seg in [group]])

    # 1 ── May 1804
    st.step("camp-dubois", "From Camp Dubois to St. Charles", "14-21 May 1804", """
        In 1803 Thomas Jefferson, newly the buyer of the Louisiana territory from France, commissioned an
        expedition to describe the new country, find a practical way across the continent and plant an
        American presence before European powers did. Captain Meriwether Lewis led it and invited his friend
        William Clark to share the command. The Corps of Discovery spent the winter at Camp Dubois on the
        Illinois side of the Mississippi. On 14 May 1804 Clark, with about thirty others, set off at four in
        the afternoon in a keelboat and two pirogues and went up the Missouri to St. Charles, where Lewis
        and ten more joined them six days later. On 21 May the whole company pushed off up the river.""",
            date=when(1804, 5, 14, end=(1804, 5, 21)), camera={"center": [-91.0, 39.0], "zoom": 7.0},
            entities=[polity("sponsor of the expedition"),
                      ent("Louisiana Purchase", "Q193155", role="1803: the reason for the journey"),
                      ent("Corps of Discovery", "Q5172576", role="the company"),
                      ent("Thomas Jefferson", "Q11812", role="president; commissioned it"),
                      ent("Meriwether Lewis", "Q313492", role="captain"), ent("William Clark", "Q355348", role="co-commander"),
                      ent("Camp Dubois", "Q2935211", role="winter camp, 1803-04"), ent("St. Charles", "Q773432", role="Lewis joined, 20 May")])
    st.state("outbound", active=True, line=chain(O_START))
    st.state("louisiana", active=True)
    st.state("camp-dubois", active=True)
    st.state("st-charles", active=True)
    st.state("st-louis", active=True)
    st.put("corps", start=list(CAMP_DUBOIS), at=offset(ST_CHARLES, east=3_000, north=3_000), move="explore", via=O_START[1:-1], mlabel="keelboat and two pirogues")
    conj(st)
    st.note(offset(CAMP_DUBOIS, east=-60_000, north=40_000), "About 45 members at most", "label")

    # 2 ── summer 1804
    st.step("floyd", "Up the Missouri to the Great Plains", "May-August 1804", """
        From St. Charles the Corps worked the keelboat up the Missouri through what are now Kansas City and
        Omaha, making slow headway against the current. On 20 August Sergeant Charles Floyd died, apparently of
        a burst appendix, the only member lost on the whole journey. He was buried on a bluff by the river at
        what is now Sioux City, with a cedar post to mark the grave, and the Corps camped a mile upstream at a
        stream they named Floyd's River. In the last week of August they came to the edge of the Great Plains,
        a country of elk, deer, bison, pronghorn and beaver.""",
            date=when(1804, 5, 21, end=(1804, 8, 31)), camera={"center": [-94.0, 41.0], "zoom": 5.8},
            entities=[polity(), ent("Charles Floyd", "Q1064378", role="sergeant; died 20 August 1804"),
                      ent("Corps of Discovery", "Q5172576", role="working upriver"),
                      ent("Meriwether Lewis", "Q313492", role="captain"), ent("William Clark", "Q355348", role="co-commander")])
    st.state("outbound", line=chain(O_START, O_LOWER))
    st.state("floyd-bluff", active=True, state="founded")
    st.put("corps", at=offset(SIOUX_CITY, east=-6_000, north=-4_000), move="explore", via=O_LOWER[1:-1])
    conj(st)
    st.note(offset(SIOUX_CITY, east=40_000, north=45_000), "Floyd dies, 20 August: the only death", "death")

    # 3 ── September 1804
    st.step("lakota", "Tension with the Lakota", "September 1804", """
        Earlier travellers had warned that the Teton Sioux, the Lakota, meant to hold the Missouri against free
        trade. The Corps met them near the mouth of the Bad River, at today's Fort Pierre. When the Americans
        thought a horse had been stolen, the council went badly: chiefs including Black Buffalo and the Partisan
        asked for tribute, warriors seized the boat's oar, and on 25 September Clark drew his sword while Lewis
        had the men present arms. Black Buffalo ordered his warriors back and the captains bought passage with
        more gifts and tobacco. The Corps then pushed upriver to the Arikara villages.""",
            date=when(1804, 9, 1, end=(1804, 9, 28)), camera={"center": [-99.0, 44.5], "zoom": 6.2},
            entities=[polity(), ent("Corps of Discovery", "Q5172576", role="held the council"),
                      ent("Meriwether Lewis", "Q313492", role="gave the order to present arms"), ent("William Clark", "Q355348", role="drew his sword")])
    st.state("floyd-bluff", state=None)
    st.state("outbound", line=chain(O_START, O_LOWER, O_PLAINS))
    st.state("fort-pierre", active=True, state="contested")
    st.put("corps", at=offset(FORT_PIERRE, east=-4_000, north=-6_000), move="explore", via=O_PLAINS[1:-1])
    conj(st)
    st.note(offset(FORT_PIERRE, east=-70_000, north=40_000), "Black Buffalo calms the warriors, 25 Sept", "clash")

    # 4 ── winter 1804-05
    st.step("fort-mandan", "Winter at Fort Mandan", "Winter 1804 - April 1805", """
        The Corps built Fort Mandan for the winter near today's Washburn, North Dakota, in Mandan country. The
        Mandan chiefs came to council and peace was sealed with a ceremonial pipe. There the captains met the
        French-Canadian trader Toussaint Charbonneau and his young Shoshone wife Sacagawea, and Charbonneau
        became an interpreter. Sacagawea gave birth to Jean Baptiste on 11 February 1805, perhaps at the fort.
        The men repaired gear and dried meat, Clark drew a map from what the chief Sheheke told him, and
        before they left on 7 April the keelboat went back to St. Louis with specimens and a report on the
        peoples of the Missouri.""",
            date=when(1804, 10, end=(1805, 4, 7)), camera={"center": [-100.8, 47.0], "zoom": 6.4},
            entities=[polity(), ent("Fort Mandan", "Q1147514", role="winter quarters"),
                      ent("Sacagawea", "Q238960", role="joined with Charbonneau"), ent("Corps of Discovery", "Q5172576", role="wintering")])
    st.state("fort-pierre", state=None)
    st.state("outbound", line=chain(O_START, O_LOWER, O_PLAINS, O_MANDAN))
    st.state("fort-mandan", active=True, state="founded")
    st.put("corps", at=offset(FORT_MANDAN, east=-3_000, north=-3_000), move="explore", via=O_MANDAN[1:-1])
    conj(st)
    st.note(offset(FORT_MANDAN, east=-90_000, north=-60_000), "Keelboat sent home with specimens, April 1805", "event")

    # 5 ── spring-summer 1805
    st.step("great-falls", "The Great Falls portage", "April-July 1805", """
        From Fort Mandan the party went on westward in canoes and pirogues over water no American had
        documented. They reached the Great Falls of the Missouri on 13 June 1805; Hidatsa friends had warned
        of them, and Lewis went ahead to scout the cascades. Clark chose a portage route that began up Belt
        Creek, and the boats were hauled on crude wagons built on the spot. The carry was about eighteen miles
        and took thirty-one days. The party's large pirogue was left behind, two canoes were built to replace
        it, and the Corps went on upstream on 15 July. Around these weeks Sacagawea fell dangerously ill and
        recovered after drinking mineral water.""",
            date=when(1805, 4, 7, end=(1805, 7, 15)), camera={"center": [-107.0, 47.8], "zoom": 5.6},
            entities=[polity(), ent("Great Falls Portage", "Q5599166", role="18 miles in 31 days"),
                      ent("Sacagawea", "Q238960", role="interpreter; fell ill"), ent("Corps of Discovery", "Q5172576", role="portaging")])
    st.state("outbound", line=chain(O_START, O_LOWER, O_PLAINS, O_MANDAN, O_FALLS))
    st.state("great-falls", active=True, state="contested")
    st.put("corps", at=offset(GREAT_FALLS, east=-3_000, north=-3_000), move="explore", via=O_FALLS[1:-1], mlabel="west of the known maps")
    conj(st)
    st.note(offset(GREAT_FALLS, east=-160_000, north=-90_000), "Portage 13 June - 15 July", "event")

    # 6 ── July-August 1805
    st.step("lemhi", "Across the divide at Lemhi Pass", "July-August 1805", """
        Above the falls the river led south through the mountains to the Three Forks and then up the
        Beaverhead toward its headwaters. The Corps crossed the Continental Divide near Lemhi Pass, on the
        Montana-Idaho line at 2,247 metres, into the Shoshone country where Sacagawea had been born. Her
        presence, a woman with an infant, reassured the nations they met and she helped with diplomacy,
        though scholars stress she was an interpreter and not the expedition's guide. Beyond the pass the
        waters ran west toward the Columbia.""",
            date=when(1805, 7, 16, end=(1805, 8, 31)), camera={"center": [-112.5, 45.8], "zoom": 6.0},
            entities=[polity(), ent("Lemhi Pass", "Q6521136", role="the Continental Divide crossed"),
                      ent("Shoshone", "Q26774", role="Sacagawea's people"), ent("Sacagawea", "Q238960", role="interpreter"),
                      ent("Corps of Discovery", "Q5172576", role="crossing the divide")])
    st.state("great-falls", state=None)
    st.state("outbound", line=chain(O_START, O_LOWER, O_PLAINS, O_MANDAN, O_FALLS, O_DIVIDE))
    st.state("lemhi", active=True)
    st.state("three-forks", active=True)
    st.put("corps", at=offset(LEMHI_PASS, east=-5_000, north=3_000), move="explore", via=O_DIVIDE[1:-1])
    conj(st)
    st.note(offset(LEMHI_PASS, east=70_000, north=-30_000), "Waters beyond the pass run west", "label")

    # 7 ── September 1805
    st.step("lolo", "Over the Bitterroots by the Lolo Trail", "September 1805", """
        The Corps went north through the Bitterroot valley to Travelers' Rest, where they stopped from 9 to
        11 September, then took the Lolo Trail over the Bitterroot Range. The trail, the old route of the
        Nez Perce between the Bitterroot valley and Weippe Prairie, was followed under the guidance of Old
        Toby of the Shoshone through early snow. Lolo Pass, at 1,595 metres, is its highest point. The crossing
        was made in snow, and the Corps came down on foot and then took to canoes on the Clearwater, the
        first of the river legs that would carry them to the sea.""",
            date=when(1805, 9, 9, end=(1805, 10, 7)), camera={"center": [-115.5, 46.5], "zoom": 6.6},
            entities=[polity(), ent("Traveler's Rest", "Q7835974", role="9-11 September 1805"),
                      ent("Lolo Pass", "Q452977", role="highest point of the Lolo Trail"),
                      ent("Corps of Discovery", "Q5172576", role="crossing the Bitterroots")])
    st.state("lemhi", state=None)
    st.state("three-forks", state=None)
    st.state("outbound", line=chain(O_START, O_LOWER, O_PLAINS, O_MANDAN, O_FALLS, O_DIVIDE, O_BITTERROOT, O_LOLO))
    st.state("travelers-rest", active=True)
    st.state("lolo-pass", active=True)
    st.put("corps", at=offset(WEIPPE, east=3_000, north=-3_000), move="explore", via=O_BITTERROOT[1:] + O_LOLO[1:-1], mlabel="Old Toby of the Shoshone guides")
    conj(st)
    st.note(offset(LOLO_PASS, east=20_000, north=-40_000), "Snowbound crossing on foot", "event")

    # 8 ── October-November 1805
    st.step("columbia", "Down the Clearwater, Snake and Columbia", "October-November 1805", """
        In canoes the Corps ran down the Clearwater to the Snake and the Snake to the Columbia, past Celilo
        Falls and the confluence with the Willamette at today's Portland. On the lower river they used William
        Broughton's 1792 notes and maps to find their way, and the sight of Mount Hood and other volcanoes
        told them they were nearing the coast. On 7 November 1805 they sighted the Pacific Ocean for the first
        time and reached the shore about two weeks later.""",
            date=when(1805, 10, 8, end=(1805, 11, 7)), camera={"center": [-120.5, 46.0], "zoom": 5.8},
            entities=[polity(), ent("Corps of Discovery", "Q5172576", role="descending to the Pacific"),
                      ent("William Clark", "Q355348", role="mapped the river")])
    st.state("travelers-rest", state=None)
    st.state("lolo-pass", state=None)
    st.state("outbound", line=chain(O_START, O_LOWER, O_PLAINS, O_MANDAN, O_FALLS, O_DIVIDE, O_BITTERROOT, O_LOLO, O_CLEARWATER, O_COLUMBIA))
    st.put("corps", at=offset(CATHLAMET, east=3_000, north=-3_000), move="explore", via=O_CLEARWATER[1:] + O_COLUMBIA[1:-1], mlabel="Pacific sighted 7 Nov")
    conj(st)
    st.note(offset(PORTLAND, east=60_000, north=-70_000), "Mount Hood in sight", "label")
    st.state("far-west", active=True, area=FAR_WEST)

    # 9 ── winter 1805-06
    st.step("clatsop", "Fort Clatsop", "November 1805 - March 1806", """
        The party faced a second bitter winter, camped on the north side of the Columbia in a storm-wracked
        place Clark called Dismal Nitch. Elk, their main food, had retreated and they could not buy enough from
        their neighbours. On 24 November a majority voted to move to the south side near today's Astoria, and
        Sacagawea and York, enslaved by Clark, took part in the vote. They built Fort Clatsop two miles up the
        Netul River, partly to claim an American presence. Lewis filled his journals with botany; the men
        suffered colds and influenza. Chinook told them of trading ships, among them Captain Samuel Hill's, but
        no direct contact was made.""",
            date=when(1805, 11, 8, end=(1806, 3, 22)), camera={"center": [-123.6, 46.1], "zoom": 8.0},
            entities=[polity(), ent("Fort Clatsop", "Q1375324", role="winter quarters, 1805-06"),
                      ent("Sacagawea", "Q238960", role="voted on the site"), ent("Corps of Discovery", "Q5172576", role="wintering")])
    st.state("outbound", line=chain(O_START, O_LOWER, O_PLAINS, O_MANDAN, O_FALLS, O_DIVIDE, O_BITTERROOT, O_LOLO, O_CLEARWATER, O_COLUMBIA, O_COAST))
    st.state("fort-clatsop", active=True, state="founded")
    st.state("dismal-nitch", active=True)
    st.state("cape-disappointment", active=True)
    st.put("corps", at=offset(FORT_CLATSOP, east=-3_000, north=2_000), move="explore", via=O_COAST[1:-1], mlabel="north shore, then south")
    conj(st)
    st.note(offset(DISMAL_NITCH, east=-14_000, north=18_000), "Vote to cross the river, 24 Nov", "event")

    # 10 ── March-June 1806
    st.step("homeward", "Homeward up the Columbia", "23 March - June 1806", """
        On 23 March 1806, once the stormy weather had eased, the Corps left Fort Clatsop and began the journey
        home by canoe up the Columbia and then overland. Before leaving, Clark gave the Chinook a letter for
        the next ship's captain, the same Hill, who took it to Canton and had it forwarded, so that Jefferson
        received it before the explorers came back. At Camp Chopunnish on the north bank of the Clearwater in
        Idaho the men bought sixty-five horses, but snow still lay on the Bitterroots and blocked the
        crossing for weeks. On 11 April the Corps' dog Seaman was stolen and retrieved.""",
            date=when(1806, 3, 23, end=(1806, 6, 28)), camera={"center": [-119.5, 46.0], "zoom": 5.8},
            entities=[polity(), ent("Fort Clatsop", "Q1375324", role="left 23 March 1806"),
                      ent("Corps of Discovery", "Q5172576", role="starting home"), ent("Thomas Jefferson", "Q11812", role="got Clark's letter early")])
    st.state("fort-clatsop", state=None)
    st.state("dismal-nitch", state=None)
    st.state("cape-disappointment", state=None)
    st.state("camp-chopunnish", active=True)
    st.state("return-route", active=True, line=chain(R_COLUMBIA))
    st.put("corps", start=offset(FORT_CLATSOP, east=-3_000, north=2_000), at=offset(KAMIAH, east=-3_000, north=3_000), move="explore", via=R_COLUMBIA[1:-1], mlabel="65 horses bought")
    conj(st)
    st.note(offset(KAMIAH, east=-110_000, north=-50_000), "Seaman stolen and recovered, 11 April", "event")

    # 11 ── 30 June - 3 July 1806
    st.step("split", "The Corps divides at Travelers' Rest", "30 June - 3 July 1806", """
        Back over the Lolo Trail the Corps reached Travelers' Rest again from 30 June to 3 July. Here Lewis
        and Clark parted, planning to explore more of the country before meeting at the junction of the
        Yellowstone and the Missouri. Lewis went north to the Marias River, to study the country, with a few
        men. Clark turned south, retracing the route through the mountains toward the Three Forks, to reach
        the Yellowstone River and follow it down. The two parties kept apart until they reunited in August.""",
            date=when(1806, 6, 30, end=(1806, 7, 3)), camera={"center": [-112.5, 46.6], "zoom": 6.0},
            entities=[polity(), ent("Traveler's Rest", "Q7835974", role="the Corps split here, 1806"),
                      ent("Meriwether Lewis", "Q313492", role="to the Marias River"), ent("William Clark", "Q355348", role="to the Yellowstone")])
    st.state("camp-chopunnish", state=None)
    st.state("far-west", active=False)
    st.state("travelers-rest", active=True)
    st.state("return-route", line=chain(R_COLUMBIA, R_LOLO))
    st.state("lewis-route", active=True, line=chain(L_FALLS))
    st.state("clark-route", active=True, line=chain(C_SOUTH))
    st.put("corps", move="explore", via=R_LOLO[1:-1], at=offset(TRAVELERS_REST, east=0, north=-4_000), mlabel="over the Lolo Trail")
    conj(st)
    st.hide("corps")
    st.put("lewis", start=offset(TRAVELERS_REST, east=4_000, north=2_000), at=offset(GREAT_FALLS, east=-5_000, north=-3_000), move="explore", via=L_FALLS[1:-1], mlabel="to the Great Falls")
    conj(st)
    st.put("clark", start=offset(TRAVELERS_REST, east=-4_000, north=-2_000), at=offset(THREE_FORKS, east=-3_000, north=3_000), move="explore", via=C_SOUTH[1:-1], mlabel="south to the Three Forks")
    conj(st)
    st.note(offset(TRAVELERS_REST, east=-90_000, north=40_000), "Lewis and Clark divide the Corps", "event")

    # 12 ── July 1806
    st.step("marias", "Lewis on the Marias: the Two Medicine fight", "July 1806", """
        Lewis took a small party to explore the Marias River. In the Blackfeet country his group of four
        met some Blackfeet men, and in the night the Blackfeet tried to take the white men's weapons. In the
        struggle the soldiers killed two Blackfeet men. Lewis, George
        Drouillard and the two Field brothers fled more than a hundred miles in a day before camping again.
        Meanwhile Clark came down to the Yellowstone and into Crow country, where half his horses vanished one
        night without a Crow ever being seen.""",
            date=when(1806, 7, 4, end=(1806, 7, 31)), camera={"center": [-109.5, 47.0], "zoom": 5.0},
            entities=[polity(), ent("Meriwether Lewis", "Q313492", role="fought and fled"), ent("William Clark", "Q355348", role="lost half his horses to theft"),
                      ent("Corps of Discovery", "Q5172576", role="divided into two parties")])
    st.state("travelers-rest", state=None)
    st.state("two-medicine", active=True, state="contested")
    st.state("lewis-route", line=chain(L_FALLS, L_MARIAS))
    st.state("clark-route", line=chain(C_SOUTH, [THREE_FORKS, (-111.0, 45.7), LIVINGSTON, BILLINGS]))
    st.put("lewis", move="explore", via=L_MARIAS[1:-1], at=offset(TWO_MEDICINE, east=-3_000, north=-4_000), state="engaged", mlabel="Blackfeet attempt to steal arms")
    conj(st)
    st.put("clark", move="explore", via=[(-111.0, 45.7), LIVINGSTON], at=offset(BILLINGS, east=-3_000, north=-4_000), mlabel="down the Yellowstone")
    conj(st)
    st.note(offset(TWO_MEDICINE, east=80_000, north=55_000), "Two Blackfeet men killed in the struggle", "death")

    # 13 ── August 1806
    st.step("reunion", "The reunion at the Yellowstone's mouth", "August 1806", """
        Lewis fled back to the Missouri and went down it; Clark followed the Yellowstone down to its mouth. The two parties came together about 11
        August at the junction of the Yellowstone and the Missouri. In the reunion one of Clark's hunters,
        Pierre Cruzatte, took Lewis for an elk and shot him in the thigh. With the whole Corps together
        again, and the current in its favour, it was able to go home down the Missouri quickly.""",
            date=when(1806, 8, 1, end=(1806, 8, 12)), camera={"center": [-107.0, 47.2], "zoom": 5.4},
            entities=[polity(), ent("Meriwether Lewis", "Q313492", role="shot in the thigh by a hunter"),
                      ent("William Clark", "Q355348", role="came down the Yellowstone"), ent("Corps of Discovery", "Q5172576", role="reunited")])
    st.state("two-medicine", state=None)
    st.state("yellowstone-mouth", active=True, state="contested")
    st.state("lewis-route", line=chain(L_FALLS, L_MARIAS, L_HOME))
    st.state("clark-route", line=chain(C_SOUTH, C_YELLOWSTONE))
    st.put("lewis", move="explore", via=L_HOME[1:-1], at=offset(YELLOWSTONE_MOUTH, east=-5_000, north=3_000), state="wounded", mlabel="down the Missouri")
    conj(st)
    st.put("clark", move="explore", via=C_YELLOWSTONE[1:-1][3:], at=offset(YELLOWSTONE_MOUTH, east=4_000, north=-3_000))
    conj(st)

    # 14 ── August-September 1806
    st.step("st-louis", "Home to St. Louis", "12 August - 23 September 1806", """
        The reunited Corps went down the Missouri and reached St.
        Louis on 23 September 1806, six months after leaving the Pacific. They had made contact with some two
        dozen Native American nations and brought back maps, journals, plant and animal specimens and the Mandan
        chief Sheheke, whom they took east to visit the president. Jefferson told Congress only briefly of the
        success after two months. The journey made the new territory known, gave the United States a claim to
        the Columbia country and opened the Missouri and Pacific to later trade and exploration.""",
            date=when(1806, 8, 12, end=(1806, 9, 23)), camera={"center": [-97.0, 42.5], "zoom": 4.4},
            entities=[polity("claimed the Columbia country"), ent("St. Louis", "Q38022", role="arrived 23 September 1806"),
                      ent("Corps of Discovery", "Q5172576", role="returned"), ent("Thomas Jefferson", "Q11812", role="sponsor"),
                      ent("Louisiana Purchase", "Q193155", role="the land that was explored")])
    st.state("yellowstone-mouth", state=None)
    st.state("far-west", active=False)
    st.state("return-route", line=chain(R_COLUMBIA, R_LOLO))
    st.state("home-route", active=True, line=chain(HOME))
    st.hide("lewis")
    st.hide("clark")
    st.put("corps", start=offset(YELLOWSTONE_MOUTH, east=0, north=0), at=offset(ST_LOUIS, east=3_000, north=3_000), move="explore", via=HOME[1:-1], mlabel="arrived 23 Sept")
    conj(st)
    st.note(offset(ST_LOUIS, east=-90_000, north=-60_000), "23 September 1806: the Corps is home", "event")

    # ── features ────────────────────────────────────────────────────────────
    features = [
        site("camp-dubois", CAMP_DUBOIS, "Camp Dubois", "Camp Dubois", "Q2935211"),
        city("st-charles", ST_CHARLES, "St. Charles", "us", "St. Charles", "Q773432"),
        city("st-louis", ST_LOUIS, "St. Louis", "us", "St. Louis", "Q38022"),
        site("floyd-bluff", offset(SIOUX_CITY, east=0, north=0), "Floyd's Bluff: Sergeant Floyd buried", "Charles Floyd", "Q1064378", conjectural=True),
        {"id": "fort-pierre", "kind": "site", "label": "Council with the Lakota (Bad River)", "at": list(FORT_PIERRE), "active": False, "conjectural": True},
        site("fort-mandan", FORT_MANDAN, "Fort Mandan", "Fort Mandan", "Q1147514"),
        site("great-falls", GREAT_FALLS, "Great Falls Portage", "Great Falls Portage", "Q5599166"),
        {"id": "three-forks", "kind": "site", "label": "Three Forks", "at": list(THREE_FORKS), "active": False},
        city("lemhi", LEMHI_PASS, "Lemhi Pass", "us", "Lemhi Pass", "Q6521136", kind="pass"),
        site("travelers-rest", TRAVELERS_REST, "Travelers' Rest", "Traveler's Rest", "Q7835974"),
        city("lolo-pass", LOLO_PASS, "Lolo Pass", "us", "Lolo Pass", "Q452977", kind="pass"),
        {"id": "dismal-nitch", "kind": "site", "label": "Dismal Nitch", "at": list(DISMAL_NITCH), "active": False, "conjectural": True},
        {"id": "cape-disappointment", "kind": "site", "label": "Cape Disappointment", "at": list(CAPE_DISAPPOINTMENT), "active": False},
        site("fort-clatsop", FORT_CLATSOP, "Fort Clatsop", "Fort Clatsop", "Q1375324"),
        {"id": "camp-chopunnish", "kind": "site", "label": "Camp Chopunnish (approximate)", "at": list(KAMIAH), "active": False, "conjectural": True},
        {"id": "two-medicine", "kind": "site", "label": "Two Medicine fight (site approximate)", "at": list(TWO_MEDICINE), "active": False, "conjectural": True},
        {"id": "yellowstone-mouth", "kind": "site", "label": "Yellowstone-Missouri junction", "at": list(YELLOWSTONE_MOUTH), "active": False, "conjectural": True},
        march("outbound", "The Corps' route west, 1804-05", chain(*OUT), side="us", route_kind="voyage"),
        march("return-route", "Return to Travelers' Rest, 1806", chain(R_COLUMBIA, R_LOLO), side="us", route_kind="voyage"),
        march("lewis-route", "Lewis: Great Falls and the Marias, 1806", chain(L_FALLS, L_MARIAS, L_HOME), side="us", route_kind="voyage"),
        march("clark-route", "Clark: the Yellowstone, 1806", chain(C_SOUTH, C_YELLOWSTONE), side="us", route_kind="voyage"),
        march("home-route", "Down the Missouri to St. Louis, 1806", chain(HOME), side="us", route_kind="voyage"),
        region("louisiana", "influence", "The Missouri country (schematic)", MISSOURI_COUNTRY, side="us"),
        region("far-west", "extent", "Country beyond the divide (schematic)", FAR_WEST, side="us"),
    ]

    return st.doc(
        schema=3, slug="lewis-and-clark-expedition", kind="exploration",
        entity={"name": "Meriwether Lewis", "wikidata": "Q313492"},  # the expedition (Q505802) is not in the atlas; voyages attach to their leader
        title="The Lewis and Clark Expedition, 1804-1806", date_label="1804-1806", year=1804,
        period={"start": {"year": 1804, "month": 5}, "end": {"year": 1806, "month": 9}},
        camera={"center": [-103.0, 43.5], "zoom": 3.7},
        intro="""After the Louisiana Purchase of 1803, President Thomas Jefferson sent a small military party under
        Captain Meriwether Lewis and Lieutenant William Clark to follow the Missouri to its source, cross the
        mountains and find a practical route to the Pacific. The Corps of Discovery left Camp Dubois, Illinois,
        on 14 May 1804, wintered with the Mandan, met the Shoshone on the far side of the Continental Divide,
        came down the Columbia to the ocean and spent a second winter at Fort Clatsop. In 1806 they came back
        by nearly the same road, divided to explore the Marias and Yellowstone rivers, and reached St. Louis
        on 23 September. This map follows them step by step along the rivers and passes the sources name.""",
        outcome="The Corps returned with maps, specimens and knowledge of some two dozen peoples and gave the United States a claim to the Columbia country.",
        uncertainty="""Every river and trail line is reconstructed from named towns, passes and rivers on today's map, not
        from the journals' day-by-day positions, so all routes are conjectural. The Two Medicine fight site, Dismal
        Nitch, Camp Chopunnish, the Marias and Yellowstone junction points and all unit positions are approximate. The
        two shaded areas are schematic, not borders. The sources vary on the size of the Corps (as many as 45
        members), and place the reunion of Lewis and Clark near the Yellowstone's mouth on 11 August, with one
        article putting it at Sanish, North Dakota. Sacagawea's illness is dated by the source to the Marias River
        on 16 June, which sits oddly with the Great Falls date and is left loose. Dates of Lemhi Pass and the
        Lolo crossing are given only as the sources round them.""",
        legend=[{"swatch": "#1d4ed8", "label": "Route west and home (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Return and 1806 split routes", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Area crossed (schematic)", "style": "fill"},
                {"swatch": "#166534", "label": "Camps, forts and passes", "style": "dot"}],
        sources=[{"title": "Lewis and Clark Expedition - Wikipedia", "url": "https://en.wikipedia.org/wiki/Lewis_and_Clark_Expedition", "kind": "web"},
                 {"title": "Fort Mandan - Wikipedia", "url": "https://en.wikipedia.org/wiki/Fort_Mandan", "kind": "web"},
                 {"title": "Great Falls Portage - Wikipedia", "url": "https://en.wikipedia.org/wiki/Great_Falls_Portage", "kind": "web"},
                 {"title": "Lolo Pass - Wikipedia", "url": "https://en.wikipedia.org/wiki/Lolo_Pass_(Idaho-Montana)", "kind": "web"}],
        sides=[{"id": "us", "name": "United States", "color": "#1d4ed8", "polity": {"name": US[0], "wikidata": US[1]}}],
        units=[{"id": "corps", "side": "us", "kind": "expedition", "label": "Corps of Discovery"},
               {"id": "lewis", "side": "us", "kind": "group", "label": "Lewis's party"},
               {"id": "clark", "side": "us", "kind": "group", "label": "Clark's party"}],
        features=features,
    )
