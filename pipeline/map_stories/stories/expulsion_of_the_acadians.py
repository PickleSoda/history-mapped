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
FUNDY_OUT = [GRANDPRE, (-64.50, 45.34), (-65.60, 44.95), (-66.40, 44.25), (-66.60, 43.40), (-68.0, 42.8)]
TO_NE = [(-68.0, 42.8), (-70.2, 42.2), BOSTON]
TO_CT = [(-70.2, 41.5), (-72.1, 41.2), (-72.9, 41.25)]
TO_MID = [(-70.2, 41.3), (-73.9, 40.3), (-74.9, 38.8), (-75.4, 38.4)]
TO_BALT = [(-75.4, 38.4), (-76.0, 36.95), (-76.35, 38.4), BALTIMORE]
TO_SOUTH = [(-75.4, 38.4), (-75.5, 35.2), (-79.0, 32.6), CHARLESTON]
FR_PEI = [PORTLAJOYE, (-62.2, 45.85), (-61.0, 45.1), (-60.0, 45.2), (-58.5, 45.8)]
ATLANTIC = [(-58.5, 45.8), (-50.0, 46.5), (-30.0, 47.5), (-12.0, 47.8), (-5.8, 48.4)]
TO_STMALO = [(-5.8, 48.4), (-3.6, 48.9), STMALO]
TO_NANTES = [(-5.8, 48.4), (-4.5, 47.5), BELLEILE, (-2.4, 47.1)]
RESTI = [MIRAMICHI, (-64.8, 47.6), (-65.0, 48.0), (-66.0, 48.07), RESTIGOUCHE]
SJ_RIVER = [SAINTJOHN, (-66.2, 45.45), (-66.3, 45.7), FREDERICTON]
LOU_FR = [LOUISBOURG, (-58.5, 45.8)]

BRIT = ("Kingdom of Great Britain", "Q161885")
BAM = ("British America", "Q258532")

def build() -> dict:
    st = Story()

    st.step("eve", "Acadia in 1755", "Summer 1755",
            """After Britain took Acadia in 1713 the French-speaking settlers on the Bay of Fundy and at Chignecto never gave the unconditional oath of loyalty that London wanted. They had negotiated a conditional, neutral one, and many were bound to their Mi'kmaq neighbours by marriage. With the Seven Years' War opening in North America, Governor Charles Lawrence and his council saw them as a threat that fed and sheltered the French at Louisbourg and Fort Beauséjour. The plan to expel them followed the British capture of Beauséjour.""",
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

    st.step("fundy", "The Bay of Fundy roundup", "August to October 1755",
            """On 10 August 1755 the first wave began at Chignecto and moved to Grand-Pré, Piziquid (Windsor) and Annapolis Royal. Men and boys were gathered, then families were loaded onto transports and houses and barns were burned behind them. Some escaped toward the Saint John and Petitcodiac rivers and the Miramichi. Acadians and Mi'kmaq won the Battle of Petitcodiac that year, but the deportations went on, and in November George Scott led 700 troops against Memramcook.""",
            date=when(1755, 8, end=(1755, 11)), camera={"center": [-65.0, 45.4], "zoom": 6.0},
            entities=[ent(*BRIT, role="deporting power", show=True)])
    st.state("settle-fundy", state="destroyed")
    st.state("settle-chig", state="destroyed")
    st.state("route-fundy", active=True, line=chain(FUNDY_OUT))
    st.put("brit-army", start=list(BEAUSEJOUR), at=list(GRANDPRE), move="march", via=[(-64.2, 45.5)])
    conj(st)
    st.put("fleet1", start=list(GRANDPRE), at=list(ANNAPOLIS), move="sail", via=[(-64.5, 45.34), (-65.6, 44.95)])
    conj(st)

    st.step("colonies", "Scattered among the Thirteen Colonies", "Late 1755 to 1756",
            """The transports carried the exiles to colonies from Massachusetts to Georgia, about 2,000 to Massachusetts, 700 to Connecticut, 1,000 to Maryland and 500 to Pennsylvania. Governor Shirley kept some ships offshore for four winter months, and half aboard died. Virginia refused its shipload, which was held at Williamsburg and later sent on to Britain. About 1,400, mostly Chignecto people, reached the Carolinas and Georgia. Families were split, and children were bound out to local households.""",
            date=when(1755, 11, end=(1756, 3)), camera={"center": [-73.0, 40.0], "zoom": 4.4},
            entities=[ent(*BAM, role="received the exiles", show=True)])
    st.state("route-ne", active=True, line=chain(FUNDY_OUT, TO_NE))
    st.state("route-south", active=True, line=chain(FUNDY_OUT[:-1], [(-68.0, 42.8)] + TO_SOUTH[:1] if False else TO_MID, TO_SOUTH))
    st.state("boston", active=True); st.state("baltimore", active=True); st.state("charleston", active=True)
    st.state("philadelphia", active=True); st.state("savannah", active=True); st.state("williamsburg", active=True)
    st.put("fleet1", at=list(BOSTON), move="sail", via=FUNDY_OUT[1:] + [(-70.2, 42.2)])
    conj(st)
    st.put("exiles-south", start=list(GRANDPRE), at=list(CHARLESTON), move="sail", via=FUNDY_OUT[1:] + TO_MID[:] + TO_SOUTH[1:-1])
    conj(st)
    st.hide("brit-army")

    st.step("resist", "Resistance and refuge", "1756 to 1757",
            """Some Acadians slipped away, and Charles Deschamps de Boishébert led Acadian and Mi'kmaq partisans in a guerrilla war. A party of about 55 who had evaded the roundup at Annapolis reached Cape Sable, from where raids hit Lunenburg nine times in three years. Partisans ambushed soldiers at Fort Edward, raided Fort Cumberland in April 1757 and won at Bloody Creek that year. Back in Britain's colonies, exiles refused to stay in rural allotments and drifted into port cities, and some threatened to go north.""",
            date=when(1756, 3, end=(1757, 12)), camera={"center": [-65.5, 45.3], "zoom": 5.6},
            entities=[ent("Charles Deschamps de Boishébert et de Raffetot", "Q2958896", role="led refugees and partisans"),
                      ent("Jean-Baptiste Cope", "Q6168886", role="Mi'kmaq chief allied to France")])
    st.state("refuge", active=True, area=hull(MIRAMICHI, RESTIGOUCHE, (-65.6, 47.5), km=20))
    st.state("route-ne", active=False); st.state("route-south", active=False); st.state("route-fundy", active=False)
    st.state("boston", active=False); st.state("baltimore", active=False); st.state("charleston", active=False)
    st.state("philadelphia", active=False); st.state("savannah", active=False); st.state("williamsburg", active=False)
    st.hide("fleet1"); st.hide("exiles-south")
    st.put("refugees", start=list(CAPESABLE), at=list(MIRAMICHI), move="migrate",
           via=[(-65.9, 44.2), (-65.8, 45.0), (-65.2, 46.0)])
    conj(st)

    st.step("louisbourg", "Louisbourg falls and the second wave begins", "June to autumn 1758",
            """After the Siege of Louisbourg of summer 1758 the British dropped the policy of sending the Acadians to the Thirteen Colonies and began shipping them straight to France. Thousands were taken from Île Saint-Jean and Île Royale. The ships Violet, carrying about 280 people, and Duke William, with over 360, foundered on the crossing, and almost 1,000 died together with the Ruby. The Île Saint-Jean campaign had the highest share of deaths of any region. Hundreds from Île Royale instead fled to Boishébert's camps.""",
            date=when(1758, 7, end=(1758, 12)), camera={"center": [-30.0, 47.0], "zoom": 2.9},
            entities=[ent("Siege of Louisbourg", "Q3050672", role="opened the second wave", show=False),
                      ent(*BRIT, role="deporting power", show=True)])
    st.state("route-france", active=True, line=chain(FR_PEI, ATLANTIC, TO_STMALO))
    st.state("route-nantes", active=True, line=chain(FR_PEI, ATLANTIC, TO_NANTES))
    st.state("stmalo", active=True); st.state("nantes", active=True); st.state("portlajoye", active=True)
    st.state("wreck", active=True, state="destroyed")
    st.state("refuge", active=False)
    st.hide("refugees")
    st.put("exiles-france", start=list(PORTLAJOYE), at=list(STMALO), move="sail",
           via=FR_PEI[1:] + ATLANTIC[1:] + [(-3.6, 48.9)])
    conj(st)

    st.step("petitcodiac", "Rangers on the Petitcodiac and in the Gulf", "June to November 1758",
            """Those who had fled earlier were hunted down. From June to November, Benoni Danks and Gorham's Rangers cleared the Petitcodiac, and on 1 July they ambushed about 30 Acadians led by Joseph Broussard dit Beausoleil near present-day Moncton, wounding him. In September Charles Hardy and James Wolfe took 1,500 troops in nine vessels to Gaspé Bay and sent parties to Miramichi, Grande-Rivière, Pabos and Mont-Louis, destroying about 200 fishing vessels and taking some 200 prisoners.""",
            date=when(1758, 7, end=(1758, 11)), camera={"center": [-64.5, 47.0], "zoom": 5.3},
            entities=[ent("Benoni Danks", "Q2896405", role="ranger captain"),
                      ent("James Wolfe", "Q379812", role="led the troops on the Gulf raid"),
                      ent("Charles Hardy", "Q2959316", role="commanded the naval force"),
                      ent("Joseph Broussard", "Q2038237", role="Acadian resistance leader")])
    st.state("route-france", active=False); st.state("route-nantes", active=False)
    st.state("stmalo", active=False); st.state("nantes", active=False); st.state("portlajoye", active=False)
    st.state("wreck", active=False)
    st.hide("exiles-france")
    st.state("route-gulf", active=True, line=chain([LOUISBOURG, (-60.5, 46.7), (-62.0, 47.2)], [(-62.0, 47.2), (-64.0, 48.5), GASPE], RESTI[:1]))
    st.state("settle-petit", active=True, state="destroyed", area=hull(BEAUSEJOUR, MONCTON, km=12))
    st.put("rangers", start=list(BEAUSEJOUR), at=list(MONCTON), move="march", via=[(-64.5, 45.95)])
    conj(st)
    st.put("gulf-force", start=list(LOUISBOURG), at=list(GASPE), move="sail", via=[(-60.5, 46.7), (-62.0, 47.2), (-64.0, 48.5)])
    conj(st)

    st.step("saintjohn", "Up the Saint John River", "Autumn 1758 to February 1759",
            """Colonel Robert Monckton led 1,150 soldiers with Ranger companies up the Saint John River, destroying Acadian settlements from the river's mouth, where Fort Frederick was built, through Grimross and Jemseg to the largest village, Sainte-Anne des Pays-Bas. On 18 February 1759 Lieutenant Moses Hazen and about fifteen men burned its 147 buildings and two churches, against the governor's orders. The Saint John valley, a refuge for those who had escaped in 1755, was emptied.""",
            date=when(1759, 2), camera={"center": [-65.8, 46.0], "zoom": 6.4},
            entities=[ent("Robert Monckton", "Q3435942", role="led the expedition"),
                      ent("Moses Hazen", "Q3324755", role="ranger lieutenant")])
    st.state("route-gulf", active=False)
    st.state("route-sj", active=True, line=chain(SJ_RIVER))
    st.state("settle-sj", active=True, state="destroyed", area=hull(SAINTJOHN, FREDERICTON, km=12))
    st.state("saintjohn-c", active=True); st.state("sainteanne", active=True, state="burning")
    st.hide("gulf-force"); st.hide("rangers")
    st.put("brit-army", start=list(HALIFAX), at=list(SAINTJOHN), move="sail", via=[(-64.0, 44.4), (-65.6, 43.9)])
    conj(st)
    st.put("brit-army", at=list(FREDERICTON), move="march", via=SJ_RIVER[1:-1])
    conj(st)

    st.step("restigouche", "The last camps at Restigouche", "1760 to late 1761",
            """The remaining refugees gathered along the Baie des Chaleurs and the Restigouche River, where Boishébert kept a camp at Petit-Rochelle, probably near present-day Pointe-à-la-Croix. In late 1761, the year after the Battle of Restigouche, Captain Roderick Mackenzie and his force captured over 330 Acadians there. By this time most of the settled land had been given to New England Planters, who began to arrive in 1760, and the wartime Acadia the exiles had known was gone.""",
            date=when(1761, 10, end=(1761, 12)), camera={"center": [-66.0, 47.9], "zoom": 6.0},
            entities=[ent("Charles Deschamps de Boishébert et de Raffetot", "Q2958896", role="kept the refugee camp")])
    st.state("route-sj", active=False); st.state("settle-sj", active=True, state="abandoned")
    st.state("sainteanne", active=False); st.state("saintjohn-c", active=False)
    st.hide("brit-army")
    st.state("refuge", active=True, state="captured", by="brit", area=hull(RESTIGOUCHE, (-65.2, 48.0), km=15))
    st.state("route-resti", active=True, line=chain(RESTI))
    st.put("refugees", start=list(MIRAMICHI), at=list(RESTIGOUCHE), move="migrate", via=RESTI[1:-1])
    conj(st)

    st.step("france", "Exile in Britain and France", "1763",
            """With the Treaty of Paris in 1763 the deported who had been held in Britain, where some lived in crowded warehouses and suffered plague, were freed. Around 3,000 refugees gathered in French port cities, especially Nantes. Seventy-eight families were settled on Belle-Île-en-Mer off Brittany, and Louis XV offered land in Poitou to 626 families, the 'Grande Ligne'. About 1,500 accepted, but the soil was poor and by the end of 1775 most had left. Virginia's shipload had also been sent on to Britain.""",
            date=when(1763, 2), camera={"center": [-3.5, 48.0], "zoom": 5.2},
            entities=[ent("Kingdom of Great Britain", "Q161885", role="held prisoners until 1763", show=True)])
    st.state("route-resti", active=False); st.state("refuge", active=False)
    st.state("stmalo", active=True); st.state("nantes", active=True); st.state("belleile", active=True)
    st.state("falmouth", active=True); st.state("poitou", active=True, state="new", area=hull((-0.9, 46.6), (0.2, 46.9), (-0.3, 46.3), km=15))
    st.hide("refugees")
    st.put("exiles-france", start=list(STMALO), at=list(NANTES), move="migrate", via=[(-2.4, 47.9)])
    conj(st)

    st.step("south", "Georgia and Carolina exiles try to go home", "1760s",
            """Acadians in Georgia, led by Jacques Maurice Vigneau of Baie Verte, obtained passports from Governor John Reynolds, and South Carolina followed and supplied two vessels. After repeated groundings, the voyagers returned toward the Bay of Fundy, were captured on the way and imprisoned, and only 900 reached Acadia, under half of those who set out. About thirty fled a confinement island in February, and about a dozen are recorded as returning overland, a journey given as 6,800 km.""",
            date=when(1764, 1), camera={"center": [-72.0, 39.0], "zoom": 4.1},
            entities=[ent(*BAM, role="the colonies they left", show=True)])
    st.state("stmalo", active=False); st.state("nantes", active=False); st.state("belleile", active=False)
    st.state("falmouth", active=False); st.state("poitou", active=False)
    st.state("savannah", active=True); st.state("charleston", active=True)
    st.state("route-return", active=True, line=chain([SAVANNAH, CHARLESTON], [CHARLESTON, (-76.0, 36.95), (-74.9, 38.8), (-70.2, 41.5), (-68.0, 42.8), (-66.6, 43.4), (-66.4, 44.25), (-65.6, 44.95)]))
    st.hide("exiles-france")
    st.put("returnees", start=list(SAVANNAH), at=list(ANNAPOLIS), move="sail", via=[CHARLESTON, (-79.0, 32.6), (-75.5, 35.2), (-74.9, 38.8), (-70.2, 41.5), (-68.0, 42.8), (-66.6, 43.4), (-66.4, 44.25)])
    conj(st)

    st.step("order", "The order-in-council of 1764", "11 July 1764",
            """On 11 July 1764 the British government allowed the Acadians to return to British territory in small isolated groups, provided each took an unqualified oath. Their lands had been forfeited and were often already granted to the New England Planters, so many became fishermen on Nova Scotia's French Shore, and others were scattered along eastern New Brunswick and the Gulf shore. A 1764 census counted 2,600 still in Nova Scotia. Of some 14,100 Acadians about 11,500 were deported and 5,000 died. Other exiles later reached Spanish Louisiana, where their descendants became the Cajuns.""",
            date=when(1764, 7), camera={"center": [-64.5, 45.5], "zoom": 5.4},
            entities=[ent("Nova Scotia", "Q1952", role="where the returnees went", show=False),
                      ent(*BRIT, role="issued the order", show=True)])
    st.state("route-return", active=False); st.state("savannah", active=False); st.state("charleston", active=False)
    st.state("settle-fundy", state="recovered", area=hull(ANNAPOLIS, (-65.2, 44.1), CAPESABLE, km=14))
    st.hide("returnees")
    st.put("settlers", start=list(HALIFAX), at=list(ANNAPOLIS), move="migrate", via=[(-64.2, 44.4), (-65.1, 44.1)])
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
        city("falmouth", FALMOUTH, "Falmouth", name="Falmouth", kind="port"),
        site("wreck", (-30.0, 47.5), "Ships lost at sea, 1758", "Wreck of Violet and Duke William", None),
        march("route-fundy", "Out of the Bay of Fundy", sea_chain(FUNDY_OUT), route_kind="migration"),
        march("route-ne", "To Massachusetts", sea_chain(FUNDY_OUT, TO_NE), route_kind="migration"),
        march("route-south", "To the southern colonies", sea_chain(FUNDY_OUT, TO_MID, TO_SOUTH), route_kind="migration"),
        march("route-france", "To Saint-Malo, 1758", sea_chain(FR_PEI, ATLANTIC, TO_STMALO), route_kind="migration"),
        march("route-nantes", "To Nantes, 1758", sea_chain(FR_PEI, ATLANTIC, TO_NANTES), route_kind="migration"),
        march("route-gulf", "Gulf of St. Lawrence raid, 1758", sea_chain([LOUISBOURG, (-60.5, 46.7), (-62.0, 47.2)], [(-62.0, 47.2), (-64.0, 48.5), GASPE], RESTI[:1]), route_kind="campaign"),
        march("route-sj", "Saint John River campaign", chain(SJ_RIVER), route_kind="campaign"),
        march("route-resti", "Flight to Restigouche", chain(RESTI), route_kind="migration"),
        march("route-return", "Attempt to return north", sea_chain([SAVANNAH, CHARLESTON], [CHARLESTON, (-76.0, 36.95), (-74.9, 38.8), (-70.2, 41.5), (-68.0, 42.8), (-66.6, 43.4), (-66.4, 44.25), (-65.6, 44.95)]), route_kind="migration"),
        region("settle-fundy", "extent", "Acadian lands on the Fundy shore", hull(ANNAPOLIS, GRANDPRE, WINDSOR, km=12), side="acad"),
        region("settle-chig", "extent", "Chignecto settlements", hull(BEAUSEJOUR, (-64.55, 45.97), km=12), side="acad"),
        region("settle-petit", "front", "Petitcodiac settlements", hull(BEAUSEJOUR, MONCTON, km=12), side="acad"),
        region("settle-sj", "front", "Saint John valley settlements", hull(SAINTJOHN, FREDERICTON, km=12), side="acad"),
        region("refuge", "extent", "Refugee camps", hull(MIRAMICHI, RESTIGOUCHE, (-65.6, 47.5), km=20), side="acad"),
        region("poitou", "extent", "Poitou resettlement", hull((-0.9, 46.6), (0.2, 46.9), (-0.3, 46.3), km=15), side="acad"),
    ]
    return st.doc(
        schema=3, slug="expulsion-of-the-acadians", kind="migration",
        entity={"name": "Expulsion of the Acadians", "wikidata": "Q2723587"},
        title="The Expulsion of the Acadians, 1755–1764", date_label="1755–1764", year=1755,
        period={"start": {"year": 1755, "month": 6}, "end": {"year": 1764, "month": 7}},
        camera={"center": [-60.0, 44.0], "zoom": 3.4},
        intro="""Between 1755 and 1764 Britain forcibly removed most of the French-speaking Acadians of the Maritime region, in the North American theatre of the Seven Years' War. Of an estimated 14,100 Acadians, about 11,500 were deported and roughly 5,000 died of disease, starvation or shipwreck. The first wave in 1755 scattered families along the seaboard of the Thirteen Colonies, and after the fall of Louisbourg in 1758 a second wave shipped them to France and Britain. Others fled to refuge camps or slipped away, and the 1764 census still counted 2,600 in Nova Scotia. This story follows the roundups, the sea lanes, the fugitives and the last returns.""",
        outcome="""About 11,500 of some 14,100 Acadians were deported and some 5,000 of them died; in July 1764 return to British lands became legally possible, but the land was gone.""",
        uncertainty="""All sea lanes and overland tracks are conjectural reconstructions between named places, as are the hulls for settled land, cleared districts, refuge camps and the Poitou settlement. The sources give approximate figures, and the use of the word genocide is debated by scholars. Settlement points are modern town centres, not exact parish sites. The Georgia and Carolina return attempt is undated in the article, so it is placed loosely in the 1760s. The wreck of Violet and Duke William is shown mid-Atlantic only as an indicative mark. Louisiana is mentioned only in the closing narrative, because the sources date the Louisiana migration later.""",
        legend=[{"swatch": "#b91c1c", "label": "Deportation route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "British operations", "style": "line"},
                {"swatch": "#f59e0b", "label": "Acadian lands and refuges", "style": "fill"}],
        sources=[{"title": "Expulsion of the Acadians — Wikipedia", "url": "https://en.wikipedia.org/wiki/Expulsion_of_the_Acadians", "kind": "web"}],
        sides=[{"id": "brit", "name": "Britain and the colonies", "color": "#1d4ed8", "polity": {"name": BRIT[0], "wikidata": BRIT[1]}},
               {"id": "acad", "name": "Acadians and allies", "color": "#f59e0b"}],
        units=[{"id": "brit-army", "side": "brit", "kind": "army", "label": "British troops"},
               {"id": "fleet1", "side": "brit", "kind": "fleet", "label": "Transports, 1755"},
               {"id": "rangers", "side": "brit", "kind": "army", "label": "Danks's Rangers"},
               {"id": "gulf-force", "side": "brit", "kind": "fleet", "label": "Hardy and Wolfe, 1758"},
               {"id": "exiles-south", "side": "acad", "kind": "group", "label": "Exiles bound south"},
               {"id": "exiles-france", "side": "acad", "kind": "group", "label": "Exiles bound for France"},
               {"id": "refugees", "side": "acad", "kind": "group", "label": "Refugees with Boishébert"},
               {"id": "returnees", "side": "acad", "kind": "group", "label": "Exiles trying to return"},
               {"id": "settlers", "side": "acad", "kind": "group", "label": "Returnees to Nova Scotia"}],
        features=features,
    )
