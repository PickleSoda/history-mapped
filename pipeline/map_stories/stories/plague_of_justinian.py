"""Plague of Justinian, 541-549 (with later recurrences) - map story builder (schema 3, epidemic).

Anchors: dates and mortality from the Wikipedia articles "Plague of Justinian" and "First plague
pandemic" (sections History, Epidemiology, Africa and South Arabia, Francia, Plague of 664), read
through the cached `research` command. Town points are Wikidata P625 or `places` (OSM) hits.
Reconstructed: the sea and land tracks (no source traces them), the order of arrival in Syria,
Palestine, Persia, Italy and North Africa (the sources only say the plague reached everywhere by
543), the point for Maelgwn's Rhos, and every shaded region (hulls around outbreak places).
"""

from pipeline.map_stories.geo import hull_region, merge_rings
from pipeline.map_stories.layout import Story, ent, route, when

# name -> (lon, lat), cluster, label
PLACES = {
    "pelusium": ((32.6, 31.05), "egypt", "Pelusium"),
    "alexandria": ((29.8925, 31.1975), "egypt", "Alexandria"),
    "constantinople": ((28.976, 41.012), "anatolia", "Constantinople"),
    "antioch": ((36.1817, 36.2047), "levant", "Antioch"),
    "gaza": ((34.4581, 31.5129), "levant", "Gaza"),
    "jerash": ((35.8914, 32.2723), "levant", "Jerash"),
    "marib": ((45.323, 15.458), "arabia", "Ma'rib"),
    "aksum": ((38.7173, 14.1284), "aksum", "Aksum"),
    "ctesiphon": ((44.5808, 33.0936), "persia", "Ctesiphon"),
    "carthage": ((10.3235, 36.8526), "africa", "Carthage"),
    "rome": ((12.4828, 41.8931), "italy", "Rome"),
    "arles": ((4.6286, 43.6769), "gaul", "Arles"),
    "bavaria": ((11.5754, 48.1371), "germany", "Southern Germany (graves)"),
    "edix": ((0.0371, 52.1277), "britain", "Edix Hill, Cambridgeshire"),
    "rhos": ((-3.83, 53.28), "wales", "Gwynedd (Rhos)"),
    "clermont": ((3.0819, 45.7775), "gaul", "Auvergne"),
    "dijon": ((5.0415, 47.3216), "gaul", "Dijon"),
    "bourges": ((2.3991, 47.0812), "gaul", "Bourges"),
    "chalon": ((4.8534, 46.7831), "gaul", "Chalon-sur-Saone"),
    "lyon": ((4.832, 45.7578), "gaul", "Lyon"),
    "narbonne": ((3.0042, 43.1838), "gaul", "Narbonne"),
    "albi": ((2.1479, 43.9278), "gaul", "Albi"),
    "marseille": ((5.3764, 43.2967), "gaul", "Marseille"),
    "viviers": ((4.6898, 44.483), "gaul", "Viviers"),
    "avignon": ((4.8059, 43.9493), "gaul", "Avignon"),
    "dublin": ((-6.2606, 53.3494), "ireland", "Ireland (Dublin)"),
}
P = {k: v[0] for k, v in PLACES.items()}
TOWN_QID = {
    "pelusium": ("Pelusium", "Q1145715"), "alexandria": ("Alexandria", "Q87"), "constantinople": ("Constantinople", "Q16869"),
    "antioch": ("Antioch", "Q200441"), "jerash": ("Jerash", "Q31565"), "ctesiphon": ("Ctesiphon", "Q192541"),
    "carthage": ("Carthage", "Q6343"), "rome": ("Rome", "Q220"), "arles": ("Arles", "Q48292"), "marseille": ("Marseille", "Q23482"),
}
#: Points not placed by a source for this plague: drawn conjectural.
CONJ_POINTS = {"aksum", "ctesiphon", "carthage", "rome", "bavaria", "rhos", "dublin", "viviers"}

REACHED = [
    ["aksum"],
    ["pelusium"],
    ["alexandria"],
    ["constantinople"],
    [],
    ["antioch"],
    ["gaza", "jerash"],
    ["marib"],
    ["ctesiphon"],
    ["carthage", "rome"],
    ["arles", "bavaria"],
    ["edix", "rhos"],
    [],
    ["clermont", "dijon", "bourges", "chalon", "lyon", "narbonne", "albi", "marseille", "viviers", "avignon"],
    ["dublin"],
]
INTENSITY = [0.3, 0.45, 0.55, 0.85, 0.95, 0.8, 0.75, 0.6, 0.6, 0.7, 0.55, 0.5, 0.35, 0.35, 0.3]
MORTALITY = {
    3: {"constantinople": (None, "Procopius: 10,000 a day at the peak; some moderns say 5,000")},
    4: {"constantinople": (None, "about a fifth of the city (up to 40% on one view)")},
}


def _line(*segs):
    out = []
    for s in segs:
        for p in s:
            if not out or out[-1] != list(p):
                out.append(list(p))
    return out


def _hulls(places, buffer_km):
    clusters = {}
    for p in places:
        clusters.setdefault(PLACES[p][1], []).append(P[p])
    return merge_rings(*[hull_region(pts, buffer_km if len(pts) > 1 else buffer_km * 0.8, max_points=20) for pts in clusters.values()])


RED_SEA = route((38.72, 14.13), (39.5, 15.4), (38.2, 19.0), (35.6, 24.0), (33.6, 27.7), (32.55, 29.95), (32.6, 31.05), sea=True)
NILE_SEA = route((29.8925, 31.1975), (28.2, 35.6), (26.6, 36.4), (25.8, 38.2), (26.2, 40.0), (27.5, 40.6), (28.976, 41.012), sea=True)
LEVANT = route((32.6, 31.05), (34.4581, 31.5129), (35.9, 32.27), (36.1817, 36.2047))
PERSIA = route((36.1817, 36.2047), (38.0, 36.0), (40.0, 35.3), (42.5, 34.3), (44.5808, 33.0936))
WEST = route((28.976, 41.012), (27.5, 40.6), (26.4, 40.2), (25.6, 39.4), (24.0, 37.2), (23.0, 35.5), (18.0, 36.8), (12.0, 37.4), (11.0, 37.1), (10.3235, 36.8526),
             (9.0, 38.3), (7.8, 40.5), (7.8, 42.5), (5.5, 43.0), (4.63, 43.55), sea=True)


CHRONICLE = "justinian-heraclius-and-the-lombards-c-518-643-ce"
CHRONICLE_ENTRIES = {"pelusium": 50, "constantinople": 51}


def build() -> dict:
    st = Story()
    seen: list[str] = []

    def spread(i):
        new = REACHED[i]
        for p in new:
            st.state(f"o-{p}", active=True, state="infected")
        for p in REACHED[i - 2] if i >= 2 else []:
            st.state(f"o-{p}", state="recovered")
        for p, (n, label) in MORTALITY.get(i, {}).items():
            st.state(f"o-{p}", state="peak", value_label=label)
        seen.extend(new)
        st.state("reached", active=True, area=_hulls(seen, 170), intensity=INTENSITY[i])
        if new:
            st.state("raging", active=True, area=_hulls(new, 120), intensity=min(1.0, INTENSITY[i] + 0.1))
        else:
            st.state("raging", active=False)

    def towns(i, roles=None):
        roles = roles or {}
        return [ent(*TOWN_QID[p], role=roles.get(p, "outbreak")) for p in REACHED[i] if p in TOWN_QID]

    def conj():
        st.s["moves"][-1]["conjectural"] = True

    # 1
    st.step("origins", "Where the plague came from", "541", """
        Several sixth-century writers put the origin of the great plague in Africa. Jacob of Edessa says it began
        in Kush, south of Egypt, in 541-542, and Evagrius and John of Ephesus place it on Egypt's southern border
        and in Himyar in Yemen. Procopius, by contrast, saw it first at Pelusium. Ancient DNA instead points to the
        Tian Shan far to the east. The map follows the African tradition, with a Red Sea sea-lane to Egypt, where
        an alliance between Aksum and the Romans linked the two shores.""",
        date=when(541), camera={"center": [38.0, 24.0], "zoom": 4.0},
        entities=[ent("Plague of Justinian", "Q821711", role="the first outbreak of the pandemic"),
                  ent("Kingdom of Aksum", "Q139377", role="allied with Rome; hit by the plague", show=True),
                  ent("Evagrius Scholasticus", "Q365678", role="places it in Nubia")])
    st.put("ship-red-sea", at=[38.2, 19.0])
    st.state("r-origin", active=True, line=_line(RED_SEA[:4]))
    spread(0)

    # 2
    st.step("pelusium", "Pelusium, 541", "541", """
        Procopius, the Byzantine historian who lived through the plague, says it first showed itself at Pelusium,
        a frontier city on the eastern edge of the Nile delta, and from there ran west to Alexandria and east into
        Palestine. His account, cast in the manner of Thucydides on the plague of Athens, describes fevers,
        swellings in the groin, armpits and behind the ears, delirium and coma. The Egyptian dating fits the
        epitaphs of Palestine, which also point to 541.""",
        date=when(541), camera={"center": [33.5, 30.5], "zoom": 5.4},
        entities=towns(1) + [ent("Procopius of Caesarea", "Q186153", role="eyewitness historian"), ent("Byzantine Empire", "Q12544", show=True)])
    st.put("ship-red-sea", move="spread", via=[(35.6, 24.0), (33.6, 27.7)], at=[32.55, 29.95], mlabel="conjectural Red Sea route")
    conj()
    st.state("r-origin", line=_line(RED_SEA))
    spread(1)

    # 3
    st.step("alexandria", "Alexandria and the grain ships", "541", """
        From Pelusium the plague passed to Alexandria, the great port from which Egypt's grain went to the capital.
        Contemporaries believed that infected rats on the grain ships carried it to Constantinople, and the sea
        lane drawn here follows that account, though the route itself is inferred. Egypt was the empire's granary,
        so a plague in its ports was also a plague in the supply line of the city that Justinian ruled from.""",
        date=when(541), camera={"center": [30.0, 35.0], "zoom": 4.6},
        entities=towns(2) + [ent("Justinian I", "Q41866", role="emperor, 527-565")])
    st.hide("ship-red-sea")
    st.put("grain-ship", at=[29.9, 31.5])
    st.put("grain-ship", move="spread", via=[(28.2, 35.6), (26.6, 36.4), (25.8, 38.2), (26.2, 40.0)], at=[27.5, 40.6], mlabel="grain ships (conjectural track)")
    conj()
    st.state("r-sea", active=True, line=_line(NILE_SEA))
    spread(2)

    # 4
    st.step("constantinople", "Constantinople, 542", "542", """
        By 542 the plague had reached Constantinople, the capital, which received so much grain from Egypt.
        Procopius wrote that at its worst 10,000 people died in a day, a figure he borrowed in form from
        Thucydides and which is doubted; some modern writers use 5,000. Bodies were piled unburied, funerals were
        neglected, and the whole city smelled of the dead. Later estimates put the loss at about a fifth of the
        city's people, or up to two-fifths on another view.""",
        date=when(542), camera={"center": [29.0, 41.0], "zoom": 6.2},
        entities=towns(3, {"constantinople": "capital; about a fifth died"}) + [ent("Byzantine Empire", "Q12544", show=True)])
    st.hide("grain-ship")
    st.note((28.4, 41.4), "Procopius: 10,000 dead a day", "death")
    spread(3)

    # 5
    st.step("justinian-ill", "The emperor falls ill", "542", """
        Procopius records that Justinian himself caught the plague in 542, at the height of the epidemic, and
        recovered. His recovery did not spare the empire the rest of the toll. In the Secret History Procopius
        accuses the emperor of keeping up tax demands on the dead farmers' neighbours, while the shortage of
        workers pushed up wages, by as much as 150 per cent in Egyptian papyri. Justinian issued laws on
        intestate inheritance and on moneylenders, and had corpses disposed of.""",
        date=when(542), camera={"center": [29.0, 41.0], "zoom": 6.2},
        entities=[ent("Justinian I", "Q41866", role="caught the plague and recovered"), ent("Procopius of Caesarea", "Q186153", role="Secret History")])
    spread(4)

    # 6
    st.step("syria", "Syria and Antioch", "542", """
        The plague soon filled Syria. Evagrius Scholasticus, a child in Antioch at the time, caught it and had the
        buboes, but lived; over the following outbreaks of his life he lost his wife, a daughter and her child,
        other children, most of his servants and people of his country estate. John of Ephesus, writing in Syriac,
        is the other eyewitness of its ravages. The track from Egypt up the Levantine coast is reconstructed.""",
        date=when(542), camera={"center": [35.5, 34.0], "zoom": 5.4},
        entities=towns(5, {"antioch": "Evagrius' city"}) + [ent("Evagrius Scholasticus", "Q365678", role="caught it as a child"), ent("John of Ephesus", "Q718607", role="eyewitness")])
    st.state("r-east", active=True, line=_line(LEVANT[:2]))
    st.put("caravan-levant", at=[34.0, 31.3])
    st.put("caravan-levant", move="spread", via=[(34.4581, 31.5129), (35.9, 32.27)], at=[36.18, 36.2], mlabel="conjectural track")
    conj()
    st.state("r-east", line=_line(LEVANT))
    spread(5)

    # 7
    st.step("palestine", "Palestine, Jerash and Gaza", "542", """
        Greek epitaphs from Byzantine Palestine and Arabia support the traditional dating of the first outbreak
        to 541, and one scholar notes a rise in Christian epitaphs in the 540s, especially around Gaza and the
        Negev. At Jerash, in what is now Jordan, archaeologists have found a mass grave of plague victims. The
        evidence of graves and inscriptions is firmer than any chronicle account of how the disease crossed this
        country.""",
        date=when(542), camera={"center": [35.2, 31.8], "zoom": 6.4},
        entities=towns(6, {"jerash": "mass grave of victims"}))
    st.hide("caravan-levant")
    spread(6)

    # 8
    st.step("himyar", "Southern Arabia", "543", """
        The plague also touched the Arabian peninsula. A Sabaic inscription of 543 tells how Abraha, the Ethiopian
        ruler of Himyar, repaired the Ma'rib dam after sickness and death had struck the local community, and the
        plague may be documented there. The dam text does not name the disease, so Ma'rib is a probable rather
        than certain outbreak. Aksum is also recorded as hit, in the Chronicle of Seert.""",
        date=when(543), camera={"center": [43.0, 17.0], "zoom": 4.9},
        entities=[ent("Himyarite Kingdom", "Q289577", role="Abraha repaired the Ma'rib dam"), ent("Kingdom of Aksum", "Q139377", role="also struck")])
    spread(7)

    # 9
    st.step("persia", "The Sasanian Empire", "543", """
        The Sasanian Empire, Rome's rival, was also devastated, though its outbreak seems to have come later than
        the Roman one, in spite of Persia's closer trade with Central Asia and India. That sequence is one of the
        arguments for an African, not Asian, entry into the Mediterranean. The sources used here give no dates
        for individual Persian cities, so Ctesiphon is placed schematically; Khosrow I was shah.""",
        date=when(543), camera={"center": [42.0, 34.0], "zoom": 4.9},
        entities=[ent("Sasanian Empire", "Q83891", role="struck later than Rome", show=True), ent("Khosrow I", "Q207381", role="shah")] + towns(8))
    st.state("r-persia", active=True, line=_line(PERSIA))
    spread(8)

    # 10
    st.step("west", "Africa and Italy", "543", """
        By 543 the plague had spread to every corner of Justinian's empire and, with the Mediterranean sea-lanes,
        reached the western provinces. The war of reconquest was at its height, and the Ostrogoths, who held Italy
        and had been struggling, were given a new lease of life. The Byzantines, who had nearly retaken Italy
        and the western coast, were weakened at a critical moment. Carthage and Rome are marked conjecturally.""",
        date=when(543), camera={"center": [14.0, 38.5], "zoom": 4.2},
        entities=towns(9) + [ent("Ostrogothic Kingdom", "Q583038", role="revived by the plague", show=True), ent("Byzantine Empire", "Q12544", show=True)])
    st.put("west-ship", at=[26.4, 40.2])
    st.put("west-ship", move="spread", via=[(24.0, 37.2), (18.0, 36.8), (11.0, 37.1)], at=[10.5, 37.2], mlabel="conjectural sea route")
    conj()
    st.state("r-west", active=True, line=_line(WEST[:10]))
    spread(9)

    # 11
    st.step("gaul", "Gaul and southern Germany", "547-549", """
        Gregory of Tours records that Arles and the country around it were struck in the late 540s, and the
        Franks suffered a number of further epidemics after that. Plague victims have also been found in German
        graves, and from their genomes scientists traced the Justinianic strain to the Tian Shan. The Provence
        outbreak probably came by sea from the east; the place for Germany is only the broad region of the
        sampled skeletons.""",
        date=when(547, end=(549,)), camera={"center": [6.0, 46.0], "zoom": 4.5},
        entities=towns(10) + [ent("Gregory of Tours", "Q67841", role="chronicler of the Frankish epidemics"), ent("Francia", "Q146246", show=True)])
    st.hide("west-ship")
    st.put("west-ship", start=[10.5, 37.2], move="spread", via=[(9.0, 38.3), (7.8, 40.5), (7.8, 42.5), (5.5, 43.0)], at=[4.9, 43.4], mlabel="conjectural")
    conj()
    st.state("r-west", line=_line(WEST))
    spread(10)

    # 12
    st.step("britain", "Britain, 547", "547", """
        The plague reached Britain. Victims buried at the early Anglo-Saxon cemetery of Edix Hill, near Cambridge,
        show it, and Welsh tradition remembers the Yellow Plague of Rhos, which killed King Maelgwn of Gwynedd,
        who is said to have died in 547. The Welsh accounts are late and the cemetery is undated within the
        period, so both places are a reconstruction of where the disease touched down.""",
        date=when(547), camera={"center": [-2.5, 52.8], "zoom": 5.6},
        entities=[ent("Maelgwn Gwynedd", "Q886399", role="king, died of the Yellow Plague")])
    st.hide("west-ship")
    spread(11)

    # 13
    st.step("wane", "549 and after", "549", """
        The sources end the first great outbreak in 549, with the plague lingering in northern Europe and
        Arabia. The pandemic was not over: it returned several times in Evagrius' lifetime, and the first plague
        pandemic is counted at fifteen to eighteen waves, running to about 750. Estimates of the total dead
        range from 15 to 100 million over two centuries, and revisionists argue that the destruction was exaggerated.""",
        date=when(549), camera={"center": [15.0, 42.0], "zoom": 3.2},
        entities=[ent("First plague pandemic", "Q96377989", role="the long series of waves")])
    spread(12)

    # 14
    st.step("recurrences", "The plague returns to Gaul", "571-590", """
        Gregory of Tours tells of epidemics in the Frankish kingdom: in 571 the Auvergne, Dijon, Bourges,
        Chalon-sur-Saone and Lyon, Narbonne in 582, Albi in 584, Marseille in 588, and in 590 Viviers and Avignon.
        He blames a ship from Spain for Marseille, and describes the swellings as snakebite-like wounds. In 590 the
        plague also broke out in Rome under Pope Pelagius II. The 571-590 Frankish places are all marked on the map
        at once.""",
        date=when(571, end=(590,)), camera={"center": [4.5, 45.5], "zoom": 5.2},
        entities=[ent("Gregory of Tours", "Q67841", role="source for each outbreak"), ent("Marseille", "Q23482", role="ship from Spain, 588"), ent("Francia", "Q146246", show=True)])
    spread(13)

    # 15
    st.step("664", "Britain and Ireland, 664", "664", """
        A plague in 664, recorded by Bede and coinciding with a solar eclipse, afflicted both Great Britain and
        Ireland and continued intermittently for several decades. It belongs to the same long pandemic, though
        the sources used here do not tie it to the Justinianic strain by name. The 664 plague falls long after the
        Justinianic waves that Evagrius lived through. The Irish and British points are schematic, and the shaded areas only mark
        where the sources place it.""",
        date=when(664), camera={"center": [-3.5, 53.0], "zoom": 5.2},
        entities=[ent("First plague pandemic", "Q96377989", role="a late wave")])
    spread(14)

    features = [
        {"id": "reached", "kind": "region", "region_kind": "spread", "label": "Plague had reached", "area": _hulls(REACHED[1], 170), "active": False, "conjectural": True},
        {"id": "raging", "kind": "region", "region_kind": "affected", "label": "Newly struck", "area": _hulls(REACHED[1], 120), "active": False, "conjectural": True},
        {"id": "r-origin", "kind": "route", "route_kind": "trade", "label": "Red Sea route (African tradition)", "line": RED_SEA, "active": False, "conjectural": True},
        {"id": "r-sea", "kind": "route", "route_kind": "trade", "label": "Grain lane to the capital", "line": NILE_SEA, "active": False, "conjectural": True},
        {"id": "r-east", "kind": "route", "route_kind": "road", "label": "Egypt to Syria", "line": LEVANT, "active": False, "conjectural": True},
        {"id": "r-persia", "kind": "route", "route_kind": "road", "label": "Syria to Persia", "line": PERSIA, "active": False, "conjectural": True},
        {"id": "r-west", "kind": "route", "route_kind": "voyage", "label": "Sea route west", "line": WEST, "active": False, "conjectural": True},
    ]
    for key, (at, _c, label) in PLACES.items():
        f = {"id": f"o-{key}", "kind": "outbreak", "label": label, "at": list(at), "active": False}
        if key in TOWN_QID:
            f["entity"] = ent(*TOWN_QID[key])
        if key in CONJ_POINTS:
            f["conjectural"] = True
        features.append(f)

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        chronicle={"slug": CHRONICLE},
        schema=3,
        slug="plague-of-justinian",
        kind="epidemic",
        entity={"name": "Plague of Justinian", "wikidata": "Q821711"},
        title="The Plague of Justinian, 541–549",
        date_label="541-549 (with later waves)",
        year=541,
        period={"start": {"year": 541}, "end": {"year": 664}},
        camera={"center": [28.0, 38.0], "zoom": 3.6},
        intro=(
            "The plague of Justinian was the first recorded outbreak of plague caused by Yersinia pestis, and began "
            "the first plague pandemic. It reached Egypt in 541, spread round the Mediterranean until 544, and "
            "lingered in northern Europe and Arabia until 549. It is named for the emperor Justinian I, who "
            "according to his historian Procopius caught the disease in 542 and recovered, while in his capital it "
            "killed perhaps a fifth of the population. This map follows the outbreak from its African origins "
            "through Egypt, Constantinople, Syria, Palestine, Arabia, Persia, Italy, Gaul and Britain, and on to "
            "the later waves recorded by Gregory of Tours and Bede."
        ),
        outcome="Mortality remains hotly debated: from about a fifth of Constantinople to a quarter of the eastern Mediterranean, against revisionist claims of limited demographic effect.",
        uncertainty=(
            "Origins are disputed: Jacob of Edessa, Evagrius and John of Ephesus point to Nubia and Himyar, Procopius to "
            "Pelusium, and ancient DNA to the Tian Shan. Death tolls are uncertain. Procopius' 10,000 a day is "
            "modelled on Thucydides and doubted; the 15 to 100 million for the whole pandemic is disputed, and "
            "Mordechai and Eisenberg argue the effects were overstated. All routes are reconstructed, as are "
            "the order of arrival in Syria, Persia, Italy and North Africa, the points for Aksum, Ctesiphon, "
            "Carthage, Rome, Germany, Rhos, Viviers and Ireland, and every shaded region (hulls around outbreak "
            "places, not true extents). Welsh sources on Maelgwn are late."
        ),
        alt_sites=[{"at": [80.0, 42.0], "label": "Tian Shan", "note": "DNA points to the ancestral strain here"}],
        legend=[
            {"swatch": "#7f1d1d", "label": "Plague had reached (schematic)", "style": "fill"},
            {"swatch": "#c2410c", "label": "Newly struck this period", "style": "fill"},
            {"swatch": "#991b1b", "label": "Place with a recorded outbreak", "style": "dot"},
            {"swatch": "#78350f", "label": "Reconstructed route", "style": "line"},
        ],
        sources=[
            {"title": "Plague of Justinian - Wikipedia", "url": "https://en.wikipedia.org/wiki/Plague_of_Justinian", "kind": "web"},
            {"title": "First plague pandemic - Wikipedia", "url": "https://en.wikipedia.org/wiki/First_plague_pandemic", "kind": "web"},
        ],
        sides=[],
        units=[
            {"id": "ship-red-sea", "kind": "merchant_ship", "label": "Ship from the Red Sea"},
            {"id": "grain-ship", "kind": "merchant_ship", "label": "Grain ships"},
            {"id": "caravan-levant", "kind": "caravan", "label": "Travellers to Syria"},
            {"id": "west-ship", "kind": "merchant_ship", "label": "Ship to the west"},
        ],
        features=features,
    )
