"""The Natufians and the first villages, 12,500-9,500 BC — map story builder (schema 3, diffusion).
Sources: Wikipedia articles Natufian culture, Tell Abu Hureyra, Younger Dryas, Ain Mallaha, Wadi Hammeh 27, Mureybet,
Ohalo II, Aetokremnos, Pre-Pottery Neolithic A (via brief/research).
Anchors: site points from Wikidata P625. Reconstructed: all regions and routes (exchange lines, the Cyprus crossing,
the spread of settlement), Shubayqa 1 position (no point found)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

AIN_MALLAHA = (35.579, 33.087)
WADI_HAMMEH = (35.644, 32.605)
HAYONIM = (35.218, 32.920)
EL_WAD = (34.966, 32.671)
RAQEFET = (35.077, 32.654)
OHALO = (35.572, 32.722)
ABU_HUREYRA = (38.4, 35.867)
MUREYBET = (38.129, 36.043)
QARAMEL = (37.275, 36.378)
JERICHO = (35.446, 31.872)
GOBEKLI = (38.9225, 37.223)
AETOKREMNOS = (32.991, 34.571)
SHUBAYQA = (37.1, 32.1)          # conjectural: north-eastern Jordanian desert, no P625 found
NEGEV = (34.917, 30.5)
SINAI = (34.0, 29.5)
OBSIDIAN_SRC = (34.6, 38.5)      # conjectural: central Anatolia
NILE = (31.5, 30.8)              # conjectural: Nile valley / delta
HAIFA_COAST = (34.95, 32.8)

OBS_LINE = [OBSIDIAN_SRC, (36.0, 37.2), (36.4, 35.0), (35.8, 34.0), AIN_MALLAHA]
NILE_LINE = [NILE, (33.0, 31.0), (34.3, 31.3), (35.0, 32.3), AIN_MALLAHA]
CYP_LINE = [HAIFA_COAST, (34.2, 33.0), (33.3, 33.6), AETOKREMNOS]
EUPH_LINE = [(35.6, 33.2), (36.6, 34.5), (37.6, 35.4), ABU_HUREYRA]
NAT = ("Natufian culture", "Q733489")


def build() -> dict:
    st = Story()
    st.step("kebaran", "Foragers of the Mediterranean woodland", "about 12,500 BC",
            """Before the Natufians, the Levant belonged to mobile Kebaran and related foragers. At Ohalo II on the Sea of Galilee, a camp some 23,000 years old already shows brushwood huts and the gathering of wild cereals. The Natufian is generally seen as growing out of Kebaran roots in the Mediterranean woodland belt, with the Mushabian of the Negev and Sinai also discussed as contributors. Scholars argue about outside influence: some point to North African parallels, while others note that the supposed novelties were already present earlier in the Levant.""",
            date=when(-12500, end=(-12000,)),
            camera={"center": [35.6, 32.5], "zoom": 6.2},
            entities=[ent(*NAT, role="emerging culture")])
    st.state("woodland", active=True, state="new", area=hull(HAYONIM, WADI_HAMMEH, EL_WAD, OHALO, km=40))
    st.state("ohalo", active=True)
    st.put("nat", start=list(OHALO), at=list(OHALO))

    st.step("hammeh", "A base camp at Wadi Hammeh", "about 12,500 to 12,000 BC",
            """At Wadi Hammeh 27, in the Jordan valley near Pella, an Early Natufian camp was occupied for roughly five centuries. Its builders put up large, durable dwellings that were kept up and revisited over generations, which the excavators read as a forerunner of the first villages. Recent digs there found a large burial ground, begun around 12,500 BC, over which houses were later built. The site is dated to about 14,500 to 14,000 years ago, a little earlier than the usual start of the Early Natufian.""",
            date=when(-12500, end=(-12000,)),
            entities=[ent(*NAT, role="builders")])
    st.state("hammeh", active=True, state="founded")
    st.put("nat", at=list(WADI_HAMMEH), move="migrate")
    conj(st)

    st.step("bread", "Wild cereals, gazelle and early bread", "about 12,500 to 11,000 BC",
            """The Natufians lived by gathering and hunting. Mountain gazelle was the main prey, with deer, aurochs, boar and ibex in the steppe and fish and waterfowl in the Jordan valley. Wild cereals, legumes, almonds, acorns and pistachios were collected across the Levant. Bread-like food from wild seeds and tubers has been found at Shubayqa 1, a 14,400-year-old site in the Jordanian desert, and a flatbread is also attributed to the Natufians at about 12,500 BC. The exact position drawn here for Shubayqa 1 is only approximate.""",
            date=when(-12500, end=(-11000,)),
            camera={"center": [36.0, 32.6], "zoom": 5.8},
            entities=[ent(*NAT, role="gatherers")])
    st.state("shubayqa", active=True, state="founded")
    st.state("diet", active=True, state="new", area=hull(AIN_MALLAHA, SHUBAYQA, NEGEV, EL_WAD, km=45))
    st.put("nat", at=list(AIN_MALLAHA), move="migrate", start=list(WADI_HAMMEH))
    conj(st)

    st.step("mallaha", "Ain Mallaha, a village of stone houses", "about 12,000 BC",
            """Ain Mallaha, also called Eynan, lies in the Hula valley and was occupied between about 14,300 and 12,200 years ago. Its round stone-built houses make it the classic Natufian village. Here the first signs of storage appear, though not every Natufian site had stores. A burial held an elderly person with a puppy of four to five months, one of the earliest hints of dog domestication. Hunting and gathering still fed the community, so sedentism came before farming.""",
            date=when(-12000, end=(-11000,)),
            camera={"center": [35.5, 33.0], "zoom": 7},
            entities=[ent(*NAT, role="villagers", show=True)])
    st.state("mallaha", active=True, state="founded")
    st.put("nat", at=list(AIN_MALLAHA))


    st.step("caves", "Caves and terraces of Mount Carmel and Galilee", "about 12,000 to 11,000 BC",
            """Alongside open villages the Natufians used caves, especially in the Carmel range and western Galilee. At El Wad the occupation lay on the terrace in front of the cave, and Hayonim Cave held burials, two of them with canids. Garrod named the culture after her work at Shuqba Cave in Wadi Natuf. Most known sites lie in present-day Israel and Palestine, but that partly reflects where excavation has been heaviest, not the true limits of the culture.""",
            date=when(-12000, end=(-11000,)),
            camera={"center": [35.2, 32.8], "zoom": 7.2},
            entities=[ent(*NAT, role="cave users"), ent("El Wad", "Q9252252", role="terrace site"),
                      ent("HaYonim Cave", "Q3128874", role="burial cave")])
    st.state("elwad", active=True)
    st.state("hayonim", active=True)
    st.state("core", active=True, state="new", area=hull(AIN_MALLAHA, WADI_HAMMEH, EL_WAD, HAYONIM, km=35))
    st.put("nat", at=list(HAYONIM), move="migrate", via=[(35.4, 33.0)])
    conj(st)

    st.step("exchange", "Obsidian, shells and a crossing to Cyprus", "about 12,000 to 10,000 BC",
            """Ain Mallaha yielded Anatolian obsidian and shellfish from the Nile valley, evidence of exchange over hundreds of kilometres. Parthenocarpic figs from Africa were carried to the south-eastern Fertile Crescent around 10,000 BC, according to the article. Natufians are also suggested to have visited Cyprus, which needed a sea crossing; Aetokremnos on the south coast of Cyprus is dated to around 12,000 years ago. The routes drawn are reconstructions between the known source regions and sites.""",
            date=when(-12000, end=(-10000,)),
            camera={"center": [34.0, 33.5], "zoom": 5.2},
            entities=[ent(*NAT, role="exchange partners")])
    st.state("obs", active=True, line=chain(OBS_LINE))
    st.state("nile", active=True, line=chain(NILE_LINE))
    st.state("cyprus", active=True, line=sea_chain(CYP_LINE))
    st.state("aetokremnos", active=True)
    st.put("nat", at=list(AETOKREMNOS), move="sail", start=list(HAYONIM), via=[(35.0,32.8)]+CYP_LINE[1:-1])
    conj(st)

    st.step("hureyra", "Abu Hureyra on the Euphrates", "about 11,300 BC",
            """Far from the Mediterranean woodland, Tell Abu Hureyra in the upper Euphrates valley of Syria was first settled around 13,300 years ago by sedentary hunter-gatherers. This Abu Hureyra 1 village, whose people are often linked with the Natufian world, left the best plant remains of the period because flotation recovered them. Gazelle and wild plants fed the people, and the settlement lasted through the move to farming. The area drawn along the route from the Levant is a reconstruction.""",
            date=when(-11300, end=(-10900,)),
            camera={"center": [37.0, 34.8], "zoom": 5.8},
            entities=[ent(*NAT, role="related settlers"), ent("Tell Abu Hureyra", "Q1754526", role="village")])
    st.state("abu", active=True, state="founded")
    st.state("euph", active=True, line=chain(EUPH_LINE))
    st.state("steppe", active=True, state="new", area=hull(ABU_HUREYRA, MUREYBET, QARAMEL, km=35))
    st.hide("nat")
    st.put("nat", at=list(ABU_HUREYRA), start=list(AETOKREMNOS), move="migrate", via=EUPH_LINE[1:-1])
    conj(st)

    st.step("beer", "Brewing at Raqefet Cave", "about 11,000 BC",
            """In Raqefet Cave on Mount Carmel, residues dated to about 13,000 years ago are the oldest known evidence of possible beer brewing. The article cautions that they could result from spontaneous fermentation. The Natufian bone industry made harpoons and fish hooks, and stone and bone pendants and limestone figurines were also made at El Wad, Ain Mallaha and Ain Sakhri. Cereals mattered for more than hunger, and the settled life had social and ritual aspects.""",
            date=when(-11000, end=(-10800,)),
            camera={"center": [35.1, 32.7], "zoom": 8},
            entities=[ent(*NAT, role="brewers"), ent("Raqefet Cave", "Q13581163", role="site")])
    st.state("raqefet", active=True)
    st.put("nat", at=list(RAQEFET), start=list(ABU_HUREYRA), move="migrate", via=EUPH_LINE[::-1][1:])
    conj(st)

    st.step("dryas", "The Younger Dryas turns cold and dry", "about 10,800 BC",
            """The Younger Dryas, about 12,900 to 11,700 years ago, was a sudden return to cold across the north Atlantic world. In the Levant the Late Natufian is thought to coincide with it, and one theory holds that drought endangered the wild cereals on which large settled groups depended. The article calls that theory controversial. The Late Natufian is often seen as a time of reduced settlement and greater mobility, though that is not stated in the sources used here, so treat the shrinking area drawn as an illustration.""",
            date=when(-10800, end=(-9700,)),
            camera={"center": [36.0, 33.5], "zoom": 5.4},
            entities=[ent(*NAT, role="Late Natufian"), ent("Fertile Crescent", "Q170526", role="region")])
    st.state("woodland", state="recovered")
    st.state("core", state="peak")
    st.state("drought", active=True, state="disrupted", area=hull(AIN_MALLAHA, NEGEV, ABU_HUREYRA, km=60))
    st.put("nat", at=list(HAYONIM), start=list(RAQEFET), move="migrate")
    conj(st)

    st.step("rye", "Rye cultivation at Abu Hureyra", "about 10,800 BC",
            """At Abu Hureyra, cultivation began at the start of the Younger Dryas, and rye appears to be the first cereal crop systematically grown there, perhaps around 13,000 years ago. Where local wild stands failed, people may have cleared scrub and sown seed. Evidence is scattered; a Natufian origin for farming is debated, and Ohalo II shows plant use thousands of years earlier. The site later became a village of the first farmers.""",
            date=when(-10800, end=(-10000,)),
            camera={"center": [38.4, 35.9], "zoom": 7.5},
            entities=[ent("Tell Abu Hureyra", "Q1754526", role="site of early cultivation")])
    st.state("abu", state="peak")
    st.hide("nat")
    st.put("nat", at=list(ABU_HUREYRA), start=list(HAYONIM), move="migrate", via=EUPH_LINE[1:-1])
    conj(st)

    st.step("villages", "Mureybet and Tell Qaramel", "about 10,200 BC",
            """North of the Natufian heartland, villages grew in northern Syria. Mureybet on the Euphrates, now drowned by a reservoir, was occupied from about 10,200 BC. Hunters first gathered and later cultivated crops that stayed wild, and domestic animals appeared by the end. Tell Qaramel, near Aleppo, is dated roughly 10,900 to 8700 BC. These sites belong to the Pre-Pottery Neolithic A cultural sphere which followed the Natufian, rather than to the Natufian proper.""",
            date=when(-10200, end=(-9700,)),
            camera={"center": [37.8, 36.0], "zoom": 6.5},
            entities=[ent("Mureybet", "Q1427189", role="village"), ent("Tell Qaramel", "Q4178402", role="village")])
    st.state("mureybet", active=True, state="founded")
    st.state("qaramel", active=True, state="founded")
    st.state("steppe", state="peak")
    st.put("nat", at=list(MUREYBET), move="migrate")
    conj(st)

    st.step("jericho", "Jericho and the Neolithic", "about 9600 BC",
            """The Pre-Pottery Neolithic A, taken as roughly 10,000 to 8800 BC, followed the Natufian. It brought small round mud-brick houses, crop cultivation, hunting and burial under house floors. Kenyon defined the stage at Jericho, where the Jericho article puts the first permanent settlement between 9600 and 9000 BC; sources differ. Natufian ancestry appears in later Levantines, with further gene flow from Anatolia. Göbekli Tepe in south-eastern Anatolia, dated to about 10,000 BC, shows how widely the new way of life developed.""",
            date=when(-9600, end=(-9500,)),
            camera={"center": [36.5, 34.0], "zoom": 5.4},
            entities=[ent("Jericho", "Q5687", role="PPNA type site"), ent("Göbekli Tepe", "Q214944", role="contemporary site")])
    st.state("jericho", active=True, state="founded")
    st.state("gobekli", active=True)
    st.state("neolithic", active=True, state="new", area=hull(JERICHO, MUREYBET, GOBEKLI, ABU_HUREYRA, km=45))
    st.put("nat", at=list(JERICHO), start=list(MUREYBET), move="migrate", via=[(36.5, 33.2)])
    conj(st)

    features = [
        site("ohalo", OHALO, "Ohalo II", name="Ohalo II", qid="Q1517652"),
        site("hammeh", WADI_HAMMEH, "Wadi Hammeh 27", name="Wadi Hammeh 27", qid="Q2538721"),
        site("mallaha", AIN_MALLAHA, "Ain Mallaha", name="ʿAin Mallaha", qid="Q2915013"),
        site("elwad", EL_WAD, "El Wad", name="El Wad", qid="Q9252252"),
        site("hayonim", HAYONIM, "Hayonim Cave", name="HaYonim Cave", qid="Q3128874"),
        site("raqefet", RAQEFET, "Raqefet Cave", name="Raqefet Cave", qid="Q13581163"),
        site("shubayqa", SHUBAYQA, "Shubayqa 1 (approx.)", name="Shubayqa 1", qid=None, conjectural=True),
        site("aetokremnos", AETOKREMNOS, "Aetokremnos", name="Aetokremnos", qid="Q1752701"),
        city("abu", ABU_HUREYRA, "Abu Hureyra", name="Abu Hureyra", qid="Q1754526", kind="village"),
        site("mureybet", MUREYBET, "Mureybet", name="Mureybet", qid="Q1427189"),
        site("qaramel", QARAMEL, "Tell Qaramel", name="Tell Qaramel", qid="Q4178402"),
        city("jericho", JERICHO, "Jericho", name="Jericho", qid="Q5687", kind="village"),
        site("gobekli", GOBEKLI, "Göbekli Tepe", name="Göbekli Tepe", qid="Q214944"),
        march("obs", "Obsidian from Anatolia", chain(OBS_LINE), route_kind="trade"),
        march("nile", "Nile shellfish", chain(NILE_LINE), route_kind="trade"),
        march("cyprus", "Crossing to Cyprus", sea_chain(CYP_LINE), route_kind="voyage"),
        march("euph", "Settlement toward the Euphrates", chain(EUPH_LINE), route_kind="migration"),
        region("woodland", "spread", "Mediterranean woodland foragers", hull(HAYONIM, WADI_HAMMEH, EL_WAD, OHALO, km=40), side="n"),
        region("core", "extent", "Natufian core zone", hull(AIN_MALLAHA, WADI_HAMMEH, EL_WAD, HAYONIM, km=35), side="n"),
        region("diet", "extent", "Gathering and hunting range", hull(AIN_MALLAHA, SHUBAYQA, NEGEV, EL_WAD, km=45), side="n"),
        region("steppe", "extent", "Euphrates villages", hull(ABU_HUREYRA, MUREYBET, QARAMEL, km=35), side="n"),
        region("drought", "affected", "Younger Dryas drought zone", hull(AIN_MALLAHA, NEGEV, ABU_HUREYRA, km=60), side="n"),
        region("neolithic", "extent", "Early Neolithic villages", hull(JERICHO, MUREYBET, GOBEKLI, ABU_HUREYRA, km=45), side="n"),
    ]
    return st.doc(
        schema=3, slug="natufian-culture", kind="diffusion",
        entity={"name": "Natufian culture", "wikidata": "Q733489"},
        title="The Natufians and the first villages, 12,500-9,500 BC", date_label="12,500–9,500 BC", year=-12500,
        period={"start": {"year": -12500}, "end": {"year": -9500}},
        camera={"center": [36.0, 33.0], "zoom": 5.5},
        intro="""Between about 12,500 and 9,500 BC, in the last millennia of the Ice Age and the first of the present warm period, the Natufians of the Levant built some of the earliest permanent settlements known. They were hunter-gatherers, yet they lived in stone-built houses at Ain Mallaha and Wadi Hammeh, stored food, buried their dead in villages and caves, and gathered wild cereals, perhaps even brewing from them. This story follows them from the Mediterranean woodland, through contacts with Anatolia, Egypt and Cyprus, to Abu Hureyra on the Euphrates, the Younger Dryas cold snap and the Neolithic villages that followed. Dates are radiocarbon estimates and shift between sources.""",
        outcome="The Natufian world gave way to the Pre-Pottery Neolithic villages of the Levant and Upper Mesopotamia, whose people carried much of its ancestry and its habits of settled life.",
        uncertainty="""All regions, the obsidian, Nile and Cyprus routes, the route toward the Euphrates and the movements of the marker are reconstructions; the sources give sites, not paths. Shubayqa 1 has no point in the sources used and is placed approximately in north-eastern Jordan. Radiocarbon dates differ: Wadi Hammeh is dated 14,500 to 14,000 years ago, earlier than the usual Early Natufian start. Whether the Younger Dryas drove the origins of farming is controversial, and whether Abu Hureyra's inhabitants should be called Natufian is not settled in the sources used.""",
        legend=[{"swatch": "#b45309", "label": "Natufian area (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Exchange and settlement routes (reconstructed)", "style": "line"}],
        sources=[{"title": "Natufian culture — Wikipedia", "url": "https://en.wikipedia.org/wiki/Natufian_culture", "kind": "web"},
                 {"title": "Tell Abu Hureyra — Wikipedia", "url": "https://en.wikipedia.org/wiki/Tell_Abu_Hureyra", "kind": "web"},
                 {"title": "Younger Dryas — Wikipedia", "url": "https://en.wikipedia.org/wiki/Younger_Dryas", "kind": "web"}],
        sides=[{"id": "n", "name": "Natufians and neighbours", "color": "#b45309"}],
        units=[{"id": "nat", "side": "n", "kind": "group", "label": "Natufian communities"}],
        features=features,
    )
