"""Smallpox in the Americas, 1518-1650 — map story builder (schema 3, epidemic, not ambient).

Sources researched through the cached `research` command: Wikipedia "Native American disease and
epidemics" (history of epidemics, smallpox, population), "Population history of the Indigenous
peoples of the Americas" (overview, depopulation by Old World diseases), "Fall of Tenochtitlan"
(smallpox reduces the local population), "Huayna Capac", "Inca Civil War", "Columbian exchange"
(of diseases), "Taino" (genocide and depopulation) and "Cocoliztli epidemics". Town points come
from Wikidata P625 or `places`. Every route and shaded region is a schematic reconstruction, so
all are `conjectural`: the sources date outbreaks, they do not map them.
"""

from pipeline.map_stories.geo import hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places: key -> ((lon, lat), label, (entity name, qid) | None) ─────────────
PL = {
    "santo-domingo": ((-69.8918, 18.4714), "Santo Domingo", ("Santo Domingo", "Q34820")),
    "cempoala": ((-96.4041, 19.4471), "Cempoala (per Spanish sources)", ("Cempoala", "Q1053364")),
    "tepeaca": ((-97.9025, 18.9681), "Tepeaca", ("Tepeaca", "Q942512")),
    "tlaxcala": ((-98.2386, 19.3167), "Tlaxcala", ("Tlaxcala", "Q614072")),
    "tenochtitlan": ((-99.1314, 19.4350), "Tenochtitlan", ("Tenochtitlan", "Q13695")),
    "chalco": ((-98.8189, 19.2384), "Chalco", None),
    "quito": ((-78.5123, -0.2202), "Quito", ("Quito", "Q2900")),
    "cusco": ((-71.9786, -13.5169), "Cusco", ("Cusco", "Q5582862")),
    "la-serena": ((-71.2520, -29.9027), "La Serena", ("La Serena", "Q14467")),
    "plymouth": ((-70.6625, 41.9575), "Plymouth", ("Plymouth Colony", "Q126195")),
    "salem": ((-70.8957, 42.5214), "Naumkeag (Salem)", None),
    "mohawk-valley": ((-73.6871, 42.7609), "Mohawk country", None),
    "quebec": ((-71.2242, 46.8161), "Quebec", ("Quebec City", "Q2145")),
    "huronia": ((-80.0, 44.7), "Huron country", None),
}
P = {k: v[0] for k, v in PL.items()}
#: Overland line from the isthmus of Panama through the Darien, the Atrato and Cauca valleys and Pasto to Quito
#: (inland waypoints from Wikidata P625: Yaviza, Riosucio, Quibdo, Cali, Popayan, Pasto); schematic.
ANDES_LAND = [(-80.0, 9.0), (-79.3, 9.25), (-78.5, 9.1), (-78.0, 8.75), (-77.69, 8.16), (-77.11, 7.44),
              (-76.66, 5.69), (-76.52, 3.44), (-76.61, 2.45), (-77.27, 1.21), P["quito"]]

# Reconstructed clusters of land that the shaded "reached" area is built from (schematic hulls).
CLUSTERS = {
    "caribbean": ([(-68.4, 18.6), (-74.3, 18.5), (-71.7, 19.8), (-71.3, 17.8)], 12),
    "mexico-1520": ([P["cempoala"], P["tepeaca"], P["tlaxcala"]], 35),
    "tenochtitlan": ([P["tenochtitlan"]], 30),
    "chalco": ([P["chalco"]], 20),
    "andes": ([P["quito"], (-78.5, -7.2), P["cusco"]], 100),
    "mexico-1545": ([P["tenochtitlan"], P["tlaxcala"], P["tepeaca"], (-99.5, 19.0)], 90),
    "chile": ([P["la-serena"], (-70.9, -30.6), (-70.7, -29.5)], 40),
    "new-england": ([P["plymouth"], P["salem"], (-71.3, 42.75)], 25),
    "mohawk": ([P["mohawk-valley"], (-77.0, 43.25)], 40),
    "huron": ([P["huronia"], (-79.3, 44.8)], 40),
    "st-lawrence": ([P["quebec"]], 35),
}

#: Clusters first reached in each step (index = step), and the shading strength then.
NEW = [["caribbean"], ["mexico-1520"], ["tenochtitlan"], ["chalco"], ["andes"], [], ["mexico-1545"], ["chile"], ["new-england"],
       ["mohawk"], ["huron", "st-lawrence"], []]
INTENSITY = [0.5, 0.6, 0.85, 0.8, 0.75, 0.8, 0.8, 0.6, 0.8, 0.75, 0.75, 0.7]
#: Outbreak points shown from each step.
PTS = [["santo-domingo"], ["cempoala", "tepeaca", "tlaxcala"], ["tenochtitlan"], ["chalco"], ["quito"], [], [],
       ["la-serena"], ["plymouth", "salem"], ["mohawk-valley"], ["quebec", "huronia"], []]
VALUES = {
    2: {"tenochtitlan": (None, "≈40% of ≈200,000 died (estimate)")},
    9: {"mohawk-valley": (None, "7,740 → 2,830 (-63%)")},
    10: {"huronia": (None, "≈half of the Huron died")},
}


def _ring(cluster: str):
    pts, km = CLUSTERS[cluster]
    return hull_region(pts, km if len(pts) > 1 else km * 0.8, max_points=20)


def _area(clusters: list[str]):
    return merge_rings(*[_ring(c) for c in clusters])




def build() -> dict:
    st = Story()
    seen: list[str] = []

    def spread(i: int) -> None:
        for p in PTS[i]:
            st.state(f"o-{p}", active=True, state="infected")
        for p, (n, label) in VALUES.get(i, {}).items():
            st.state(f"o-{p}", state="peak", value_label=label, **({"value_n": n} if n else {}))
        seen.extend(NEW[i])
        st.state("reached", active=True, area=_area(seen), intensity=INTENSITY[i])
        if NEW[i]:
            st.state("raging", active=True, area=_area(NEW[i]), intensity=min(1.0, INTENSITY[i] + 0.1))
        else:
            st.state("raging", active=False)

    def conj() -> None:
        st.s["moves"][-1]["conjectural"] = True

    # 1 ── late 1518
    st.step("hispaniola", "Hispaniola, 1518", "Late 1518", """
        The first well-documented smallpox epidemic in the Americas began on Hispaniola in late 1518. The Taino there
        had already suffered: an influenza epidemic struck the settlement of La Isabela after Columbus's second voyage
        in 1493, and the anthropologist Jason Hickel estimates that forced labour in the mines killed a third of the
        workers every six months. Historians argue over how much smallpox itself added. Andres Resendez notes that the
        Spanish record no smallpox in the New World before 1519 and points to slavery as the main killer, while scholars
        such as Noble David Cook rank epidemic disease first. One estimate holds that the island probably had at least
        500,000 people before contact and fewer than 500 by 1526; other estimates run from 10,000 to a million.""",
        date=when(1518, 10, end=(1518, 12)), camera={"center": [-71.0, 19.0], "zoom": 5.6},
        entities=[ent("Hispaniola", "Q25277", role="first well-documented epidemic"), ent("Santo Domingo", "Q34820", role="Spanish capital"),
                  ent("Taino people", "Q210623", role="Indigenous population"), ent("Spanish Empire", "Q80702", show=True)])
    spread(0)

    # 2 ── May–September 1520
    st.step("mexico-1520", "From the Gulf coast to Tlaxcala", "May-September 1520", """
        Smallpox reached the mainland in 1520. Spanish sources blamed an enslaved African man, Francisco de Eguia, of
        the force Panfilo de Narvaez had brought, who had stayed behind ill at Cempoala on the Gulf coast;
        another account speaks of a single soldier arriving in Mexico in 1520. The Eguia attribution is disputed.
        What the record shows is a slow spread from May to September through Tepeaca and Tlaxcala, the
        allied city where Cortes was sheltering after being driven out of Tenochtitlan on the Noche Triste and
        planning his return. Maxixcatl, a Tlaxcalan chieftain, died of it.""",
        date=when(1520, 5, end=(1520, 9)), camera={"center": [-97.8, 19.2], "zoom": 7.2},
        entities=[ent("Hernan Cortes", "Q7326", role="rebuilding his alliances"), ent("Tlaxcala", "Q614072", role="Spanish ally; outbreak", show=True),
                  ent("Tepeaca", "Q942512", role="outbreak"), ent("Cempoala", "Q1053364", role="where Spanish sources say Eguia stayed ill")])
    st.put("carrier", at=list(P["cempoala"]))
    st.put("carrier", move="spread", via=[(-97.0, 19.2)], at=list(P["tepeaca"]), mlabel="from Cempoala (per Spanish sources) inland")
    conj()
    st.state("route-mexico", active=True, line=route(P["cempoala"], (-97.0, 19.2), P["tepeaca"], P["tlaxcala"]))
    spread(1)

    # 3 ── October–December 1520
    st.step("tenochtitlan-1520", "Smallpox in Tenochtitlan", "October-December 1520", """
        The epidemic broke out in Tenochtitlan in late October 1520 and ran for about sixty days, ending in early
        December. The tlatoani Cuitlahuac, who had succeeded Moctezuma, died of it after ruling eighty days. The Mexica
        called it the great rash. The Florentine Codex records that many died of hunger because the sick could not
        search for food. The Spanish had learned of the disease at Tepeaca and told their allies to avoid bathhouses and
        not to scratch the sores. An estimated forty percent of the 200,000 people in the capital died of smallpox,
        and the Aztecs are said to have lost about half their population to smallpox and other diseases.""",
        date=when(1520, 10, end=(1520, 12)), camera={"center": [-98.7, 19.3], "zoom": 8.0},
        entities=[ent("Tenochtitlan", "Q13695", role="capital struck"), ent("Cuitlahuac", "Q315628", role="tlatoani; died of smallpox"),
                  ent("Aztec Empire", "Q2608489", role="devastated", show=True)])
    st.put("carrier", move="spread", at=list(P["tenochtitlan"]), via=[(-98.3, 19.4)], mlabel="Valley of Mexico")
    conj()
    st.put("cortes-army", at=offset(P["tlaxcala"], east=-3_000, north=-3_000))
    st.state("route-mexico", line=route(P["cempoala"], (-97.0, 19.2), P["tepeaca"], P["tlaxcala"], (-98.7, 19.4), P["tenochtitlan"]))
    spread(2)

    # 4 ── May–August 1521
    st.step("siege-1521", "The siege and the fall", "May-August 1521", """
        When Cortes returned in 1521 with Spanish troops, brigantines and Native allies, the epidemic had already
        devastated the city and killed much of its leadership. As the capital recovered, the disease passed on to
        Chalco, on the south-eastern shore of Lake Texcoco, which had changed sides to the Spanish. Smallpox played a
        crucial role in the Spanish success, a fact some accounts of the siege leave out. After the surrender on
        13 August as many as 40,000 bodies lay in the canals or awaited burial, and estimates of killed in the whole
        campaign run from 100,000 to 240,000.""",
        date=when(1521, 5, end=(1521, 8)), camera={"center": [-98.9, 19.35], "zoom": 8.4},
        entities=[ent("Siege of Tenochtitlan", "Q593267", role="Spanish and Tlaxcalan victory", show=True),
                  ent("Hernan Cortes", "Q7326", role="commander"), ent("Aztec Empire", "Q2608489", show=True)])
    st.hide("carrier")
    st.put("cortes-army", move="march", at=offset(P["tenochtitlan"], east=-12_000, north=-4_000), via=[(-98.7, 19.4)], mlabel="Cortes and allies")
    conj()
    spread(3)

    # 5 ── c. 1527
    st.step("huayna-capac", "An epidemic before Pizarro", "c. 1527", """
        A few years before the Spanish arrived, an epidemic, possibly smallpox, is thought to have spread from
        Central America into the Inca realm. Huayna Capac, the eleventh Sapa Inca, died in 1527; by one account he had
        already contracted a fever while campaigning in what is now Colombia before he returned to Quito. Some link it to
        smallpox or measles, and to the deaths of his brother and of his eldest son and heir, Ninan Cuyochi. Others
        dispute this: the earliest accounts of his illness are vague
        and none of the descriptions of his mummy mentions pockmarks.""",
        date=when(1527), camera={"center": [-76.0, -6.0], "zoom": 4.6},
        entities=[ent("Huayna Capac", "Q311433", role="emperor; died of an unnamed illness"), ent("Quito", "Q2900", role="northern capital"),
                  ent("Inca Empire", "Q28573", show=True)])
    st.hide("cortes-army")
    st.state("route-andes", active=True, line=route(*ANDES_LAND))
    spread(4)

    # 6 ── 1529–1532
    st.step("inca-civil-war", "The Inca civil war", "1529-1532", """
        After Huayna Capac's death his sons Huascar and Atahualpa vied for the throne. Some accounts say the realm
        had been divided between them, the north around Quito and the south around Cusco; others that Atahualpa
        governed the north for his brother. Huascar is said to have begun the war, though possibly it was Atahualpa.
        Atahualpa, with the generals Chalcuchima and Quizquiz, won, and Tumebamba was destroyed. How many died is
        unknown: estimates of war deaths run from 60,000 to over a million, and the epidemic is believed to have
        killed 200,000 or more; one account calls it smallpox carried by Pizarro's men. Atahualpa was returning towards Cusco when Pizarro's men climbed into the Andes and, at Cajamarca,
        took him prisoner.""",
        date=when(1529, 1, end=(1532, 4)), camera={"center": [-76.0, -7.0], "zoom": 4.8},
        entities=[ent("Inca civil war", "Q1763918", role="succession war", show=True), ent("Huascar", "Q213749", role="Cusco claimant"),
                  ent("Atahualpa", "Q179577", role="Quito claimant, victor"), ent("Cusco", "Q5582862", role="southern capital")])
    st.put("huascar", at=offset(P["cusco"], east=1_000, north=2_000))
    st.put("atahualpa", at=offset(P["quito"], east=1_000, north=2_000))
    st.put("atahualpa", move="march", at=offset(P["cusco"], east=-25_000, north=15_000), via=[(-78.5, -7.2), (-75.5, -10.5)], mlabel="Atahualpa's generals")
    conj()
    spread(5)

    # 7 ── 1545–1548
    st.step("cocoliztli", "Waves in New Spain", "1545-1548", """
        One list gives smallpox epidemics across the Americas in 1525, 1558 and 1589, typhus in 1546 and measles in 1618. The great
        epidemic of 1545-1548, the cocoliztli, was probably not smallpox, whose symptoms it does not match. It is thought
        to have emerged in the highlands near Puebla, and about 800,000 died in the Valley of Mexico. Contemporaries
        gave high shares: the encomendero Gonzalo de Ortiz wrote that three of every four Indians died, and the
        missionary Motolinia suggested a fall of 60-90 percent in New Spain's people. Drought, forced resettlement and
        crowding with Old World livestock are offered as conditions that let it spread; the pathogen itself is still
        debated. In the last three decades of the century the population of present-day Mexico fell to about a
        million people.""",
        date=when(1545, end=(1548,)), camera={"center": [-98.6, 19.2], "zoom": 7.0},
        entities=[ent("Cocoliztli epidemic", "Q63472138", role="highland epidemic, cause disputed"), ent("Spanish Empire", "Q80702", show=True)])
    st.hide("huascar")
    st.hide("atahualpa")
    spread(6)

    # 8 ── 1561–62
    st.step("chile-1561", "By sea to Chile", "1561-1562", """
        Chile had been shielded from Peru by the Atacama Desert and the Andes. At the end of 1561 smallpox came by
        sea: it reached La Serena on a ship carrying the new governor, Francisco de Villagra, and ravaged the
        Native people at the end of 1561 and in early 1562. Modern estimates put losses at 20 to 25 percent. The Spanish historian
        Marmolejo wrote that the gold mines had to close when all their native labourers died. During the sixteenth
        century the disease also devastated the peoples of what are now Colombia and Peru.""",
        date=when(1561, 10, end=(1562, 4)), camera={"center": [-72.0, -26.0], "zoom": 5.0},
        entities=[ent("La Serena", "Q14467", role="landing of the disease"), ent("Francisco de Villagra", "Q1442314", role="governor, arrived by sea")])
    st.put("villagra-ship", at=(-77.5, -12.5))
    st.put("villagra-ship", move="sail", via=[(-75.5, -18.0), (-71.5, -24.0), (-72.0, -28.5)], at=offset(P["la-serena"], east=-8_000, north=0), mlabel="Villagra's ship")
    conj()
    st.state("route-chile", active=True, line=route((-77.5, -12.5), (-75.5, -18.0), (-71.5, -24.0), (-72.0, -28.5), (-71.6, -29.9), P["la-serena"], sea=True))
    spread(7)

    # 9 ── 1616–1619
    st.step("new-england", "The Great Dying in New England", "1616-1619", """
        In 1616-1619 an epidemic wiped out much of the coastal peoples of New England before the Pilgrims arrived
        at Plymouth. It is called the Great Dying. It was long thought to be smallpox, but a long list of
        diseases is named, and leptospirosis spreading along the Merrimack River is suspected. Among the Pennacook, coastal groups such as
        the Naumkeag lost 80 to 90 percent and inland ones 50 to 75 percent. Villages were left empty, and
        the Pilgrims built Plymouth on the abandoned site of a Patuxet village whose people had cleared much of the land. Estimates of total loss go as high as 95 percent.""",
        date=when(1616, end=(1619,)), camera={"center": [-71.0, 42.2], "zoom": 7.0},
        entities=[ent("Plymouth Colony", "Q126195", role="settled the emptied coast")])
    st.hide("villagra-ship")
    spread(8)

    # 10 ── 1633–1636
    st.step("mohawk", "Smallpox reaches the Mohawk", "1633-1636", """
        In 1633 smallpox came to eastern North America with colonists at Plymouth in Massachusetts and soon
        struck local Native communities. It reached the Mohawk in 1634 and the Lake Ontario country by 1636. By one
        count the Mohawk fell from 7,740 to 2,830 people, a loss of 63 percent, and the whole tribe was down at once,
        too weak to tend the sick or bury the dead. The Iroquois in Quebec went through twenty-four epidemics,
        nearly all smallpox, between 1613 and 1690.""",
        date=when(1633, end=(1636,)), camera={"center": [-74.0, 43.0], "zoom": 5.8},
        entities=[ent("Mohawk", "Q116971", role="struck in the 1630s"), ent("Plymouth Colony", "Q126195", role="point of arrival")])
    st.state("route-ne", active=True, line=route(P["plymouth"], (-71.6, 42.45), (-72.6, 42.7), P["mohawk-valley"], (-75.5, 43.1), (-77.0, 43.25)))
    spread(9)

    # 11 ── 1639
    st.step("huron-1639", "Huron country, 1639", "Summer 1639", """
        In the summer of 1639 smallpox struck the Huron, the Wendat, whose homeland reached to Georgian Bay and
        who controlled most of the early fur trade in the area of New France. It came with French traders from Quebec
        who had wintered among them. By the end the Huron numbered roughly 9,000, about half of their strength before
        1634. The historian Roland G. Robertson says that smallpox killed more than half of them in the late
        1630s.""",
        date=when(1639, 6, end=(1639, 9)), camera={"center": [-76.5, 45.5], "zoom": 5.4},
        entities=[ent("Wendat people", "Q138544527", role="Huron; lost half or more"), ent("Quebec City", "Q2145", role="French trading base")])
    st.put("traders", at=offset(P["quebec"], east=0, north=2_000))
    st.put("traders", move="spread", via=[(-73.5, 45.5), (-75.7, 45.4), (-78.5, 46.3)], at=offset(P["huronia"], east=0, north=5_000), mlabel="French traders (inferred route)")
    conj()
    st.state("route-huron", active=True, line=route(P["quebec"], (-73.5, 45.5), (-75.7, 45.4), (-78.5, 46.3), P["huronia"]))
    spread(10)

    # 12 ── 1650
    st.step("collapse", "The collapse in numbers", "By 1650", """
        One estimate puts Mexico at 25 to 30 million before 1519, about 3 million fifty years later and perhaps
        1.2 million in 1620. Peru is given as about 9 million before Columbus falling to 600,000 in 1620, and what is
        now Brazil as falling from an estimated high of 4 million to some 300,000, at an undated point.
        Pre-1492 totals for the hemisphere run from 8 to 112 million, with newer estimates between 45 and 60 million.
        A 2019 study counts 6 million left by 1600. Scholars still argue whether epidemics, or
        slavery, war and famine acting with them, did the greater harm.""",
        date=when(1650), camera={"center": [-68.0, -2.0], "zoom": 2.3},
        entities=[ent("Spanish Empire", "Q80702", show=True)])
    st.hide("traders")
    spread(11)

    features = [
        {"id": "reached", "kind": "region", "region_kind": "spread", "label": "Smallpox or another epidemic had reached (schematic)", "area": _area(NEW[0]),
         "active": False, "conjectural": True},
        {"id": "raging", "kind": "region", "region_kind": "affected", "label": "Newly struck (schematic)", "area": _area(NEW[0]),
         "active": False, "conjectural": True},
        {"id": "route-mexico", "kind": "route", "route_kind": "road", "label": "Path inland (from Cempoala in Spanish sources)", "line": route(P["cempoala"], P["tepeaca"]),
         "active": False, "conjectural": True},
        {"id": "route-andes", "kind": "route", "route_kind": "road", "label": "From Central America towards Quito", "line": route(*ANDES_LAND),
         "active": False, "conjectural": True},
        {"id": "route-chile", "kind": "route", "route_kind": "voyage", "label": "By sea to La Serena", "line": route((-77.5, -12.5), P["la-serena"], sea=True),
         "active": False, "conjectural": True},
        {"id": "route-ne", "kind": "route", "route_kind": "road", "label": "From Plymouth to the Mohawk and Lake Ontario", "line": route(P["plymouth"], P["mohawk-valley"]),
         "active": False, "conjectural": True},
        {"id": "route-huron", "kind": "route", "route_kind": "trade", "label": "French traders to Huron country", "line": route(P["quebec"], P["huronia"]),
         "active": False, "conjectural": True},
    ]
    for key, (at, label, e) in PL.items():
        f = {"id": f"o-{key}", "kind": "outbreak", "label": label, "at": list(at), "active": False}
        if e:
            f["entity"] = ent(*e)
        features.append(f)


    return st.doc(
        schema=3, slug="smallpox-in-the-americas", kind="epidemic",
        entity={"name": "Smallpox", "wikidata": "Q12214"},
        title="Smallpox in the Americas, 1518–1650", date_label="1518–1650", year=1518,
        period={"start": {"year": 1518}, "end": {"year": 1650}},
        camera={"center": [-80.0, 18.0], "zoom": 2.8},
        intro=(
            "Before 1492 the peoples of the Americas had never met smallpox, measles, influenza or typhus. The first "
            "well-documented smallpox epidemic began on Hispaniola in late 1518, crossed to Mexico in 1520, where it "
            "struck Tenochtitlan in the middle of Cortes's campaign, and during the century spread across South America, "
            "reaching Chile by sea in 1561. Colonists brought smallpox separately to New England in 1633, and in the 1630s "
            "it struck the Mohawk and the Huron of the north-east. Other diseases and violence acted alongside smallpox, "
            "and each step says where it is the known cause and where it is only one of several. The shaded areas are schematic outlines "
            "drawn around named places, not measured extents."
        ),
        outcome=(
            "By 1650 the Native peoples of the Americas had collapsed: one estimate has 80 to 95 percent dying in "
            "epidemics within 100 to 150 years of 1492; the lowest estimates for Mexico, Central and South America "
            "give a fall from all causes of 80 percent by 1700."
        ),
        uncertainty=(
            "No census exists for 1492, so all totals are estimates: hemisphere figures range from 8 to 112 million, "
            "and Mexico's pre-conquest figure from 17 to 30 million. For Hispaniola, early estimates run from 10,000 to "
            "1,000,000; Karen Anderson Cordova puts the maximum at 500,000, and a 2020 genetic study suggests earlier "
            "Caribbean estimates may have been at least tenfold too large. Records often cannot tell smallpox from measles or typhus, and several epidemics "
            "here (the 1545 cocoliztli, the New England Great Dying) are not securely smallpox; the New England epidemic "
            "is dated 1616-1619 in one account and 1617-1619 in another. Whether smallpox killed Huayna Capac is "
            "disputed: one account has him return to Quito with a fever caught in present-day Colombia, possibly measles "
            "or smallpox; another places him at Tumebamba and names malaria or smallpox. The accounts also differ on how "
            "disease reached the Inca: from Central America a few years before the Spanish arrived, or with Pizarro's "
            "men, who explored the coast in 1524-1526. The Mohawk epidemic is placed by 1633, in 1634 or in 1635 in "
            "different accounts. The Huron are said to have fallen to about 9,000, half their number before 1634, or, in "
            "another account, to about 12,000 after losing half to two-thirds in the epidemics of 1634-1640. "
            "Scholars also differ on the share of deaths owed to disease versus slavery, war and hunger. Every route "
            "and shaded region is reconstructed: the outbreaks are dated, not mapped."
        ),
        legend=[
            {"swatch": "#7f1d1d", "label": "Smallpox or another epidemic had reached (schematic)", "style": "fill"},
            {"swatch": "#c2410c", "label": "Newly struck this period", "style": "fill"},
            {"swatch": "#991b1b", "label": "Place with a dated outbreak", "style": "dot"},
        ],
        sources=[
            {"title": "Native American disease and epidemics — Wikipedia", "url": "https://en.wikipedia.org/wiki/Native_American_disease_and_epidemics", "kind": "web"},
            {"title": "Population history of the Indigenous peoples of the Americas — Wikipedia", "url": "https://en.wikipedia.org/wiki/Population_history_of_the_Indigenous_peoples_of_the_Americas", "kind": "web"},
            {"title": "Fall of Tenochtitlan — Wikipedia", "url": "https://en.wikipedia.org/wiki/Fall_of_Tenochtitlan", "kind": "web"},
            {"title": "Columbian exchange — Wikipedia", "url": "https://en.wikipedia.org/wiki/Columbian_exchange", "kind": "web"},
            {"title": "Taíno — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ta%C3%ADno", "kind": "web"},
            {"title": "Huayna Capac — Wikipedia", "url": "https://en.wikipedia.org/wiki/Huayna_Capac", "kind": "web"},
            {"title": "Inca Civil War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Inca_Civil_War", "kind": "web"},
            {"title": "Cocoliztli epidemics — Wikipedia", "url": "https://en.wikipedia.org/wiki/Cocoliztli_epidemics", "kind": "web"},
            {"title": "Plymouth Colony — Wikipedia", "url": "https://en.wikipedia.org/wiki/Plymouth_Colony", "kind": "web"},
            {"title": "Mohawk people — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mohawk_people", "kind": "web"},
            {"title": "Wendat people — Wikipedia", "url": "https://en.wikipedia.org/wiki/Wendat_people", "kind": "web"},
            {"title": "Smallpox (Q12214) — Wikidata", "url": "https://www.wikidata.org/wiki/Q12214", "kind": "web"},
        ],
        sides=[],
        units=[
            {"id": "carrier", "kind": "group", "label": "The spreading disease"},
            {"id": "cortes-army", "kind": "army", "label": "Cortes and his allies"},
            {"id": "huascar", "kind": "army", "label": "Huascar's army"},
            {"id": "atahualpa", "kind": "army", "label": "Atahualpa's army"},
            {"id": "villagra-ship", "kind": "merchant_ship", "label": "Ship to La Serena"},
            {"id": "traders", "kind": "caravan", "label": "French traders"},
        ],
        features=features,
    )
