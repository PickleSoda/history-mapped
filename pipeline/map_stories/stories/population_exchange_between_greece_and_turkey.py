"""Population exchange between Greece and Turkey, 1923-1930 - map story builder (schema 3, migration).
Sources: Wikipedia "Population exchange between Greece and Turkey" and "Convention Concerning the Exchange of
Greek and Turkish Populations", read through `brief` and `research`.
Anchors: city points from OSM/P625 (via `places`) or the brief's P625. Reconstructed: every route (the sources
name origins and destinations, not itineraries) and every area hull."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain

LAUSANNE = (6.633, 46.533)
ANKARA = (32.839, 39.936)
ISTANBUL = (28.960, 41.010)
IZMIR = (27.138, 38.413)
SAMSUN = (36.330, 41.287)
TRABZON = (39.730, 41.005)
KAYSERI = (35.487, 38.722)
KARS = (43.090, 40.600)
ERZURUM = (41.270, 39.905)
BURSA = (29.068, 40.183)
IZMIT = (29.951, 40.772)
AYVALIK = (26.692, 39.318)
EDIRNE = (26.559, 41.676)
THESS = (22.936, 40.640)
KAVALA = (24.412, 40.937)
SERRES = (23.55, 41.09)
FLORINA = (21.40, 40.78)
IOANNINA = (20.852, 39.664)
KOMOTINI = (25.404, 41.118)
HERAKLION = (25.133, 35.339)
ATHENS = (23.735, 37.976)
PIRAEUS = (23.647, 37.943)

GREECE = ("Kingdom of Greece", "Q209065")
TURKEY = ("Turkey", "Q43")
CONV = ("Convention Concerning the Exchange of Greek and Turkish Populations", "Q5166224")

BLACK_SEA = [TRABZON, (38.0, 41.3), SAMSUN, (35.3, 42.15), (32.5, 42.1), (30.0, 41.5), (29.15, 41.25)]
BOSPORUS_AEGEAN = [(29.15, 41.25), ISTANBUL, (27.9, 40.75), (26.75, 40.2), (26.2, 40.0), (25.0, 39.5), (24.6, 38.5), (24.1, 37.6), PIRAEUS]
INLAND = [KAYSERI, (32.49, 37.87), (30.54, 38.76), IZMIR]
IZMIR_PIRAEUS = [IZMIR, (26.45, 38.5), (26.3, 38.0), (25.2, 37.6), (24.2, 37.55), PIRAEUS]
KARS_LEG = [KARS, (42.0, 40.3), ERZURUM, (40.3, 40.6), TRABZON]
THESS_IZMIR = [THESS, (23.0, 40.3), (23.45, 39.85), (24.0, 39.3), (24.6, 39.3), (25.4, 38.9), (26.0, 38.75), IZMIR]
CRETE_IZMIR = [HERAKLION, (24.9, 36.2), (25.7, 37.0), (26.3, 38.0), (26.45, 38.5), IZMIR]


def build() -> dict:
    st = Story()

    # 1
    st.step("lausanne", "Signed at Lausanne", "30 January 1923", """The compulsory exchange begins on paper in Lausanne,
        where the Ankara government and Greece sign a convention on 30 January 1923. Fridtjof Nansen, working for the League of
        Nations, is its architect; Eleftherios Venizelos had asked for such an exchange after Greece's defeat. The text names
        Turkish nationals of the Greek Orthodox religion and Greek nationals of the Muslim religion, so faith, not language,
        decides who must go. Article 3 reaches back to people who left after 18 October 1912, the first day of the First
        Balkan War. Property left behind is to be listed and valued, and the two states are to settle the balance.""",
            date=when(1923, 1), camera={"center": [16.0, 42.5], "zoom": 3.4},
            entities=[ent(*CONV, role="signed 30 January 1923"), ent("Fridtjof Nansen", "Q72292", role="architect of the exchange"),
                      ent("Eleftherios Venizelos", "Q205545", role="requested the exchange"),
                      ent(*GREECE, role="party", show=True), ent(*TURKEY, role="party", show=True),
                      ent("Lausanne", "Q807", role="conference city")])
    st.state("lausanne", active=True)
    st.state("ankara", active=True)
    st.state("athens", active=True)

    # 2
    st.step("already", "The Greeks who had already fled", "February-April 1923", """When the convention is signed, most of the
        Greeks of Aegean Turkey are already gone. After the capture of Smyrna in September 1922 over a million Orthodox subjects
        had left their homes, and about 900,000 reached Greece in the autumn of 1922, a third of them from Eastern Thrace by
        Nansen's count. The coast around Smyrna, Aivali, Bursa and Nicomedia stands half empty. The treaty therefore turns a
        flight that has already happened into law, and it bars the refugees from coming back.""",
            date=when(1923, 2, end=(1923, 4)), camera={"center": [27.5, 39.8], "zoom": 5.4},
            entities=[ent(*TURKEY, show=True), ent(*GREECE, show=True), ent("İzmir", "Q35997", role="Smyrna, taken September 1922"),
                      ent("Greco-Turkish War", "Q87138", role="preceded the exchange")])
    st.state("izmir", active=True)
    st.state("istanbul", active=True)
    st.state("ayvalik", active=True)
    st.state("emptied", active=True, state="disrupted", area=hull(IZMIR, AYVALIK, BURSA, IZMIT, km=45))
    st.state("edirne", active=True)

    # 3
    st.step("effect", "The exchange takes effect", "1 May 1923", """The compulsory exchange formally starts on 1 May 1923.
        What remains to be moved are the Greeks of central Anatolia, whether they speak Greek or Turkish, those of Pontus and
        those of the Kars region of the Caucasus. The Mixed Commission records about 190,000 Greeks moved under the formal
        scheme against roughly 355,000 Muslims from Greece, a count far smaller than the earlier flight. In Greece the whole
        sequence is remembered as the Asia Minor Catastrophe. Turkey and Greece both exempt some communities.""",
            date=when(1923, 5), camera={"center": [28.0, 39.5], "zoom": 4.6},
            entities=[ent(*CONV, role="in force from 1 May 1923"), ent(*GREECE, show=True), ent(*TURKEY, show=True)])
    st.state("emptied", state="disrupted")
    st.state("kayseri", active=True)
    st.state("trabzon", active=True)
    st.state("kars", active=True)

    # 4
    st.step("inland", "From inner Anatolia to the coast", "Summer 1923", """From Cappadocia and other inland districts, Greek- and
        Turkish-speaking Orthodox families are moved towards the western ports and then by ship to Greece. The sources name the
        origins and the destination but not the roads or the sailings, so the line on the map is a reconstruction through Konya,
        Afyon and Smyrna. Abandoned houses were often occupied or looted before any organised settlement, as the property left
        behind passed to the Turkish state.""",
            date=when(1923, 6, end=(1923, 9)), camera={"center": [29.0, 38.8], "zoom": 5.0},
            entities=[ent(*TURKEY, show=True), ent("İzmir", "Q35997", role="port of embarkation")])
    st.state("rinland", active=True, line=chain(INLAND))
    st.state("raegean", active=True, line=chain(IZMIR_PIRAEUS))
    st.state("piraeus", active=True)
    st.put("ortinland", start=list(KAYSERI), at=list(PIRAEUS), move="migrate", via=INLAND[1:] + IZMIR_PIRAEUS[1:-1])
    conj(st)

    # 5
    st.step("pontus", "Pontic Greeks leave the Black Sea", "Summer-autumn 1923", """The Greek Orthodox people of the Pontic coast, such as
        Trabzon and Samsun, are exchanged too. About 280,000 Pontic Greeks are counted among the arrivals in Greece.
        Their natural way out is the Black Sea, through the Bosporus, past Istanbul and down the Dardanelles into the Aegean.
        That itinerary is inferred from geography; the article names the regions of origin, not the ships or ports.""",
            date=when(1923, 7, end=(1923, 12)), camera={"center": [32.0, 40.2], "zoom": 4.4},
            entities=[ent(*TURKEY, show=True), ent(*GREECE, show=True), ent("Samsun", "Q160450", role="Pontic port"),
                      ent("Istanbul", "Q406", role="straits")])
    st.hide("ortinland")
    st.state("samsun", active=True)
    st.state("rpontus", active=True, line=chain(sea_chain(BLACK_SEA), sea_chain(BOSPORUS_AEGEAN)))
    st.put("ortpontus", start=list(TRABZON), at=list(PIRAEUS), move="sail", via=(BLACK_SEA[1:] + BOSPORUS_AEGEAN[:-1]))
    conj(st)

    # 6
    st.step("kars", "From the Kars region", "1923", """A smaller stream comes from the former Russian province of Kars in the
        south Caucasus, whose Orthodox population is likewise covered by the convention. Of the Greeks who reached Greece from
        outside Anatolia, some 50,000 are counted from the Caucasus. No source traces their journey here; the line to the Black
        Sea coast at Trabzon, where they would have taken ship, is conjectural.""",
            date=when(1923, 8, end=(1923, 12)), camera={"center": [40.0, 40.5], "zoom": 5.2},
            entities=[ent(*TURKEY, show=True)])
    st.hide("ortpontus")
    st.state("rkars", active=True, line=chain(KARS_LEG))
    st.put("ortkars", start=list(KARS), at=list(TRABZON), move="migrate", via=KARS_LEG[1:-1])
    conj(st)

    # 7
    st.step("macedonia", "Muslims leave Macedonia", "1923-1924", """The traffic runs the other way for the Muslims of Greece,
        who were almost untouched by the war and so left in 1923 and 1924. About 354,647 moved to Turkey after the agreement, most
        from northern Greece. Thessaloniki and Kavala are the best documented gathering points. The sea lane to Smyrna on the map is
        reconstructed; the sources do not give the ports or ships. Their houses and fields would shelter the farm families arriving
        from Anatolia.""",
            date=when(1923, 10, end=(1924, 12)), camera={"center": [25.0, 39.8], "zoom": 5.3},
            entities=[ent(*GREECE, show=True), ent(*TURKEY, show=True), ent("Thessaloniki", "Q17151", role="main port of Macedonia")])
    st.hide("ortkars")
    st.state("thess", active=True)
    st.state("kavala", active=True)
    st.state("rmac", active=True, line=chain(sea_chain(THESS_IZMIR)))
    st.put("musmac", start=list(THESS), at=list(IZMIR), move="sail", via=THESS_IZMIR[1:-1])
    conj(st)

    # 8
    st.step("crete", "Cretan and Epirote Muslims", "1923-1924", """The exchange also takes Cretan Muslims, one of whom later said
        that migrants were born in one place and grew old in another, strangers in both. In Epirus the Muslim Albanians of Chameria
        raised a hard question at Lausanne about who counted as Greek, Turkish or Albanian, because the convention sorted people by
        religion, not ethnicity. The Cretan sea route to Izmir is a conjecture, as is the Epirote point at Ioannina, used here only as the
        region's town.""",
            date=when(1923, 11, end=(1924, 12)), camera={"center": [24.0, 37.8], "zoom": 5.0},
            entities=[ent(*GREECE, show=True), ent(*TURKEY, show=True)])
    st.hide("musmac")
    st.state("heraklion", active=True)
    st.state("ioannina", active=True)
    st.state("rcrete", active=True, line=chain(sea_chain(CRETE_IZMIR)))
    st.put("muscrete", start=list(HERAKLION), at=list(IZMIR), move="sail", via=CRETE_IZMIR[1:-1])
    conj(st)

    # 9
    st.step("exempt", "Who was allowed to stay", "1923-1924", """The Muslims of Western Thrace were exempted, as were the Greeks of
        Constantinople and of the islands of Imbros and Tenedos. Yet Greeks who had fled Istanbul before the Turkish army entered
        were not allowed back. About 340,000 Greeks remained in Turkey, 220,000 of them in Istanbul in 1924. Turkish measures such
        as the 1932 law closing thirty trades to Greek citizens later pushed the figure lower.""",
            date=when(1924, 1), camera={"center": [27.0, 40.8], "zoom": 5.6},
            entities=[ent(*TURKEY, show=True), ent(*GREECE, show=True), ent("Istanbul", "Q406", role="Greeks allowed to stay")])
    st.hide("muscrete")
    st.state("komotini", active=True)
    st.state("exemptthrace", active=True, state="held", area=hull(KOMOTINI, (24.7, 41.3), (26.1, 41.4), (26.0, 41.0), km=25))

    # 10
    st.step("greece", "Settling a million newcomers in Greece", "1923-1924", """Greece, with just over five million people, has to take
        in 1,221,489 new citizens. When the Refugee Settlement Commission arrives it has no statistics on the number of refugees
        or on the available acres. The government has already placed 72,581 farming families provisionally, almost all in Macedonia,
        where the houses of the exchanged Muslims make settlement practicable. The shaded area is an approximation of that zone.""",
            date=when(1924, 3, end=(1925, 12)), camera={"center": [23.0, 39.5], "zoom": 5.4},
            entities=[ent(*GREECE, role="host state", show=True), ent("Thessaloniki", "Q17151", role="refugee city")])
    st.state("piraeus", active=True)
    st.state("macsettle", active=True, state="disrupted", area=hull(THESS, KAVALA, SERRES, FLORINA, km=30))

    # 11
    st.step("turkey", "Resettling Anatolia", "1924-1925", """In Turkey the Muslim newcomers find that many Greek homes have been looted or
        taken over by people displaced by the war before the state can seize them, so settling the exchange population is hard.
        Property left by the Greek elite exceeded that left by the Muslim farmers of Greece, and the two sides drew up claims for
        a mixed commission to balance. The towns of the west had been emptied of their Christians and now fill with Muslims.""",
            date=when(1924, 6, end=(1925, 12)), camera={"center": [29.5, 39.0], "zoom": 5.2},
            entities=[ent(*TURKEY, role="host state", show=True), ent("Ankara", "Q3640", role="seat of government")])
    st.state("emptied", state="recovered")

    # 12
    st.step("thess27", "Newcomers and neighbours in Thessaloniki", "1927", """Thessaloniki, then the Balkans' largest Jewish city, takes
        in many refugees, who compete with the Ladino-speaking Sephardic community for jobs and trade. Refugees tended to vote
        for Venizelos's Liberals while Jews and the remaining Muslims leaned to his opponents. In 1927 a group of refugee merchants
        founded the antisemitic National Union of Greece, which never became a major party. Many Jews turned to Zionism and
        emigrated to Palestine in the interwar years.""",
            date=when(1927, 1), camera={"center": [23.0, 40.6], "zoom": 6.5},
            entities=[ent(*GREECE, show=True), ent("Thessaloniki", "Q17151", role="city where tension grew")])

    # 13
    st.step("balance", "What the exchange left", "1927-1930", """By 1927 the non-Muslim share of Turkey's population had fallen from about
        20 percent in 1906 to 2.6 percent, and the Muslim minority of Greece outside Thrace was largely gone. Both states had
        achieved the religious homogeneity they sought, at the cost of about 1.2 million Orthodox and 400,000 Muslim lives
        uprooted. Estimates of Greek deaths in Anatolia from 1914 to 1923 range from 289,000 to 900,000, and scholars still
        argue about how to classify the exchange.""",
            date=when(1927, 6, end=(1930, 12)), camera={"center": [26.0, 39.8], "zoom": 4.6},
            entities=[ent(*GREECE, show=True), ent(*TURKEY, show=True)])

    features = [
        city("lausanne", LAUSANNE, "Lausanne", name="Lausanne", qid="Q807", kind="city"),
        city("ankara", ANKARA, "Ankara", name="Ankara", qid="Q3640", kind="city"),
        city("athens", ATHENS, "Athens", name="Athens", kind="city"),
        city("izmir", IZMIR, "Smyrna (Izmir)", name="İzmir", qid="Q35997", kind="port"),
        city("istanbul", ISTANBUL, "Istanbul", name="Istanbul", qid="Q406", kind="city"),
        city("ayvalik", AYVALIK, "Aivali (Ayvalık)", name="Ayvalık", kind="port"),
        city("edirne", EDIRNE, "Edirne", name="Edirne", kind="city"),
        city("kayseri", KAYSERI, "Cappadocia (Kayseri)", name="Kayseri", kind="city"),
        city("trabzon", TRABZON, "Trabzon", name="Trabzon", kind="port"),
        city("samsun", SAMSUN, "Samsun", name="Samsun", qid="Q160450", kind="port"),
        city("kars", KARS, "Kars", name="Kars", kind="city"),
        city("piraeus", PIRAEUS, "Piraeus", name="Piraeus", kind="port"),
        city("thess", THESS, "Thessaloniki", name="Thessaloniki", qid="Q17151", kind="port"),
        city("kavala", KAVALA, "Kavala", name="Kavala", kind="port"),
        city("heraklion", HERAKLION, "Heraklion", name="Heraklion", kind="port"),
        city("ioannina", IOANNINA, "Ioannina (Epirus)", name="Ioannina", kind="city"),
        city("komotini", KOMOTINI, "Komotini (Western Thrace)", name="Komotini", kind="city"),
        march("rinland", "Inland Greeks to Smyrna (conjectural)", chain(INLAND), route_kind="migration"),
        march("raegean", "Smyrna to Piraeus (conjectural)", sea_chain(IZMIR_PIRAEUS), route_kind="migration"),
        march("rpontus", "Pontic Greeks by sea (conjectural)", sea_chain(BLACK_SEA + BOSPORUS_AEGEAN[1:]), route_kind="migration"),
        march("rkars", "Kars to the Black Sea (conjectural)", chain(KARS_LEG), route_kind="migration"),
        march("rmac", "Macedonian Muslims to Smyrna (conjectural)", sea_chain(THESS_IZMIR), route_kind="migration"),
        march("rcrete", "Cretan Muslims to Smyrna (conjectural)", sea_chain(CRETE_IZMIR), route_kind="migration"),
        region("emptied", "affected", "Aegean Turkey emptied of Greeks by 1922", hull(IZMIR, AYVALIK, BURSA, IZMIT, km=45), side="ort"),
        region("exemptthrace", "extent", "Western Thrace, exempted", hull(KOMOTINI, (24.7, 41.3), (26.1, 41.4), (26.0, 41.0), km=25), side="mus"),
        region("macsettle", "affected", "Macedonia: first refugee settlement", hull(THESS, KAVALA, SERRES, FLORINA, km=30), side="ort"),
    ]
    return st.doc(
        schema=3, slug="population-exchange-between-greece-and-turkey", kind="migration",
        entity={"name": "Population exchange between Greece and Turkey", "wikidata": "Q131017"},
        title="Population exchange between Greece and Turkey, 1923-1930", date_label="1923-1930", year=1923,
        period={"start": {"year": 1923, "month": 1}, "end": {"year": 1930, "month": 12}},
        camera={"center": [27.0, 39.5], "zoom": 4.6},
        intro="""On 30 January 1923 the governments of Greece and Turkey, meeting at Lausanne after the Greco-Turkish War, agreed to a compulsory exchange of populations, defined by religion. About 1.2 million Greek Orthodox Christians from Asia Minor, Eastern Thrace, Pontus and the Caucasus and some 355,000 to 400,000 Muslims from Greece were made refugees. Most of the Greeks had in fact fled before the convention took effect on 1 May 1923, while most of the Muslims left in 1923 and 1924. Nansen of the League of Nations designed it. This story follows who moved from where to where, who was exempted, and how the two countries absorbed the newcomers.""",
        outcome="Greece took in 1,221,489 Orthodox refugees and Turkey about 355,000 Muslims; both states became far more religiously uniform, and Turkey's non-Muslim share fell to 2.6 percent by 1927.",
        uncertainty="""Every route here is conjectural: the sources name origins and destinations (Kayseri, Trabzon, Kars, Thessaloniki, Crete) but not itineraries or ports, so the inland, Black Sea, Kars, Macedonian and Cretan lines are reconstructions. The three shaded areas (Aegean Turkey, Western Thrace, Macedonian settlement) are hulls around named towns, not boundaries. Numbers differ by source: the Mixed Commission counts about 190,000 Greeks under the formal exchange, others 1.2 to 1.3 million arrivals in total, and Muslim figures run from 354,647 to 400,000. Estimates of Greek deaths range from 289,000 to 900,000.""",
        legend=[{"swatch": "#1d4ed8", "label": "Orthodox Christians' routes (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Muslims' routes (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Area affected", "style": "fill"}],
        sources=[{"title": "Population exchange between Greece and Turkey - Wikipedia", "url": "https://en.wikipedia.org/wiki/Population_exchange_between_Greece_and_Turkey", "kind": "web"},
                 {"title": "Convention Concerning the Exchange of Greek and Turkish Populations - Wikipedia", "url": "https://en.wikipedia.org/wiki/Convention_Concerning_the_Exchange_of_Greek_and_Turkish_Populations", "kind": "web"}],
        sides=[{"id": "ort", "name": "Greek Orthodox of Turkey", "color": "#1d4ed8"},
               {"id": "mus", "name": "Muslims of Greece", "color": "#b91c1c"}],
        units=[{"id": "ortinland", "side": "ort", "kind": "group", "label": "Inland Orthodox families"},
               {"id": "ortpontus", "side": "ort", "kind": "group", "label": "Pontic Greeks"},
               {"id": "ortkars", "side": "ort", "kind": "group", "label": "Greeks of Kars"},
               {"id": "musmac", "side": "mus", "kind": "group", "label": "Muslims of Macedonia"},
               {"id": "muscrete", "side": "mus", "kind": "group", "label": "Cretan Muslims"}],
        features=features,
    )
