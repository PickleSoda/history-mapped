"""War of 1812, 1812-1815 — map story builder (schema 3, war).
Sources: Wikipedia, "War of 1812" and the articles on the Siege of Detroit, the Battles of Lake Erie,
Plattsburgh, Horseshoe Bend, Lundy's Lane, New Orleans and others, read through `brief` and `research`.
Anchors: battle sites and cities from their P625 (research); Fort Mims, Sandwich, Amherstburg, Sackett's Harbor,
Fort Meigs, Benedict and similar points are placed by the mainstream reconstruction.
Reconstructed: every march and sailing line, the regions (Michigan under British occupation, Upper Creek country,
the Niagara front)."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
DETROIT = (-83.0487, 42.3301)          # P625 (Siege of Detroit)
AMHERSTBURG = (-83.10, 42.10)          # Fort Malden, approximate
YORK = (-79.38, 43.65)                 # Toronto
QUEENSTON = (-79.0506, 43.1619)        # P625 (Queenston Heights)
FORT_GEORGE = (-79.0611, 43.2508)      # P625
STONEY = (-79.7642, 43.2183)           # P625
BURLINGTON = (-79.85, 43.28)           # Burlington Heights, approximate
CHIPPAWA = (-79.0247, 43.0522)         # P625
LUNDY = (-79.0955, 43.0891)            # P625
FORT_ERIE = (-78.924, 42.8934)         # P625 (Siege of Fort Erie)
BUFFALO = (-78.88, 42.89)
FORT_MEIGS = (-83.65, 41.55)           # approximate
FRENCHTOWN = (-83.40, 41.92)           # River Raisin, approximate
THAMES = (-81.9314, 42.5625)           # P625 (Moraviantown)
PERRY_BASE = (-80.08, 42.13)           # Presque Isle (Erie)
PUT_IN_BAY = (-82.825, 41.6622)        # P625 (Lake Erie)
SACKETTS = (-76.12, 43.95)
PLATTSBURGH = (-73.3756, 44.6804)      # P625 (the naval battle in Plattsburgh Bay)
MACOMB_FORTS = (-73.448, 44.684)       # American works south of the Saranac, approximate
PREVOST_CAMP = (-73.47, 44.712)        # British army north of the Saranac, approximate
MONTREAL = (-73.57, 45.50)
BOSTON = (-71.06, 42.36)
GUERRIERE = (-55.55, 41.70)            # P625 (Wikidata point, off Nova Scotia/Newfoundland)
BERMUDA = (-64.78, 32.30)
CAPE_HENRY = (-76.00, 36.95)
BENEDICT = (-76.68, 38.52)             # Patuxent landing, approximate
BLADENSBURG = (-76.9375, 38.9367)      # P625
WASHINGTON = (-77.04, 38.90)
NORTH_POINT = (-76.4876, 39.2789)      # P625
FORT_MCHENRY = (-76.58, 39.2633)       # P625
BALTIMORE = (-76.61, 39.29)
NASHVILLE = (-86.78, 36.16)
FORT_MIMS = (-87.83, 31.18)            # approximate, conjectural
HORSESHOE = (-85.7353, 32.9822)        # P625
MOBILE = (-88.04, 30.69)
FORT_BOWYER = (-88.0231, 30.2281)      # P625
PENSACOLA = (-87.21, 30.42)
LAKE_BORGNE = (-89.4372, 30.1644)      # P625
CHALMETTE = (-89.9908, 29.9425)        # P625 (Battle of New Orleans)
NEW_ORLEANS = (-90.07, 29.95)
CHICAGO = (-87.63, 41.88)

US = ("United States", "Q30")
UK = ("United Kingdom of Great Britain and Ireland", "Q174193")
CANADAS = ("The Canadas", "Q7721124")

BROCK_LEG = [YORK, (-80.2, 42.79), (-82.0, 42.2), AMHERSTBURG, (-83.04, 42.31)]
BROCK_LEG2 = [(-83.04, 42.31), (-82.0, 42.2), (-80.2, 42.79), QUEENSTON]
HARRISON_LEG = [FORT_MEIGS, (-83.1, 42.1), (-82.4, 42.5), THAMES]
JACKSON_LEG = [NASHVILLE, (-86.3, 34.8), (-86.1, 33.8), HORSESHOE]
JACKSON_LEG2 = [HORSESHOE, PENSACOLA, MOBILE, (-89.25, 30.32), NEW_ORLEANS]
MICHIGAN = [DETROIT, (-83.42, 41.95), (-83.75, 42.45), (-83.3, 42.6)]   # US side of the Detroit River only
# up the bay past Smith Point, round Cedar Point into the Patuxent and up the river to Benedict
PATUXENT = [(-76.32, 38.29), (-76.42, 38.315), (-76.475, 38.325), (-76.485, 38.35), (-76.50, 38.38),
            (-76.55, 38.40), (-76.585, 38.42), (-76.62, 38.44), (-76.645, 38.47), (-76.665, 38.50)]
BENEDICT_ANCHOR = (-76.665, 38.515)    # the fleet in the Patuxent off Benedict, approximate
CHES_LEG = [BERMUDA, (-72.0, 34.5), CAPE_HENRY, (-76.18, 37.90), (-76.28, 38.15), *PATUXENT, BENEDICT]
# back down the Patuxent, up the bay east of Annapolis to the mouth of the Patapsco
BAY_UP = [*PATUXENT[::-1], (-76.40, 38.50), (-76.43, 38.85), (-76.37, 39.00), (-76.42, 39.15)]
PATAPSCO_FLEET = (-76.52, 39.215)      # the fleet in the Patapsco below Fort McHenry, approximate
ROSS_LEG = [BENEDICT, BLADENSBURG, WASHINGTON]


def build() -> dict:
    st = Story()

    # 1 ──
    st.step("declaration", "A war nobody was ready for", "June 1812", """Congress voted for war on strict party lines, and Madison signed the declaration on 18 June 1812. The United States objected to British limits on its trade with Napoleonic France and to the Royal Navy's impressment of sailors from American ships. Britain was absorbed in the Napoleonic Wars, with most of its army in Spain, and officially had 6,034 regulars in Canada. The American army counted fewer than 12,000 men, and its militia often refused to cross the border. Madison hoped that seizing Canada would force a settlement. The first blow fell on the Detroit River.""",
            date=when(1812, 6, end=(1812, 7)), camera={"center": [-78.0, 42.0], "zoom": 4.6},
            entities=[ent(*US, role="declared war", show=True), ent(*UK, role="at war with France too", show=True),
                      ent(*CANADAS, role="the invaded colonies", show=True),
                      ent("James Madison", "Q11813", role="US president"), ent("Napoleonic Wars", "Q78994", role="the wider war")])
    st.state("washington", active=True)
    st.state("detroit", active=True)
    st.state("toronto", active=True)
    st.put("hull", start=list(DETROIT), at=list(DETROIT))
    st.put("brock", start=list(YORK), at=list(YORK))
    st.note(offset(WASHINGTON, east=-30_000, north=-40_000), "War declared 18 June 1812", "event")

    # 2 ──
    st.step("detroit", "Detroit surrenders to a bluff", "July–August 1812", """William Hull crossed the Detroit River to Sandwich on 12 July and issued a proclamation that stiffened Canadian resistance. After a Shawnee ambush on troops sent to support his supply convoy he went back to the American side on 7 August. Isaac Brock hurried west to Amherstburg and, with Tecumseh's warriors, bluffed Hull, whose army in fact outnumbered theirs but who feared a massacre and lacked powder. Detroit and the Michigan Territory fell on 16 August. Fort Dearborn at Chicago was evacuated and its column destroyed on 15 August.""",
            date=when(1812, 7, end=(1812, 8)), camera={"center": [-82.0, 42.4], "zoom": 6.2},
            entities=[ent("Battle of Detroit", "Q2888469", role="surrender, 16 August", show=False),
                      ent("Isaac Brock", "Q2566", role="British commander"), ent("William Hull", "Q881002", role="US commander"),
                      ent("Tecumseh", "Q257808", role="Shawnee ally of Britain"),
                      ent(*UK, show=True), ent(*US, show=True)])
    st.state("brock-route", active=True, line=chain(BROCK_LEG))
    st.state("detroit", state="captured", by="uk")
    st.state("detroit-battle", active=True)
    st.state("chicago", active=True, state="destroyed")
    st.state("michigan", active=True, area=hull(*MICHIGAN, km=3))
    st.put("brock", at=[-83.04, 42.31], move="sail", via=BROCK_LEG[1:-1]); conj(st)
    st.put("hull", state="captured", by="uk")

    # 3 ──
    st.step("frigates", "Frigates at sea, a coast under blockade", "August 1812", """On 19 August USS Constitution beat HMS Guerriere in the Atlantic, the first of several frigate victories that lifted American morale. The US built heavier frigates meant to overmatch British ones, while the Royal Navy counted on numbers. The effect on the war was small: by one count three frigates were lost on each side. Britain began a loose blockade in late 1812 with 20 ships on station. It was extended to the whole coast on 31 May 1814 and had 135 ships by the war's end, leaving most American warships in port and cutting trade.""",
            date=when(1812, 8), camera={"center": [-62.0, 40.0], "zoom": 3.4},
            entities=[ent("USS Constitution vs HMS Guerriere", "Q7868544", role="19 August 1812"),
                      ent(*US, show=True), ent(*UK, show=True)])
    st.hide("hull"); st.hide("brock")
    st.state("constitution-site", active=True)
    st.state("boston", active=True)
    st.put("constitution", start=list(BOSTON), at=list(GUERRIERE), move="sail", via=[(-67.0, 42.0)]); conj(st)

    # 4 ──
    st.step("queenston", "Queenston Heights: Brock falls", "October 1812", """Brock then crossed to the Niagara frontier. On 13 October Stephen Van Rensselaer's Americans crossed the river and took the heights at Queenston, but the New York militia would not follow them across. Brock was killed leading a first counterattack, a loss British leadership long felt. That afternoon Roger Sheaffe's regulars, militia and Mohawk warriors retook the heights and forced the Americans to surrender. Farther east, Henry Dearborn's militia refused to go beyond American territory, and the year ended with no American gain in Canada.""",
            date=when(1812, 10), camera={"center": [-79.4, 43.2], "zoom": 8.0},
            entities=[ent("Battle of Queenston Heights", "Q200682", role="13 October 1812"),
                      ent("Isaac Brock", "Q2566", role="killed in the battle"), ent(*UK, show=True), ent(*US, show=True)])
    st.hide("constitution")
    st.state("brock-route", line=chain(BROCK_LEG, BROCK_LEG2))
    st.state("queenston-battle", active=True)
    st.state("detroit", state="held")
    st.put("brock", start=[-83.04, 42.31], at=list(QUEENSTON), move="sail", via=BROCK_LEG2[1:-1], state="killed"); conj(st)
    st.put("us-niagara", start=list(offset(QUEENSTON, east=-3000, north=-1500)), at=list(offset(QUEENSTON, east=-3000, north=-1500)))
    st.put("uk-niagara", start=list(QUEENSTON), at=list(offset(QUEENSTON, east=2500, north=2500)))

    # 5 ──
    st.step("northwest", "Raisin River and Fort Meigs", "January–May 1813", """William Henry Harrison took over the American Army of the Northwest and set out to retake Detroit. A detachment was beaten at Frenchtown on the River Raisin on 22 January 1813, and Potawatomi allies of Henry Procter killed about 60 prisoners; 'Remember the River Raisin' became an American rallying cry. In May Procter, Tecumseh and Roundhead besieged Fort Meigs in northwestern Ohio. The fort held, the warriors drifted away, and the repulse at Fort Stephenson ended the British Ohio campaign.""",
            date=when(1813, 1, end=(1813, 5)), camera={"center": [-83.2, 41.9], "zoom": 7.0},
            entities=[ent("William Henry Harrison", "Q11869", role="US commander"), ent("Tecumseh", "Q257808", role="Shawnee leader"),
                      ent("Roundhead", "Q7371246", role="Wyandot war leader"), ent(*UK, show=True), ent(*US, show=True)])
    st.hide("constitution"); st.hide("us-niagara"); st.hide("uk-niagara"); st.hide("brock")
    st.state("brock-route", active=False)
    st.state("frenchtown", active=True); st.state("fort-meigs", active=True, state="held")
    st.state("harrison-route", active=True, line=chain([FORT_MEIGS, FORT_MEIGS]))
    st.put("harrison", start=list(FORT_MEIGS), at=list(FORT_MEIGS))
    st.put("procter", start=list(AMHERSTBURG), at=list(offset(FORT_MEIGS, east=3000, north=2000)), move="advance")
    conj(st)

    # 6 ──
    st.step("ontario", "York burned, the Niagara see-saw", "April–June 1813", """Both sides raced to build ships at their lakeside yards, and Sackett's Harbor produced 11 warships. On 27 April Chauncey and Dearborn took York, the capital of Upper Canada, and American soldiers burned its legislature. On 27 May an amphibious force took Fort George and the British fell back to Burlington Heights. They hit the pursuers at Stoney Creek on 5 June and, after Laura Secord's warning, captured an American force at Beaver Dams on 24 June. Fort George was blockaded and the offensive ended.""",
            date=when(1813, 4, end=(1813, 6)), camera={"center": [-78.8, 43.5], "zoom": 7.2},
            entities=[ent("Battle of Fort George", "Q3636438", role="27 May 1813"), ent("Battle of Stoney Creek", "Q177470", role="5 June 1813"),
                      ent("Toronto", "Q172", role="York, taken 27 April"), ent(*UK, show=True), ent(*US, show=True)])
    st.hide("harrison"); st.hide("procter")
    st.state("toronto", state="captured", by="us")
    st.state("fort-george", active=True, state="captured", by="us")
    st.state("stoney", active=True)
    st.state("niagara-front", active=True, area=hull(FORT_GEORGE, QUEENSTON, STONEY, BURLINGTON, km=14))
    st.put("us-niagara", start=list(SACKETTS), at=list(FORT_GEORGE), move="sail", via=[(-77.5, 43.7), YORK]); conj(st)
    st.put("uk-niagara", start=list(FORT_GEORGE), at=list(BURLINGTON), move="retreat")

    # 7 ──
    st.step("creek", "The Creek War in the South", "August 1813–March 1814", """A civil war among the Creek, with the Red Sticks allied to Tecumseh and to British and Spanish trade, widened when Red Sticks stormed Fort Mims north of Mobile on 30 August 1813, killing some 400. Georgia and Mississippi militias attacked the Upper Creek towns, and Andrew Jackson led Tennessee militia and allied Creek and Cherokee fighters down to the Coosa and Tallapoosa. On 27 March 1814 he crushed the Red Sticks at Horseshoe Bend, which effectively ended the war.""",
            date=when(1813, 8, end=(1814, 3)), camera={"center": [-86.5, 33.3], "zoom": 5.8},
            entities=[ent("Creek War", "Q1186260", role="the war within the war"), ent("Battle of Horseshoe Bend", "Q1785910", role="27 March 1814"),
                      ent("Andrew Jackson", "Q11817", role="US general"), ent("Red Sticks", "Q672085", role="Upper Creek faction"),
                      ent(*US, show=True)])
    st.state("fort-mims", active=True, state="destroyed")
    st.state("horseshoe", active=True)
    st.state("creek-country", active=True, area=hull((-86.9, 32.8), (-85.7, 33.0), (-86.2, 33.9), (-87.2, 33.4), km=30))
    st.state("jackson-route", active=True, line=chain(JACKSON_LEG))
    st.put("jackson", start=list(NASHVILLE), at=list(HORSESHOE), move="march", via=JACKSON_LEG[1:-1]); conj(st)

    # 8 ──
    st.step("lake-erie", "Perry wins Lake Erie", "September 1813", """Oliver Hazard Perry's squadron, fitted out at Presque Isle (Erie), met the British on Lake Erie off Put-in-Bay on 10 September 1813. Nine American vessels defeated and captured six British ones. The victory gave the United States control of the lake for the rest of the war and cut Procter's supply line to Detroit, so the British had to give up the western frontier of Upper Canada. It also opened a water route for Harrison's army.""",
            date=when(1813, 9), camera={"center": [-82.0, 42.0], "zoom": 7.0},
            entities=[ent("Battle of Lake Erie", "Q990715", role="10 September 1813"), ent(*US, show=True), ent(*UK, show=True)])
    st.hide("us-niagara"); st.hide("uk-niagara"); st.hide("jackson"); st.hide("procter")
    st.state("lake-erie-site", active=True)
    st.put("perry", start=list(PERRY_BASE), at=list(PUT_IN_BAY), move="sail", via=[(-81.5, 41.95)]); conj(st)
    st.put("harrison", start=list(FORT_MEIGS), at=list(FORT_MEIGS))

    # 9 ──
    st.step("thames", "The Thames and the death of Tecumseh", "October 1813", """With the lake secure, Harrison retook Detroit and pursued Procter's retreating force and Tecumseh's warriors up the Thames valley in Upper Canada. On 5 October 1813 the Americans broke the British line at Moraviantown and Tecumseh was killed. His confederacy never recovered. Britain lost the Western District of Upper Canada, and Detroit and the Michigan Territory returned to American control, though British supplies still reached the nations of the Old Northwest through Mackinac.""",
            date=when(1813, 10), camera={"center": [-82.4, 42.4], "zoom": 7.4},
            entities=[ent("Battle of the Thames", "Q645288", role="5 October 1813"), ent("Tecumseh", "Q257808", role="killed"),
                      ent("William Henry Harrison", "Q11869", role="US commander"), ent(*US, show=True), ent(*UK, show=True)])
    st.hide("perry")
    st.state("michigan", active=False)
    st.state("detroit", state="recovered")
    st.state("thames", active=True)
    st.state("harrison-route", line=chain(HARRISON_LEG))
    st.put("harrison", start=list(FORT_MEIGS), at=list(THAMES), move="advance", via=HARRISON_LEG[1:-1]); conj(st)
    st.put("procter", start=list(AMHERSTBURG), at=list(offset(THAMES, east=-4000, north=-1000)), move="retreat", via=[(-82.3, 42.45)])
    st.state("tecumseh-note", active=True)

    # 10 ──
    st.step("niagara-1814", "Chippawa, Lundy's Lane and Fort Erie", "July–September 1814", """With Napoleon beaten the British could reinforce Canada, and the Americans tried once more on the Niagara. They took Fort Erie on 3 July, and Winfield Scott's trained brigade beat Phineas Riall at Chippawa on 5 July. Lundy's Lane on 25 July, considered the bloodiest battle of the war, ended in a stalemate, and Brown fell back to Fort Erie. The British assault on it on 14 August cost them about 950 men against 84 American losses. They lifted the siege, and the Americans blew up the fort and recrossed the river in the autumn.""",
            date=when(1814, 7, end=(1814, 9)), camera={"center": [-79.1, 43.0], "zoom": 8.4},
            entities=[ent("Battle of Chippawa", "Q1793109", role="5 July 1814"), ent("Battle of Lundy's Lane", "Q364322", role="25 July 1814"),
                      ent("Siege of Fort Erie", "Q7510006", role="August–September 1814"),
                      ent("Winfield Scott", "Q354759", role="US brigade commander"), ent("Jacob Brown", "Q11122898", role="US commander"),
                      ent("Phineas Riall", "Q1265505", role="British commander"), ent(*US, show=True), ent(*UK, show=True)])
    st.hide("harrison"); st.hide("procter")
    st.state("chippawa", active=True); st.state("lundy", active=True); st.state("fort-erie", active=True, state="contested")
    st.state("niagara-front", area=hull(FORT_ERIE, CHIPPAWA, LUNDY, QUEENSTON, km=10))
    st.put("us-niagara", start=list(BUFFALO), at=list(FORT_ERIE), move="march", via=[CHIPPAWA, LUNDY, (-79.0, 42.98)]); conj(st)
    st.put("uk-niagara", start=list(FORT_GEORGE), at=list(offset(FORT_ERIE, east=3500, north=3500)), move="advance", via=[LUNDY])

    # 11 ──
    st.step("washington", "Washington burns", "August 1814", """A brigade of 2,500 Peninsular War veterans under Robert Ross came from Bermuda and joined the ships and troops already on station under Admiral Cochrane to raid the Chesapeake coasts. Ross's force, about 4,500 strong, landed on the Patuxent, scattered Barney's flotilla and on 24 August routed a force of regulars and inexperienced state militia at Bladensburg. Ross entered Washington and burned the Capitol, the White House and other public buildings, sparing private homes, partly in retaliation for American burnings in Upper Canada. Officials fled into Virginia.""",
            date=when(1814, 8), camera={"center": [-76.6, 38.4], "zoom": 6.4},
            entities=[ent("Battle of Bladensburg", "Q1432141", role="24 August 1814"), ent("Robert Ross", "Q1538405", role="British commander"),
                      ent("Alexander Cochrane", "Q714600", role="British admiral"), ent("Washington, D.C.", "Q61", role="the capital"),
                      ent(*UK, show=True), ent(*US, show=True)])
    st.hide("us-niagara"); st.hide("uk-niagara")
    st.state("bermuda", active=True); st.state("bladensburg", active=True)
    st.state("washington", active=True, state="burning")
    st.state("chesapeake-route", active=True, line=chain(CHES_LEG, ROSS_LEG))
    st.put("uk-fleet", start=list(BERMUDA), at=list(BENEDICT_ANCHOR), move="sail", via=CHES_LEG[1:-1]); conj(st)
    st.put("ross", start=list(BENEDICT), at=list(WASHINGTON), move="march", via=[BLADENSBURG]); conj(st)
    st.put("us-chesapeake", start=list(BALTIMORE), at=list(offset(BLADENSBURG, east=-3000, north=2000)), move="advance")

    # 12 ──
    st.step("plattsburgh", "Plattsburgh: the northern invasion fails", "September 1814", """Prevost led about 10,000 men from Lower Canada south toward Lake Champlain, but he would not storm Alexander Macomb's defences at Plattsburgh without naval control of the lake. He forced Captain Downie to attack with the unfinished HMS Confiance on 11 September. Thomas Macdonough's squadron won after a hard fight and Downie was killed. Prevost called off the attack and withdrew into Canada, a result that strengthened the American hand in the talks then under way at Ghent.""",
            date=when(1814, 9), camera={"center": [-73.5, 44.9], "zoom": 7.8},
            entities=[ent("Battle of Plattsburgh", "Q2237111", role="6 to 11 September 1814"), ent("George Prevost", "Q602260", role="British commander"),
                      ent(*UK, show=True), ent(*US, show=True)])
    st.hide("uk-fleet"); st.hide("ross"); st.hide("us-chesapeake")
    st.state("plattsburgh", active=True)
    st.put("prevost", start=list(MONTREAL), at=list(PREVOST_CAMP), move="advance")
    st.put("macomb", start=list(MACOMB_FORTS), at=list(MACOMB_FORTS))

    # 13 ──
    st.step("baltimore", "Baltimore holds", "September 1814", """The British turned on Baltimore. Ross landed at North Point on 12 September and was killed by American snipers as the advance began, and the fight at North Point ended with the army still short of the city. The fleet bombarded Fort McHenry for 25 hours, but could not force the harbour and a night barge attack was beaten off. The army withdrew and the fleet sailed. Francis Scott Key, watching from a ship, wrote the poem that became 'The Star-Spangled Banner'.""",
            date=when(1814, 9), camera={"center": [-76.5, 39.1], "zoom": 8.4},
            entities=[ent("Battle of Baltimore", "Q1850527", role="12 to 14 September 1814"), ent("Battle of North Point", "Q4871911", role="12 September"),
                      ent("Fort McHenry", "Q1438634", role="bombarded for 25 hours"), ent("Baltimore", "Q5092", role="the target"),
                      ent("Robert Ross", "Q1538405", role="killed at North Point"), ent(*UK, show=True), ent(*US, show=True)])
    st.hide("prevost"); st.hide("macomb")
    st.state("baltimore", active=True); st.state("fort-mchenry", active=True, state="held")
    st.state("washington", state="recovered")
    st.put("uk-fleet", start=list(BENEDICT_ANCHOR), at=list(PATAPSCO_FLEET), move="sail", via=[*BAY_UP, (-76.49, 39.19)]); conj(st)
    st.put("ross", start=list(BENEDICT), at=list(NORTH_POINT), move="sail", via=[*BAY_UP, (-76.44, 39.20)], state="killed"); conj(st)
    st.put("us-chesapeake", start=list(BLADENSBURG), at=list(offset(BALTIMORE, east=6000, north=-2000)), move="march")

    # 14 ──
    st.step("gulf", "The Gulf coast and the road to New Orleans", "September–December 1814", """British arms reached the Red Sticks and runaway slaves at Apalachicola in 1814, and Spanish Pensacola was opened to the Royal Navy. The attack on Fort Bowyer on 14 September was repulsed, and in November Jackson took Pensacola with about 4,000 men. Cochrane's ships then reached the Louisiana coast on 9 December, carrying an army sent to gain control of the entrance of the Mississippi. They beat the American gunboats on Lake Borgne on 14 December and landed, while Jackson marched in and fortified south of New Orleans.""",
            date=when(1814, 9, end=(1814, 12)), camera={"center": [-88.8, 30.2], "zoom": 6.2},
            entities=[ent("Battle of Lake Borgne", "Q2890908", role="14 December 1814"), ent("Fort Bowyer", "Q5470844", role="repulsed British, 14 September"),
                      ent("Andrew Jackson", "Q11817", role="US general"), ent("New Orleans", "Q34404", role="the objective"),
                      ent(*US, show=True), ent(*UK, show=True)])
    st.hide("uk-fleet"); st.hide("ross"); st.hide("us-chesapeake")
    st.state("fort-bowyer", active=True); st.state("lake-borgne", active=True)
    st.state("neworleans", active=True)
    st.state("jackson-route", line=chain(JACKSON_LEG, JACKSON_LEG2))
    st.put("jackson", start=list(HORSESHOE), at=list(offset(NEW_ORLEANS, east=6000, north=-4000)), move="march", via=JACKSON_LEG2[1:-1]); conj(st)
    st.state("pensacola", active=True)
    st.put("uk-gulf", start=[-87.6, 28.9], at=list(LAKE_BORGNE), move="sail", via=[(-88.7, 29.9), (-89.0, 30.15)]); conj(st)

    # 15 ──
    st.step("new-orleans", "New Orleans, 8 January 1815", "8 January 1815", """On 8 January 1815 Edward Pakenham's veterans advanced across open ground at Chalmette against Jackson's earthworks, held by regulars, militia, pirates and other volunteers. Artillery and musketry broke the assault in about half an hour. By the official returns the British lost over 2,000, including Pakenham and Samuel Gibbs, and the Americans 71. The battle came fifteen days after the peace was signed but before the United States ratified it, and the victory made Jackson a national hero. The British withdrew.""",
            date=when(1815, 1), camera={"center": [-89.8, 30.0], "zoom": 8.6},
            entities=[ent("Battle of New Orleans", "Q41894", role="8 January 1815"), ent("Edward Pakenham", "Q1293005", role="killed"),
                      ent("Andrew Jackson", "Q11817", role="US commander"), ent(*US, show=True), ent(*UK, show=True)])
    st.hide("uk-gulf")
    st.state("chalmette", active=True)
    st.put("jackson", at=list(offset(CHALMETTE, east=-1500, north=500)))
    st.put("pakenham", start=list(LAKE_BORGNE), at=list(offset(CHALMETTE, east=2500, north=-1500)), move="march", state="engaged"); conj(st)

    # 16 ──
    st.step("ghent", "The peace of Ghent", "December 1814–February 1815", """Talks had begun at Ghent in August 1814. Britain first sought a buffer state for the Indigenous nations, naval control of the lakes and access to the Mississippi, and the Americans asked for Upper Canada. After Plattsburgh, Baltimore and a tired Europe, Lord Liverpool settled for the pre-war status quo. The treaty was signed on 24 December, ratified by the Prince Regent on 27 December and by the United States on 17 February 1815. Territory was returned and the boundary restored, and Indigenous nations won nothing lasting.""",
            date=when(1815, 2), camera={"center": [-38.0, 44.0], "zoom": 2.1},
            entities=[ent("Treaty of Ghent", "Q1324198", role="signed 24 December 1814"), ent("Earl of Liverpool", "Q312569", role="British prime minister"),
                      ent(*US, show=True), ent(*UK, show=True)])
    st.hide("jackson"); st.hide("pakenham")
    st.state("ghent", active=True)
    st.state("washington", active=True, state="recovered")
    st.note((3.72, 51.05), "Treaty signed 24 December 1814", "event")

    features = [
        city("washington", WASHINGTON, "Washington", name="Washington, D.C.", qid="Q61"),
        city("detroit", DETROIT, "Detroit", name="Detroit", qid="Q12439"),
        city("toronto", YORK, "York (Toronto)", name="Toronto", qid="Q172"),
        city("baltimore", BALTIMORE, "Baltimore", name="Baltimore", qid="Q5092", kind="port"),
        city("neworleans", NEW_ORLEANS, "New Orleans", name="New Orleans", qid="Q34404", kind="port"),
        city("boston", BOSTON, "Boston", name="Boston", kind="port"),
        city("bermuda", BERMUDA, "Bermuda", name="Bermuda", kind="port"),
        city("ghent", (3.72, 51.05), "Ghent", name="Ghent"),
        city("chicago", CHICAGO, "Fort Dearborn", name="Fort Dearborn"),
        city("fort-meigs", FORT_MEIGS, "Fort Meigs", name="Fort Meigs"),
        city("pensacola", PENSACOLA, "Pensacola", name="Pensacola", kind="port"),
        city("fort-george", FORT_GEORGE, "Fort George", name="Fort George", qid=None),
        site("detroit-battle", DETROIT, "Siege of Detroit, 1812", "Battle of Detroit", "Q2888469"),
        site("queenston-battle", QUEENSTON, "Queenston Heights, 1812", "Battle of Queenston Heights", "Q200682"),
        site("constitution-site", GUERRIERE, "Constitution v. Guerriere, 1812", "USS Constitution vs HMS Guerriere", "Q7868544", conjectural=True),
        site("frenchtown", FRENCHTOWN, "Frenchtown, 1813", "Battle of Frenchtown", None, conjectural=True),
        site("stoney", STONEY, "Stoney Creek, 1813", "Battle of Stoney Creek", "Q177470"),
        site("fort-mims", FORT_MIMS, "Fort Mims, 1813", "Fort Mims", None, conjectural=True),
        site("horseshoe", HORSESHOE, "Horseshoe Bend, 1814", "Battle of Horseshoe Bend", "Q1785910"),
        site("lake-erie-site", PUT_IN_BAY, "Lake Erie, 1813", "Battle of Lake Erie", "Q990715"),
        site("thames", THAMES, "The Thames, 1813", "Battle of the Thames", "Q645288"),
        site("tecumseh-note", offset(THAMES, east=7000, north=6000), "Tecumseh killed", "Tecumseh", None),
        site("chippawa", CHIPPAWA, "Chippawa, 1814", "Battle of Chippawa", "Q1793109"),
        site("lundy", LUNDY, "Lundy's Lane, 1814", "Battle of Lundy's Lane", "Q364322"),
        site("fort-erie", FORT_ERIE, "Fort Erie, 1814", "Siege of Fort Erie", "Q7510006"),
        site("bladensburg", BLADENSBURG, "Bladensburg, 1814", "Battle of Bladensburg", "Q1432141"),
        site("plattsburgh", PLATTSBURGH, "Plattsburgh, 1814", "Battle of Plattsburgh", "Q2237111"),
        site("fort-mchenry", FORT_MCHENRY, "Fort McHenry, 1814", "Fort McHenry", "Q1438634"),
        site("fort-bowyer", FORT_BOWYER, "Fort Bowyer, 1814", "Fort Bowyer", "Q5470844"),
        site("lake-borgne", LAKE_BORGNE, "Lake Borgne, 1814", "Battle of Lake Borgne", "Q2890908"),
        site("chalmette", CHALMETTE, "New Orleans (Chalmette), 1815", "Battle of New Orleans", "Q41894"),
        march("brock-route", "Brock's march to Detroit and Niagara", sea_chain(BROCK_LEG, BROCK_LEG2), route_kind="campaign"),
        march("harrison-route", "Harrison's advance to the Thames", chain(HARRISON_LEG), route_kind="campaign"),
        march("jackson-route", "Jackson's road to Horseshoe Bend and New Orleans", chain(JACKSON_LEG, JACKSON_LEG2), route_kind="campaign"),
        march("chesapeake-route", "British voyage and march on Washington", sea_chain(CHES_LEG) , route_kind="campaign"),
        region("michigan", "extent", "Michigan Territory held by Britain", hull(*MICHIGAN, km=3), side="uk"),
        region("niagara-front", "front", "Niagara front", hull(FORT_GEORGE, QUEENSTON, STONEY, BURLINGTON, km=14), side="us"),
        region("creek-country", "affected", "Upper Creek country", hull((-86.9, 32.8), (-85.7, 33.0), (-86.2, 33.9), (-87.2, 33.4), km=30)),
    ]
    return st.doc(
        schema=3, slug="war-of-1812", kind="war",
        entity={"name": "War of 1812", "wikidata": "Q26013"},
        title="The War of 1812, 1812–1815", date_label="1812–1815", year=1812,
        period={"start": {"year": 1812, "month": 6}, "end": {"year": 1815, "month": 2}},
        camera={"center": [-78.0, 41.0], "zoom": 4.0},
        intro="The United States declared war on Britain on 18 June 1812, angered by trade restrictions in the Napoleonic Wars and by the impressment of sailors. The war was fought on the Great Lakes, the Niagara and Detroit frontiers, the Chesapeake, the Gulf coast and the Atlantic. Britain, busy in Europe, mostly stood on the defensive until Napoleon fell, while American invasions of Canada failed and the Royal Navy blockaded the coast. Indigenous nations fought on both sides; those allied to Britain, led in the Northwest by Tecumseh, were resisting American expansion. This replay follows Detroit, Lake Erie, Niagara, the Creek War, the burning of Washington, Baltimore and New Orleans, to the peace of Ghent.",
        outcome="Inconclusive: the Treaty of Ghent restored the pre-war boundary with British North America, and neither side took territory from the other. The United States kept the Old Northwest, while the Indigenous nations allied to Britain lost their cause and much of their land.",
        uncertainty="All marches and sailing lines are reconstructions, as are the Michigan, Niagara and Upper Creek regions. Fort Mims, Frenchtown and the Constitution-Guerriere position are conjectural; the Wikidata point for the frigate action is a rough estimate. Casualty and strength figures differ between sources: British regulars in North America in 1812 are given as 6,034 in Canada or 9,777 in regular units and fencibles, and frigates lost as three on each side or eight American and six British. Britain did not return escaped slaves as the Treaty of Ghent required and later paid compensation; estimates of their number run from at least 3,000 to about 4,000.",
        legend=[{"swatch": "#1d4ed8", "label": "United States", "style": "dot"},
                {"swatch": "#b91c1c", "label": "British and allies", "style": "dot"},
                {"swatch": "#475569", "label": "March or voyage (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Front or occupied area", "style": "fill"}],
        sources=[{"title": "War of 1812 — Wikipedia", "url": "https://en.wikipedia.org/wiki/War_of_1812", "kind": "web"},
                 {"title": "Siege of Detroit — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Detroit", "kind": "web"},
                 {"title": "Battle of New Orleans — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_New_Orleans", "kind": "web"}],
        sides=[{"id": "us", "name": "United States and allies", "color": "#1d4ed8", "polity": {"name": US[0], "wikidata": US[1]}},
               {"id": "uk", "name": "Britain, Canadas and Indigenous allies", "color": "#b91c1c", "polity": {"name": UK[0], "wikidata": UK[1]}}],
        units=[{"id": "hull", "side": "us", "kind": "army", "label": "Hull's army of the Northwest"},
               {"id": "brock", "side": "uk", "kind": "army", "label": "Brock's force"},
               {"id": "constitution", "side": "us", "kind": "ship", "label": "USS Constitution"},
               {"id": "us-niagara", "side": "us", "kind": "army", "label": "American Niagara army"},
               {"id": "uk-niagara", "side": "uk", "kind": "army", "label": "British Niagara army"},
               {"id": "harrison", "side": "us", "kind": "army", "label": "Harrison's army"},
               {"id": "procter", "side": "uk", "kind": "army", "label": "Procter and Tecumseh"},
               {"id": "jackson", "side": "us", "kind": "army", "label": "Jackson's army"},
               {"id": "perry", "side": "us", "kind": "fleet", "label": "Perry's squadron"},
               {"id": "uk-fleet", "side": "uk", "kind": "fleet", "label": "Cochrane's fleet"},
               {"id": "ross", "side": "uk", "kind": "army", "label": "Ross's troops"},
               {"id": "us-chesapeake", "side": "us", "kind": "army", "label": "Maryland defenders"},
               {"id": "prevost", "side": "uk", "kind": "army", "label": "Prevost's army"},
               {"id": "macomb", "side": "us", "kind": "army", "label": "Macomb's garrison"},
               {"id": "uk-gulf", "side": "uk", "kind": "fleet", "label": "British Gulf squadron"},
               {"id": "pakenham", "side": "uk", "kind": "army", "label": "Pakenham's army"}],
        features=features,
    )
