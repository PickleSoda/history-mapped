"""Expulsion of the Acadians, 1755-1764 — map story builder (schema 3, migration).
Sources: the Wikipedia article "Expulsion of the Acadians", read through `brief` and `research`.
Anchors: Fort Beauséjour, Louisbourg and Acadia from their P625; towns from OSM/Wikidata points.
Reconstructed: every sea lane, the refugee and return routes, and the hulls of settled and cleared land."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

ANNAPOLIS = (-65.516, 44.742)
GRANDPRE = (-64.306, 45.105)
WINDSOR = (-64.136, 44.991)
BEAUSEJOUR = (-64.2916, 45.8646)
MONCTON = (-64.78, 46.09)
HALIFAX = (-63.586, 44.649)
LOUISBOURG = (-59.985, 45.8925)
PORTLAJOYE = (-63.135, 46.195)
SAINTJOHN = (-66.059, 45.279)
FREDERICTON = (-66.64, 45.96)
MIRAMICHI = (-65.47, 47.03)
GASPE = (-64.5, 48.83)
RESTIGOUCHE = (-66.68, 48.01)
CAPESABLE = (-65.62, 43.39)
BOSTON = (-71.058, 42.359)
HARTFORD = (-72.673, 41.766)
NEWYORK = (-74.006, 40.713)
PHILADELPHIA = (-75.164, 39.953)
BALTIMORE = (-76.611, 39.291)
WILLIAMSBURG = (-76.70, 37.271)
CHARLESTON = (-79.940, 32.788)
SAVANNAH = (-81.092, 32.079)
NEWORLEANS = (-90.063, 29.957)
NANTES = (-1.554, 47.219)
STMALO = (-2.026, 48.650)
BELLEILE = (-3.197, 47.334)
FALMOUTH = (-5.069, 50.155)

# Sea lanes (conjectural; the sources name destinations, not tracks)
MINAS = [(-64.2, 45.22), (-64.3, 45.31), (-64.44, 45.355), (-64.7, 45.25)]  # Minas Basin, Minas Passage, Minas Channel
FUNDY_OUT = [GRANDPRE] + MINAS + [(-65.60, 44.95), (-66.5, 44.4), (-66.60, 43.40), (-68.0, 42.8)]
# Chignecto convoy (13 October 1755, bound for South Carolina and Georgia): Cumberland Basin and Chignecto Bay into the Bay of Fundy
CHIG_OUT = [BEAUSEJOUR, (-64.34, 45.835), (-64.40, 45.79), (-64.48, 45.72), (-64.67, 45.62), (-64.9, 45.52), (-65.05, 45.32),
            (-65.60, 44.95), (-66.5, 44.4), (-66.60, 43.40), (-68.0, 42.8)]
ANNAPOLIS_GUT = [(-65.82, 44.70), (-65.70, 44.66), ANNAPOLIS]  # in through Digby Gut
TO_NE = [(-68.0, 42.8), (-70.2, 42.2), BOSTON]
TO_CT = [(-70.2, 41.5), (-72.1, 41.2), (-72.9, 41.25)]
# Southbound outside Nantucket, Long Island, the Jersey shore, Delmarva and the Carolina capes
SOUTHBOUND = [(-68.0, 42.8), (-69.6, 41.2), (-71.0, 40.9), (-73.0, 40.4), (-73.8, 40.1), (-74.2, 39.3),
              (-74.7, 38.75), (-74.9, 38.0), (-75.6, 36.9), (-75.3, 35.4), (-75.35, 35.05), (-76.3, 34.4),
              (-77.8, 33.6), (-79.3, 32.6), CHARLESTON]
# Northbound from Georgia and Carolina back into the Bay of Fundy
RETURN_N = [SAVANNAH, (-80.7, 31.9), (-79.7, 32.55), (-77.8, 33.6), (-76.3, 34.4), (-75.35, 35.05), (-75.3, 35.4),
            (-75.6, 36.9), (-74.9, 38.0), (-74.7, 38.75), (-74.2, 39.3), (-73.8, 40.1), (-73.0, 40.4), (-71.0, 40.9),
            (-69.6, 41.2), (-68.0, 42.8), (-66.6, 43.4), (-66.6, 44.3)] + ANNAPOLIS_GUT
# Port-la-Joye out through Northumberland Strait and the Strait of Canso (where one transport was wrecked)
FR_PEI = [PORTLAJOYE, (-63.15, 46.1), (-63.1, 45.98), (-62.7, 45.85), (-61.95, 46.0), (-61.55, 45.8),
          (-61.42, 45.66), (-61.36, 45.58), (-61.27, 45.5), (-61.05, 45.45), (-60.8, 45.38), (-60.4, 45.3), (-58.5, 45.8)]
# Halifax round Cape Sable to the Saint John (Monckton detached a force to Cape Sable en route)
TO_SJ = [HALIFAX, (-63.53, 44.47), (-64.2, 44.1), (-64.6, 43.85), (-65.6, 43.25), (-66.4, 43.35), (-66.6, 44.3), SAINTJOHN]
# Louisbourg round Cape North to Gaspé Bay, then a detachment to Miramichi Bay
MIRAMICHI_BAY = (-64.9, 47.17)
GULF_RAID = [LOUISBOURG, (-59.75, 46.05), (-59.95, 46.6), (-60.0, 47.35), (-62.0, 48.0), (-63.9, 48.6),
             (-64.1, 48.68), (-64.3, 48.74), GASPE]
GULF_MIRA = [GASPE, (-64.3, 48.74), (-64.1, 48.65), (-63.95, 48.4), (-64.3, 47.9), (-64.6, 47.4), MIRAMICHI_BAY]
FRENCH_SHORE = (-66.0, 44.2)
ATLANTIC = [(-58.5, 45.8), (-50.0, 46.5), (-30.0, 47.5), (-12.0, 47.8), (-5.8, 48.4)]
TO_STMALO = [(-5.8, 48.4), (-3.6, 48.9), STMALO]
TO_NANTES = [(-5.8, 48.4), (-4.5, 47.5), BELLEILE, (-2.4, 47.1)]
RESTI = [MIRAMICHI, (-65.1, 47.1), MIRAMICHI_BAY, (-64.6, 47.4), (-64.3, 47.9), (-64.55, 48.12), (-65.0, 47.97),
         (-65.6, 47.88), (-66.1, 48.02), (-66.38, 48.085), (-66.55, 48.05), RESTIGOUCHE]
SJ_RIVER = [SAINTJOHN, (-66.2, 45.45), (-66.3, 45.7), FREDERICTON]
LOU_FR = [LOUISBOURG, (-58.5, 45.8)]

BRIT = ("Kingdom of Great Britain", "Q161885")
BAM = ("British America", "Q258532")

def build() -> dict:
    st = Story()

    st.step("eve", "Acadia in 1755", "Summer 1755",
            """After Britain took Acadia in 1713 the French-speaking settlers on the Bay of Fundy and at Chignecto never gave the unconditional oath of loyalty that London wanted. They had negotiated a conditional, neutral one, and many were bound to their Mi'kmaq neighbours by marriage. With the Seven Years' War opening in North America, Governor Charles Lawrence and the Nova Scotia Council saw them as a military threat: some had helped supply the French fortresses of Louisbourg and Beauséjour, and in the council's view Acadian civilians had provided intelligence, sanctuary and logistical support while others fought the British. After the British captured Beauséjour, Lawrence and the council ordered all Acadians expelled, without distinguishing those who had stayed neutral from those who had taken up arms.""",
            date=when(1755, 6), camera={"center": [-64.8, 45.6], "zoom": 5.6},
            entities=[ent(*BRIT, role="ruled Nova Scotia", show=True),
                      ent("Acadia", "Q2822228", role="the colony's old territory"),
                      ent("Charles Lawrence", "Q2959594", role="governor of Nova Scotia"),
                      ent("Fort Beauséjour", "Q844533", role="French fort at Chignecto")])
    st.state("settle-fundy", active=True, state="held")
    st.state("settle-chig", active=True, state="held")
    st.state("beausejour", active=True)
    st.state("annapolis", active=True)
    st.state("grandpre", active=True)
    st.state("louisbourg", active=True)

    st.step("fundy", "The Bay of Fundy roundup", "August to December 1755",
            """On 10 August 1755 the first wave began at Chignecto and moved to Grand-Pré, Piziquid (Windsor) and Annapolis Royal. John Winslow seized 400 men at Fort Cumberland, and at Grand-Pré 418 males aged ten and older were imprisoned in the church for five weeks; their families were deported with them. Monckton at Chignecto and Winslow at Grand-Pré burned the villages to prevent a return, Winslow recording 255 homes and 276 barns, but the buildings at Piziquid were left standing. At Annapolis Royal the Acadians were embarked in December, and those aboard the Pembroke seized the ship. Some escaped toward the Saint John and Petitcodiac rivers and the Miramichi. Acadians and Mi'kmaq won the Battle of Petitcodiac that year, but the deportations went on, and in November George Scott led 700 troops against Memramcook.""",
            date=when(1755, 8, end=(1755, 12)), camera={"center": [-65.0, 45.4], "zoom": 6.0},
            entities=[ent(*BRIT, role="deporting power", show=True)])
    st.state("settle-fundy", state="destroyed")
    st.state("settle-chig", state="destroyed")
    st.state("route-fundy", active=True, line=sea_chain(FUNDY_OUT))
    st.put("brit-army", start=list(BEAUSEJOUR), at=list(GRANDPRE), move="sail",
           via=[(-64.34, 45.835), (-64.40, 45.79), (-64.48, 45.72), (-64.67, 45.62), (-64.9, 45.52), (-65.05, 45.32), (-64.85, 45.22)] + MINAS[::-1])
    conj(st)
    st.put("fleet1", start=list(GRANDPRE), at=list(ANNAPOLIS), move="sail", via=MINAS + [(-65.6, 44.95)] + ANNAPOLIS_GUT[:-1])
    conj(st)

    st.step("colonies", "Scattered among the Thirteen Colonies", "Late 1755 to 1756",
            """The transports carried the exiles to colonies from Massachusetts to Georgia: about 2,000 landed in Massachusetts and about 1,000 went to Maryland, Connecticut prepared for 700 and Pennsylvania took in 500. In Massachusetts, William Shirley, who had ordered their deportation, kept them from landing for four winter months, and half died of cold and starvation aboard the ships. Virginia refused to accept the Acadians sent to it; they were detained at Williamsburg, where hundreds died, and later sent on to Britain. About 1,400 settled in the Carolinas and Georgia; those who had resisted most, particularly the people of Chignecto, were reported to have been sent there. In Massachusetts some men and women were forced into servitude, and children were taken from their parents and placed with families across the colony.""",
            date=when(1755, 11, end=(1756, 3)), camera={"center": [-73.0, 40.0], "zoom": 4.4},
            entities=[ent(*BAM, role="received the exiles", show=True)])
    st.state("route-ne", active=True, line=sea_chain(FUNDY_OUT, TO_NE))
    st.state("route-south", active=True, line=sea_chain(CHIG_OUT, SOUTHBOUND))
    st.state("boston", active=True); st.state("baltimore", active=True); st.state("charleston", active=True)
    st.state("philadelphia", active=True); st.state("savannah", active=True); st.state("williamsburg", active=True)
    st.put("fleet1", at=list(BOSTON), move="sail", via=ANNAPOLIS_GUT[-2::-1] + FUNDY_OUT[-3:] + [(-70.2, 42.2)])
    conj(st)
    st.put("exiles-south", start=list(BEAUSEJOUR), at=list(CHARLESTON), move="sail", via=CHIG_OUT[1:] + SOUTHBOUND[1:-1])
    conj(st)
    st.hide("brit-army")

    st.step("resist", "Resistance and refuge", "1756 to 1757",
            """Some Acadians slipped away, and the French officer Charles Deschamps de Boishébert led the Mi'kmaq and the Acadians in a guerrilla war. About 55 who had escaped the deportation at Annapolis Royal are reported to have reached the Cape Sable region and joined raids on Lunenburg, which Acadians and Mi'kmaq raided nine times in three years. Partisans ambushed soldiers outside Fort Edward in September 1756, raided Fort Edward and Fort Cumberland in April 1757 and won at Bloody Creek that year. In the colonies, exiles refused to stay in the rural communities they had been assigned and drifted into port cities, and some threatened to go north to French-held regions.""",
            date=when(1756, 3, end=(1757, 12)), camera={"center": [-65.5, 45.3], "zoom": 5.6},
            entities=[ent("Charles Deschamps de Boishébert et de Raffetot", "Q2958896", role="led refugees and partisans"),
                      ent("Jean-Baptiste Cope", "Q6168886", role="Mi'kmaq chief allied to France")])
    st.state("refuge", active=True, area=hull(MIRAMICHI, RESTIGOUCHE, (-65.6, 47.5), km=20))
    st.state("route-ne", active=False); st.state("route-south", active=False); st.state("route-fundy", active=False)
    st.state("boston", active=False); st.state("baltimore", active=False); st.state("charleston", active=False)
    st.state("philadelphia", active=False); st.state("savannah", active=False); st.state("williamsburg", active=False)
    st.hide("fleet1"); st.hide("exiles-south")
    st.put("refugees", start=list(BEAUSEJOUR), at=list(MIRAMICHI), move="migrate",
           via=[MONCTON, (-65.0, 46.5)])
    conj(st)
    st.put("fugitives", start=list(ANNAPOLIS), at=list(CAPESABLE), move="migrate", via=[(-65.55, 44.1)])
    conj(st)

    st.step("south", "Georgia and Carolina exiles try to go home", "1756 to 1757",
            """Under the leadership of Jacques Maurice Vigneau of Baie Verte, most of the Acadians in Georgia received passports from the governor, John Reynolds, letting them leave the colony, and South Carolina followed, supplying two vessels. After running aground repeatedly, some set out for the Bay of Fundy and were captured and imprisoned on the way; only 900 reached Acadia, less than half of those who had begun the voyage. The South Carolina Gazette reported that in February about 30 Acadians, among them Alexandre Broussard, brother of Joseph Broussard, fled the island where they were confined. About a dozen are recorded as reaching Acadia after an overland journey of some 6,800 km.""",
            date=when(1756, 4, end=(1757, 12)), camera={"center": [-72.0, 39.0], "zoom": 4.1},
            entities=[ent(*BAM, role="the colonies they left", show=True)])
    st.state("savannah", active=True); st.state("charleston", active=True)
    st.state("route-return", active=True, line=sea_chain(RETURN_N))
    st.put("returnees", start=list(SAVANNAH), at=list(ANNAPOLIS), move="sail", via=RETURN_N[1:-1])
    conj(st)

    st.step("louisbourg", "Louisbourg falls and the second wave begins", "June to autumn 1758",
            """After the Siege of Louisbourg of summer 1758 the British dropped the policy of sending the Acadians to the Thirteen Colonies and began deporting them directly to France. Thousands were deported from Île Saint-Jean and Île Royale. The transports Duke William, Violet and Ruby sank on the way to France in 1758 with hundreds of deportees aboard, and the loss of Violet and Duke William brought the highest death toll of the expulsion. The Île Saint-Jean campaign had the largest share of deaths among the deported. Hundreds of Île Royale Acadians instead fled to one of Boishébert's refugee camps south of the Baie des Chaleurs.""",
            date=when(1758, 7, end=(1758, 12)), camera={"center": [-30.0, 47.0], "zoom": 2.9},
            entities=[ent("Siege of Louisbourg", "Q3050672", role="opened the second wave", show=False),
                      ent(*BRIT, role="deporting power", show=True)])
    st.state("route-france", active=True, line=sea_chain(FR_PEI, ATLANTIC, TO_STMALO))
    st.state("stmalo", active=True); st.state("portlajoye", active=True)
    st.state("wreck", active=True, state="destroyed")
    st.state("refuge", active=False)
    st.state("route-return", active=False); st.state("savannah", active=False); st.state("charleston", active=False)
    st.hide("refugees"); st.hide("fugitives"); st.hide("returnees")
    st.put("exiles-france", start=list(PORTLAJOYE), at=list(STMALO), move="sail",
           via=FR_PEI[1:] + ATLANTIC[1:] + [(-3.6, 48.9)])
    conj(st)

    st.step("petitcodiac", "Rangers on the Petitcodiac and in the Gulf", "June to November 1758",
            """The British moved against Acadians who lived along the Petitcodiac or had taken refuge there from the earlier deportations. From June to November, Benoni Danks and Gorham's Rangers carried out the operation, Danks waging frontier warfare contrary to Governor Lawrence's direction. On 1 July Danks began pursuing Acadians on the river; near present-day Moncton his Rangers ambushed about 30 led by Joseph Broussard dit Beausoleil, of whom three were killed and scalped and the rest captured, and Broussard was seriously wounded. In September Charles Hardy and James Wolfe took 1,500 troops in nine vessels to Gaspé Bay and sent parties to Miramichi Bay, Grande-Rivière, Pabos and Mont-Louis; over the following weeks Hardy destroyed about 200 fishing vessels and took about 200 prisoners.""",
            date=when(1758, 7, end=(1758, 11)), camera={"center": [-64.5, 47.0], "zoom": 5.3},
            entities=[ent("Benoni Danks", "Q2896405", role="ranger captain"),
                      ent("James Wolfe", "Q379812", role="led the troops on the Gulf raid"),
                      ent("Charles Hardy", "Q2959316", role="commanded the naval force"),
                      ent("Joseph Broussard", "Q2038237", role="Acadian resistance leader")])
    st.state("route-france", active=False)
    st.state("stmalo", active=False); st.state("portlajoye", active=False)
    st.state("wreck", active=False)
    st.hide("exiles-france")
    st.state("route-gulf", active=True, line=sea_chain(GULF_RAID, GULF_MIRA))
    st.state("settle-petit", active=True, state="destroyed", area=hull(BEAUSEJOUR, MONCTON, km=12))
    st.put("rangers", start=list(BEAUSEJOUR), at=list(MONCTON), move="march", via=[(-64.5, 45.95)])
    conj(st)
    st.put("gulf-force", start=list(LOUISBOURG), at=list(GASPE), move="sail", via=GULF_RAID[1:-1])
    conj(st)

    st.step("saintjohn", "Up the Saint John River", "Autumn 1758 to February 1759",
            """Colonel Robert Monckton led British soldiers, with New England Rangers, up the Saint John River to destroy the Acadian settlements, raiding from the river's mouth, where Fort Frederick was built, through Grimross and Jemseg to the largest village, Sainte-Anne des Pays-Bas. On 18 February 1759 Lieutenant Moses Hazen and a party of Rangers, acting contrary to Governor Lawrence's direction, pillaged and burned its 147 buildings and two Catholic churches, in what has become known as the 'Ste Anne's Massacre'. Only a handful of Acadians were found there, as most had already fled north with their families. The Acadian militia under Joseph Godin-Bellefontaine ambushed the Rangers but was overwhelmed, and Godin refused to swear an oath even as the Rangers tortured and killed his daughter and three of his grandchildren in front of him. Most of the river's Acadians were refugees from the earlier deportations. The Acadians and Maliseet of the river surrendered after the fall of Quebec in September 1759, but in 1761 there were still 42 Acadians at Sainte-Anne and 10–12 at Grimross.""",
            date=when(1759, 2), camera={"center": [-65.8, 46.0], "zoom": 6.4},
            entities=[ent("Robert Monckton", "Q3435942", role="led the expedition"),
                      ent("Moses Hazen", "Q3324755", role="ranger lieutenant")])
    st.state("route-gulf", active=False)
    st.state("route-sj", active=True, line=chain(SJ_RIVER))
    st.state("settle-sj", active=True, state="destroyed", area=hull(SAINTJOHN, FREDERICTON, km=12))
    st.state("saintjohn-c", active=True); st.state("sainteanne", active=True, state="burning")
    st.hide("gulf-force"); st.hide("rangers")
    st.put("brit-army", start=list(HALIFAX), at=list(SAINTJOHN), move="sail", via=TO_SJ[1:-1])
    conj(st)
    st.put("brit-army", at=list(FREDERICTON), move="march", via=SJ_RIVER[1:-1])
    conj(st)

    st.step("restigouche", "The refugee camp at Restigouche", "1760 to late 1761",
            """Acadians took refuge along the Baie des Chaleurs and the Restigouche River, where Boishébert had a refugee camp at Petit-Rochelle, probably near present-day Pointe-à-la-Croix. Several hundred Acadians were captured at the camp: over 330 in late 1761, the year after the Battle of Restigouche, by Captain Roderick Mackenzie and his force, though another account ties the capture to the 1760 battle itself. Meanwhile, from 1760, much of the Acadians' former land was granted to New England Planters.""",
            date=when(1761, 10, end=(1761, 12)), camera={"center": [-66.0, 47.9], "zoom": 6.0},
            entities=[ent("Charles Deschamps de Boishébert et de Raffetot", "Q2958896", role="had a refugee camp at Petit-Rochelle")])
    st.state("route-sj", active=False); st.state("settle-sj", active=True, state="destroyed")
    st.state("sainteanne", active=False); st.state("saintjohn-c", active=False)
    st.hide("brit-army")
    st.state("refuge", active=True, state="captured", by="brit", area=hull(RESTIGOUCHE, (-65.2, 48.0), km=15))
    st.state("route-resti", active=True, line=sea_chain(RESTI))
    st.put("refugees", start=list(MIRAMICHI), at=list(RESTIGOUCHE), move="migrate", via=RESTI[1:-1])
    conj(st)

    st.step("france", "Exile in Britain and France", "1763",
            """The Acadians Virginia had refused, sent on to Britain, were held there as prisoners until the Treaty of Paris in 1763. Many Acadians sent to Britain were housed in crowded warehouses and subject to plagues, while others were allowed to join local communities. About 3,000 Acadian refugees eventually gathered in France's port cities and went to Nantes. After the treaty, 78 families were settled on Belle-Île-en-Mer off Brittany, and Louis XV offered land in Poitou to 626 families, in a region they called La Grande Ligne. About 1,500 Acadians accepted, but the land proved infertile, and by the end of 1775 most had left.""",
            date=when(1763, 2), camera={"center": [-3.5, 48.0], "zoom": 5.2},
            entities=[ent("Kingdom of Great Britain", "Q161885", role="held prisoners until 1763", show=True)])
    st.state("route-resti", active=False); st.state("refuge", active=False)
    st.state("stmalo", active=True); st.state("nantes", active=True); st.state("belleile", active=True)
    st.state("poitou", active=True, state="new", area=hull((-0.9, 46.6), (0.2, 46.9), (-0.3, 46.3), km=15))
    st.hide("refugees")
    st.put("exiles-france", start=list(STMALO), at=list(NANTES), move="migrate", via=[(-2.4, 47.9)])
    conj(st)

    st.step("order", "The order-in-council of 1764", "11 July 1764",
            """On 11 July 1764 the British government allowed the Acadians to return to British territory in small isolated groups, provided each took an unqualified oath. Their lands had been forfeited and were often already granted to the New England Planters, so many became fishermen on the west coast of Nova Scotia, the French Shore, and the British authorities scattered others in groups along the shores of eastern New Brunswick and the Gulf of St. Lawrence. A 1764 census counted 2,600 Acadians who had eluded capture still in Nova Scotia. Of an estimated 14,100 Acadians, about 11,500 had been deported and 5,000 of them had died. Many of those deported to Britain and France later went to Spanish Louisiana, where 'Acadians' eventually became 'Cajuns'.""",
            date=when(1764, 7), camera={"center": [-64.5, 45.5], "zoom": 5.4},
            entities=[ent(*BRIT, role="issued the order", show=True)])
    st.state("stmalo", active=False); st.state("nantes", active=False); st.state("belleile", active=False)
    st.state("poitou", active=False)
    st.state("french-shore", active=True, state="new")
    st.hide("exiles-france")
    st.put("settlers", start=list(HALIFAX), at=list(FRENCH_SHORE), move="migrate", via=[(-64.3, 44.75), (-65.2, 44.4)])
    conj(st)

    features = [
        city("annapolis", ANNAPOLIS, "Annapolis Royal", name="Annapolis Royal", kind="town"),
        city("grandpre", GRANDPRE, "Grand-Pré", name="Grand-Pré", kind="town"),
        site("beausejour", BEAUSEJOUR, "Fort Beauséjour", "Fort Beauséjour", "Q844533"),
        city("louisbourg", LOUISBOURG, "Louisbourg", name="Fortress of Louisbourg", qid="Q540062", kind="city"),
        city("portlajoye", PORTLAJOYE, "Port-la-Joye", name="Port-la-Joye", kind="port"),
        city("saintjohn-c", SAINTJOHN, "Saint John", name="Saint John", kind="port"),
        city("sainteanne", FREDERICTON, "Sainte-Anne des Pays-Bas", name="Sainte-Anne des Pays-Bas", kind="town"),
        city("boston", BOSTON, "Boston", name="Boston", kind="port"),
        city("philadelphia", PHILADELPHIA, "Philadelphia", name="Philadelphia", kind="port"),
        city("baltimore", BALTIMORE, "Baltimore", name="Baltimore", kind="port"),
        city("williamsburg", WILLIAMSBURG, "Williamsburg", name="Williamsburg", kind="town"),
        city("charleston", CHARLESTON, "Charleston", name="Charleston", kind="port"),
        city("savannah", SAVANNAH, "Savannah", name="Savannah", kind="port"),
        city("stmalo", STMALO, "Saint-Malo", name="Saint-Malo", kind="port"),
        city("nantes", NANTES, "Nantes", name="Nantes", kind="port"),
        city("belleile", BELLEILE, "Belle-Île-en-Mer", name="Belle-Île", kind="port"),
        site("wreck", (-30.0, 47.5), "Ships lost at sea, 1758", "Wreck of Violet and Duke William", None),
        march("route-fundy", "Out of the Bay of Fundy", sea_chain(FUNDY_OUT), route_kind="migration"),
        march("route-ne", "To Massachusetts", sea_chain(FUNDY_OUT, TO_NE), route_kind="migration"),
        march("route-south", "To the southern colonies", sea_chain(CHIG_OUT, SOUTHBOUND), route_kind="migration"),
        march("route-france", "To Saint-Malo, 1758", sea_chain(FR_PEI, ATLANTIC, TO_STMALO), route_kind="migration"),
        march("route-gulf", "Gulf of St. Lawrence raid, 1758", sea_chain(GULF_RAID, GULF_MIRA), route_kind="campaign"),
        march("route-sj", "Saint John River campaign", chain(SJ_RIVER), route_kind="campaign"),
        march("route-resti", "Flight to Restigouche", sea_chain(RESTI), route_kind="migration"),
        march("route-return", "Attempt to return north", sea_chain(RETURN_N), route_kind="migration"),
        region("settle-fundy", "extent", "Acadian lands on the Fundy shore", hull(ANNAPOLIS, GRANDPRE, WINDSOR, km=12), side="acad"),
        region("settle-chig", "extent", "Chignecto settlements", hull(BEAUSEJOUR, (-64.55, 45.97), km=12), side="acad"),
        region("settle-petit", "front", "Petitcodiac settlements", hull(BEAUSEJOUR, MONCTON, km=12), side="acad"),
        region("settle-sj", "front", "Saint John valley settlements", hull(SAINTJOHN, FREDERICTON, km=12), side="acad"),
        region("refuge", "extent", "Refugee camps", hull(MIRAMICHI, RESTIGOUCHE, (-65.6, 47.5), km=20), side="acad"),
        region("poitou", "extent", "Poitou resettlement", hull((-0.9, 46.6), (0.2, 46.9), (-0.3, 46.3), km=15), side="acad"),
        region("french-shore", "extent", "French Shore fishing settlements", hull((-65.98, 44.43), (-66.14, 44.2), (-66.12, 43.84), km=10), side="acad"),
    ]
    return st.doc(
        schema=3, slug="expulsion-of-the-acadians", kind="migration",
        entity={"name": "Expulsion of the Acadians", "wikidata": "Q2723587"},
        title="The Expulsion of the Acadians, 1755–1764", date_label="1755–1764", year=1755,
        period={"start": {"year": 1755, "month": 6}, "end": {"year": 1764, "month": 7}},
        camera={"center": [-60.0, 44.0], "zoom": 3.4},
        intro="""Between 1755 and 1764 Britain forcibly removed most of the French-speaking Acadians of the Maritime region, in the North American theatre of the Seven Years' War. Of an estimated 14,100 Acadians, about 11,500 were deported and roughly 5,000 died of disease, starvation or shipwreck. The first wave, from 1755, scattered them among the Thirteen Colonies, and after the fall of Louisbourg in 1758 a second wave shipped them to France and Britain. Others fled to refuge camps or slipped away, and a 1764 census still counted 2,600 in Nova Scotia. This story follows the roundups, the sea lanes, the fugitives and the last returns.""",
        outcome="""Of an estimated 14,100 Acadians, about 11,500 were deported and some 5,000 of them died; from July 1764 they could legally return to British territory, but their land had been forfeited.""",
        uncertainty="""Routes, tracks and areas are conjectural; settlements are at modern town centres. The totals (14,100 Acadians, 11,500 deported, 5,000 dead) have no named authority; the earlier population is also put at 14,000. The deportations began on 10 or 11 August 1755. Violet (about 280 aboard), Duke William (over 360) and Ruby sank with almost 1,000 dead; another account has 756 dead on the first two, 103 on Ruby and about 1,500 Île Saint-Jean deportees dead en route, with both sinkings off Land's End or mid-Atlantic; the wreck mark is indicative. Monckton's Saint John force is given as 1,150 and as 2,000 and Hazen's party as about fifteen and as 22; the valley is said to have been cleared in 1758, though Acadians remained in 1761. The Petit-Rochelle camp is called Boishébert's and, in 1758, Jean-François Bourdon de Dombourg's; its capture is dated to 1760 and to late 1761. The undated Georgia and Carolina return is placed in 1756–1757, when John Reynolds, who issued Georgia's passports, was governor. The expulsion is largely regarded as a crime against humanity. John Mack Faragher likens it to ethnic cleansing, with religious as well as military motives; John Grenier says he overstates religion; A. J. B. Johnston and Naomi Griffiths compare it to other deportations of the period, not ethnic cleansing. Maurice Basque rejects the term genocide, and John G. Reid doubts that 20th-century terms fit. Basque also argues Evangeline leads accounts to stress neutral Acadians over resisters.""",
        legend=[{"swatch": "#b91c1c", "label": "Deportation route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "British operations", "style": "line"},
                {"swatch": "#f59e0b", "label": "Acadian lands and refuges", "style": "fill"}],
        sources=[{"title": "Expulsion of the Acadians — Wikipedia", "url": "https://en.wikipedia.org/wiki/Expulsion_of_the_Acadians", "kind": "web"},
                 {"title": "Bay of Fundy campaign — Wikipedia", "url": "https://en.wikipedia.org/wiki/Bay_of_Fundy_campaign", "kind": "web"},
                 {"title": "Ile Saint-Jean campaign — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ile_Saint-Jean_campaign", "kind": "web"},
                 {"title": "John Reynolds (Royal Navy officer) — Wikipedia", "url": "https://en.wikipedia.org/wiki/John_Reynolds_(Royal_Navy_officer)", "kind": "web"}],
        sides=[{"id": "brit", "name": "Britain and the colonies", "color": "#1d4ed8", "polity": {"name": BRIT[0], "wikidata": BRIT[1]}},
               {"id": "acad", "name": "Acadians and allies", "color": "#f59e0b"}],
        units=[{"id": "brit-army", "side": "brit", "kind": "army", "label": "British troops"},
               {"id": "fleet1", "side": "brit", "kind": "fleet", "label": "Transports, 1755"},
               {"id": "rangers", "side": "brit", "kind": "army", "label": "Danks's Rangers"},
               {"id": "gulf-force", "side": "brit", "kind": "fleet", "label": "Hardy and Wolfe, 1758"},
               {"id": "exiles-south", "side": "acad", "kind": "group", "label": "Exiles bound south"},
               {"id": "exiles-france", "side": "acad", "kind": "group", "label": "Exiles bound for France"},
               {"id": "refugees", "side": "acad", "kind": "group", "label": "Acadian refugees"},
               {"id": "fugitives", "side": "acad", "kind": "group", "label": "Escapees from Annapolis Royal"},
               {"id": "returnees", "side": "acad", "kind": "group", "label": "Exiles trying to return"},
               {"id": "settlers", "side": "acad", "kind": "group", "label": "Returnees to Nova Scotia"}],
        features=features,
    )
