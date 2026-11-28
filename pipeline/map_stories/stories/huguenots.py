"""Huguenot flight from France, 1685-1700 — map story builder (schema 3, migration).
Sources: the Wikipedia article "Huguenots" (sections Edict of Fontainebleau, The trip, Exodus: South Africa,
England, Germany and Scandinavia, North America, Effects), read through `brief` and `research`.
Anchors: city points from OSM / Wikidata P625 (brief and places); London is a common-knowledge point.
Reconstructed: every route (the flight was clandestine, so lines are plausible corridors, not records),
the stronghold region and the Cape settlement area. Left out: any trans-Pacific leg (outside the story)."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

PARIS = (2.348, 48.854)
DIEPPE = (1.079, 49.925)
LAROCHELLE = (-1.151, 46.159)
BORDEAUX = (-0.580, 44.841)
LYON = (4.832, 45.758)
GENEVA = (6.15, 46.2)
LAUSANNE = (6.633, 46.522)
MONTPELLIER = (3.877, 43.611)
CEVENNES = (3.739, 44.426)
CANTERBURY = (1.080, 51.280)
LONDON = (-0.128, 51.507)
SOUTHAMPTON = (-1.404, 50.903)
DUBLIN = (-6.261, 53.349)
ROTTERDAM = (4.478, 51.924)
AMSTERDAM = (4.892, 52.373)
BERLIN = (13.395, 52.517)
CAPETOWN = (18.417, -33.929)
FRANSCHHOEK = (19.119, -33.909)
CHARLESTON = (-79.940, 32.788)
NEWROCHELLE = (-73.783, 40.912)

R_NORTH = [PARIS, (2.9, 50.0), (3.06, 50.63), (3.72, 51.05), (4.2, 51.5), ROTTERDAM]
R_PRUSSIA = [AMSTERDAM, (6.9, 52.4), (9.7, 52.4), BERLIN]
R_SWISS = [LYON, (5.3, 46.0), GENEVA, LAUSANNE]
R_ENG_W = [LAROCHELLE, (-4.0, 46.6), (-5.4, 48.4), (-3.0, 49.6), SOUTHAMPTON]
R_ENG_N = [DIEPPE, (1.3, 50.7), (1.35, 51.1), CANTERBURY, LONDON]
R_IRE = [LONDON, (-2.5, 51.4), (-5.2, 52.6), DUBLIN]
R_CAPE = [ROTTERDAM, (2.0, 51.5), (-1.5, 49.8), (-6.0, 47.0), (-12.0, 38.0), (-20.0, 22.0), (-22.0, 12.0),
          (-15.0, -2.0), (-4.0, -20.0), (8.0, -31.0), (15.5, -34.6), CAPETOWN]
R_CAPE2 = [CAPETOWN, (19.0, -33.9), FRANSCHHOEK]
# London financed colonial emigration c. 1700 and New Rochelle's founders came via England: lines start at an English port.
R_CAR = [SOUTHAMPTON, (-3.0, 49.6), (-8.0, 48.5), (-25.0, 40.0), (-50.0, 35.0), (-72.0, 33.0), (-79.5, 32.6), CHARLESTON]
R_NY = [(-25.0, 40.0), (-50.0, 40.0), (-70.0, 40.3), (-73.9, 40.6), NEWROCHELLE]

LOUIS = ("Louis XIV", "Q7742")
FW = ("Frederick William, Elector of Brandenburg", "Q152727")
W3 = ("William III of Orange", "Q129987")


def build() -> dict:
    st = Story()

    st.step("revocation", "The Edict of Fontainebleau", "October 1685",
            """Louis XIV had spent years pressing the Reformed of France to convert: missionaries and cash rewards for converts first, then closed schools and barred professions, then the dragonnades, when troops occupied and looted Protestant homes. In 1685 the Edict of Fontainebleau revoked the toleration granted at Nantes, outlawed Protestant worship, ordered children raised as Catholics and, the sting for this story, forbade emigration. Protestants lived mostly in the south and west, the ground shaded here, and it was from there and the northern provinces that the flight began.""",
            date=when(1685, 10), camera={"center": [3.0, 46.5], "zoom": 5.0},
            entities=[ent(*LOUIS, role="revoked the edict"),
                      ent("Huguenots", "Q101935", role="the outlawed Reformed Protestants")])
    st.state("stronghold", active=True, area=hull(LAROCHELLE, BORDEAUX, MONTPELLIER, CEVENNES, (0.3, 47.5), km=60))
    st.state("la-rochelle", active=True)
    st.state("montpellier", active=True)
    st.state("paris", active=True)
    st.note(offset(CEVENNES, east=-200_000, north=150_000), "Reformed strongholds", "label")

    st.step("north", "By night to the Dutch border", "late 1685",
            """Those who left had to trust guides who knew the paths out. Guides were costly, some betrayed their clients, and the penalty for the guide was the galleys until 1687 and hanging afterwards. Refugees moved at night, often in disguise, some with an expensive printed guide naming safe towns and contacts. Those near a border or the coast left in greater numbers: about 40 percent of northern Protestants went, against about 25 percent in the south. Many walked hundreds of miles to the Dutch Republic.""",
            date=when(1685, 11, end=(1687, 12)), camera={"center": [3.5, 50.0], "zoom": 5.3})
    st.state("r-north", active=True, line=chain(R_NORTH))
    st.state("rotterdam", active=True)
    st.put("g-nl", start=list(PARIS), at=list(ROTTERDAM), move="migrate", via=R_NORTH[1:-1])
    conj(st)

    st.step("swiss", "Overland to Switzerland", "from 1685",
            """Others went by land to Switzerland. On the way lay Geneva, John Calvin's adopted home and the centre of the Calvinist movement; the very name Huguenot may come from Besancon Hugues, who had defended Geneva against Catholic Savoy. The frontiers, and even the boundaries between French provinces, were well guarded, and arrest was a constant fear. Networks of helpers, Protestant and Catholic, escorted fugitives across France, and many arrived tired, starving and penniless. The line from Lyon is a plausible corridor, not a documented route.""",
            date=when(1685, 12), camera={"center": [5.5, 46.2], "zoom": 6.2},
            entities=[ent("Old Swiss Confederacy", "Q435583", role="a land refuge"), ent("Geneva", "Q71", role="the Calvinist city")])
    st.hide("g-nl")
    st.state("r-swiss", active=True, line=chain(R_SWISS))
    st.state("geneva", active=True)
    st.state("lausanne", active=True)
    st.put("g-swiss", start=list(LYON), at=list(LAUSANNE), move="migrate", via=R_SWISS[1:-1])
    conj(st)

    st.step("prussia", "The Elector's welcome", "1686",
            """Frederick William of Brandenburg, a Calvinist ruler of a war-ravaged and thinly peopled land, answered the Revocation in 1685 with the Edict of Potsdam, granting refugees special privileges and churches. About 20,000 Huguenots came to Brandenburg-Prussia, out of nearly 50,000 in Germany as a whole; some formed two new regiments in his army. In Berlin they built the quarters of Dorotheenstadt and Friedrichstadt, and by 1700 a fifth of the city spoke French. The overland line here, through the Dutch Republic and north Germany, is reconstructed.""",
            date=when(1686), camera={"center": [9.0, 52.4], "zoom": 5.4},
            entities=[ent(*FW, role="issued the Edict of Potsdam")])
    st.hide("g-swiss")
    st.state("r-prussia", active=True, line=chain(R_PRUSSIA))
    st.state("amsterdam", active=True)
    st.state("berlin", active=True)
    st.put("g-prussia", start=list(AMSTERDAM), at=list(BERLIN), move="migrate", via=R_PRUSSIA[1:-1])
    conj(st)

    st.step("england", "Across the Channel", "1686",
            """Many left by sea, from Bordeaux, La Rochelle, the Ile de Re, Nantes and other Atlantic ports, aboard English and Dutch ships; Normandy and the Atlantic coast, close to the sea, lost more of their Protestants than inland regions. Some 40,000 to 50,000 settled in England, mostly in southern coastal towns, with the greatest number in London, where they made up about 5 percent of the population by 1700. Canterbury, long a Calvinist hub in Kent, took in many. The English government and private bodies paid for relief. Silk weaving, among other crafts, was founded by the newcomers.""",
            date=when(1686, 6), camera={"center": [-1.0, 49.5], "zoom": 5.4},
            entities=[ent("La Rochelle", "Q82185", role="Atlantic port of departure")])
    st.hide("g-prussia")
    st.state("r-eng-w", active=True, line=sea_chain(R_ENG_W))
    st.state("r-eng-n", active=True, line=chain(R_ENG_N))
    st.state("southampton", active=True)
    st.state("canterbury", active=True)
    st.state("london", active=True)
    st.put("g-eng", start=list(LAROCHELLE), at=list(SOUTHAMPTON), move="sail", via=R_ENG_W[1:-1])
    conj(st)
    st.put("g-eng-n", start=list(DIEPPE), at=list(LONDON), move="sail", via=R_ENG_N[1:-1])
    conj(st)

    st.step("america", "To the Carolinas and New York", "1685-1700",
            """About 4,000 Huguenots reached the Thirteen Colonies, settling especially in New York, the Delaware valley, New Jersey and Virginia. London financed the emigration of many more around 1700, especially to South Carolina. New Rochelle, north of Manhattan, founded by refugees who came on from England and named after La Rochelle, became one of the best known. France refused to let non-Catholics settle in New France, which may help to explain why that colony stayed small beside its British neighbours. The Atlantic lines are reconstructed; sources give destinations, not courses.""",
            date=when(1686, 9, end=(1700, 12)), camera={"center": [-45.0, 38.0], "zoom": 2.9},
            entities=[ent("Charleston", "Q47716", role="a Carolina landing"),
                      ent("New Rochelle", "Q744948", role="Huguenot town north of New York")])
    st.hide("g-eng")
    st.hide("g-eng-n")
    st.state("r-car", active=True, line=sea_chain(R_CAR))
    st.state("r-ny", active=True, line=sea_chain(R_NY))
    st.state("charleston", active=True)
    st.state("new-rochelle", active=True)
    st.put("g-car", start=list(SOUTHAMPTON), at=list(CHARLESTON), move="sail", via=R_CAR[1:-1])
    conj(st)
    st.put("g-ny", start=list(R_NY[0]), at=list(NEWROCHELLE), move="sail", via=R_NY[1:-1])
    conj(st)

    st.step("cape-depart", "A fleet for the Cape", "31 December 1687",
            """The Dutch East India Company ran a post at the Cape of Good Hope, and on 31 December 1687 the first organised party of Huguenots sailed for it from the Netherlands. Huguenots had first settled at the Cape in 1671; the first on record was the wagonmaker Francois Vilion. The Company's official policy was to integrate the Huguenots with the Dutch community. The sea line from a Dutch port (drawn from Rotterdam) and down the Atlantic is reconstructed; the sources name only the destination.""",
            date=when(1687, 12), camera={"center": [-5.0, 10.0], "zoom": 2.6})
    st.hide("g-car")
    st.hide("g-ny")
    st.state("r-cape", active=True, line=sea_chain(R_CAPE[:7]))
    st.state("capetown", active=True)
    st.put("g-cape", start=list(ROTTERDAM), at=list(R_CAPE[6]), move="sail", via=R_CAPE[1:6])
    conj(st)

    st.step("cape-arrive", "Franschhoek, the French Corner", "1688-1689",
            """The bulk of the Huguenots who settled at the Cape came in 1688 and 1689, in seven ships forming the organised migration; quite a few arrived as late as 1700, after which only small groups came at a time. Many were granted land in the area later called Franschhoek, Dutch for French Corner, and some brought vineyard and brandy-distilling skills to the Cape wine industry. Within three generations they had generally adopted Dutch as their home language, though many Western Cape farms still bear French names and many Afrikaans-speaking families carry Huguenot surnames.""",
            date=when(1688, 1, end=(1689, 12)), camera={"center": [15.0, -30.0], "zoom": 3.4})
    st.state("r-cape", line=sea_chain(R_CAPE))
    st.state("r-cape2", active=True, line=chain(R_CAPE2))
    st.state("franschhoek", active=True)
    st.state("cape-area", active=True, area=hull(CAPETOWN, FRANSCHHOEK, (18.9, -33.75), km=15))
    st.put("g-cape", at=list(FRANSCHHOEK), move="sail", via=R_CAPE[7:])
    conj(st)

    st.step("william", "England's refuge and William III", "1689",
            """England, a major Protestant nation, had patronised Huguenot refugees since the mid-1500s. William III, the Dutch stadtholder who became King of England, had been Louis XIV's strongest opponent since the French attack on the Dutch Republic in 1672, and Huguenot regiments fought for him in the Williamite War in Ireland, winning land grants and titles. Funds for the emigration came from the government and from private agencies. Estimates of the English intake reach 50,000 Protestants before and after the Naturalization Act of 1708, many of whom moved on, notably to Ireland. In relative terms it was among the largest single-community migrations into Britain.""",
            date=when(1689), camera={"center": [-3.5, 52.5], "zoom": 5.4},
            entities=[ent(*W3, role="Louis XIV's strongest opponent")])
    st.hide("g-cape")
    st.state("r-ire", active=True, line=sea_chain(R_IRE))
    st.state("dublin", active=True)
    st.put("g-eng", start=list(SOUTHAMPTON), at=list(LONDON), move="migrate", via=[(-1.4, 51.1)])
    conj(st)
    st.put("g-ire", start=list(LONDON), at=list(DUBLIN), move="sail", via=R_IRE[1:-1])
    conj(st)

    st.step("remain", "What was left behind", "1700",
            """Those who stayed in France were forcibly converted to Catholicism and called new converts. Estimates of those who fled range from 200,000 to 1,000,000, and by 1686 Protestants made up only about 1 percent of the French population. The kingdom lost craftsmen, merchants, doctors and officers, a loss it took years to recover from. Huguenots remained in numbers in only one region, the rugged Cevennes, where open revolt by the Camisards would break out in 1702. The refugees had by then planted lasting communities from Berlin and London to the Cape and the Carolinas.""",
            date=when(1700), camera={"center": [3.0, 47.0], "zoom": 4.4},
            entities=[ent("Cevennes", "Q626655", role="last Huguenot heartland"),
                      ent("Camisards", "Q374281", role="rose in 1702")])
    st.hide("g-eng")
    st.hide("g-ire")
    st.hide("g-car")
    st.hide("g-ny")
    st.hide("g-cape")
    st.state("stronghold", area=hull(CEVENNES, MONTPELLIER, (4.0, 44.9), km=45))

    features = [
        region("stronghold", "extent", "Huguenot France", hull(LAROCHELLE, BORDEAUX, MONTPELLIER, CEVENNES, km=60),
               side="h", conjectural=True),
        region("cape-area", "extent", "Huguenot farms at the Cape", hull(CAPETOWN, FRANSCHHOEK, km=15),
               side="h", conjectural=True),
        city("la-rochelle", LAROCHELLE, "La Rochelle", name="La Rochelle", qid="Q82185", kind="port"),
        city("montpellier", MONTPELLIER, "Montpellier", name="Montpellier", qid="Q6441", kind="city"),
        city("paris", PARIS, "Paris", name="Paris", kind="city"),
        city("rotterdam", ROTTERDAM, "Rotterdam", name="Rotterdam", kind="port"),
        city("amsterdam", AMSTERDAM, "Amsterdam", name="Amsterdam", kind="port"),
        city("berlin", BERLIN, "Berlin", name="Berlin", kind="city"),
        city("geneva", GENEVA, "Geneva", name="Geneva", qid="Q71", kind="city"),
        city("lausanne", LAUSANNE, "Lausanne", name="Lausanne", kind="city"),
        city("southampton", SOUTHAMPTON, "Southampton", name="Southampton", kind="port"),
        city("canterbury", CANTERBURY, "Canterbury", name="Canterbury", kind="city"),
        city("london", LONDON, "London", name="London", kind="city"),
        city("dublin", DUBLIN, "Dublin", name="Dublin", kind="port"),
        city("capetown", CAPETOWN, "Cape Town", name="Cape Town", kind="port"),
        city("franschhoek", FRANSCHHOEK, "Franschhoek", name="Franschhoek", kind="town"),
        city("charleston", CHARLESTON, "Charleston", name="Charleston", qid="Q47716", kind="port"),
        city("new-rochelle", NEWROCHELLE, "New Rochelle", name="New Rochelle", qid="Q744948", kind="town"),
        march("r-north", "Flight to the Dutch Republic", chain(R_NORTH), route_kind="migration"),
        march("r-prussia", "Road to Brandenburg", chain(R_PRUSSIA), route_kind="migration"),
        march("r-swiss", "Road to Switzerland", chain(R_SWISS), route_kind="migration"),
        march("r-eng-w", "Atlantic ports to England", sea_chain(R_ENG_W), route_kind="migration"),
        march("r-eng-n", "Normandy to Kent and London", chain(R_ENG_N), route_kind="migration"),
        march("r-ire", "On to Ireland", sea_chain(R_IRE), route_kind="migration"),
        march("r-cape", "To the Cape of Good Hope", sea_chain(R_CAPE), route_kind="voyage"),
        march("r-cape2", "Cape Town to Franschhoek", chain(R_CAPE2), route_kind="migration"),
        march("r-car", "To South Carolina", sea_chain(R_CAR), route_kind="voyage"),
        march("r-ny", "To New York", sea_chain(R_NY), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="huguenots", kind="migration",
        entity={"name": "Huguenots", "wikidata": "Q101935"},
        title="The Huguenot flight from France, 1685-1700", date_label="1685-1700", year=1685,
        period={"start": {"year": 1685, "month": 10}, "end": {"year": 1700, "month": 12}},
        camera={"center": [0.0, 40.0], "zoom": 2.6},
        intro="""In October 1685 Louis XIV's Edict of Fontainebleau withdrew every protection the French Reformed church had held since Nantes, and forbade its members to leave. Hundreds of thousands left anyway, by night, with paid guides, on foot, or by sea in English and Dutch ships. This story follows them in the fifteen years after the Revocation: over the northern frontier to the Dutch Republic, to Geneva, to Brandenburg-Prussia, across the Channel to England and Ireland, south down the Atlantic to the Cape of Good Hope and west across it to New York and Carolina. The routes are reconstructed, some named places stand in for whole regions, and the numbers are the source's estimates.""",
        outcome="An estimated 200,000 to 1,000,000 people fled; France lost skilled people, while Huguenot communities took root from Berlin and London to the Cape and the Carolinas.",
        uncertainty="""Every route is a reconstructed corridor: the flight was illegal and unrecorded. The source names La Rochelle and the other Atlantic ports, Canterbury, London, Berlin, the Cape and the colonies; Dieppe stands in for Normandy, Lyon and Lausanne for the road to Switzerland, Southampton for England's southern coastal towns and the English port of the colonial voyages, and Rotterdam and Amsterdam for the Dutch Republic. The Huguenots of France, the Cape settlement area and the later Cevennes region are hand-drawn hulls, not borders. Totals of those who fled vary from 200,000 to 1,000,000; the figures for England (40,000 to 50,000), Germany (about 50,000) and the colonies (about 4,000) are the source's estimates. Some arrivals dated here, such as the Carolina voyages, are known only to fall within the span. London's point is not from the research tools.""",
        legend=[{"swatch": "#7c3aed", "label": "Flight routes (reconstructed)", "style": "line"},
                {"swatch": "#a78bfa", "label": "Huguenot areas (conjectural)", "style": "fill"}],
        sources=[{"title": "Huguenots - Wikipedia", "url": "https://en.wikipedia.org/wiki/Huguenots", "kind": "web"},
                 {"title": "Edict of Fontainebleau - Wikipedia", "url": "https://en.wikipedia.org/wiki/Edict_of_Fontainebleau", "kind": "web"}],
        sides=[{"id": "h", "name": "Huguenot refugees", "color": "#7c3aed"}],
        units=[{"id": u, "side": "h", "kind": "group", "label": lab} for u, lab in [
            ("g-nl", "Refugees to the Netherlands"), ("g-swiss", "Refugees to Switzerland"),
            ("g-prussia", "Refugees to Brandenburg"), ("g-eng", "Refugees to England"),
            ("g-eng-n", "Refugees from Normandy"), ("g-cape", "Settlers for the Cape"),
            ("g-ire", "Refugees to Ireland"), ("g-car", "Emigrants to Carolina"), ("g-ny", "Emigrants to New York")]],
        features=features,
    )
