"""The Great Trek, 1835-1843 — map story builder (schema 3, migration).
Sources: the Wikipedia articles on the Great Trek, the Battle of Blood River and the Battle of Vegkop, read through `brief` and `research`.
Anchors: Grahamstown, Durban, Pietermaritzburg, Weenen, Winburg, Thaba Nchu, Maputo, uMgungundlovu and the two battle sites from their P625.
Reconstructed: every wagon route (the article names only a few waypoints), Mosega, the Soutpansberg, the Drakensberg crossing and all regions."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

GRAHAMSTOWN = (26.533, -33.3)        # P625 (Makhanda)
GRAAFF = (24.541, -32.252)           # P625
DURBAN = (31.025, -29.858)           # P625
PMB = (30.380, -29.601)              # P625
WEENEN = (30.0725, -28.854)          # P625
UMG = (31.268, -28.436)              # P625
BLOOD = (30.542, -28.105)            # P625
VEGKOP = (27.914, -27.478)           # P625
WINBURG = (27.017, -28.533)          # P625
THABA = (26.833, -29.2)              # P625
MAPUTO = (32.573, -25.969)           # P625 (Delagoa Bay)
MOSEGA = (26.1, -25.85)              # conjectural: the sources give no point
SOUTPANS = (29.7, -23.1)             # conjectural
TARKA = (26.0, -32.0)                # conjectural
PASS = (29.2, -28.9)                 # conjectural Drakensberg crossing
FLIGHT = (31.0, -28.6)               # conjectural: Ithaleni, "southwest of uMgungundlovu"
Q_BOER = ("Boer", "Q188201")
CAPE = ("Cape Colony", "Q370736")
ZULU = ("Zulu Kingdom", "Q729768")
NATALIA = ("Natalia Republic", "Q1029847")
BRIT = ("British Empire", "Q8680")

K1 = [GRAHAMSTOWN, (27.6, -32.3), (28.7, -31.0), (29.6, -30.3), DURBAN]
K2 = [DURBAN, (29.6, -30.3), (28.7, -31.0), (27.6, -32.3), GRAHAMSTOWN]
T1 = [GRAAFF, (25.2, -30.8), (26.2, -29.5), (27.4, -27.5), (27.7, -26.8)]
T2 = [(27.7, -26.8), (28.7, -25.0), SOUTPANS]
T3 = [SOUTPANS, (31.5, -24.5), MAPUTO]
P1 = [TARKA, (25.5, -30.7), (26.5, -29.3), VEGKOP]
M1 = [GRAAFF, (25.3, -30.8), THABA]
P2 = [VEGKOP, (26.8, -26.6), MOSEGA]
ND = [MOSEGA, (27.5, -23.8), (28.6, -20.5)]
R1 = [WINBURG, (28.3, -28.7), PASS, WEENEN, (30.8, -28.5), UMG]
PR = [(29.9, -29.0), (30.3, -28.5), BLOOD]
ZU1 = [UMG, (30.6, -28.7), WEENEN]
ZU2 = [UMG, (31.0, -28.2), BLOOD]


def build() -> dict:
    st = Story()
    st.step("natal", "The commission reaches Port Natal", "February 1835",
            """The story opens at the bay later called Durban. A Kommissietrek of 40 men, one woman and a retinue of servants, with 14 wagons, had left Grahamstown in September 1834 under Petrus Lafras Uys to judge whether Natal could be a new homeland for Boers tired of British rule. They kept to the flat inland country, crossing swollen rivers in the rainy season, and reached Port Natal after some 650 kilometres, to be welcomed by the few British hunters and traders there. They camped in a laager and sent the guide Dick King to Dingane.""",
            date=when(1835, 2), camera={"center": [28.0, -31.0], "zoom": 5.0},
            entities=[ent(*CAPE, role="colony they wished to leave", show=True), ent(*ZULU, role="power whose land lay beyond", show=True),
                      ent("Piet Uys", "Q3903506", role="Kommissietrek leader (the brief gives the name; the article names Petrus Lafras Uys)"), ent("Durban", "Q5468", role="Port Natal")])
    st.state("kom-route", active=True, line=chain(K1))
    st.state("durban", active=True)
    st.state("grahamstown", active=True)
    st.put("kommissie", start=list(GRAHAMSTOWN), at=list(DURBAN), move="migrate", via=K1[1:-1]); conj(st)

    st.step("report", "Home with the Natalia report", "June–October 1835",
            """The commission left Port Natal in early June 1835 with a load of ivory, retraced its route, and reached Grahamstown in October. Jan Gerritze Bantjes, whose pen had recorded the journey, wrote up the report on Natalia, or Natal Land, from the notes and rough harbour maps made at the bay. Presented in meetings, it painted Natal as watered, fertile and almost empty. The article calls it the catalyst for the Great Trek: the first sparks of trek fever began to take hold, and the first parties set out within months.""",
            date=when(1835, 6, end=(1835, 10)),
            entities=[ent(*CAPE, show=True)])
    st.state("kom-route", line=chain(K1, K2))
    st.put("kommissie", at=list(GRAHAMSTOWN), move="migrate", via=K2[1:-1]); conj(st)

    st.step("first-parties", "Tregardt and van Rensburg set out", "September 1835 – January 1836",
            """The first two parties of Voortrekkers left in September 1835, led by Louis Tregardt and Hans van Rensburg. They went north, away from the colony's frontier and the British administration, and crossed the Vaal river at Robert's Drift in January 1836. The Great Trek was never one column: some 6,000 people, roughly a tenth of the colony's white population, left in the first wave from 1835 to 1840, in separate parties with different leaders and no agreed destination beyond a wish to live beyond British rule.""",
            date=when(1835, 9, end=(1836, 1)), camera={"center": [28.0, -29.0], "zoom": 5.0},
            entities=[ent(*Q_BOER, role="the trekkers", show=True), ent(*CAPE, role="colony they left", show=True),
                      ent("Louis Tregardt", "Q3263213"), ent("Lang Hans van Rensburg", "Q19661184")])
    st.hide("kommissie")
    st.state("treg-route", active=True, line=chain(T1))
    st.state("grahamstown", active=False)
    st.put("tregardt", start=list(GRAAFF), at=list(T1[-1]), move="migrate", via=T1[1:-1]); conj(st)

    st.step("main-treks", "Potgieter and Maritz leave", "Late 1835 – September 1836",
            """A party under Hendrik Potgieter left the Tarka area in late 1835 or early 1836, and Gerrit Maritz began his trek from Graaff-Reinet in September 1836. Unlike the northern pioneers, these groups made for the high interior between the Orange and Vaal rivers. Nobody agreed where to settle, though all wanted a route to the sea. They moved slowly, in ox-drawn wagon trains that could be drawn up into a laager, and they were soon among the lands of Mzilikazi's Ndebele.""",
            date=when(1836, 1, end=(1836, 9)),
            entities=[ent(*Q_BOER, show=True), ent("Hendrik Potgieter", "Q510522"), ent("Gerrit Maritz", "Q3642733"), ent("Thaba 'Nchu", "Q1256430")])
    st.state("pot-route", active=True, line=chain(P1))
    st.state("mar-route", active=True, line=chain(M1))
    st.state("thaba", active=True)
    st.put("potgieter", start=list(TARKA), at=list(VEGKOP), move="migrate", via=P1[1:-1]); conj(st)
    st.put("maritz", start=list(GRAAFF), at=list(THABA), move="migrate", via=M1[1:-1]); conj(st)

    st.step("split", "Split and disaster in the north", "April–July 1836",
            """In April 1836, about 110 kilometres short of the Soutpansberg, the two parties split after a quarrel between their leaders. In late July van Rensburg's whole party of 49 was killed at Inhambane by an impi of Manukosi, apart from two children saved by a Zulu warrior. Tregardt's people settled around the Soutpansberg and then went on to Delagoa Bay, where most of the party, Tregardt among them, died of fever. The northern road, much the longest, ended without a Boer settlement.""",
            date=when(1836, 4, end=(1836, 7)),
            entities=[ent(*Q_BOER, show=True), ent("Louis Tregardt", "Q3263213"), ent("Maputo", "Q3889", role="Delagoa Bay")])
    st.state("treg-route", line=chain(T1, T2, T3))
    st.state("maputo", active=True)
    st.put("tregardt", at=list(MAPUTO), move="migrate", via=T2[1:] + T3[1:-1]); conj(st)

    st.step("vegkop", "Vegkop: the laager holds", "August–October 1836",
            """In August 1836 an Ndebele patrol killed six men, two women and six children of the Liebenberg family, part of Potgieter's party, probably to take cattle. On 20 October an army of 4,600 Ndebele attacked Potgieter's laager at Vegkop. Thirty-five armed trekkers beat it off, at a cost of two men and almost all their cattle. The wagon circle, with its guns, showed the trekkers' main defensive method for the rest of the migration.""",
            date=when(1836, 8, end=(1836, 10)), camera={"center": [27.8, -27.4], "zoom": 7.0},
            entities=[ent(*Q_BOER, show=True), ent("Battle of Vegkop", "Q2890303", role="the laager attacked"), ent("Hendrik Potgieter", "Q510522")])
    st.state("vegkop", active=True)
    st.hide("tregardt"); st.hide("maritz")

    st.step("mosega", "Mosega and the Ndebele flight", "Late 1836 – 1837",
            """Potgieter, Uys and Maritz answered with two punitive commandos. The first sacked the Ndebele settlement at Mosega, killing 400 and taking 7,000 cattle. The second forced Mzilikazi and his followers to flee, ending up in what is now Zimbabwe. The Ndebele had themselves been uprooted by the Mfecane. By spring 1837 five or six large Voortrekker colonies stood between the Vaal and Orange rivers, with about 2,000 people. The trekkers held this ground by force rather than by treaty.""",
            date=when(1836, 11, end=(1837, 9)), camera={"center": [28.0, -25.0], "zoom": 5.4},
            entities=[ent(*Q_BOER, show=True), ent("Hendrik Potgieter", "Q510522"), ent("Winburg", "Q238991")])
    st.state("nd-route", active=True, line=chain(ND))
    st.state("winburg", active=True)
    st.state("highveld", active=True)
    st.state("mosega", active=True, state="captured", by="boer")
    st.put("potgieter", at=list(MOSEGA), move="attack", via=P2[1:-1]); conj(st)
    st.put("ndebele", start=list(MOSEGA), at=[28.6, -20.5], move="retreat", via=ND[1:-1]); conj(st)

    st.step("retief-talks", "Retief seeks land from Dingane", "October 1837",
            """Piet Retief, a leader of the Boers gathered on the highveld, went to Dingane in October 1837 to negotiate a treaty for land in what is now KwaZulu-Natal. The king was suspicious, because of earlier Voortrekker arrivals over the Drakensberg, and demanded that the Boers first return cattle stolen by a rival chief, Sekonyela. They did. Retief's written land request, and the Boers' demand for a signed contract guaranteeing private property, clashed with Zulu custom, in which a chief could only lend communal land for a time.""",
            date=when(1837, 10), camera={"center": [29.5, -28.5], "zoom": 6.2},
            entities=[ent(*Q_BOER, show=True), ent(*ZULU, role="Dingane's kingdom", show=True), ent("Piet Retief", "Q982129"),
                      ent("Dingane kaSenzangakhona", "Q470145"), ent("uMgungundlovu", "Q2467337", role="the royal capital")])
    st.hide("ndebele"); st.hide("potgieter")
    st.state("retief-route", active=True, line=chain(R1))
    st.state("umg", active=True)
    st.put("retief", start=list(WINBURG), at=list(UMG), move="migrate", via=R1[1:-1]); conj(st)

    st.step("massacre", "The killing at uMgungundlovu", "February 1838",
            """After the cattle were returned, Dingane invited Retief to his residence at uMgungundlovu to finalise the treaty. There he had Retief and seventy of his followers killed. Only the missionary Francis Owen left a written eyewitness account, so interpretations differ: the article notes that the king may have planned it beforehand or decided on it once the Boers arrived. His reported cry was to kill the witches. The date follows Retief's death in Wikidata, 6 February 1838. The treaty was later recovered from Retief's body.""",
            date=when(1838, 2),
            entities=[ent(*ZULU, show=True), ent("Piet Retief", "Q982129"), ent("Dingane kaSenzangakhona", "Q470145"), ent("uMgungundlovu", "Q2467337")])
    st.note(UMG, "Retief and about 70 men killed", "death")
    st.state("retief-route", line=chain(R1))
    st.put("retief", state="killed")

    st.step("weenen", "The Weenen massacre", "February 1838",
            """A Zulu army of some 7,000 immediately attacked the Voortrekker camps in the Drakensberg foothills, at the places later called Blaauwkrans and Weenen. In what became the Weenen massacre 532 people died, including 282 Voortrekkers, 185 of them children, and 250 Khoikhoi and Basuto who travelled with them. Unlike on the eastern Cape frontier, women and children were killed along with men. Half of the Natal contingent of Voortrekkers was wiped out.""",
            date=when(1838, 2, end=(1838, 3)), camera={"center": [30.4, -28.7], "zoom": 7.0},
            entities=[ent(*ZULU, show=True), ent(*Q_BOER, show=True), ent("Weenen", "Q2096873")])
    st.hide("retief")
    st.state("weenen", active=True, state="destroyed")
    st.put("impi", start=list(UMG), at=list(WEENEN), move="attack", via=ZU1[1:-1]); conj(st)

    st.step("flight", "The Flight Commando fails", "1838",
            """The Voortrekkers hit back with a punitive raid of 347 men, later called the Flight Commando, supported by newcomers from the highveld. About 7,000 Zulu warriors beat it at Ithaleni, southwest of uMgungundlovu. The article blames the Afrikaner leaders' reluctance to take orders from one another, a weakness that, it says, later hindered sustained success in the Anglo-Boer Wars. The Zulu victory left the Natal trekkers cornered in their laagers, and help had to come from elsewhere.""",
            date=when(1838, 4, end=(1838, 10)),
            entities=[ent(*ZULU, show=True), ent(*Q_BOER, show=True), ent("Piet Uys", "Q3903506")])
    st.hide("impi")
    st.put("commando", start=[30.2, -28.9], at=list(FLIGHT), move="attack", via=[(30.6, -28.8)]); conj(st)

    st.step("blood-river", "Blood River", "16 December 1838",
            """Andries Pretorius arrived to help in November 1838, and a few days before the battle the trekkers met Zulu impis at the Ncome river, which they call Blood River. Pretorius's laager beat the Zulu army, and the guns gave the trekkers a clear advantage over short stabbing spears and cattle-hide shields. The Boers credited a vow to God to keep the day as a Sabbath, so 16 December became a public holiday, later Dingane's Day, then the Day of the Vow, and after apartheid the Day of Reconciliation.""",
            date=when(1838, 12, 16), camera={"center": [30.5, -28.2], "zoom": 7.2},
            entities=[ent("Battle of Blood River", "Q1392699", role="the battle"), ent("Andries Pretorius", "Q440155"), ent(*ZULU, show=True), ent(*Q_BOER, show=True)])
    st.hide("commando")
    st.state("blood", active=True)
    st.put("pretorius", start=list(PR[0]), at=list(BLOOD), move="advance", via=PR[1:-1]); conj(st)
    st.put("impi", start=list(UMG), at=[30.75, -28.15], move="attack", via=[(31.0, -28.2)]); conj(st)

    st.step("natalia", "The Natalia Republic", "1839",
            """After the victory and the recovery of the treaty from Retief's body, the Voortrekkers proclaimed the Natalia Republic. Its capital was Pietermaritzburg, founded in 1839 (the Wikidata date for the republic is 12 October 1839). Dingane's half-brother Mpande, who sided with the trekkers, sent 10,000 men to join their follow-up expeditions, and a civil war split the Zulu nation. The republic claimed the lands between the Drakensberg and the sea, a region the shading here marks only roughly.""",
            date=when(1839, 10), camera={"center": [30.4, -29.0], "zoom": 6.4},
            entities=[ent(*NATALIA, show=True), ent(*ZULU, show=True), ent("Pietermaritzburg", "Q185591")])
    st.hide("impi"); st.hide("pretorius")
    st.state("pmb", active=True)
    st.state("natal-area", active=True)
    st.put("maritz", start=list(THABA), at=list(PMB), move="migrate", via=[(28.5, -29.0), PASS]); conj(st)

    st.step("mpande", "Mpande becomes king", "1840",
            """Dingane died in 1840 and Mpande kaSenzangakhona was proclaimed king. The Zulu nation, under him, allied with the short-lived Natalia Republic. For the trekkers this was the closest they came to a secure settlement; for the Zulu it ended a reign that had begun after Shaka. The article ties the Zulu kingdom's later decline and eventual collapse to the conflicts of these years, a long process stretching well beyond the Trek itself.""",
            date=when(1840), camera={"center": [30.6, -28.8], "zoom": 6.0},
            entities=[ent(*ZULU, show=True), ent(*NATALIA, show=True), ent("Dingane kaSenzangakhona", "Q470145")])

    st.step("annexed", "Britain annexes Natal", "May 1843",
            """The Natalia Republic lasted from October 1839 to May 1843, when the British Empire annexed it. The trekkers had escaped the Cape's rules only to see them follow them to the coast. Many then moved back inland, toward the Orange and Vaal country, where the republics of the Orange Free State and the South African Republic (Transvaal) later arose. Those states are outside this window: the Wikidata dates are 1852 for Transvaal and 1854 for the Free State.""",
            date=when(1843, 5), camera={"center": [28.0, -28.0], "zoom": 5.0},
            entities=[ent(*BRIT, role="annexed the republic", show=True), ent(*NATALIA, show=True), ent(*Q_BOER, show=True)])
    st.state("natal-area", state="captured", by="brit")
    st.state("pmb", state="captured", by="brit")
    st.put("maritz", at=list(WINBURG), move="migrate", via=[PASS, (27.5, -28.7)]); conj(st)

    features = [
        city("grahamstown", GRAHAMSTOWN, "Grahamstown", name="Makhanda", qid="Q951161"),
        city("durban", DURBAN, "Port Natal (Durban)", name="Durban", qid="Q5468", kind="port"),
        city("maputo", MAPUTO, "Delagoa Bay", name="Maputo", qid="Q3889", kind="port"),
        city("thaba", THABA, "Thaba 'Nchu", name="Thaba 'Nchu", qid="Q1256430"),
        city("winburg", WINBURG, "Winburg", name="Winburg", qid="Q238991"),
        city("umg", UMG, "uMgungundlovu", name="uMgungundlovu", qid="Q2467337", side="zulu"),
        city("pmb", PMB, "Pietermaritzburg", name="Pietermaritzburg", qid="Q185591"),
        city("weenen", WEENEN, "Weenen", name="Weenen", qid="Q2096873"),
        city("mosega", MOSEGA, "Mosega (approx.)", conjectural=True),
        site("vegkop", VEGKOP, "Battle of Vegkop, 1836", "Battle of Vegkop", "Q2890303"),
        site("blood", BLOOD, "Battle of Blood River, 1838", "Battle of Blood River", "Q1392699"),
        march("kom-route", "Kommissietrek, 1834–35", chain(K1, K2), side="boer", route_kind="migration"),
        march("treg-route", "Tregardt's and van Rensburg's trek", chain(T1, T2, T3), side="boer", route_kind="migration"),
        march("pot-route", "Potgieter's trek", chain(P1), side="boer", route_kind="migration"),
        march("mar-route", "Maritz's trek", chain(M1), side="boer", route_kind="migration"),
        march("nd-route", "Ndebele flight north", chain(ND), side="ndebele", route_kind="migration"),
        march("retief-route", "Retief to uMgungundlovu", chain(R1), side="boer", route_kind="migration"),
        region("highveld", "extent", "Trekker colonies, 1837", hull(WINBURG, THABA, VEGKOP, (26.0, -27.5), km=60), side="boer"),
        region("natal-area", "extent", "Natalia (approx.)", hull(DURBAN, PMB, WEENEN, (29.9, -29.9), km=30), side="boer"),
    ]
    return st.doc(
        schema=3, slug="great-trek", kind="migration",
        entity={"name": "Great Trek", "wikidata": "Q338949"},
        title="The Great Trek, 1835–1843", date_label="1835–1843", year=1835,
        period={"start": {"year": 1835, "month": 2}, "end": {"year": 1843, "month": 5}},
        camera={"center": [28.0, -29.5], "zoom": 4.8},
        intro="""From the 1830s thousands of Dutch-speaking Boers left the Cape Colony in wagon trains and went north and east into the South African interior, calling themselves voortrekkers. Their quarrel with Britain ran over slavery abolished in 1834, English made the language of the courts, taxes and a frontier policy they thought weak. About 12,000 took part, roughly a fifth of the colony's Dutch-speaking whites. The map follows the first wave: the 1834–35 scouting party to Natal, the separate treks to the highveld and the north, the fights with the Ndebele and the Zulu, the Natalia Republic and its annexation by Britain in 1843. It is a story of founding for the Boers and of dispossession and war for the Ndebele and the Zulu kingdom.""",
        outcome="""The trek led to the Boer republics of the Transvaal and the Orange Free State and pushed the Ndebele north, while Natal passed to Britain in 1843 and the Zulu kingdom began its decline.""",
        uncertainty="""Every wagon route is conjectural: the article names only a few waypoints (Grahamstown, Ixopo, the Vaal crossing, Port Natal). The Soutpansberg, the Drakensberg crossing, Mosega, the Ithaleni site and the starting points of Potgieter's and Pretorius's columns are placed approximately. The regions for the highveld colonies and Natalia are hulls, not borders. The Vegkop date is 20 October 1836 in the article text but 16 October in Wikidata; the 1838 Weenen and Ithaleni events carry year-level dates only. Retief's death date, 6 February 1838, comes from Wikidata. Accounts of Dingane's intentions differ.""",
        legend=[{"swatch": "#b45309", "label": "Trekker route (reconstructed)", "style": "line"},
                {"swatch": "#dc2626", "label": "Trekker-held area (approximate)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Ndebele flight", "style": "line"}],
        sources=[{"title": "Great Trek — Wikipedia", "url": "https://en.wikipedia.org/wiki/Great_Trek", "kind": "web"},
                 {"title": "Battle of Blood River — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Blood_River", "kind": "web"},
                 {"title": "Battle of Vegkop — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Vegkop", "kind": "web"}],
        sides=[{"id": "boer", "name": "Voortrekkers", "color": "#b45309", "polity": {"name": "Boer", "wikidata": "Q188201"}},
               {"id": "zulu", "name": "Zulu Kingdom", "color": "#16a34a", "polity": {"name": ZULU[0], "wikidata": ZULU[1]}},
               {"id": "ndebele", "name": "Ndebele", "color": "#1d4ed8"},
               {"id": "brit", "name": "British Empire", "color": "#dc2626", "polity": {"name": BRIT[0], "wikidata": BRIT[1]}}],
        units=[{"id": "kommissie", "side": "boer", "kind": "group", "label": "Kommissietrek"},
               {"id": "tregardt", "side": "boer", "kind": "group", "label": "Tregardt's party"},
               {"id": "potgieter", "side": "boer", "kind": "group", "label": "Potgieter's party"},
               {"id": "maritz", "side": "boer", "kind": "group", "label": "Maritz's party"},
               {"id": "retief", "side": "boer", "kind": "group", "label": "Retief's delegation"},
               {"id": "commando", "side": "boer", "kind": "army", "label": "Flight Commando"},
               {"id": "pretorius", "side": "boer", "kind": "army", "label": "Pretorius's commando"},
               {"id": "ndebele", "side": "ndebele", "kind": "group", "label": "Mzilikazi's Ndebele"},
               {"id": "impi", "side": "zulu", "kind": "army", "label": "Zulu army"}],
        features=features,
    )
