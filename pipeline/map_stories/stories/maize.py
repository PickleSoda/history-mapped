"""Maize: domestication in Mexico and spread across the Americas, then the world — map story builder (schema 3, diffusion).
Sources: the Wikipedia article Maize (sections Maize and teosinte, Pre-Columbian development, Spreading to the north,
Columbian exchange), read through `brief` and `research`.
Anchors: Iguala, Guila Naquitz Cave, Tehuacan, Valley of Oaxaca from their P625 (the brief); Balsas valley, San Andres,
Lower Central America, Ecuador, Melinquina, the north and Atlantic legs are reconstructed (conjectural) routes and areas."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

BALSAS = (-100.0, 18.0)          # middle Balsas valley, centre of domestication (reconstructed)
IGUALA = (-99.538, 18.345)       # P625
GUILA = (-96.309, 16.975)        # Guila Naquitz Cave P625
TEHU = (-97.394, 18.463)         # Tehuacan P625
SANAND = (-94.0, 18.14)          # San Andres, Tabasco: 5 km NE of La Venta (P625 -94.032, 18.105) per its article
GUATE = (-90.5, 15.0)
PANAMA = (-80.0, 8.5)
COLOMB = (-75.5, 5.0)
ECUA = (-78.5, -1.5)
PERU = (-75.0, -13.5)            # Peruvian Andes waypoint (no dated site; reconstructed path)
MELI = (-71.2, -40.1)            # Melinquina, Lacar Department (approximate)
NMEX = (-107.0, 34.0)
ARIZ = (-111.0, 33.5)
CAHOKIA = (-90.06, 38.65)
VERACRUZ = (-96.1, 19.2)
SEVILLE = (-5.98, 37.39)
GENOA = (8.9, 44.4)
GUINEA = (-2.0, 4.8)

S1 = [BALSAS, IGUALA, TEHU, GUILA]
S2 = [TEHU, SANAND, GUATE, PANAMA, COLOMB]
S3 = [COLOMB, ECUA, (-78.0, -7.0), PERU]
S4 = [PERU, (-70.0, -18.5), (-70.6, -33.4), (-72.0, -38.5), MELI]
CORE = [BALSAS, IGUALA, TEHU, SANAND, GUATE, PANAMA, COLOMB, ECUA]   # dated by the colombia step
N1 = [TEHU, (-101.0, 21.0), (-104.5, 25.5), (-108.0, 31.5), NMEX]
N2 = [NMEX, ARIZ]
N3 = [NMEX, (-100.0, 33.0), (-95.0, 36.0), CAHOKIA]
# Gulf of Mexico, Florida Straits and out past the Bahamas; in at the Guadalquivir mouth and up the river to Seville
A1 = [VERACRUZ, (-90.0, 23.0), (-83.5, 23.75), (-81.0, 24.1), (-79.75, 25.2), (-79.6, 27.5), (-76.0, 30.0),
      (-30.0, 33.0), (-9.5, 36.6), (-7.8, 36.7), (-6.5, 36.78), SEVILLE]
# down the river, through the Strait of Gibraltar and along the Spanish and French coasts to Genoa
A2 = [SEVILLE, (-6.5, 36.78), (-6.5, 36.6), (-6.15, 36.05), (-5.6, 35.95), (-4.0, 36.2), (-2.0, 36.45),
      (-0.3, 37.5), (0.7, 38.85), (2.0, 40.3), (3.6, 41.4), (6.5, 42.8), (8.0, 43.7), GENOA]
# down the African coast, offshore of Cape Juby, Cape Bojador, Cap Blanc, Cap-Vert and Cape Palmas
A3 = [(-9.5, 36.6), (-11.0, 31.0), (-13.0, 28.6), (-14.5, 27.4), (-16.9, 24.0), (-18.0, 21.0), (-18.0, 14.7),
      (-17.3, 10.5), (-14.5, 7.0), (-9.0, 3.9), (-5.0, 4.2), GUINEA]

MESO = ("Mesoamerica", "Q13703")
OLMEC = ("Olmec", "Q135364")
INCA = ("Tawantinsuyu", "Q28573")
MAPUCHE = ("Mapuche", "Q178484")
CENAM = ("Central America", "Q27611")


def band(*pts, km=45):
    """A reconstructed strip: small hulls between consecutive named places, merged."""
    return merge_rings(*[hull(a, b, km=km) for a, b in zip(pts, pts[1:])])


def build() -> dict:
    st = Story()
    st.step("balsas", "Teosinte becomes maize", "about 7000 BC",
            """Genetic work led by John Doebley in 2004 matched modern maize most closely to Balsas teosinte, a wild grass of the
            Balsas River valley in Mexico's southwestern highlands. Doebley and colleagues had shown in 2002 that maize was
            domesticated only once, about 9,000 years ago. Hunter-gatherers probably used teosinte because it made their food
            supply more secure. Its kernels fall off the cob on their own, while those of maize do not, so the crop relies on
            people to spread. The middle part of the Balsas valley is the likely location of early domestication; the
            extent of the early growing area is a reconstruction.""",
            date=when(-7000, end=(-6500,)), camera={"center": [-99.0, 18.0], "zoom": 6.0},
            entities=[ent(*MESO, role="culture area of the domestication", show=True)])
    st.state("reach", active=True, area=hull(BALSAS, IGUALA, km=60))
    st.state("balsaspt", active=True)
    st.put("south", start=list(BALSAS), at=list(BALSAS))

    st.step("iguala", "Milling stones near Iguala", "about 6700 BC",
            """Stone milling tools bearing maize residue were found in a cave not far from Iguala, Guerrero, in a layer of
            deposits about 8,700 years old. The middle Balsas valley is the likely location of early domestication.
            The earliest maize plants grew a single, small ear each. Even so, the crop did not
            stay in its home valley for long: by 8,000 years ago it had reached highland Ecuador, far to the south, as the next
            step shows.""",
            date=when(-6700, end=(-6000,)), camera={"center": [-99.0, 18.0], "zoom": 6.5},
            entities=[ent("Iguala de la Independencia", "Q607167", role="cave with milling tools nearby")])
    st.state("iguala", active=True)
    st.state("southroute", active=True, line=chain(S1[:2]))
    st.put("south", start=list(BALSAS), at=list(IGUALA), move="spread"); conj(st)

    st.step("ecuador", "Maize in highland Ecuador", "by about 6000 BC",
            """Maize reached highland Ecuador at least 8,000 years ago, earlier than its dated arrival at the
            places in between: lower Central America by 7,600 years ago and the Colombian Andes from 7,000 years ago. The
            evidence says little about the thousands of kilometres between, so the route through Central America and
            Colombia is a reconstructed likely corridor, not a traced path. The date shows
            the crop had travelled far within about a thousand years of its domestication.""",
            date=when(-6000, end=(-5600,)), camera={"center": [-85.0, 6.0], "zoom": 3.6},
            entities=[ent(*CENAM, role="likely corridor")])
    st.state("southroute", line=chain(S1[:3], S2, S3[:2]))
    st.state("ecuador", active=True)
    st.state("reach", area=merge_rings(hull(BALSAS, IGUALA, km=60), hull(ECUA, km=60)))
    st.put("south", at=list(ECUA), move="spread", via=[TEHU, SANAND, PANAMA, COLOMB]); conj(st)

    st.step("tabasco", "Lower Central America and the Gulf coast", "about 5600 to 5300 BC",
            """The plant reached lower Central America by about 7,600 years ago, and maize pollen dated to about 7,300 years ago
            was found at San Andres, a site on the Tabasco coastal plain by the Gulf of Mexico. A primitive maize was being
            grown in southern Mexico, Central America and northern South America by 7,000 years ago. The
            oldest surviving maize types are those of the Mexican highlands, and maize spread from there to the lowlands
            and over the Americas along two major paths.""",
            date=when(-5600, end=(-5000,)), camera={"center": [-86.0, 10.0], "zoom": 4.0},
            entities=[ent(*CENAM, role="reached by 7,600 years ago")])
    st.state("sanandres", active=True)
    st.state("reach", area=merge_rings(band(*CORE[:6]), hull(ECUA, km=60)))

    st.step("colombia", "Into the Colombian Andes", "5000 to 4000 BC",
            """In the valleys of the Colombian Andes maize turns up between about 7,000 and 6,000 years ago, later than the
            first dated maize in highland Ecuador further south. The dates come from scattered sites, so the reconstructed
            corridor through Colombia links the finds rather than tracing a path. The next dated point to the south comes
            much later: before the Inca expansion, maize is recorded as far south as 40 degrees S, and the southward spread
            is taken up again there in a later step.""",
            date=when(-5000, end=(-4000,)), camera={"center": [-76.5, 2.0], "zoom": 5.0},

            entities=[ent("Andes", "Q5456", role="mountain corridor")])
    st.state("colombia", active=True)
    st.state("reach", area=merge_rings(band(*CORE)))

    st.step("oaxaca", "Ears in the Oaxaca cave", "about 4250 BC",
            """In Guila Naquitz Cave in the Valley of Oaxaca, archaeologists found early maize ears roughly 6,250 years old.
            Oaxaca lies in the Mexican highlands, home of the oldest surviving maize
            types. The ears come more than two thousand years after the milling tools near Iguala, so they show the crop still grown in its
            home region, not the moment it arrived there.""",
            date=when(-4250, end=(-3500,)),

            entities=[ent("Guilá Naquitz Cave", "Q3120596", role="site of 6,250-year-old ears"),
                      ent("Valley of Oaxaca", "Q2528964", role="valley")])
    st.state("guila", active=True)
    st.state("southroute", line=chain(S1, S2, S3[:2]))
    st.state("reach", area=merge_rings(band(*CORE), band(TEHU, GUILA)))

    st.step("tehuacan", "Tehuacan valley", "about 3450 BC",
            """The oldest maize ears from caves near Tehuacan, Puebla, are about 5,450 years old, younger than
            those of Guila Naquitz. Like the Oaxaca ears they are much younger than the milling tools near Iguala, so the cave
            finds mark what happened to survive, not the first appearance of the crop. By this time maize had long been grown
            as far away as the Colombian Andes and highland Ecuador.""",
            date=when(-3450, end=(-2500,)),

            entities=[ent("Tehuacán", "Q842261", role="caves nearby, ears 5,450 years old")])
    st.state("tehuacan", active=True)

    st.step("north", "Maize begins to move north", "about 2500 BC",
            """Around 4,500 years ago, maize began to spread north. The route is not recorded; the path up
            the Mexican plateau toward the American Southwest, where the next dated sites lie, is a reconstruction, and no continuous trail of finds
            connects the two regions. By then the crop had been grown in southern Mexico for some four and a half thousand
            years, and it had long since spread through Central America into the northern Andes.""",
            date=when(-2500, end=(-2100,)),

            entities=[ent(*MESO, role="source area", show=True)])
    st.state("northroute", active=True, line=chain(N1[:4]))
    st.state("reach", area=merge_rings(band(*CORE), band(TEHU, GUILA), band(*N1[:4])))
    st.put("north", start=list(TEHU), at=[-108.0, 31.5], move="spread", via=[(-101.0, 21.0), (-104.5, 25.5)]); conj(st)

    st.step("southwest", "Fields in New Mexico and Arizona", "about 2100 BC",
            """Maize was first cultivated at several sites in New Mexico and Arizona about 4,100 years ago, some 400 years after
            its northward spread began. The sites are scattered across the region, so the reconstructed
            route simply ends in the Southwest, without a single point of entry. During the first millennium AD, maize cultivation spread more widely in
            the areas to the north, and the northern path continues in a later step.""",
            date=when(-2100, end=(-1500,)),

            entities=[])
    st.state("northroute", line=chain(N1, N2))
    st.state("southwest", active=True)
    st.state("reach", area=merge_rings(band(*CORE), band(TEHU, GUILA), band(*N1), band(*N2)))
    st.put("north", at=list(NMEX), move="spread"); conj(st)

    st.step("nixtamal", "Alkali cooking", "1500 to 1200 BC",
            """Indigenous Americans had learned to soak maize in alkaline water, made with ashes and lime, since at least 1200 to
            1500 BC. This process, nixtamalization, was meant to loosen the hulls, but it also freed the B vitamin niacin, which
            maize holds in a form the body cannot use. In prehistoric times Mesoamerican women ground maize into cornmeal on
            a metate quern. Where maize
            later became a staple in Western farming without the technique, malnutrition followed; lack of niacin causes
            pellagra.""",
            date=when(-1500, end=(-1000,)),

            entities=[ent(*MESO, role="home of the technique", show=True)])

    st.step("olmec", "Maize at the heart of Olmec life", "about 1000 BC",
            """By about 3,000 years ago maize was central to the Olmec culture, including its calendar, language and myths.
            After ceramic vessels were invented, the Olmec cooked maize together with beans, improving the nutritional value
            of the staple meal. The Olmec and Maya grew maize in many varieties throughout Mesoamerica and cooked, ground and
            processed it through nixtamalization, and in Mesoamerica maize was deified as a maize god.""",
            date=when(-1000, end=(-500,)),

            entities=[ent(*OLMEC, role="maize-centred culture", show=True)])

    st.step("east", "Eastern North America adopts maize", "about AD 900",
            """During the first millennium AD maize cultivation spread more widely north of Mexico, and the large-scale
            adoption of maize farming and eating in eastern North America took place about AD 900. Native Americans cleared
            large forest and grassland areas for the crop. The rise of maize growing 500 to 1,000 years ago in what is now
            the southeastern United States coincided with a decline of freshwater mussels. The route east is not
            recorded and is a reconstruction.""",
            date=when(900, end=(1000,)),

            entities=[])
    st.state("northroute", line=chain(N1, N3))
    st.state("cahokia", active=True)
    st.state("reach", area=merge_rings(band(*CORE), band(TEHU, GUILA), band(*N1), band(*N2), band(*N3)))
    st.put("north", at=list(CAHOKIA), move="spread", via=[(-100.0, 33.0), (-95.0, 36.0)]); conj(st)

    st.step("south", "Across the Andes to 40 degrees south", "before AD 1438",
            """Before the Inca Empire expanded, maize was traded and carried as far south as 40 degrees S at Melinquina, in
            Lacar Department, Argentina, probably brought over the Andes from Chile. The Mapuche of south-central Chile grew it
            with quinoa and potatoes in pre-Hispanic times. The Inca expansion began in 1438; this southern limit is dated
            only as before that expansion, and the route down the Andes from Ecuador is a reconstruction without dated
            sites.""",
            date=when(1400, end=(1438,)),

            entities=[ent(*MAPUCHE, role="maize growers of south-central Chile", show=True),
                      ent(*INCA, role="its expansion from 1438 dates the step")])
    st.state("southroute", line=chain(S1, S2, S3, S4))
    st.state("meli", active=True)
    st.state("reach", area=merge_rings(band(*CORE), band(TEHU, GUILA), band(*N1), band(*N2), band(*N3), band(*S3[1:]), band(*S4)))
    st.put("south", at=list(MELI), move="spread", via=[(-78.0, -7.0), PERU, (-70.0, -18.5), (-70.6, -33.4), (-72.0, -38.5)]); conj(st)

    st.step("world", "Carried across the Atlantic", "16th century",
            """After 1492 Spanish settlers ate maize, and explorers and traders carried it back to Europe. It was grown in Spain
            within a few decades of Columbus's voyages and then spread to Italy, West Africa, the Philippines and elsewhere,
            since it grows in many climates; the Portuguese brought it to Africa in the 16th century. By the 17th century it
            was a common peasant food in southern Europe, and by the 18th the chief food of the southern French and Italian
            peasantry, especially as polenta in Italy. The Atlantic crossings are schematic, and the route to the Philippines
            is not traced.""",
            date=when(1500, end=(1600,)), camera={"center": [-42.0, 4.0], "zoom": 1.8},
            entities=[ent(*MESO, role="where maize was domesticated", show=True)])
    st.state("atlantic", active=True, line=sea_chain(A1, A2))
    st.state("africa", active=True, line=sea_chain(A3))
    st.state("seville", active=True)
    st.put("ocean", start=list(VERACRUZ), at=list(SEVILLE), move="sail", via=A1[1:-1]); conj(st)

    features = [
        site("balsaspt", BALSAS, "Balsas valley (likely cradle)", "Balsas River valley", None),
        city("iguala", IGUALA, "Iguala caves", name="Iguala de la Independencia", qid="Q607167"),
        city("ecuador", ECUA, "Highland Ecuador"),
        city("sanandres", SANAND, "San Andres pollen", name="San Andrés (Mesoamerican site)", qid="Q7413241"),
        city("colombia", COLOMB, "Colombian Andes"),
        site("guila", GUILA, "Guila Naquitz Cave", "Guilá Naquitz Cave", "Q3120596"),
        city("tehuacan", TEHU, "Tehuacan", name="Tehuacán", qid="Q842261"),
        city("southwest", NMEX, "New Mexico and Arizona"),
        city("cahokia", CAHOKIA, "Eastern North America"),
        city("meli", MELI, "Melinquina"),
        city("seville", SEVILLE, "Spain"),
        march("southroute", "Southern spread (reconstructed)", chain(S1, S2, S3, S4), route_kind="migration"),
        march("northroute", "Northern spread (reconstructed)", chain(N1, N2, N3), route_kind="migration"),
        march("atlantic", "To Spain and Italy (schematic)", sea_chain(A1, A2), route_kind="voyage"),
        march("africa", "To West Africa (schematic)", sea_chain(A3), route_kind="voyage"),
        region("reach", "spread", "Area where maize was grown", hull(BALSAS, IGUALA, km=60), side="m"),
    ]
    return st.doc(
        schema=3, slug="maize", kind="diffusion",
        entity={"name": "Maize", "wikidata": "Q11575"},
        title="Maize: from Mexican teosinte to the world",
        date_label="7000 BC to AD 1600", year=-7000,
        period={"start": {"year": -7000}, "end": {"year": 1600}},
        camera={"center": [-85.0, 12.0], "zoom": 2.6},
        intro="""Maize was domesticated once, by indigenous people in southern Mexico, about 9,000 years ago, from a wild grass
        called teosinte. The middle Balsas River valley is the likely home of the change, and stone milling tools with maize
        residue lie in an 8,700-year-old layer of a cave near Iguala. The plant then travelled with people, since it relies on
        them to spread: south through Central America to the Andes, north to the American Southwest and later eastern North
        America, and after 1492 across the Atlantic to Spain, then Italy and West Africa. This story follows that spread
        through its dated finds. Most of the paths between them are inferred, and every route and growing area is
        a reconstruction.""",
        outcome="Since the Columbian exchange maize has become a staple food in many parts of the world, and a greater weight of it is now produced each year than of any other grain.",
        uncertainty="""Every route and growing area is reconstructed from scattered dated finds. The middle Balsas valley is
        only the likely location of domestication; the links through the Gulf coast, Central America, Colombia and Ecuador are a likely corridor with few
        sites; the northern and eastern paths and the Andean path to Melinquina are conjectural, and the Atlantic crossings are
        schematic. BC dates are converted from rounded 'years ago' figures and are approximate. The San Andres maize pollen
        is dated in one account to 7,300 years ago and in another to as early as 5100 BC; the earliest human activity there,
        maize pollen and charcoal from slash-and-burn farming, is dated to 5300 BC. San Andres lies 5 km northeast of
        La Venta; the position of Melinquina is approximate. The southern limit is dated only as before the
        Inca expansion that began in 1438, so its start year of 1400 is an assumption.""",
        legend=[{"swatch": "#ca8a04", "label": "Spread of maize (reconstructed)", "style": "line"},
                {"swatch": "#facc15", "label": "Area where maize was grown", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Sea passage (schematic)", "style": "line"}],
        sources=[{"title": "Maize — Wikipedia", "url": "https://en.wikipedia.org/wiki/Maize", "kind": "web"},
                 {"title": "San Andrés (Mesoamerican site) — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/San_Andr%C3%A9s_(Mesoamerican_site)", "kind": "web"},
                 {"title": "Inca Empire — Wikipedia", "url": "https://en.wikipedia.org/wiki/Inca_Empire", "kind": "web"}],
        sides=[{"id": "m", "name": "Maize growers", "color": "#ca8a04"}],
        units=[{"id": "south", "side": "m", "kind": "group", "label": "Maize carried south"},
               {"id": "north", "side": "m", "kind": "group", "label": "Maize carried north"},
               {"id": "ocean", "side": "m", "kind": "fleet", "label": "Maize carried to Spain"}],
        features=features,
    )
