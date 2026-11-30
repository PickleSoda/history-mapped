"""Partition of India, 1947-2000 — map story builder (schema 3, migration).
Sources: the Wikipedia articles "Partition of India", "Radcliffe Line" and "Direct Action Day", read through `brief` and `research`.
Anchors: cities from their OSM/Wikidata points (places tool). Reconstructed (conjectural): every refugee route, the
drawn Radcliffe Line (a coarse generalisation, not the surveyed boundary), and every shaded region of violence or settlement."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

LAHORE = (74.314, 31.566)
AMRITSAR = (74.877, 31.627)
DELHI = (77.22, 28.63)
KOLKATA = (88.364, 22.573)
DHAKA = (90.389, 23.764)
RAWALPINDI = (73.054, 33.592)
KARACHI = (67.021, 24.855)
PANIPAT = (76.977, 29.391)
JAMMU = (74.858, 32.719)
MULTAN = (71.472, 30.198)
AMBALA = (76.77, 30.384)
KURUKSHETRA = (76.848, 29.969)
AJMER = (74.639, 26.469)
MUMBAI = (72.87, 19.055)
HYDERABAD = (68.361, 25.408)
KHULNA = (89.564, 22.817)
MIRPUR = (73.748, 33.149)
SIALKOT = (74.542, 32.494)
LUDHIANA = (75.85, 30.9)
JESSORE = (89.2, 23.17)
MALDA = (88.14, 25.0)
COMILLA = (91.18, 23.46)
SUKKUR = (68.86, 27.7)
RAJOURI = (74.3, 33.38)
JODHPUR = (73.02, 26.29)
KINGSWAY = (77.2, 28.69)

# coarse generalisations of the Radcliffe Line (conjectural)
LINE_PUNJAB = [(75.40, 32.38), (75.22, 32.15), (74.98, 32.02), (74.78, 31.80), (74.577, 31.59), (74.55, 31.2), (74.5, 30.95), (73.95, 30.35), (73.88, 30.0)]
LINE_BENGAL = [(88.35, 26.45), (88.4, 25.5), (88.2, 24.8), (88.5, 24.0), (88.85, 23.1), (88.95, 22.4), (89.05, 21.9)]
SEA_SINDH = [KARACHI, (66.8, 24.2), (68.6, 22.1), (69.2, 21.4), (70.2, 20.5), (71.2, 20.2), (72.4, 19.6), MUMBAI]

IND = ("Dominion of India", "Q1775277")
PAK = ("Dominion of Pakistan", "Q2006542")
RAJ = ("British Raj", "Q129286")
INC = ("Indian National Congress", "Q10225")
ML = ("All-India Muslim League", "Q223898")


def build() -> dict:
    st = Story()

    st.step("plan", "The 3 June Plan", "June 1947", """The Cabinet Mission had failed in 1946. On the Muslim League's Direct Action Day, 16 August 1946, returning Muslim celebrants attacked Hindus in Calcutta, and Hindus struck back the next day; by official accounts about 4,000 Hindus and Muslims died in three days. Violence spread to Bihar and Garhmukteshwar, where Hindus attacked Muslims, and to Noakhali and Rawalpindi, where Muslims attacked Hindus and Sikhs. On 3 June 1947 Lord Mountbatten announced that independence would come on 14 August and set out the plan: the Punjab and Bengal assemblies would vote on dividing their provinces, Sind, Baluchistan, the North-West Frontier Province and Sylhet would decide by vote or referendum, and a boundary commission would draw the lines. Indian political leaders had accepted the plan on 2 June.""",
            date=when(1947, 6), camera={"center": [79.0, 27.0], "zoom": 4.0},
            entities=[ent(*RAJ, role="outgoing colonial state", show=True), ent(*INC, role="accepted the plan"), ent(*ML, role="demanded Pakistan"),
                      ent("Lord Mountbatten", "Q157068", role="Viceroy; announced the plan"), ent("Muhammad Ali Jinnah", "Q160554", role="Muslim League leader"),
                      ent("Jawaharlal Nehru", "Q1047", role="Congress leader"), ent("Direct Action Day", "Q2096814", role="1946 violence in Calcutta")])
    for f in ("delhi", "karachi", "kolkata", "dir-action"):
        st.state(f, active=True)

    st.step("commissions", "The boundary commissions", "July 1947", """The Indian Independence Act, passed by the British Parliament on 18 July 1947, set out the arrangements for partition and ended British suzerainty over the princely states, which could accede to either dominion or stay outside both. For Punjab and Bengal, a boundary commission was formed in each, with two Muslim and two non-Muslim judges and Sir Cyril Radcliffe as common chairman. The judges divided two against two on the major questions, which left Radcliffe to decide. In Punjab the main disputed areas lay in the Bari and Bist doabs; in the Bari doab, Gurdaspur, Amritsar, Lahore and Montgomery districts were all disputed. Provisional governments for East and West Punjab were set up on a notional split by district majority.""",
            date=when(1947, 7), camera={"center": [82.0, 27.5], "zoom": 4.4},
            entities=[ent("Indian Independence Act 1947", "Q1661579", role="legal basis"), ent("Cyril Radcliffe", "Q472691", role="chairman of both commissions"),
                      ent(*RAJ, show=True)])
    st.state("punjab-div", active=True)
    st.state("bengal-div", active=True)
    for f in ("lahore", "amritsar"):
        st.state(f, active=True)

    st.step("independence", "Two dominions", "14–15 August 1947", """Pakistan came into being on 14 August 1947, with Muhammad Ali Jinnah sworn in as Governor-General at Karachi. India followed on 15 August, with ceremonies in New Delhi and Jawaharlal Nehru as prime minister. Pakistan took two non-contiguous parts, East and West, with India lying between them. Mountbatten stayed in Delhi as India's first Governor-General until June 1948, and Gandhi remained in Bengal to work with refugees. The boundary award itself was not yet public, so many people in Punjab and Bengal did not know on which side of the line their districts would fall.""",
            date=when(1947, 8, end=(1947, 8)), camera={"center": [79.0, 27.0], "zoom": 4.0},
            entities=[ent(*IND, role="independent 15 August", show=True), ent(*PAK, role="independent 14 August", show=True),
                      ent("Mohandas Karamchand Gandhi", "Q1001", role="in Bengal with refugees")])
    st.state("punjab-div", active=False)
    st.state("bengal-div", active=False)

    st.step("award", "The Radcliffe Line", "August 1947", """The line was made public on 17 August, two days after independence. In Punjab the west went to Pakistan and the east to India. Gurdaspur, with a slender Muslim majority, was split along the Ravi: Shakargarh tehsil went to Pakistan and the three eastern tehsils to India. Pakistanis allege that Mountbatten manipulated that award, and Indian historians now accept that he probably influenced the Ferozepur award. In Bengal, Muslim-majority Murshidabad and Malda went to India, and Hindu-majority Khulna and the Buddhist-majority Chittagong Hill Tracts to Pakistan. Its publication was accompanied by even worse violence; Talbot and Singh call the partition massacres unprecedented in scale and brutality. The line is drawn here only as a coarse generalisation.""",
            date=when(1947, 8), camera={"center": [82.0, 27.0], "zoom": 4.4},
            entities=[ent("Radcliffe Line", "Q1419358", role="the boundary", show=False), ent(*IND, show=True), ent(*PAK, show=True)])
    st.state("line-punjab", active=True, line=chain(LINE_PUNJAB))
    st.state("line-bengal", active=True, line=chain(LINE_BENGAL))

    st.step("punjab", "Flight across Punjab", "August–December 1947", """Massive violence struck both sides of the new border; in Punjab alone the exchange of populations was organised because of it. About 12 million people crossed the province: around 6.5 million Muslims into West Punjab and 4.7 million Hindus and Sikhs into East Punjab. Virtually no Muslim remained in East Punjab apart from Malerkotla and Nuh, and virtually no Hindu or Sikh in West Punjab apart from Rahim Yar Khan and Bahawalpur. Deaths are disputed: Mountbatten and his partisans claimed 200,000; Sir Francis Mudie, governor of West Punjab, estimated that 500,000 Muslims died trying to enter his province, and the British High Commissioner in Karachi gave 800,000 in all. Nehru wrote on 22 August that twice as many Muslims had been killed in East Punjab as Hindus and Sikhs in West Punjab.""",
            date=when(1947, 8, end=(1947, 12)), camera={"center": [75.0, 31.0], "zoom": 5.8},
            entities=[ent(*IND, show=True), ent(*PAK, show=True)])
    for f in ("lahore", "amritsar", "r-hs"):
        st.state(f, active=True)
    st.state("r-hs", line=chain([RAWALPINDI, SIALKOT, LAHORE, AMRITSAR]))
    st.state("r-mus", active=True, line=chain([AMBALA, LUDHIANA, AMRITSAR, LAHORE]))
    st.state("punjab-aff", active=True, state="disrupted")
    st.put("hs-punjab", start=list(RAWALPINDI), at=list(AMRITSAR), move="migrate", via=[SIALKOT, LAHORE])
    conj(st)
    st.put("mus-punjab", start=list(AMBALA), at=list(LAHORE), move="migrate", via=[LUDHIANA, AMRITSAR])
    conj(st)
    st.note((75.88, 30.75), "Malerkotla: Muslims remained", "label")

    st.step("bengal", "Bengal: a slower movement", "August 1947 – 1948", """In Bengal, East Bengal went to Pakistan and West Bengal to India. Hindus in the districts awarded to Pakistan were attacked, and this persecution drove hundreds of thousands to India; Calcutta took in a mass of Hindu refugees, who occupied some homes left by Muslims departing for East Pakistan. Migration across Bengal at partition is estimated at 3.3 million: 2.6 million Hindus to India and 0.7 million Muslims to East Pakistan. The movement came in waves rather than at once: refugees from East Pakistan in India passed 6 million by 1973, and crude estimates give 1.5 million Muslims moving from West Bengal and Bihar to East Bengal in the two decades after partition.""",
            date=when(1947, 8, end=(1948, 12)), camera={"center": [89.2, 23.6], "zoom": 6.0},
            entities=[ent("West Bengal", "Q1356", role="Indian side", show=True), ent("East Bengal", "Q2347909", role="Pakistani side", show=True)])
    st.hide("hs-punjab"); st.hide("mus-punjab")
    for f in ("r-hs", "r-mus", "punjab-aff"):
        st.state(f, active=False)
    for f in ("kolkata", "dhaka", "khulna", "r-bengal"):
        st.state(f, active=True)
    st.state("r-bengal", line=chain([DHAKA, JESSORE, KOLKATA]))
    st.state("bengal-aff", active=True, state="disrupted")
    st.put("hind-bengal", start=list(DHAKA), at=list(KOLKATA), move="migrate", via=[JESSORE])
    conj(st)
    st.put("mus-bengal", start=list(KOLKATA), at=list(DHAKA), move="migrate", via=[JESSORE])
    conj(st)

    st.step("delhi", "Delhi and its camps", "September 1947", """Hindu and Sikh refugees from West Punjab and the North-West Frontier Province poured into Delhi, and communal pogroms rocked the city. Nehru estimated 1,000 casualties, other sources twenty times as many, and Gyanendra Pandey's 2010 account gives 20,000 to 25,000 Muslim casualties. Tens of thousands of Muslims were driven to camps at Purana Qila, the Idgah and Nizamuddin; about 330,000 left for Pakistan and about 500,000 Hindus and Sikhs arrived, and the Muslim share of the city fell from 33.2 per cent in 1941 to 5.7 per cent in 1951. Hindu and Sikh refugees were housed in Kingsway Camp, which held more than 35,000 people at a time, and at Kurukshetra near Panipat.""",
            date=when(1947, 9), camera={"center": [76.8, 29.3], "zoom": 6.2},
            entities=[ent(*IND, show=True), ent("Delhi", "Q1353", role="capital of India")])
    for f in ("r-bengal", "bengal-aff"):
        st.state(f, active=False)
    st.hide("hind-bengal"); st.hide("mus-bengal")
    for f in ("delhi", "panipat", "kingsway", "kurukshetra", "r-delhi"):
        st.state(f, active=True)
    st.state("r-delhi", line=chain([AMRITSAR, AMBALA, KURUKSHETRA, PANIPAT, DELHI]))
    st.state("delhi-aff", active=True, state="disrupted")
    st.put("hs-punjab", start=list(AMRITSAR), at=list(KURUKSHETRA), move="migrate", via=[LUDHIANA, AMBALA])
    conj(st)
    st.put("hs-punjab", at=list(DELHI), move="migrate", via=[PANIPAT])
    conj(st)

    st.step("jammu", "Jammu, Rajouri and Mirpur", "September–November 1947", """In the princely state of Jammu and Kashmir, whose ruler had chosen independence, a large number of Muslims in the Jammu region were killed from September to November 1947 and others driven to West Punjab, partly in response to stories of Muslim atrocities brought by Hindu and Sikh refugees. The killings were carried out by extremist Hindus and Sikhs, aided by the state's forces under the Maharaja, Hari Singh, who observers say aimed to change the region's demographics. From November, Hindus and Sikhs, many of them refugees from West Punjab, were massacred in Rajouri and Mirpur by Pashtun tribal militias and Pakistani soldiers, and women there were raped and sexually assaulted.""",
            date=when(1947, 9, end=(1947, 11)), camera={"center": [74.4, 32.9], "zoom": 7.0},
            entities=[ent("Jammu and Kashmir", "Q2571484", role="princely state", show=True)])
    for f in ("delhi-aff", "r-delhi", "kurukshetra", "panipat", "kingsway", "delhi"):
        st.state(f, active=False)
    st.hide("hs-punjab")
    for f in ("jammu", "rajouri", "mirpur", "jammu-aff", "sialkot"):
        st.state(f, active=True)
    st.state("jammu-aff", state="disrupted")

    st.step("sindh", "Sindh: a later exodus", "December 1947 – 1948", """Sindh saw no mass violence like Punjab and Bengal, and at first only some Hindus left; Hindus formed most of the population of Hyderabad, Karachi, Shikarpur and Sukkur. From late 1947 Muslim refugees from India crowded into camps. In December violence at Ajmer, mostly against Muslims, sent many across the Thar Desert to Sindh and sparked anti-Hindu riots in Hyderabad. Anti-Hindu riots in Karachi on 6 January 1948, with an estimated 1,100 casualties, helped trigger a large exodus: 1.2 to 1.4 million Hindus went to India, mainly by ship or train, settling chiefly in Gujarat, Maharashtra and Rajasthan. Many Muslims from Delhi and the United Provinces went to Karachi. The sea and rail routes are reconstructions.""",
            date=when(1947, 12, end=(1948, 6)), camera={"center": [71.0, 24.0], "zoom": 5.0},
            entities=[ent("Sindh", "Q37211", role="province of Pakistan", show=True), ent("Karachi", "Q8660", role="main port of departure and arrival")])
    for f in ("jammu-aff", "jammu", "rajouri", "mirpur", "sialkot"):
        st.state(f, active=False)
    for f in ("karachi", "mumbai", "hyderabad", "ajmer", "sindh-aff", "r-sea", "r-mus-delhi", "delhi"):
        st.state(f, active=True)
    st.state("sindh-aff", state="disrupted")
    st.state("r-sea", line=sea_chain(SEA_SINDH))
    st.state("r-mus-delhi", line=chain([DELHI, AJMER, JODHPUR, HYDERABAD, KARACHI]))
    st.put("hind-sindh", start=list(KARACHI), at=list(MUMBAI), move="sail", via=SEA_SINDH[1:-1])
    conj(st)
    st.put("mus-delhi", start=list(DELHI), at=list(KARACHI), move="migrate", via=[AJMER, JODHPUR, HYDERABAD])
    conj(st)

    st.step("resettle", "Camps and resettlement", "1948 – 1951", """The 1951 censuses are the main count: Pakistan identified 7,226,600 displaced people and India 7,295,870. Of Muslim refugees in Pakistan, 80.1 per cent came from East Punjab and neighbouring Rajputana states, and West Punjab took 73.1 per cent of all arrivals. In India, refugees were 2 per cent of the population; Delhi's population grew from 917,939 in 1941 to 1,744,072 in 1951, and camps became colonies such as Lajpat Nagar, Rajinder Nagar and Punjabi Bagh. Bengali refugees went to West Bengal, Assam, Tripura and beyond, and Sindhi Hindus to Gujarat, Maharashtra and Rajasthan. In all, about 14.5 million people crossed the borders, and one study of the 1931, 1941 and 1951 censuses concluded that 2.3 to 3.2 million people went missing in Punjab.""",
            date=when(1948, 1, end=(1951, 12)), camera={"center": [78.0, 26.0], "zoom": 4.4},
            entities=[ent(*IND, show=True), ent(*PAK, show=True), ent("Delhi", "Q1353", role="largest single-city intake")])
    for f in ("r-sea", "r-mus-delhi", "sindh-aff", "hyderabad", "ajmer"):
        st.state(f, active=False)
    st.hide("hind-sindh"); st.hide("mus-delhi")
    for f in ("delhi", "karachi", "lahore", "kolkata", "settle-in", "settle-pk"):
        st.state(f, active=True)

    st.step("women", "Missing people and recovered women", "1949 – 1954", """Both governments promised to recover women abducted and raped during the riots. The Indian government claimed 33,000 Hindu and Sikh women had been abducted and the Pakistani government claimed 50,000 Muslim women. Legal claims by 1949 listed about 12,000 women recovered in India and 6,000 in Pakistan; by 1954 the counts were 20,728 Muslim women recovered from India and 9,032 Hindu and Sikh women from Pakistan. Most Hindu and Sikh women refused to go back to India, fearing their families would not accept them, a fear Muslim women shared. Separately, a study of the 1931 and 1951 censuses estimates 2.2 million people missing along the Punjab border, and another, adding the 1941 census, 2.3 to 3.2 million. These are estimates from gaps in census counts, not recorded deaths.""",
            date=when(1949, 1, end=(1954, 12)), camera={"center": [75.5, 30.5], "zoom": 5.4},
            entities=[ent("India", "Q668", show=True), ent(*PAK, show=True)])
    for f in ("settle-in", "settle-pk", "kolkata", "karachi", "delhi"):
        st.state(f, active=False)
    for f in ("lahore", "amritsar", "punjab-aff"):
        st.state(f, active=True)
    st.state("punjab-aff", state="recovered")

    st.step("after", "Continuing movement to 2000", "1950s – 1998", """Migration did not end in 1948. Because of persecution of Muslims in India, many Muslim families kept moving to Pakistan through the 1950s and early 1960s; a 1959 International Labour Organization report counted 650,000 relocating to West Pakistan in 1951 to 1956, a figure Visaria (1969) doubted, and later migrants went to Karachi up to the 1990s. East Pakistan became independent Bangladesh in 1971. Pakistan's 1998 census recorded about 2.3 million Hindus in Sindh, and because of religious persecution in Pakistan Hindus kept moving to India: India gave citizenship to 55,000 Pakistani Hindus in 1978, and about 70,000 Hindus migrated after attacks that followed the demolition of the Babri Masjid. These later flows are totals, not mapped routes.""",
            date=when(1951, 1, end=(1998, 12)), camera={"center": [78.0, 25.0], "zoom": 4.2},
            entities=[ent("Bangladesh", "Q902", role="independent 1971", show=True), ent("Pakistan", "Q843", show=True), ent("India", "Q668", role="republic", show=True)])
    for f in ("lahore", "amritsar", "punjab-aff"):
        st.state(f, active=False)
    for f in ("karachi", "delhi", "dhaka"):
        st.state(f, active=True)

    P_PUNJAB = [RAWALPINDI, SIALKOT, LAHORE, AMRITSAR, AMBALA, MULTAN, DELHI]
    features = [
        city("delhi", DELHI, "Delhi", name="Delhi", qid="Q1353"),
        city("karachi", KARACHI, "Karachi", name="Karachi", qid="Q8660", kind="port"),
        city("kolkata", KOLKATA, "Calcutta (Kolkata)", name="Calcutta", qid="Q1348"),
        city("dhaka", DHAKA, "Dhaka", name="Dhaka", qid="Q1354"),
        city("khulna", KHULNA, "Khulna"),
        city("lahore", LAHORE, "Lahore", name="Lahore", qid="Q11739"),
        city("amritsar", AMRITSAR, "Amritsar", name="Amritsar", qid="Q48403"),
        city("panipat", PANIPAT, "Panipat"),
        city("jammu", JAMMU, "Jammu"),
        city("rajouri", RAJOURI, "Rajouri"),
        city("mirpur", MIRPUR, "Mirpur"),
        city("sialkot", SIALKOT, "Sialkot"),
        city("mumbai", MUMBAI, "Bombay (Mumbai)", kind="port"),
        city("hyderabad", HYDERABAD, "Hyderabad, Sindh"),
        city("ajmer", AJMER, "Ajmer"),
        site("dir-action", KOLKATA, "Direct Action Day, 1946", "Direct Action Day", "Q2096814", conjectural=False),
        city("kingsway", KINGSWAY, "Kingsway Camp (site approximate)", conjectural=True),
        city("kurukshetra", KURUKSHETRA, "Kurukshetra camp"),
        {"id": "line-punjab", "kind": "wall", "label": "Radcliffe Line, Punjab (generalised)", "line": chain(LINE_PUNJAB), "active": False, "conjectural": True},
        {"id": "line-bengal", "kind": "wall", "label": "Radcliffe Line, Bengal (generalised)", "line": chain(LINE_BENGAL), "active": False, "conjectural": True},
        region("punjab-div", "extent", "Punjab, to be divided", hull(RAWALPINDI, LAHORE, AMRITSAR, AMBALA, MULTAN, km=30)),
        region("bengal-div", "extent", "Bengal, to be divided", hull(KOLKATA, DHAKA, MALDA, COMILLA, JESSORE, km=25)),
        region("punjab-aff", "affected", "Punjab: main zone of displacement", hull(RAWALPINDI, SIALKOT, AMRITSAR, AMBALA, MULTAN, LAHORE, km=30)),
        region("bengal-aff", "affected", "Bengal: districts of displacement", hull(KOLKATA, DHAKA, KHULNA, MALDA, COMILLA, km=25)),
        region("delhi-aff", "affected", "Delhi and its camps", hull(DELHI, PANIPAT, KINGSWAY, km=25)),
        region("jammu-aff", "affected", "Jammu, Rajouri, Mirpur", hull(JAMMU, RAJOURI, MIRPUR, km=20)),
        region("sindh-aff", "affected", "Sindh towns", hull(HYDERABAD, SUKKUR, (69.0, 25.53), km=40)),
        region("settle-in", "spread", "Main settlement areas in India", hull(DELHI, AMBALA, KURUKSHETRA, PANIPAT, (78.0, 27.2), km=40), side="in"),
        region("settle-pk", "spread", "Main settlement areas in Pakistan", hull(LAHORE, MULTAN, RAWALPINDI, HYDERABAD, (72.0, 31.5), km=40), side="pk"),
        march("r-hs", "Hindu and Sikh flight from West Punjab", chain([RAWALPINDI, LAHORE]), route_kind="migration", side="in"),
        march("r-mus", "Muslim flight from East Punjab", chain([AMBALA, LAHORE]), route_kind="migration", side="pk"),
        march("r-bengal", "Movement between East and West Bengal", chain([DHAKA, KOLKATA]), route_kind="migration", bidirectional=True),
        march("r-delhi", "Refugee route to Delhi", chain([AMRITSAR, DELHI]), route_kind="migration", side="in"),
        march("r-sea", "Sea passage, Karachi to Bombay", sea_chain([KARACHI, MUMBAI]), route_kind="voyage", side="in"),
        march("r-mus-delhi", "Muslim route, Delhi to Karachi", chain([DELHI, KARACHI]), route_kind="migration", side="pk"),
    ]
    return st.doc(
        schema=3, slug="partition-of-india", kind="migration",
        entity={"name": "partition of India", "wikidata": "Q129053"},
        title="Partition of India, 1947 and after", date_label="1947–2000", year=1947,
        period={"start": {"year": 1947, "month": 6}, "end": {"year": 1998, "month": 12}},
        camera={"center": [79.0, 27.0], "zoom": 4.0},
        intro="""In August 1947 British India was divided into the Union of India and the Dominion of Pakistan, itself in two parts, and the provinces of Punjab and Bengal were each split by a line drawn under a London barrister, Sir Cyril Radcliffe. The division followed district-wide Muslim and non-Muslim majorities, leaving millions of Hindus, Sikhs and Muslims as minorities on either side. Between 12 and 20 million people were displaced; about 14.5 million crossed the new borders, and the 1951 censuses counted 7.2 million displaced in Pakistan and 7.3 million in India. Amid large-scale violence on both sides, estimates of the dead range from 200,000 to 2 million, and most scholars accept about one million. This map follows the plan of June 1947, the commissions, the line, the flight across Punjab and Bengal, the violence in Delhi and Jammu, the later Sindh exodus, camps and resettlement, and migration up to 1998.""",
        outcome="Two states formed; between 12 and 20 million people were displaced and about 14.5 million crossed the new borders. Estimates of the dead range from 200,000 to 2 million, and most scholars accept about one million.",
        uncertainty="""Refugee routes are reconstructed from settlement patterns and census figures; the Radcliffe Line is drawn as a coarse generalisation, and regions of violence and settlement are conjectural outlines. The sequence of events in Calcutta on Direct Action Day and responsibility for the killings remain disputed: brawls and stabbings were reported from the morning, Hindus were attacked that evening by returning Muslim celebrants and struck back the next day, and Khawaja Nazimuddin told the League's afternoon meeting that all those injured until 11 o'clock were Muslims. The dominant British view (Tuker) blames both communities equally; the Congress version blames the League and Suhrawardy. Partition death tolls are disputed: as of 2009 estimates ranged from 200,000 to 2 million, and most scholars accept about one million; Mountbatten and his partisans claimed 200,000, Francis Mudie estimated 500,000 Muslims died entering West Punjab, and the British High Commissioner in Karachi put the total at 800,000. Delhi casualties range from Nehru's 1,000 to Pandey's 20,000 to 25,000. Some scholars question calling the massacres genocide; others call the Punjab violence a retributive genocide. Historians differ over whether British haste caused the scale of the slaughter (Wolpert) or Mountbatten had no alternative (Lawrence James), and over allegations that he influenced the line in India's favour. Kingsway Camp's point is approximate; late-century flows are totals, not mapped routes.""",
        legend=[{"swatch": "#ea580c", "label": "Flight toward India (reconstructed)", "style": "line"},
                {"swatch": "#15803d", "label": "Flight toward Pakistan (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Areas of violence and displacement", "style": "fill"},
                {"swatch": "#111827", "label": "Radcliffe Line (generalised)", "style": "line"}],
        sources=[{"title": "Partition of India — Wikipedia", "url": "https://en.wikipedia.org/wiki/Partition_of_India", "kind": "web"},
                 {"title": "Radcliffe Line — Wikipedia", "url": "https://en.wikipedia.org/wiki/Radcliffe_Line", "kind": "web"},
                 {"title": "Direct Action Day — Wikipedia", "url": "https://en.wikipedia.org/wiki/Direct_Action_Day", "kind": "web"}],
        sides=[{"id": "in", "name": "Dominion of India", "color": "#ea580c", "polity": {"name": IND[0], "wikidata": IND[1]}},
               {"id": "pk", "name": "Dominion of Pakistan", "color": "#15803d", "polity": {"name": PAK[0], "wikidata": PAK[1]}}],
        units=[{"id": "hs-punjab", "side": "in", "kind": "group", "label": "Hindu and Sikh refugees from West Punjab"},
               {"id": "mus-punjab", "side": "pk", "kind": "group", "label": "Muslim refugees from East Punjab"},
               {"id": "hind-bengal", "side": "in", "kind": "group", "label": "Hindu refugees from East Bengal"},
               {"id": "mus-bengal", "side": "pk", "kind": "group", "label": "Muslims moving to East Bengal"},
               {"id": "hind-sindh", "side": "in", "kind": "ship", "label": "Sindhi Hindus by sea"},
               {"id": "mus-delhi", "side": "pk", "kind": "group", "label": "Muslims leaving Delhi for Karachi"}],
        features=features,
    )
