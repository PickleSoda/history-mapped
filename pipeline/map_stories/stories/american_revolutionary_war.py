"""American Revolutionary War, 1775-1783 — map story builder (schema 3, war).
Sources: the Wikipedia articles on the war, the Siege of Yorktown and the Siege of Pensacola, read through
`brief` and `research`.
Anchors: battle sites from their own P625 (Lexington and Concord, Bunker Hill, Long Island, Trenton, Saratoga,
Brandywine, Quebec, Charleston, Camden, Kings Mountain, Cowpens, Guilford, Yorktown, the Chesapeake capes,
Vincennes, Pensacola); towns from `places` (OSM). Reconstructed: every march and sea route (waypoints are
my own), the Iroquois country, the British-held and Patriot-held hulls, the French fleet's passage from the
Caribbean to Savannah in 1779, Gates's approach to Camden from North Carolina and the allied march to Virginia
in 1781."""
from pipeline.map_stories.geo import merge_rings, offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
BOSTON = (-71.058, 42.359)
LEXINGTON = (-71.231, 42.449)      # P625 (approx. lat, brief truncated)
CONCORD = (-71.349, 42.460)
CAMBRIDGE = (-71.106, 42.373)
BUNKER = (-71.061, 42.376)         # P625
TICONDEROGA = (-73.388, 43.842)
MONTREAL = (-73.570, 45.503)
QUEBEC = (-71.208, 46.814)
QUEBEC_BATTLE = (-71.202, 46.815)  # P625
HALIFAX = (-63.586, 44.649)
NYC = (-74.006, 40.713)
STATEN = (-74.150, 40.580)
LONG_ISLAND = (-73.981, 40.665)    # P625
WHITE_PLAINS = (-73.763, 41.034)   # conjectural, from general knowledge
NEW_BRUNSWICK = (-74.45, 40.49)    # waypoint of the retreat, conjectural
CROSSING = (-74.873, 40.300)       # P625 Washington's crossing
BUCKS_BANK = (-74.95, 40.25)       # west bank, conjectural
TRENTON = (-74.766, 40.220)
PRINCETON = (-74.660, 40.350)      # conjectural
MORRISTOWN = (-74.481, 40.797)
ALBANY = (-73.755, 42.651)
SARATOGA = (-73.6375, 42.999)      # P625
HEAD_OF_ELK = (-75.83, 39.60)      # conjectural landing
BRANDYWINE = (-75.590, 39.872)     # P625
PHILADELPHIA = (-75.164, 39.953)
VALLEY_FORGE = (-75.470, 40.097)
MONMOUTH = (-74.27, 40.26)         # Freehold, conjectural
NEWPORT = (-71.31, 41.49)
KASKASKIA = (-89.916, 37.921)
VINCENNES = (-87.536, 38.679)      # P625
SAVANNAH = (-81.092, 32.079)
CHARLESTON = (-79.940, 32.790)
CAMDEN = (-80.614, 34.365)         # P625
KINGS_MTN = (-81.381, 35.143)      # P625
COWPENS = (-81.816, 35.137)        # P625
GUILFORD = (-79.844, 36.132)       # P625
WILMINGTON = (-77.949, 34.235)
PETERSBURG = (-77.40, 37.23)
WILLIAMSBURG = (-76.707, 37.27)
YORKTOWN = (-76.5025, 37.2308)     # P625
CHESAPEAKE = (-75.539, 36.9675)    # P625 (capes)
NEW_ORLEANS = (-90.07, 29.95)
BATON_ROUGE = (-91.19, 30.45)
NATCHEZ = (-91.40, 31.56)
MOBILE = (-88.044, 30.691)
PENSACOLA = (-87.297, 30.345)      # P625 (approx.)
FINGER_LAKES = [(-76.2, 42.9), (-77.4, 42.8), (-75.6, 42.7), (-76.8, 42.2)]  # Iroquois country, conjectural

# ── route segments ──
Q_LEG = [TICONDEROGA, (-73.45, 44.7), MONTREAL, (-72.4, 46.1), QUEBEC]
B_NY1 = [HALIFAX, (-66.5, 42.8), (-71.0, 40.3), STATEN]
# out by the Narrows, down the coast, in between the capes and up the bay's main channel to the Elk River
B_PHIL = [NYC, (-74.03, 40.6), (-73.95, 40.45), (-73.9, 40.1), (-74.0, 39.6), (-74.6, 38.85), (-74.95, 38.2), (-75.5, 37.5),
          (-75.8, 36.98), (-76.05, 37.02), (-76.15, 37.4), (-76.15, 37.75), (-76.25, 38.1), (-76.38, 38.45),
          (-76.42, 38.85), (-76.32, 39.2), (-76.2, 39.36), (-75.98, 39.43), (-75.9, 39.52), HEAD_OF_ELK,
          BRANDYWINE, PHILADELPHIA]
B_BACK = [PHILADELPHIA, MONMOUTH, NYC]
BURG = [MONTREAL, (-73.5, 45.0), TICONDEROGA, (-73.6, 43.2), SARATOGA]
SOUTH1 = [SAVANNAH, (-80.5, 32.4), CHARLESTON, (-80.3, 33.6), CAMDEN]
SOUTH2 = [CAMDEN, (-80.8, 35.2), GUILFORD, (-78.5, 34.9), WILMINGTON]
SOUTH3 = [WILMINGTON, (-78.0, 35.8), PETERSBURG, WILLIAMSBURG, YORKTOWN]
ALLIED = [WHITE_PLAINS, (-74.3, 40.6), PHILADELPHIA, HEAD_OF_ELK, (-76.5, 38.7), WILLIAMSBURG, YORKTOWN]
GRASSE = [(-61.0, 15.0), (-66.0, 26.0), (-72.0, 32.5), CHESAPEAKE]
GRAVES = [(-73.9, 40.5), (-73.0, 38.0), CHESAPEAKE]
# d'Estaing came up from the Caribbean in 1779 (Siege of Savannah article); the start point is conjectural
FRENCH_S = [(-70.5, 20.4), (-72.5, 25.5), (-78.5, 30.5), (-80.8, 31.9)]
GALVEZ = [NEW_ORLEANS, BATON_ROUGE, NATCHEZ]
GALVEZ2 = [NEW_ORLEANS, (-89.3, 30.15), MOBILE, (-87.8, 30.25), PENSACOLA]

BRIT = ("Kingdom of Great Britain", "Q161885")
USA = ("United States", "Q30")
FRA = ("Kingdom of France", "Q70972")
ESP = ("Kingdom of Spain", "Q3399982")
LOY = ("American Loyalists", "Q935481")
WASH = ("George Washington", "Q23")


def _us_1783() -> list:
    """The Atlantic-side states of 1783, from small hulls along the coast (conjectural)."""
    maine = hull((-67.5, 45.05), (-68.8, 44.8), (-69.8, 44.3), (-70.25, 43.66), (-70.6, 44.6), (-69.0, 45.4), km=20)
    upper_ne = hull((-70.25, 43.66), (-71.06, 42.36), (-73.75, 42.65), (-72.6, 44.3), (-71.5, 44.6), km=20)
    lower_ne = hull((-71.06, 42.36), (-70.3, 41.7), (-71.4, 41.5), (-72.9, 41.3), (-73.75, 42.65), km=20)
    north = merge_rings(maine, upper_ne, lower_ne)
    middle = hull((-73.75, 42.65), (-74.0, 40.7), (-74.4, 39.4), (-75.14, 38.77), (-76.6, 39.3),
                  (-80.0, 40.44), (-79.0, 42.0), (-75.9, 42.0), km=25)
    south = hull((-76.6, 39.3), (-76.3, 36.85), (-77.95, 34.23), (-79.94, 32.79), (-81.1, 32.08),
                 (-82.0, 33.5), (-82.5, 35.6), (-80.0, 37.3), (-79.0, 39.0), km=25)
    return merge_rings(north, middle, south)


def build() -> dict:
    st = Story()

    # 1 ── Lexington and Concord
    st.step("lexington", "Lexington and Concord", "April 1775",
            """General Thomas Gage, governor of Massachusetts, resolved to seize the militia's stores at Concord and to
            arrest John Hancock and Samuel Adams. Patriot riders warned the countryside on the night of 18 April. At
            dawn on 19 April a skirmish at Lexington, the shot heard round the world, opened the war, and the British
            column went on to a fuller fight at Concord. On the road back, militia fire from every side cost the
            column about 300 casualties, and the troops returned to Boston, which the gathering militia then began to
            besiege.""",
            date=when(1775, 4), camera={"center": [-71.2, 42.42], "zoom": 8.6},
            entities=[ent(*BRIT, role="the Crown, whose army marched out", show=True),
                      ent("Battles of Lexington and Concord", "Q778010", role="first action of the war")])
    st.state("boston", active=True)
    st.state("lexington-site", active=True)
    st.put("b-main", start=list(BOSTON), at=list(BOSTON), move="march", via=[LEXINGTON, CONCORD, LEXINGTON])
    st.put("p-mil", start=list(CONCORD), at=list(CAMBRIDGE), move="attack", via=[LEXINGTON])
    st.note(offset(CONCORD, north=7_000), "Stores at Concord", "event")

    # 2 ── siege of Boston
    st.step("boston", "Bunker Hill and the siege of Boston", "June 1775 – March 1776",
            """In May 1775 reinforcements under Howe, Burgoyne and Clinton reached Boston, and on 17 June the British
            took the Charlestown Peninsula at Bunker Hill in a frontal assault that cost them over a thousand
            casualties. Congress made George Washington commander in chief of the new Continental Army, and he
            took command on 3 July. In March 1776 Henry Knox's guns, brought from Fort Ticonderoga, were set on
            Dorchester Heights overnight, and Howe, who had replaced Gage, evacuated Boston on 17 March and sailed
            for Halifax.""",
            date=when(1775, 6, end=(1776, 3)), camera={"center": [-69.5, 43.0], "zoom": 5.2},
            entities=[ent(*WASH, role="commander in chief from July 1775"),
                      ent("Continental Army", "Q54122", role="formed June 1775"),
                      ent("Battle of Bunker Hill", "Q334029", role="costly British assault"),
                      ent("Siege of Boston", "Q815128", role="ended by the evacuation"),
                      ent("William Howe", "Q333422", role="succeeded Gage")])
    st.state("bunker-site", active=True)
    st.state("halifax", active=True)
    st.hide("p-mil")
    st.put("p-wash", at=list(CAMBRIDGE))
    st.put("b-main", at=list(HALIFAX), move="sail", via=[(-69.8, 42.2), (-66.5, 43.2), (-65.5, 43.2), (-64.3, 44.1)])
    conj(st)
    st.note(offset(BUNKER, east=-25_000, north=-20_000), "Dorchester Heights fortified, 5 March", "event")

    # 3 ── invasion of Canada
    st.step("quebec", "The invasion of Quebec", "August 1775 – October 1776",
            """Congress feared an attack from Canada and sent a second invasion north. Montgomery left Ticonderoga in
            late August 1775 and took Montreal, while Arnold crossed the Maine wilderness; together they assaulted
            Quebec on 31 December and were beaten off. They kept a loose blockade until they retreated on 6 May
            1776, and a second defeat at Trois-Rivieres on 8 June ended the effort. British naval victory at
            Valcour Island in October pushed the Americans back to Ticonderoga. The failures hurt Patriot support,
            while aggressive anti-Loyalist policies in New England alienated the Canadians.""",
            date=when(1775, 8, end=(1776, 10)), camera={"center": [-72.5, 45.0], "zoom": 5.4},
            entities=[ent(*BRIT, role="held Quebec", show=True),
                      ent("Battle of Quebec", "Q1840117", role="31 December 1775")])
    st.state("quebec-site", active=True)
    st.state("montreal", active=True)
    st.state("ticonderoga", active=True)
    st.state("route-quebec", active=True, line=chain(Q_LEG))
    st.put("p-north", start=list(TICONDEROGA), at=list(QUEBEC), move="advance", via=Q_LEG[1:-1])
    conj(st)

    # 4 ── New York
    st.step("new-york", "The loss of New York", "July – December 1776",
            """Howe sailed from Halifax and began landing on Staten Island on 2 July, the day Congress voted for
            independence. On 27 August he outflanked Washington on Long Island, and Washington slipped his troops across the East
            River to Manhattan without loss. Howe took New York on 15 September, fought at Harlem Heights, Pell's
            Point and White Plains, and captured Fort Washington on 16 November with 3,000 prisoners. The Continental
            Army, below 5,000 men, fell back across New Jersey, and Congress left Philadelphia for Baltimore.""",
            date=when(1776, 7, end=(1776, 12)), camera={"center": [-73.9, 40.7], "zoom": 8.0},
            entities=[ent(*USA, role="declared independence in July 1776", show=True),
                      ent(*BRIT, role="landed an army at New York", show=True),
                      ent("Battle of Long Island", "Q862751", role="27 August 1776")])
    st.hide("p-north")
    st.state("nyc", active=True)
    st.state("longisland-site", active=True)
    st.state("ny-held", active=True, area=hull(NYC, STATEN, LONG_ISLAND, km=22))
    st.put("b-main", start=list(HALIFAX), at=list(NYC), move="sail", via=B_NY1[1:])
    conj(st)
    st.put("p-wash", start=list(CAMBRIDGE), at=list(BUCKS_BANK), move="march",
           via=[(-72.9, 41.3), NYC, NEW_BRUNSWICK])
    conj(st)

    # 5 ── Trenton and Princeton
    st.step("trenton", "Trenton and Princeton", "December 1776 – January 1777",
            """On the night of 25 to 26 December Washington crossed the Delaware in a hard, dangerous operation and
            surprised the Hessian garrison at Trenton, whose commander Johann Rall was killed. About 900 prisoners and
            the guns were taken. A British attempt to retake the town was stopped at Assunpink Creek on 2 January;
            that night Washington slipped round Cornwallis and beat his rearguard at Princeton next day. The two
            victories revived morale and showed the French that the Americans were worth backing. Washington then
            wintered at Morristown.""",
            date=when(1776, 12, end=(1777, 1)), camera={"center": [-74.7, 40.4], "zoom": 8.6},
            entities=[ent("Battle of Trenton", "Q653664", role="26 December 1776"),
                      ent(*WASH, role="led the crossing")])
    st.state("trenton-site", active=True)
    st.state("morristown", active=True)
    st.put("p-wash", at=list(MORRISTOWN), move="march", via=[CROSSING, TRENTON, PRINCETON])
    st.note(offset(CROSSING, east=-5_000, north=5_000), "Delaware crossed, night of 25 December", "event")

    # 6 ── Saratoga
    st.step("saratoga", "Burgoyne's army surrenders at Saratoga", "June – October 1777",
            """London chose to isolate New England by taking the Hudson Valley. John Burgoyne led regulars, German troops
            and Canadian militia south from Montreal on 14 June and took Ticonderoga on 5 July. Gates's men blocked
            roads and stripped the land, a foraging column was lost at Bennington on 16 August, and St Leger's thrust
            from Lake Ontario turned back. Burgoyne reached Saratoga on 13 September, failed at Freeman's Farm and
            Bemis Heights, and on 17 October surrendered about 6,200 men.""",
            date=when(1777, 6, end=(1777, 10)), camera={"center": [-73.6, 43.4], "zoom": 7.4},
            entities=[ent("John Burgoyne", "Q436775", role="surrendered 17 October"),
                      ent("Horatio Gates", "Q365124", role="commanded the Northern Army"),
                      ent("Battles of Saratoga", "Q846674", role="September – October 1777")])
    st.state("saratoga-site", active=True)
    st.state("albany", active=True)
    st.state("route-burgoyne", active=True, line=chain(BURG))
    st.put("b-burg", start=list(MONTREAL), at=list(SARATOGA), move="advance", via=BURG[1:-1])
    conj(st)
    st.put("p-gates", start=list(ALBANY), at=list((-73.65, 42.95)), move="advance")

    # 7 ── Philadelphia
    st.step("philadelphia", "Howe takes Philadelphia", "August – December 1777",
            """Instead of joining Burgoyne, Howe sailed from New York and landed in Chesapeake Bay on 24 August. He beat
            Washington at Brandywine on 11 September, let him withdraw in good order, and Cornwallis entered
            Philadelphia on 26 September. Washington's attack at Germantown on 4 October failed but impressed
            foreign observers. The Delaware forts fell by mid-November, and on 19 December the Americans entered
            winter quarters at Valley Forge, where about 2,000 died and von Steuben introduced Prussian drill.""",
            date=when(1777, 8, end=(1777, 12)), camera={"center": [-75.2, 39.9], "zoom": 7.6},
            entities=[ent("Battle of Brandywine", "Q301487", role="11 September 1777"),
                      ent("William Howe", "Q333422", role="took Philadelphia"),
                      ent(*WASH, role="wintered at Valley Forge")])
    st.hide("b-burg")
    st.hide("p-gates")
    st.state("philadelphia", active=True)
    st.state("brandywine-site", active=True)
    st.state("valleyforge", active=True)
    st.state("route-howe", active=True, line=sea_chain(B_PHIL[:7]) if False else chain(B_PHIL))
    st.put("b-main", at=list(PHILADELPHIA), move="sail", via=B_PHIL[1:-1])
    conj(st)
    st.put("p-wash", at=list(VALLEY_FORGE), move="march", via=[(-75.59, 39.87), (-75.25, 40.07)])
    conj(st)

    # 8 ── French alliance
    st.step("alliance", "France enters the war", "February – August 1778",
            """Saratoga convinced France's foreign minister Vergennes that an alliance was needed to stop a British
            settlement with the colonies. On 6 February 1778 France and the United States signed treaties of
            commerce and alliance. Clinton, who replaced Howe in May, withdrew from Philadelphia to New York; the
            Americans pursued and fought an inconclusive Battle of Monmouth on 28 June. A French fleet under
            d'Estaing then joined an attack on Newport that August, but a storm damaged the ships and the French
            withdrew.""",
            date=when(1778, 2, end=(1778, 8)), camera={"center": [-73.4, 40.6], "zoom": 6.8},
            entities=[ent(*FRA, role="allied with the United States", show=True),
                      ent(*USA, show=True),
                      ent("Henry Clinton", "Q450734", role="British commander from May 1778")])
    st.hide("b-burg")
    st.state("newport", active=True)
    st.put("b-main", at=list(NYC), move="march", via=B_BACK[1:-1])
    conj(st)
    st.put("p-wash", at=list(WHITE_PLAINS), move="march", via=[MONMOUTH, (-74.2, 40.7)])
    conj(st)
    st.put("f-fleet", at=list(NEWPORT))
    st.note(offset(NEWPORT, east=-5_000, north=-50_000), "Newport attack fails, August", "event")

    # 9 ── The western frontier
    st.step("west", "The western frontier", "July 1778 – 1779",
            """George Rogers Clark led Virginia militia, French-Canadian settlers and Indian allies to seize Kaskaskia on
            4 July 1778 and then Vincennes. Henry Hamilton retook Vincennes, but in February 1779 Clark counterattacked
            and took Hamilton prisoner. In the east, persistent raids by Iroquois allies of Britain brought the
            punitive Sullivan Expedition of July to September 1779, more than 4,000 soldiers who burned over forty
            villages and their crops. About 5,000 Iroquois fled to Canada and kept raiding.""",
            date=when(1778, 7, end=(1779, 9)), camera={"center": [-82.0, 40.5], "zoom": 4.6},
            entities=[ent("George Rogers Clark", "Q918990", role="took the Illinois country"),
                      ent("Siege of Fort Vincennes", "Q7510029", role="February 1779")])
    st.hide("f-fleet")
    st.state("kaskaskia", active=True)
    st.state("vincennes-site", active=True)
    st.state("iroquois", active=True, area=hull(*FINGER_LAKES, km=40))
    st.state("west-us", active=True, area=hull(KASKASKIA, VINCENNES, km=70))
    st.put("p-clark", start=list(KASKASKIA), at=list(VINCENNES), move="advance", via=[(-88.8, 38.4)])
    conj(st)

    # 10 ── South 1778-80
    st.step("south", "The Southern strategy", "December 1778 – October 1780",
            """Lord Germain expected strong Loyalist support in the South. Lieutenant-Colonel Campbell took Savannah on 29
            December 1778, and a French and American attempt to retake it in October 1779 failed. Cornwallis's
            troops captured Charleston in May 1780, with over 5,000 prisoners, the worst Patriot defeat of the war,
            and Tarleton routed Buford at the Waxhaws. Gates was beaten at Camden on 16 August. Yet Loyalist
            militia under Ferguson were defeated at Kings Mountain in October, and support proved far below
            what London had assumed.""",
            date=when(1778, 12, end=(1780, 10)), camera={"center": [-80.4, 33.6], "zoom": 6.4},
            entities=[ent(*BRIT, role="invaded Georgia and the Carolinas", show=True),
                      ent("American Loyalists", "Q935481", role="less numerous than hoped"),
                      ent("Siege of Charleston", "Q3235083", role="May 1780"),
                      ent("Battle of Camden", "Q1539513", role="16 August 1780"),
                      ent("Battle of Kings Mountain", "Q2035455", role="October 1780")])
    st.hide("p-clark")
    st.state("savannah", active=True, state="captured", by="b")
    st.state("charleston-site", active=True, state="captured", by="b")
    st.state("camden-site", active=True)
    st.state("kings-site", active=True)
    st.state("south-held", active=True, area=hull(SAVANNAH, CHARLESTON, CAMDEN, km=40))
    st.state("route-south", active=True, line=chain(SOUTH1))
    st.put("b-south", start=list(SAVANNAH), at=list(CAMDEN), move="advance", via=SOUTH1[1:-1])
    conj(st)
    st.put("p-south", start=[-80.1, 35.5], at=list(CAMDEN), move="advance")  # Gates came down from North Carolina
    conj(st)
    st.put("f-fleet", start=list(FRENCH_S[0]), at=[-80.8, 31.9], move="sail", via=FRENCH_S[1:-1])
    conj(st)

    # 11 ── Gulf coast
    st.step("gulf", "Gálvez on the Gulf coast", "1779 – May 1781",
            """From the start the Spanish governor of Louisiana, Bernardo de Gálvez, let American supplies move up from
            New Orleans. When Spain joined France's war in 1779, Gálvez cleared the British posts at Baton Rouge,
            Fort Bute and Natchez, which opened the Mississippi to Pittsburgh. In 1780 his move on Mobile broke
            British plans against New Orleans, and the siege of Pensacola, from 9 March to 10 May 1781, with nearly
            8,000 men, completed the conquest of West Florida.""",
            date=when(1779, 1, end=(1781, 5)), camera={"center": [-89.8, 30.7], "zoom": 6.2},
            entities=[ent(*ESP, role="entered the war in 1779", show=True),
                      ent("Bernardo de Gálvez", "Q386687", role="governor of Louisiana"),
                      ent("Siege of Pensacola", "Q2060558", role="9 March – 10 May 1781")])
    st.hide("f-fleet")
    st.state("neworleans", active=True)
    st.state("batonrouge", active=True, state="captured", by="s")
    st.state("natchez", active=True, state="captured", by="s")
    st.state("mobile", active=True, state="captured", by="s")
    st.state("pensacola-site", active=True, state="captured", by="s")
    st.state("route-galvez", active=True, line=chain(GALVEZ2))
    st.put("s-galvez", start=list(NEW_ORLEANS), at=list(PENSACOLA), move="advance", via=GALVEZ2[1:-1])
    conj(st)

    # 12 ── The Carolinas
    st.step("carolinas", "Greene and Cornwallis in the Carolinas", "December 1780 – June 1781",
            """Washington sent Nathanael Greene south in December 1780. Greene split his force, and Daniel Morgan's
            detachment all but destroyed Tarleton's British Legion at Cowpens on 17 January 1781. Greene then led
            Cornwallis on a long chase across North Carolina, and on 15 March fought at Guilford Court House; he
            lost the field but Cornwallis's heavy casualties forced him to retreat to Wilmington. By summer the
            Patriots held most of the interior, and the British were confined to Charleston and Savannah.""",
            date=when(1780, 12, end=(1781, 6)), camera={"center": [-79.8, 34.8], "zoom": 6.4},
            entities=[ent("Nathanael Greene", "Q366113", role="southern commander"),
                      ent("Charles Cornwallis", "Q164723", role="British commander in the south"),
                      ent("Battle of Cowpens", "Q1326527", role="17 January 1781"),
                      ent("Battle of Guilford Court House", "Q425773", role="15 March 1781")])
    st.state("cowpens-site", active=True)
    st.state("guilford-site", active=True)
    st.state("wilmington", active=True)
    st.state("south-held", area=hull(SAVANNAH, CHARLESTON, km=40))
    st.state("route-south", line=chain(SOUTH1, SOUTH2))
    st.put("b-south", at=list(WILMINGTON), move="retreat", via=SOUTH2[1:-1])
    conj(st)
    st.put("p-south", at=list(GUILFORD), move="march", via=[(-80.8, 35.2), (-80.3, 35.9)])
    conj(st)

    # 13 ── Yorktown
    st.step("yorktown", "Yorktown", "May – October 1781",
            """Cornwallis left Wilmington for Virginia and reached Petersburg on 20 May; Clinton later ordered him to
            fortify a deep-water base at Yorktown. In July the French army joined Washington north of New York, and
            the allies began moving south while de Grasse sailed from the West Indies. On 5 September de Grasse
            beat Graves at the Battle of the Chesapeake, sealing the bay. Washington and Rochambeau reached
            Yorktown on 28 September, and after redoubts fell on 14 October Cornwallis capitulated on 19 October
            with over 7,000 men.""",
            date=when(1781, 5, end=(1781, 10)), camera={"center": [-76.3, 37.4], "zoom": 7.4},
            entities=[ent("Siege of Yorktown", "Q459447", role="surrender of Cornwallis"),
                      ent("Battle of the Chesapeake", "Q1419459", role="5 September 1781"),
                      ent("Jean-Baptiste Donatien de Vimeur, comte de Rochambeau", "Q508363", role="French army commander"),
                      ent("François Joseph Paul de Grasse", "Q197627", role="French fleet commander"),
                      ent("Marquis de Lafayette", "Q186652", role="shadowed Cornwallis in Virginia"),
                      ent(*FRA, role="army and fleet at Yorktown", show=True)])
    st.hide("p-south")
    st.hide("s-galvez")
    st.state("yorktown-site", active=True)
    st.state("chesapeake-site", active=True)
    st.state("petersburg", active=True)
    st.state("route-south", line=chain(SOUTH1, SOUTH2, SOUTH3))
    st.state("route-allied", active=True, line=chain(ALLIED))
    st.state("route-grasse", active=True, line=sea_chain(GRASSE))
    st.put("b-south", at=list(YORKTOWN), move="march", via=SOUTH3[1:-1])
    conj(st)
    st.put("p-wash", at=list(YORKTOWN), move="march", via=ALLIED[1:-1])
    conj(st)
    st.put("f-roch", start=list(WHITE_PLAINS), at=list(YORKTOWN), move="march", via=ALLIED[1:-1])
    conj(st)
    st.put("f-grasse", start=[-61.0, 15.0], at=[-75.2, 36.8], move="sail", via=GRASSE[1:-1])
    conj(st)
    st.put("b-graves", start=list(GRAVES[0]), at=[-75.0, 37.1], move="sail", via=GRAVES[1:-1])
    conj(st)
    st.state("yorktown-site", state="captured", by="p")

    # 14 ── Peace
    st.step("peace", "Peace and evacuation", "October 1781 – November 1783",
            """Yorktown ended major fighting. In February 1782 the Commons voted to end offensive war; North resigned,
            and Rockingham, then Shelburne, accepted American independence. Franklin, Adams and Jay negotiated in Paris
            and signed preliminaries on 30 November 1782; Jay dealt with Britain directly, bypassing French and
            Spanish designs. Britain left Charleston on 14 December 1782. The Treaty of Paris was signed on 3
            September 1783, giving the United States the land east of the Mississippi, and the last British troops
            left New York on 25 November 1783.""",
            date=when(1781, 10, end=(1783, 11)), camera={"center": [-74.0, 38.5], "zoom": 5.0},
            entities=[ent("Treaty of Paris", "Q217450", role="3 September 1783"),
                      ent("Benjamin Franklin", "Q34969", role="chief American negotiator"),
                      ent(*USA, role="independence recognised", show=True),
                      ent(*BRIT, show=True)])
    st.hide("b-south")
    st.hide("p-wash")
    st.hide("f-roch")
    st.hide("f-grasse")
    st.hide("b-graves")
    st.state("us-east", active=True, area=_us_1783())
    st.put("b-main", at=list(HALIFAX), move="sail", via=[(-70.0, 40.4), (-66.5, 43.0), (-65.5, 43.2), (-64.3, 44.1)])
    conj(st)

    features = [
        city("boston", BOSTON, "Boston", name="Boston", kind="port"),
        city("halifax", HALIFAX, "Halifax", name="Halifax", kind="port"),
        city("montreal", MONTREAL, "Montreal", name="Montreal", kind="city"),
        city("ticonderoga", TICONDEROGA, "Fort Ticonderoga", name="Fort Ticonderoga", kind="site"),
        city("nyc", NYC, "New York", name="New York City", kind="port"),
        city("morristown", MORRISTOWN, "Morristown", name="Morristown", kind="town"),
        city("albany", ALBANY, "Albany", name="Albany", kind="town"),
        city("philadelphia", PHILADELPHIA, "Philadelphia", name="Philadelphia", kind="city"),
        city("valleyforge", VALLEY_FORGE, "Valley Forge", name="Valley Forge", kind="site"),
        city("newport", NEWPORT, "Newport", name="Newport", kind="port"),
        city("kaskaskia", KASKASKIA, "Kaskaskia", name="Kaskaskia", kind="town"),
        city("savannah", SAVANNAH, "Savannah", name="Savannah", kind="port"),
        city("wilmington", WILMINGTON, "Wilmington", name="Wilmington", kind="port"),
        city("petersburg", PETERSBURG, "Petersburg", name="Petersburg", kind="town"),
        city("neworleans", NEW_ORLEANS, "New Orleans", name="New Orleans", kind="port"),
        city("batonrouge", BATON_ROUGE, "Baton Rouge", name="Baton Rouge", kind="town"),
        city("natchez", NATCHEZ, "Natchez", name="Natchez", kind="town"),
        city("mobile", MOBILE, "Mobile", name="Mobile", kind="port"),
        site("lexington-site", LEXINGTON, "Lexington and Concord, 19 April 1775", "Battles of Lexington and Concord", "Q778010"),
        site("bunker-site", BUNKER, "Bunker Hill, 17 June 1775", "Battle of Bunker Hill", "Q334029"),
        site("quebec-site", QUEBEC_BATTLE, "Quebec, 31 December 1775", "Battle of Quebec", "Q1840117"),
        site("longisland-site", LONG_ISLAND, "Long Island, 27 August 1776", "Battle of Long Island", "Q862751"),
        site("trenton-site", TRENTON, "Trenton, 26 December 1776", "Battle of Trenton", "Q653664"),
        site("saratoga-site", SARATOGA, "Saratoga, 1777", "Battles of Saratoga", "Q846674"),
        site("brandywine-site", BRANDYWINE, "Brandywine, 11 September 1777", "Battle of Brandywine", "Q301487"),
        site("vincennes-site", VINCENNES, "Vincennes, February 1779", "Siege of Fort Vincennes", "Q7510029"),
        site("charleston-site", CHARLESTON, "Charleston, May 1780", "Siege of Charleston", "Q3235083"),
        site("camden-site", CAMDEN, "Camden, 16 August 1780", "Battle of Camden", "Q1539513"),
        site("kings-site", KINGS_MTN, "Kings Mountain, October 1780", "Battle of Kings Mountain", "Q2035455"),
        site("pensacola-site", PENSACOLA, "Pensacola, 1781", "Siege of Pensacola", "Q2060558"),
        site("cowpens-site", COWPENS, "Cowpens, 17 January 1781", "Battle of Cowpens", "Q1326527"),
        site("guilford-site", GUILFORD, "Guilford Court House, 15 March 1781", "Battle of Guilford Court House", "Q425773"),
        site("yorktown-site", YORKTOWN, "Yorktown, 1781", "Siege of Yorktown", "Q459447"),
        site("chesapeake-site", CHESAPEAKE, "Capes of the Chesapeake, 5 September 1781", "Battle of the Chesapeake", "Q1419459"),
        march("route-quebec", "American advance on Quebec", chain(Q_LEG), route_kind="campaign"),
        march("route-burgoyne", "Burgoyne's advance", chain(BURG), route_kind="campaign"),
        march("route-howe", "Howe's voyage and march to Philadelphia", chain(B_PHIL), route_kind="campaign"),
        march("route-south", "Cornwallis's campaigns", chain(SOUTH1, SOUTH2, SOUTH3), route_kind="campaign"),
        march("route-galvez", "Gálvez to Pensacola", chain(GALVEZ2), route_kind="campaign"),
        march("route-allied", "Franco-American march to Virginia", chain(ALLIED), route_kind="campaign"),
        march("route-grasse", "De Grasse to the Chesapeake", sea_chain(GRASSE), route_kind="voyage"),
        region("ny-held", "front", "British-held New York area", hull(NYC, STATEN, LONG_ISLAND, km=22), side="b"),
        region("iroquois", "affected", "Iroquois country raided in 1779", hull(*FINGER_LAKES, km=40), side="p"),
        region("west-us", "extent", "Clark's Illinois country", hull(KASKASKIA, VINCENNES, km=70), side="p"),
        region("south-held", "extent", "British-held Georgia and Carolina coast", hull(SAVANNAH, CHARLESTON, CAMDEN, km=40), side="b"),
        region("us-east", "extent", "United States, 1783 (Atlantic side)", _us_1783(), side="p"),
    ]
    return st.doc(
        schema=3, slug="american-revolutionary-war", kind="war",
        entity={"name": "American Revolutionary War", "wikidata": "Q40949"},
        title="The American Revolutionary War, 1775–1783", date_label="1775–1783", year=1775,
        period={"start": {"year": 1775, "month": 4}, "end": {"year": 1783, "month": 11}},
        camera={"center": [-76.0, 39.5], "zoom": 4.6},
        intro="""The war began on 19 April 1775 at Lexington and Concord, when British troops marched out of Boston to seize
        militia stores, and it ended with the Treaty of Paris of 3 September 1783, which recognised the independence
        of the thirteen colonies. The Continental Army under George Washington, short of money and men, fought a
        long defensive war against a stronger British army and navy. Britain tried to isolate New England, then to
        win back the South through Loyalist support; both plans failed, helped by the loss of an army at Saratoga,
        the entry of France and Spain, and the allied victory at Yorktown. This replay follows the fronts in date
        order from Boston to New York, Saratoga, Philadelphia, the frontier, the Gulf coast and the Carolinas.""",
        outcome="""Patriot and allied victory: Britain recognised American independence in the Treaty of Paris and ceded all
        land east of the Mississippi, south of the Great Lakes and north of the Floridas.""",
        uncertainty="""All marching and sailing routes are reconstructions with waypoints of my own choosing: the Quebec
        advance, Burgoyne's march, Howe's passage up the Chesapeake, the retreats across New Jersey, Cornwallis's marches,
        Gates's approach to Camden, the allied march from White Plains to Yorktown (via Philadelphia and the head of
        the bay), de Grasse's and Graves's passages, and d'Estaing's voyage from the Caribbean to Savannah in 1779,
        whose starting point the sources do not give. The Iroquois country, Clark's Illinois country and the
        British-held and United States areas are hulls, not borders. Some points (Lexington, Pensacola, White Plains,
        Monmouth, Princeton, Head of Elk) are approximate. Sources differ on signing dates of the Paris treaty (2 or 3
        September 1783).""",
        legend=[{"swatch": "#1d4ed8", "label": "American and allied movements", "style": "line"},
                {"swatch": "#b91c1c", "label": "British movements", "style": "line"},
                {"swatch": "#b91c1c", "label": "British-held area (approximate)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Patriot or allied area (approximate)", "style": "fill"}],
        sources=[{"title": "American Revolutionary War — Wikipedia", "url": "https://en.wikipedia.org/wiki/American_Revolutionary_War", "kind": "web"},
                 {"title": "Siege of Yorktown — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Yorktown", "kind": "web"},
                 {"title": "Siege of Pensacola — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Pensacola", "kind": "web"},
                 {"title": "Invasion of Quebec (1775) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Invasion_of_Quebec_(1775)", "kind": "web"},
                 {"title": "Battles of Lexington and Concord — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battles_of_Lexington_and_Concord", "kind": "web"},
                 {"title": "Siege of Savannah — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Savannah", "kind": "web"}],
        sides=[{"id": "p", "name": "Patriots and Continental Army", "color": "#1d4ed8", "polity": {"name": USA[0], "wikidata": USA[1]}},
               {"id": "b", "name": "British Crown", "color": "#b91c1c", "polity": {"name": BRIT[0], "wikidata": BRIT[1]}},
               {"id": "f", "name": "France", "color": "#0ea5e9", "polity": {"name": FRA[0], "wikidata": FRA[1]}},
               {"id": "s", "name": "Spain", "color": "#d97706", "polity": {"name": ESP[0], "wikidata": ESP[1]}}],
        units=[{"id": "p-mil", "side": "p", "kind": "army", "label": "Patriot militia"},
               {"id": "b-main", "side": "b", "kind": "army", "label": "British main army (Gage, Howe, Clinton)"},
               {"id": "p-wash", "side": "p", "kind": "army", "label": "Washington's army"},
               {"id": "p-north", "side": "p", "kind": "army", "label": "Army in Canada"},
               {"id": "b-burg", "side": "b", "kind": "army", "label": "Burgoyne's army"},
               {"id": "p-gates", "side": "p", "kind": "army", "label": "Gates's Northern Army"},
               {"id": "f-fleet", "side": "f", "kind": "fleet", "label": "D'Estaing's fleet"},
               {"id": "p-clark", "side": "p", "kind": "army", "label": "Clark's Virginia militia"},
               {"id": "b-south", "side": "b", "kind": "army", "label": "British Southern army"},
               {"id": "p-south", "side": "p", "kind": "army", "label": "Southern Continental army"},
               {"id": "s-galvez", "side": "s", "kind": "army", "label": "Gálvez's army"},
               {"id": "f-roch", "side": "f", "kind": "army", "label": "Rochambeau's army"},
               {"id": "f-grasse", "side": "f", "kind": "fleet", "label": "De Grasse's fleet"},
               {"id": "b-graves", "side": "b", "kind": "fleet", "label": "Graves's squadron"}],
        features=features,
    )
