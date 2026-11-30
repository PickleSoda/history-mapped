"""Population exchange between Greece and Turkey, 1923-1930 - map story builder (schema 3, migration).
Sources: Wikipedia "Population exchange between Greece and Turkey" and "Convention Concerning the Exchange of
Greek and Turkish Populations", read through `brief` and `research`.
Anchors: city points from OSM/P625 (via `places`) or the brief's P625. Reconstructed: every route (the sources
name origins and destinations, not itineraries) and every area hull."""
from pipeline.map_stories.geo import merge_rings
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
MAC_WEST = (21.75, 40.75)  # inland west Macedonia, keeps the hull south of the border
AEGEAN_NW = (26.9, 39.3)  # just inland of Ayvalik, keeps the hull off Lesbos
THESPROTIA = (20.26361, 39.50028)  # Igoumenitsa, capital of Thesprotia (P625)
KOMOTINI = (25.404, 41.118)
# Western Thrace (Greek side): Nestos to Evros, south of the Rhodope border. Sector hulls on Greek villages (OSM),
# small margins, so the shading stays east of the Nestos, west of the Evros (tested on OSM river lines) and out of
# Bulgaria (Veykata, Makaza, Ivaylovgrad) and Turkey (Karaagac); the Evros strip follows the river's bend at Didymoteicho.
WTHRACE = merge_rings(
    hull((24.86, 40.93), (24.84, 41.04), (24.85, 41.10), (24.80, 41.17), (24.873, 41.192), (24.952, 41.229),
         (24.973, 41.276), (25.065, 41.123), (25.071, 41.033), (24.952, 40.982), km=2.5),  # Xanthi, east of the Nestos
    hull((25.071, 41.033), (25.065, 41.123), (25.185, 41.128), KOMOTINI, (25.442, 41.177), (25.637, 41.164),
         (25.695, 41.024), (25.519, 40.907), (25.135, 40.96), km=3),  # Komotini plain, below Veykata and Makaza
    hull((25.684, 41.253), (25.854, 41.234), (26.131, 41.247), (26.25, 41.18), (26.16, 40.89), (25.878, 40.846),
         (25.695, 41.024), (25.637, 41.164), km=2.5),  # Organi, Kechros, Sidiro to Alexandroupoli and Feres
    hull((26.25, 41.18), (26.295, 41.20), (26.28, 41.28), (26.235, 41.43), km=1),  # Soufli, west of the river
    hull((26.28, 41.28), (26.40, 41.30), (26.495, 41.355), (26.235, 41.43), km=1.5),  # Didymoteicho, north of the bend
    hull((26.235, 41.43), (26.495, 41.355), (26.55, 41.40), (26.52, 41.50), (26.50, 41.56), (26.44, 41.64),
         (26.25, 41.68), (26.235, 41.58), km=1.5),  # the strip to Orestiada and Kastanies
)
HERAKLION = (25.133, 35.339)
ATHENS = (23.735, 37.976)
PIRAEUS = (23.647, 37.943)

GREECE = ("Kingdom of Greece", "Q209065")
GREECE2 = ("Second Hellenic Republic", "Q265824")
TURKEY = ("Turkey", "Q43")
ANKARA_GOV = ("Ankara government", "Q2949827")
CONV = ("Convention Concerning the Exchange of Greek and Turkish Populations", "Q5166224")

BLACK_SEA = [TRABZON, (38.0, 41.3), SAMSUN, (35.3, 42.15), (32.5, 42.1), (30.0, 41.5), (29.15, 41.25)]
BOSPORUS_AEGEAN = [(29.15, 41.25), ISTANBUL, (27.9, 40.75), (27.3, 40.5), (26.7, 40.37), (26.545, 40.26), (26.39, 40.145),
                   (26.29, 40.09), (26.19, 40.03), (25.0, 39.5), (24.6, 38.5), (24.1, 37.6), PIRAEUS]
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
        decides who must go. Article 3 reaches back to people who had left since 18 October 1912, the date the First
        Balkan War was declared. Property left behind is to be listed and valued, and the two states are to settle the balance.""",
            date=when(1923, 1), camera={"center": [16.0, 42.5], "zoom": 3.4},
            entities=[ent(*CONV, role="signed 30 January 1923"), ent("Fridtjof Nansen", "Q72292", role="architect of the exchange"),
                      ent("Eleftherios Venizelos", "Q205545", role="requested the exchange"),
                      ent(*GREECE, role="party", show=True), ent(*ANKARA_GOV, role="party", show=True),
                      ent("Lausanne", "Q807", role="conference city")])
    st.state("lausanne", active=True)
    st.state("ankara", active=True)
    st.state("athens", active=True)

    # 2
    st.step("already", "The Greeks who had already fled", "February-April 1923", """When the convention is signed, most of the
        Greeks of Aegean Turkey are already gone. By the time Mustafa Kemal's forces took Smyrna in September 1922 over a million
        Greek Orthodox Ottoman subjects had fled their homes in Turkey. By some calculations about 900,000 Greeks reached Greece
        in the autumn of 1922; Nansen counted a third of them from Eastern Thrace and two thirds from Asia Minor. The Orthodox
        of Ionia, such as Smyrna and Aivali, of Bursa and of Nicomedia are among those the convention covers. Article 3 counts
        those who have already left as exchanged. Most surviving Greeks of Turkey have by now fled recent genocidal massacres,
        and the new Turkish state sees the exchange as a way to formalize and make permanent their flight.""",
            date=when(1923, 2, end=(1923, 4)), camera={"center": [27.5, 39.8], "zoom": 5.4},
            entities=[ent(*ANKARA_GOV, show=True), ent(*GREECE, show=True), ent("İzmir", "Q35997", role="Smyrna, taken September 1922"),
                      ent("Greco-Turkish War", "Q87138", role="preceded the exchange")])
    st.state("izmir", active=True)
    st.state("istanbul", active=True)
    st.state("ayvalik", active=True)
    st.state("emptied", active=True, state="disrupted", area=hull(IZMIR, AEGEAN_NW, BURSA, IZMIT, km=20))
    st.state("edirne", active=True)

    # 3
    st.step("effect", "The exchange is due to begin", "1 May 1923", """Under Article 1 the compulsory exchange is to begin on
        1 May 1923. What remains to be moved are the Greeks of central Anatolia, whether they speak Greek or Turkish, those of
        Pontus and those of the Kars region of the Caucasus. The Mixed Commission records about 190,000 Greeks moved under the
        formal scheme against roughly 355,000 Muslims from Greece, a count far smaller than the earlier flight. In Greece the
        exchange is counted among the events called the Asia Minor Catastrophe. Article 2 exempts the Greeks of Constantinople
        and the Muslims of Western Thrace.""",
            date=when(1923, 5), camera={"center": [28.0, 39.5], "zoom": 4.6},
            entities=[ent(*CONV, role="exchange to begin 1 May 1923"), ent(*GREECE, show=True), ent(*ANKARA_GOV, show=True)])
    st.state("emptied", state="disrupted")
    st.state("kayseri", active=True)
    st.state("trabzon", active=True)
    st.state("kars", active=True)

    # 4
    st.step("inland", "From inner Anatolia to Greece", "1923", """From Cappadocia and other inland districts, the Greek- and
        Turkish-speaking Orthodox are removed from Turkey to Greece. Property the Greeks abandoned in Turkey was often looted
        by arriving immigrants, and many homes were occupied by people displaced by the war before the government could seize
        them; all possessions left in Turkey belonged to the Turkish state.""",
            date=when(1923, 6, end=(1923, 9)), camera={"center": [29.0, 38.8], "zoom": 5.0},
            entities=[ent(*ANKARA_GOV, show=True), ent("İzmir", "Q35997", role="port on the reconstructed route")])
    st.state("rinland", active=True, line=chain(INLAND))
    st.state("raegean", active=True, line=chain(IZMIR_PIRAEUS))
    st.state("piraeus", active=True)
    st.put("ortinland", start=list(KAYSERI), at=list(PIRAEUS), move="migrate", via=INLAND[1:] + IZMIR_PIRAEUS[1:-1])
    conj(st)

    # 5
    st.step("pontus", "Pontic Greeks leave the Black Sea", "1923", """The Greek Orthodox people of the Pontus region, such as
        Trabzon and Samsun, are exchanged too. One tally of arrivals in Greece from the exchange, 1,310,000 in all, counts
        about 280,000 Pontic Greeks. Many Pontic Greeks who had historically converted to Islam and adopted the Turkish language and
        national identity are simply classed as Turks for the purposes of the convention.""",
            date=when(1923, 7, end=(1923, 12)), camera={"center": [32.0, 40.2], "zoom": 4.4},
            entities=[ent(*ANKARA_GOV, show=True), ent(*GREECE, show=True), ent("Samsun", "Q160450", role="Pontic port"),
                      ent("Istanbul", "Q406", role="on the reconstructed sea route")])
    st.hide("ortinland")
    st.state("samsun", active=True)
    st.state("rpontus", active=True, line=chain(sea_chain(BLACK_SEA), sea_chain(BOSPORUS_AEGEAN)))
    st.put("ortpontus", start=list(TRABZON), at=list(PIRAEUS), move="sail", via=(BLACK_SEA[1:] + BOSPORUS_AEGEAN[:-1]))
    conj(st)

    # 6
    st.step("kars", "From the Kars region", "1923", """Another stream comes from the former Russian Caucasus province of Kars,
        whose Greek Orthodox population is likewise expelled or formally denaturalized under the convention. The Kars region
        is one of the three areas, with central Anatolia and Pontus, whose remaining Greeks the formal exchange involved.""",
            date=when(1923, 8, end=(1923, 12)), camera={"center": [40.0, 40.5], "zoom": 5.2},
            entities=[ent(*ANKARA_GOV, show=True)])
    st.hide("ortpontus")
    st.state("rkars", active=True, line=chain(KARS_LEG))
    st.put("ortkars", start=list(KARS), at=list(TRABZON), move="migrate", via=KARS_LEG[1:-1])
    conj(st)

    # 7
    st.step("macedonia", "Muslims leave Macedonia", "1923-1924", """The traffic runs the other way for the Muslims of Greece,
        who were almost untouched by the recent war and so mostly left in 1923 and 1924, after the agreement. About 354,647
        moved to Turkey, particularly from the north of the country. The Greek authorities decided to deport thousands of
        Muslims from Thesprotia, Larissa, Langadas, Drama, Edessa, Serres, Florina, Kilkis, Kavala and Thessaloniki. Their
        houses and fields would shelter the farm families arriving from Turkey.""",
            date=when(1923, 10, end=(1924, 12)), camera={"center": [25.0, 39.8], "zoom": 5.3},
            entities=[ent(*GREECE, show=True), ent(*TURKEY, show=True), ent("Thessaloniki", "Q17151", role="Muslims deported from here")])
    st.hide("ortkars")
    st.state("thess", active=True)
    st.state("kavala", active=True)
    st.state("rmac", active=True, line=chain(sea_chain(THESS_IZMIR)))
    st.put("musmac", start=list(THESS), at=list(IZMIR), move="sail", via=THESS_IZMIR[1:-1])
    conj(st)

    # 8
    st.step("crete", "Cretan and Epirote Muslims", "1923-1924", """The exchange also takes the Greek- and Turkish-speaking Muslims
        of Crete, who move principally to the Anatolian coast, but also to Syria, Lebanon and Egypt; Greeks from Asia Minor,
        principally Smyrna, arrive in Crete. Ayse Lahur Kirtunc, a Cretan Muslim expelled to Turkey, later spoke of birth in
        one place, growing old in another, and feeling a stranger in both. Many Muslims of Greece were not Turkish in ethnicity,
        notably the ethnic Albanians of the Chameria region of Epirus. At Lausanne the question of exactly who was Greek,
        Turkish or Albanian was routinely brought up; Greek and Albanian representatives found the Albanians distinguishable
        from the Turks, yet Ankara still expected a thousand "Turkish-speakers" from Chameria to settle in Turkey.""",
            date=when(1923, 11, end=(1924, 12)), camera={"center": [24.0, 37.8], "zoom": 5.0},
            entities=[ent(*GREECE, show=True), ent(*TURKEY, show=True)])
    st.hide("musmac")
    st.state("heraklion", active=True)
    st.state("thesprotia", active=True)
    st.state("rcrete", active=True, line=chain(sea_chain(CRETE_IZMIR)))
    st.put("muscrete", start=list(HERAKLION), at=list(IZMIR), move="sail", via=CRETE_IZMIR[1:-1])
    conj(st)

    # 9
    st.step("exempt", "Who was allowed to stay", "1923-1924", """The Turks and other Muslims of Western Thrace were exempted, as were
        the Greeks of Constantinople and of the islands of Imbros and Tenedos. Yet Greeks who had fled Istanbul before the
        Turkish army entered were not allowed back by Turkey. One count puts the Greeks who remained in Turkey at about 340,000,
        220,000 of them in Istanbul in 1924; another gives the Greek minority as 200,000 strong in 1924. Turkish measures such as
        the 1932 law barring Greek citizens from thirty trades and professions correlated with a reduction in the Greek
        population of Istanbul, Imbros and Tenedos.""",
            date=when(1924, 1), camera={"center": [27.0, 40.8], "zoom": 5.6},
            entities=[ent(*TURKEY, show=True), ent(*GREECE, show=True), ent("Istanbul", "Q406", role="Greeks allowed to stay")])
    st.hide("muscrete")
    st.state("komotini", active=True)
    st.state("exemptthrace", active=True, state="held", area=WTHRACE)

    # 10
    st.step("greece", "Settling a million newcomers in Greece", "1923-1924", """Greece, with just over five million people, has to take
        in 1,221,489 new citizens. When the Refugee Settlement Commission arrives it has no statistics on the number of refugees
        or on the available acres. The government has already placed 72,581 farming families provisionally, almost all in Macedonia,
        where the houses abandoned by the exchanged Muslims and the fertility of the land make settlement practicable. The 1928
        census would count refugees as 45 percent of the population of Macedonia and 20 percent of that of Greece.""",
            date=when(1924, 3, end=(1925, 12)), camera={"center": [23.0, 39.5], "zoom": 5.4},
            entities=[ent(*GREECE2, role="host state", show=True), ent("Thessaloniki", "Q17151", role="refugee city")])
    st.state("piraeus", active=True)
    st.state("macsettle", active=True, state="disrupted", area=hull(THESS, KAVALA, SERRES, MAC_WEST, km=15))

    # 11
    st.step("turkey", "Resettling Anatolia", "1924-1925", """In Turkey settling the newcomers is hard, because Greek property had often been looted
        by arriving immigrants and many homes occupied by people displaced by the war before the government could seize them.
        The possessions the Greek economic elite left in Anatolia exceeded those of the Muslim farmers of Greece; under the
        agreement the two states were to value what each side left and the country with a surplus was to pay the difference.
        By 1927 Turkish officials had settled 32,315 people from Greece in the province of Bursa alone.""",
            date=when(1924, 6, end=(1925, 12)), camera={"center": [29.5, 39.0], "zoom": 5.2},
            entities=[ent(*TURKEY, role="host state", show=True), ent("Ankara", "Q3640", role="seat of government")])
    st.state("emptied", state="recovered")

    # 12
    st.step("thess27", "Newcomers and neighbours in Thessaloniki", "1927", """Thessaloniki, then the Balkans' largest Jewish city, takes
        in many refugees, who compete with the Ladino-speaking Sephardic community for jobs and trade. Refugees tended to vote
        for Venizelos's Liberals, so the Jews and the remaining Muslims of Thrace and Macedonia tended to vote for the
        anti-Venizelist parties. In 1927 a group of refugee merchants in Thessaloniki founded the republican and antisemitic
        National Union of Greece to press for the removal of the Jews from the city; it never became a major party. Owing to
        rising antisemitism, many Jews of Thessaloniki became Zionists and emigrated to Mandatory Palestine in the interwar years.""",
            date=when(1927, 1), camera={"center": [23.0, 40.6], "zoom": 6.5},
            entities=[ent(*GREECE2, show=True), ent("Thessaloniki", "Q17151", role="city where tension grew")])

    # 13
    st.step("balance", "What the exchange left", "1927-1930", """By one count the non-Muslim share of the population of present-day Turkey
        fell from nearly 20 percent in 1906 to 2.6 percent in 1927; another puts the Christian share at 20 to 25 percent in 1914
        and 3 to 5.5 percent in 1927. The exchange had taken most of the native Muslim population of Greece, outside exempted
        Western Thrace. If its aim was religious homogeneity, both Turkey and Greece achieved it, uprooting about 1.2 million
        Orthodox Christians and 355,000 to 400,000 Muslims. The most common estimates of Ottoman Greeks killed from 1914 to 1923
        run from 300,000 to 900,000; academic estimates for the whole of Anatolia from 1914 to 1922 run from 289,000 to
        750,000. Some scholars call the exchange a legalized form of mutual ethnic cleansing; others defend it as having
        prevented another potential genocide of Greek Orthodox Christians in Turkey.""",
            date=when(1927, 6, end=(1930, 12)), camera={"center": [26.0, 39.8], "zoom": 4.6},
            entities=[ent(*GREECE2, show=True), ent(*TURKEY, show=True)])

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
        city("thesprotia", THESPROTIA, "Igoumenitsa (Thesprotia, Epirus)", name="Igoumenitsa", qid="Q213874", kind="city"),
        city("komotini", KOMOTINI, "Komotini (Western Thrace)", name="Komotini", kind="city"),
        march("rinland", "Inland Greeks to Smyrna (conjectural)", chain(INLAND), route_kind="migration"),
        march("raegean", "Smyrna to Piraeus (conjectural)", sea_chain(IZMIR_PIRAEUS), route_kind="migration"),
        march("rpontus", "Pontic Greeks by sea (conjectural)", sea_chain(BLACK_SEA + BOSPORUS_AEGEAN[1:]), route_kind="migration"),
        march("rkars", "Kars to the Black Sea (conjectural)", chain(KARS_LEG), route_kind="migration"),
        march("rmac", "Macedonian Muslims to Smyrna (conjectural)", sea_chain(THESS_IZMIR), route_kind="migration"),
        march("rcrete", "Cretan Muslims to Smyrna (conjectural)", sea_chain(CRETE_IZMIR), route_kind="migration"),
        region("emptied", "affected", "Aegean Turkey: most Greeks fled by 1923", hull(IZMIR, AEGEAN_NW, BURSA, IZMIT, km=20), side="ort"),
        region("exemptthrace", "extent", "Western Thrace, exempted", WTHRACE, side="mus"),
        region("macsettle", "affected", "Macedonia: first refugee settlement", hull(THESS, KAVALA, SERRES, MAC_WEST, km=15), side="ort"),
    ]
    return st.doc(
        schema=3, slug="population-exchange-between-greece-and-turkey", kind="migration",
        entity={"name": "Population exchange between Greece and Turkey", "wikidata": "Q131017"},
        title="Population exchange between Greece and Turkey, 1923-1930", date_label="1923-1930", year=1923,
        period={"start": {"year": 1923, "month": 1}, "end": {"year": 1930, "month": 12}},
        camera={"center": [27.0, 39.5], "zoom": 4.6},
        intro="""On 30 January 1923 the governments of Greece and Turkey, meeting at Lausanne after the Greco-Turkish War, agreed to a compulsory exchange of populations, defined by religion. About 1.2 million Greek Orthodox Christians from Asia Minor, Eastern Thrace, Pontus and the Caucasus and some 355,000 to 400,000 Muslims from Greece were displaced, most of them forcibly made refugees. Most of the Greeks covered had already been ethnically cleansed from Turkey by late 1922, before the agreement, while most of the Muslims left in 1923 and 1924, after it. Fridtjof Nansen of the League of Nations was the architect of the exchange. This story follows who moved from where to where, who was exempted, and how the two countries absorbed the newcomers.""",
        outcome="Greece took in 1,221,489 new citizens from Turkey and Turkey 355,000 to 400,000 Muslims from Greece; both states became far more religiously uniform, and by one count the non-Muslim share of Turkey's population fell to 2.6 percent by 1927.",
        uncertainty="""Routes are reconstructions: Kayseri, Piraeus, Smyrna and the other end points stand in for named regions, no itineraries or ports are given, and the Pontic line via the Bosporus and Dardanelles is inferred from geography. Areas are approximations around named towns; Igoumenitsa marks Chameria. Figures differ. The Mixed Commission counts about 190,000 Greeks under the formal exchange; Greece absorbed 1,221,489 new citizens, or 1,221,849 refugees by the 1928 census; an unattributed tally gives 1,310,000 arrivals, 280,000 of them Pontic, plus 50,000 Greeks from the Caucasus. Muslims: c. 354,647, 355,000 (Mixed Commission) or 400,000. Greeks left in 1924: 220,000 in Istanbul, or a 200,000-strong minority. Turkey in 1927: 2.6 percent non-Muslim, or 3 to 5.5 percent Christian. Article 1 set the exchange to begin on 1 May 1923, but Article 19 tied entry into effect to the peace treaty; ratification came on 23 and 25 August 1923. Ottoman Greeks killed 1914-1923: commonly 300,000 to 900,000; for Anatolia 1914-1922, 289,000 to 750,000, the top one Adam Jones's. The legal criterion was religion, but one reading holds the exchange was based on ethnic identity, religion serving as a "safe criterion". Norman Naimark called the treaty the last part of an ethnic cleansing campaign, and Dinah Shelton wrote that it completed the forcible transfer of the Greeks; others defend the exchange as having prevented another potential genocide.""",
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
