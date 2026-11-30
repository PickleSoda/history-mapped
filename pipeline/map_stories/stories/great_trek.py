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
PASS = (29.2, -28.9)                 # conjectural Drakensberg crossing (Kerkenberg)
FLIGHT = (31.274, -28.485)           # P625 (Battle of Italeni)
TREG0 = (26.8, -30.3)                # conjectural: Tregardt's 1835 grazing land "between the Caledon and Orange Rivers"
Q_BOER = ("Boer", "Q188201")
CAPE = ("Cape Colony", "Q370736")
ZULU = ("Zulu Kingdom", "Q729768")
NATALIA = ("Natalia Republic", "Q1029847")
BRIT = ("British Empire", "Q8680")

K1 = [GRAHAMSTOWN, (27.6, -32.3), (28.7, -31.0), (29.6, -30.3), DURBAN]
K2 = [DURBAN, (29.6, -30.3), (28.7, -31.0), (27.6, -32.3), GRAHAMSTOWN]
T1 = [TREG0, THABA, (27.4, -27.5), (27.7, -26.8)]
T2 = [(27.7, -26.8), (28.7, -25.0), SOUTPANS]
T3 = [SOUTPANS, (29.6, -24.2), (30.6, -24.4), (31.5, -24.5), MAPUTO]
P1 = [TARKA, (25.9, -30.7), THABA, VEGKOP]
M1 = [GRAAFF, (25.3, -30.8), THABA]
P2 = [VEGKOP, (26.8, -26.6), MOSEGA]
ND = [MOSEGA, (27.5, -23.8), (28.6, -20.5)]
R1 = [WINBURG, (28.3, -28.7), PASS, (29.9, -29.4), DURBAN, (31.1, -29.1), UMG]
PR = [PMB, (30.3, -28.9), BLOOD]
ZU1 = [UMG, (30.6, -28.7), WEENEN]
ZU2 = [UMG, (31.0, -28.2), BLOOD]


def build() -> dict:
    st = Story()
    st.step("natal", "The commission reaches Port Natal", "February 1835",
            """The story opens at the bay later called Durban. A Kommissietrek of 40 men, one woman and a retinue of servants, with 14 wagons, had left Grahamstown in September 1834 under Petrus Lafras Uys to judge whether Natal could be a new homeland for Boers tired of British rule. They kept to the flat inland country, crossing swollen rivers in the rainy season, and reached Port Natal after some 650 kilometres, to be welcomed by the few British hunters and traders there. They camped in a laager and sent the guide Dick King to Dingane.""",
            date=when(1835, 2), camera={"center": [28.0, -31.0], "zoom": 5.0},
            entities=[ent(*CAPE, role="colony they wished to leave", show=True), ent(*ZULU, role="power whose land lay beyond", show=True),
                      ent("Piet Uys", "Q3903506", role="Kommissietrek leader"), ent("Durban", "Q5468", role="Port Natal")])
    st.state("kom-route", active=True, line=chain(K1))
    st.state("durban", active=True)
    st.state("grahamstown", active=True)
    st.put("kommissie", start=list(GRAHAMSTOWN), at=list(DURBAN), move="migrate", via=K1[1:-1]); conj(st)

    st.step("report", "Home with the Natalia report", "June–October 1835",
            """The commission left Port Natal in early June 1835 with a load of ivory, retraced its route, and reached Grahamstown in October. Jan Gerritze Bantjes, whose pen had recorded the journey, wrote up the report on Natalia, or Natal Land, from the notes and rough harbour maps made at the bay. Meetings in the main church greeted its first draft with much approval, and the first sparks of trek fever began to take hold. The final report, setting out the positive aspects of Natal, acted as the catalyst that inspired the Boers at the Cape to set the Great Trek in motion.""",
            date=when(1835, 6, end=(1835, 10)),
            entities=[ent(*CAPE, show=True)])
    st.state("kom-route", line=chain(K1, K2))
    st.put("kommissie", at=list(GRAHAMSTOWN), move="migrate", via=K2[1:-1]); conj(st)

    st.step("first-parties", "Tregardt and van Rensburg set out", "September 1835 – January 1836",
            """The first two parties of Voortrekkers left in September 1835, led by Louis Tregardt and Hans van Rensburg. Tregardt, a frontier farmer who had left the colony in 1834 to live among the Xhosa and by 1835 grazed his herds between the Caledon and Orange rivers, led only a small party. The two groups were the first trekkers to stay at Thaba 'Nchu, home of the Barolong, on their way north, and crossed the Vaal river at Robert's Drift in January 1836. The Great Trek was never one column: some 6,000 people, roughly a tenth of the colony's white population, left in the first wave from 1835 to 1840, in separate parties under different leaders.""",
            date=when(1835, 9, end=(1836, 1)), camera={"center": [28.0, -29.0], "zoom": 5.0},
            entities=[ent(*Q_BOER, role="the trekkers", show=True), ent(*CAPE, role="colony they left", show=True),
                      ent("Louis Tregardt", "Q3263213"), ent("Lang Hans van Rensburg", "Q19661184"), ent("Thaba 'Nchu", "Q1256430")])
    st.hide("kommissie")
    st.state("treg-route", active=True, line=chain(T1))
    st.state("grahamstown", active=False)
    st.state("thaba", active=True)
    st.put("tregardt", start=list(TREG0), at=list(T1[-1]), move="migrate", via=T1[1:-1]); conj(st)

    st.step("main-treks", "Potgieter and Maritz leave", "Late 1835 – September 1836",
            """A party under Hendrik Potgieter left the Tarka area in late 1835 or early 1836, and Gerrit Maritz began his trek from Graaff-Reinet in September 1836. Potgieter was meant to follow Tregardt's trail, but these groups gathered on the high interior between the Orange and Vaal rivers, where Thaba 'Nchu became a safe meeting place for leaders such as Potgieter, who arrived in May 1836, Piet Uys and Maritz. Nobody agreed where to settle, though all aimed to settle near an outlet to the sea. They moved in ox-drawn wagon trains that could be drawn up into a laager. To the north lay the country of Mzilikazi's Ndebele, who in the 1820s had driven the Barolong of Thaba 'Nchu from their land beyond the Vaal.""",
            date=when(1836, 1, end=(1836, 9)),
            entities=[ent(*Q_BOER, show=True), ent("Hendrik Potgieter", "Q510522"), ent("Gerrit Maritz", "Q3642733"), ent("Thaba 'Nchu", "Q1256430")])
    st.state("pot-route", active=True, line=chain(P1))
    st.state("mar-route", active=True, line=chain(M1))
    st.state("thaba", active=True)
    st.put("potgieter", start=list(TARKA), at=list(VEGKOP), move="migrate", via=P1[1:-1]); conj(st)
    st.put("maritz", start=list(GRAAFF), at=list(THABA), move="migrate", via=M1[1:-1]); conj(st)

    st.step("split", "Split and disaster in the north", "April–July 1836",
            """In April 1836, about 110 kilometres short of the Soutpansberg, the two parties split after differences between Tregardt and van Rensburg, whom Tregardt accused of spending too much ammunition hunting ivory. Around mid-1836 van Rensburg's whole party was killed, apart from two children saved by a Zulu warrior. Tregardt's people camped around the Soutpansberg, where Potgieter's scouts visited them and promised that his trek would soon join them. It never came, delayed by conflicts to the south, and Tregardt's party stayed in the Soutpansberg until August 1837, building rudimentary houses, a workshop and a school.""",
            date=when(1836, 4, end=(1836, 7)),
            entities=[ent(*Q_BOER, show=True), ent("Louis Tregardt", "Q3263213"), ent("Lang Hans van Rensburg", "Q19661184")])
    st.hide("maritz")
    st.state("treg-route", line=chain(T1, T2))
    st.put("tregardt", at=list(SOUTPANS), move="migrate", via=T2[1:-1]); conj(st)

    st.step("vegkop", "Vegkop: the laager holds", "August–October 1836",
            """In August 1836, despite earlier peace agreements with local black leaders, an Ndebele patrol attacked the Liebenberg family, part of Potgieter's party, killing men, women and children, probably to plunder their cattle. In October King Mzilikazi sent an army of several thousand against Potgieter's laager at Vegkop. Warned two days ahead, the trekkers drew their 46 wagons into a circle and filled the gaps with thorn branches. Some 35 armed men beat off the assault, losing two of their number and almost all their livestock.""",
            date=when(1836, 8, end=(1836, 10)), camera={"center": [27.8, -27.4], "zoom": 7.0},
            entities=[ent(*Q_BOER, show=True), ent("Battle of Vegkop", "Q2890303", role="the laager attacked"), ent("Hendrik Potgieter", "Q510522")])
    st.state("vegkop", active=True)
    st.hide("tregardt")

    st.step("mosega", "Mosega and the Ndebele flight", "1837–1838",
            """After Vegkop the Barolong chief Moroka II helped the plundered trekkers with draught oxen and supplies, and at a war council at Thaba 'Nchu a Boer–Barolong–Griqua alliance was formed. Potgieter, Uys and Maritz mounted two punitive commandos. The first, under Potgieter and Maritz, sacked the Ndebele town of Mosega on 17 January 1837, killing hundreds and taking thousands of cattle. The second forced Mzilikazi and his followers to flee; in 1838 about 15,000 Ndebele crossed the Limpopo to settle in what is now Zimbabwe. By spring 1837 five or six large Voortrekker colonies stood between the Vaal and Orange rivers, with about 2,000 people. Around Winburg, Potgieter's settlers had bought access to the land between the Vaal and Vet rivers from the Bataung chief Makwana in 1836, for 42 head of cattle and a promise of protection from rival peoples.""",
            date=when(1837, 1, end=(1838, 12)), camera={"center": [28.0, -25.0], "zoom": 5.4},
            entities=[ent(*Q_BOER, show=True), ent("Hendrik Potgieter", "Q510522"), ent("Winburg", "Q238991"), ent("Thaba 'Nchu", "Q1256430")])
    st.state("nd-route", active=True, line=chain(ND))
    st.state("winburg", active=True)
    st.state("highveld", active=True)
    st.state("mosega", active=True, state="captured", by="boer")
    st.put("potgieter", at=list(MOSEGA), move="attack", via=P2[1:-1]); conj(st)
    st.put("ndebele", start=list(MOSEGA), at=[28.6, -20.5], move="retreat", via=ND[1:-1]); conj(st)

    st.step("retief-talks", "Retief seeks land from Dingane", "October–November 1837",
            """Piet Retief, elected governor of the united laagers when several trekker parties converged on the highveld, led a group east toward Natal. On 5 October 1837 he camped at Kerkenberg near the Drakensberg ridge, rode down to Port Natal, and then opened talks with Dingane for land in what is now KwaZulu-Natal. The king was suspicious, because of earlier Voortrekker arrivals over the Drakensberg, and demanded that the Boers first return some 700 cattle stolen by a rival chief, Sekonyela. They did. Retief's written request for land contained veiled threats, recalling the trekkers' defeat of peoples met on their journey, and their demand for a written contract guaranteeing private property clashed with Zulu custom, under which a chief could only grant communally owned land for a time.""",
            date=when(1837, 10, end=(1837, 11)), camera={"center": [29.8, -28.9], "zoom": 6.2},
            entities=[ent(*Q_BOER, show=True), ent(*ZULU, role="Dingane's kingdom", show=True), ent("Piet Retief", "Q982129"),
                      ent("Dingane kaSenzangakhona", "Q470145"), ent("uMgungundlovu", "Q2467337", role="the royal capital")])
    st.hide("ndebele"); st.hide("potgieter")
    st.state("retief-route", active=True, line=chain(R1))
    st.state("umg", active=True)
    st.put("retief", start=list(WINBURG), at=list(UMG), move="migrate", via=R1[1:-1]); conj(st)

    st.step("massacre", "The killing at uMgungundlovu", "6 February 1838",
            """With the cattle recovered, Retief left the Tugela region on 25 January 1838 to finalise the treaty with Dingane at his residence at uMgungundlovu. The deed of cession is dated 4 February 1838; on 6 February Dingane had Retief and his whole delegation, with their servants, seized and killed on the nearby ridge of kwaMatiwane. Interpretations of what happened differ, as only the missionary Francis Owen's written eyewitness account survived: Dingane either planned the killing in advance or decided on it after Retief's party arrived. His reputed order to his warriors, "Bulalani abathakathi!" ("kill the witches"), may indicate that he believed the Boers wielded evil supernatural powers. The deed was later recovered from Retief's body.""",
            date=when(1838, 2, 6),
            entities=[ent(*ZULU, show=True), ent("Piet Retief", "Q982129"), ent("Dingane kaSenzangakhona", "Q470145"), ent("uMgungundlovu", "Q2467337")])
    st.note(UMG, "Retief and his delegation killed", "death")
    st.state("retief-route", line=chain(R1))
    st.put("retief", state="killed")

    st.step("weenen", "The Weenen massacre", "February 1838",
            """Dingane then sent a Zulu army of some 7,000 against the Voortrekker encampments in the Drakensberg foothills, at Blaauwkrans and other sites along the Bushman River around the present town of Weenen, Dutch for weeping. Several hundred people were killed in what became known as the Weenen massacre, Voortrekkers and the Khoikhoi and Basuto who travelled with them. Unlike in earlier conflicts with the Xhosa on the eastern Cape frontier, women and children were killed along with men, and half of the Natal contingent of Voortrekkers was wiped out. Other camps drew their wagons into laagers and beat off the attacks.""",
            date=when(1838, 2, 6, end=(1838, 2, 17)), camera={"center": [30.4, -28.7], "zoom": 7.0},
            entities=[ent(*ZULU, show=True), ent(*Q_BOER, show=True), ent("Weenen massacre", "Q1464154", role="the massacre"), ent("Weenen", "Q2096873", role="the later town")])
    st.hide("retief")
    st.state("weenen", active=True)
    st.note((29.843, -28.851), "Weenen massacre", "death")
    st.put("impi", start=list(UMG), at=list(WEENEN), move="attack", via=ZU1[1:-1]); conj(st)

    st.step("flight", "The Flight Commando fails", "April 1838",
            """In April 1838 the Voortrekkers retaliated with a punitive commando against the Zulu under Piet Uys and Hendrik Potgieter, supported by newcomers from the highveld. Potgieter refused to serve under Uys, who had been elected to command, so each column kept its own leader, an arrangement that proved disastrous. About 7,000 warriors lured them into a trap at Ithaleni, close to uMgungundlovu, and roundly defeated them. Among the dead were Uys and his 15-year-old son Dirk; Uys was the only Voortrekker leader to be killed in battle during the Trek. The survivors cut their way out with difficulty, and from this the force became known as the Flight Commando.""",
            date=when(1838, 4),
            entities=[ent(*ZULU, show=True), ent(*Q_BOER, show=True), ent("Battle of Italeni", "Q4871292", role="the battle"), ent("Piet Uys", "Q3903506"), ent("Hendrik Potgieter", "Q510522")])
    st.hide("impi")
    st.put("commando", start=[30.2, -28.9], at=list(FLIGHT), move="attack", via=[(30.6, -28.8)]); conj(st)

    st.step("delagoa", "Tregardt reaches Delagoa Bay", "April–October 1838",
            """Tregardt's party left the Soutpansberg in August 1837 to find a new home or a trading route to the sea. They took their wagons, at times partly dismantled, over the crest of the Drakensberg, a feat of two and a half months, crossed the lowveld and reached the Portuguese fort at Delagoa Bay on 13 April 1838, fifty-two people in all. The Portuguese received them kindly, but within days fever struck. Tregardt's wife Martha died of malaria in May, and Tregardt himself six months later. Only in the winter of 1839 were the 26 survivors carried by schooner to Port Natal.""",
            date=when(1838, 4, end=(1838, 10)), camera={"center": [30.8, -24.6], "zoom": 6.0},
            entities=[ent(*Q_BOER, show=True), ent("Louis Tregardt", "Q3263213"), ent("Maputo", "Q3889", role="Delagoa Bay")])
    st.hide("commando")
    st.state("treg-route", line=chain(T1, T2, T3))
    st.state("maputo", active=True)
    st.put("tregardt-bay", start=list(SOUTPANS), at=list(MAPUTO), move="migrate", via=T3[1:-1]); conj(st)

    st.step("blood-river", "Blood River", "16 December 1838",
            """In November 1838 Andries Pretorius arrived from the Cape to assist in the defence, and his commando rode out from Pietermaritzburg. On 16 December 1838, from a wagon laager on the bank of the Ncome River, it fought a far larger Zulu army under Ndlela kaSompisi at what became known as the Battle of Blood River. The trekkers' guns, with two small cannon, gave them a technological advantage over short stabbing spears, fighting sticks and cattle-hide shields. Estimates put the Zulu dead at over 3,000, a figure the historian S.P. Mackenzie doubts; three trekkers were lightly wounded, Pretorius among them. The Boers attributed their victory to a vow made to God before the battle to keep the day as a Sabbath, and 16 December became a Boer public holiday, first called Dingane's Day, later the Day of the Vow, and after apartheid the Day of Reconciliation.""",
            date=when(1838, 12, 16), camera={"center": [30.5, -28.2], "zoom": 7.2},
            entities=[ent("Battle of Blood River", "Q1392699", role="the battle"), ent("Andries Pretorius", "Q440155"), ent(*ZULU, show=True), ent(*Q_BOER, show=True)])
    st.hide("tregardt-bay")
    st.state("maputo", active=False)
    st.state("blood", active=True)
    st.put("pretorius", start=list(PR[0]), at=list(BLOOD), move="advance", via=PR[1:-1]); conj(st)
    st.put("impi-ncome", start=list(UMG), at=[30.75, -28.15], move="attack", via=[(31.0, -28.2)]); conj(st)

    st.step("natalia", "The Natalia Republic", "1839",
            """After the defeat of the Zulu forces and the recovery of the treaty from Retief's body, the Voortrekkers proclaimed the Natalia Republic in 1839. Its capital was Pietermaritzburg, which the trekkers had occupied in April 1838 and which grew rapidly. Pretorius's victory led to a civil war within the Zulu nation: Dingane's half-brother Mpande aligned with the trekkers to overthrow the king, and sent 10,000 men to join their follow-up expeditions against him. The settlers of Natalia were also in loose alliance with, and quasi-supremacy over, the trekker communities at Winburg and Potchefstroom, beyond the Drakensberg.""",
            date=when(1839), camera={"center": [30.4, -29.0], "zoom": 6.4},
            entities=[ent(*NATALIA, show=True), ent(*ZULU, show=True), ent("Pietermaritzburg", "Q185591")])
    st.hide("impi-ncome"); st.hide("pretorius")
    st.state("pmb", active=True)
    st.state("natal-area", active=True)

    st.step("mpande", "Mpande becomes king", "1840",
            """In January 1840 Pretorius and a force of some 400 Boers helped Mpande in his revolt. At the Battle of Maqongqo many of Dingane's own men deserted to Mpande. Dingane, who had come to power in 1828 after assassinating his half-brother Shaka, fled to the Lubombo mountains, where a group of Nyawo and Swazi killed him. Mpande was proclaimed king, Pretorius attending his crowning in Pietermaritzburg, and they agreed on the Tugela River as the border between Zululand and Natalia. Pretorius took 36,000 head of cattle and proclaimed a large tract of land extending from St Lucia Bay to be part of the republic. The Zulu nation allied with Natalia until its annexation, and these conflicts with the trekkers contributed to the decline and eventual collapse of the Zulu Kingdom.""",
            date=when(1840), camera={"center": [30.6, -28.8], "zoom": 6.0},
            entities=[ent(*ZULU, show=True), ent(*NATALIA, show=True), ent("Dingane kaSenzangakhona", "Q470145"), ent("Battle of Maqongqo", "Q17072049"), ent("Andries Pretorius", "Q440155")])

    st.step("annexed", "Britain annexes Natal", "1843",
            """Britain declined to recognise Natalia's independence. In 1842 a British force marched to Port Natal; the trekkers besieged it at Durban until a relief force arrived by sea in June, and the volksraad at Pietermaritzburg submitted. Lord Stanley's consent to Natal becoming a British colony reached Cape Town on 23 April 1843, on the condition that the law should make no distinction "founded on mere difference of colour, origin, language or creed". On 8 August the Natal Volksraad accepted his terms, which set the Drakensberg as Natal's northern limit. Many Boers who would not acknowledge British rule trekked once more over the mountains into what became the Orange Free State and the Transvaal; by the end of 1843 no more than 500 Dutch families were left in Natal.""",
            date=when(1843, 4, end=(1843, 8)), camera={"center": [28.0, -28.0], "zoom": 5.0},
            entities=[ent(*BRIT, role="annexed the republic", show=True), ent(*NATALIA, show=True), ent(*Q_BOER, show=True)])
    st.state("natal-area", state="captured", by="brit")
    st.state("pmb", state="captured", by="brit")
    st.put("leavers", start=list(PMB), at=list(WINBURG), move="migrate", via=[PASS, (27.5, -28.7)]); conj(st)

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
        period={"start": {"year": 1835, "month": 2}, "end": {"year": 1843, "month": 8}},
        camera={"center": [28.0, -29.5], "zoom": 4.8},
        intro="""From the mid-1830s thousands of Dutch-speaking Boers left the Cape Colony in ox-drawn wagon trains for the interior of what is now South Africa, seeking to live beyond British colonial rule; they called themselves voortrekkers, pioneers. Their grievances included the abolition of slavery in 1834, the imposition of English in the courts, self-taxation and Britain's unwillingness to extend the colony's borders eastward. About 12,000 took part, roughly a fifth of the colony's Dutch-speaking whites. This account follows the first wave: the 1834–35 scouting party to Natal, the separate treks to the highveld and the north, the wars with the Ndebele and the Zulu, the Natalia Republic and its annexation by Britain in 1843. The Trek led to the founding of Boer republics, to the displacement of the Northern Ndebele and to conflicts that contributed to the decline of the Zulu Kingdom.""",
        outcome="""The Trek led to the Boer republics of the Transvaal and the Orange Free State and to the displacement of the Northern Ndebele, while Natal passed to Britain in 1843 and the conflicts with the trekkers contributed to the decline of the Zulu Kingdom.""",
        uncertainty="""Routes are reconstructed; the Soutpansberg, the Drakensberg crossing, Mosega, Ithaleni (a disputed site), the trek starts and the regions are approximate. Accounts differ. The Kommissietrek returned to Grahamstown in October 1835, or to Uitenhage in February 1835. Tregardt left in September 1835 or early 1836. Van Rensburg's 49 or 51 were killed in late July 1836 near Inhambane by Manukosi's impi, or in June at a Limpopo ford by Tsonga. Most of Tregardt's party died of fever by one account; another has 26 of 52 surviving. The Liebenberg dead number 14, or 15 to 17 with three children abducted. Vegkop: 20 or 16 October 1836; 4,600 or about 5,000 attackers; 35 defenders, or 33 men and seven boys; about 400 Ndebele dead. Mosega: 400 dead and 7,000 cattle taken, or about 6,000 cattle recovered. Retief met Dingane in October or November 1837; his party was 70, or about 100 with 34 Khoikhoi servants. Dingane's motive is disputed: some allege the Boers withheld cattle; the general view is that he would not yield the land. Weenen: 17 February 1838, ten days after Retief's death, or the same day; 532 to 534 dead (282 Voortrekkers, 185 of them children, and about 250 Khoikhoi and Basuto), about 500, or 100 men and women, 185 children and 200 Khoikhoi servants; another account has 600 Boers killed in the week after Retief's death. Ithaleni: 9 or 11 April 1838; 347 or about 400 men. Blood River: 464 or 470 trekkers against an estimated 25,000 to 30,000 or 15,000 to 21,000 Zulu.""",
        legend=[{"swatch": "#b45309", "label": "Trekker route (reconstructed)", "style": "line"},
                {"swatch": "#dc2626", "label": "Trekker-held area (approximate)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Ndebele flight", "style": "line"}],
        sources=[{"title": "Great Trek — Wikipedia", "url": "https://en.wikipedia.org/wiki/Great_Trek", "kind": "web"},
                 {"title": "Battle of Blood River — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Blood_River", "kind": "web"},
                 {"title": "Battle of Vegkop — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Vegkop", "kind": "web"},
                 {"title": "Louis Tregardt — Wikipedia", "url": "https://en.wikipedia.org/wiki/Louis_Tregardt", "kind": "web"},
                 {"title": "Piet Uys — Wikipedia", "url": "https://en.wikipedia.org/wiki/Piet_Uys", "kind": "web"},
                 {"title": "Piet Retief — Wikipedia", "url": "https://en.wikipedia.org/wiki/Piet_Retief", "kind": "web"},
                 {"title": "Dingane — Wikipedia", "url": "https://en.wikipedia.org/wiki/Dingane", "kind": "web"},
                 {"title": "Weenen battle — Wikipedia", "url": "https://en.wikipedia.org/wiki/Weenen_battle", "kind": "web"},
                 {"title": "Battle of Italeni — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Italeni", "kind": "web"},
                 {"title": "Natalia Republic — Wikipedia", "url": "https://en.wikipedia.org/wiki/Natalia_Republic", "kind": "web"},
                 {"title": "Thaba 'Nchu — Wikipedia", "url": "https://en.wikipedia.org/wiki/Thaba_%27Nchu", "kind": "web"},
                 {"title": "Winburg — Wikipedia", "url": "https://en.wikipedia.org/wiki/Winburg", "kind": "web"},
                 {"title": "Pietermaritzburg — Wikipedia", "url": "https://en.wikipedia.org/wiki/Pietermaritzburg", "kind": "web"}],
        sides=[{"id": "boer", "name": "Voortrekkers", "color": "#b45309", "polity": {"name": "Boer", "wikidata": "Q188201"}},
               {"id": "zulu", "name": "Zulu Kingdom", "color": "#16a34a", "polity": {"name": ZULU[0], "wikidata": ZULU[1]}},
               {"id": "ndebele", "name": "Ndebele", "color": "#1d4ed8"},
               {"id": "brit", "name": "British Empire", "color": "#dc2626", "polity": {"name": BRIT[0], "wikidata": BRIT[1]}}],
        units=[{"id": "kommissie", "side": "boer", "kind": "group", "label": "Kommissietrek"},
               {"id": "tregardt", "side": "boer", "kind": "group", "label": "Tregardt's party"},
               {"id": "potgieter", "side": "boer", "kind": "group", "label": "Potgieter's party"},
               {"id": "maritz", "side": "boer", "kind": "group", "label": "Maritz's party"},
               {"id": "leavers", "side": "boer", "kind": "group", "label": "Trekkers leaving Natal"},
               {"id": "retief", "side": "boer", "kind": "group", "label": "Retief's delegation"},
               {"id": "commando", "side": "boer", "kind": "army", "label": "Flight Commando"},
               {"id": "pretorius", "side": "boer", "kind": "army", "label": "Pretorius's commando"},
               {"id": "ndebele", "side": "ndebele", "kind": "group", "label": "Mzilikazi's Ndebele"},
               {"id": "impi", "side": "zulu", "kind": "army", "label": "Zulu army"},
               {"id": "tregardt-bay", "side": "boer", "kind": "group", "label": "Tregardt's party"},
               {"id": "impi-ncome", "side": "zulu", "kind": "army", "label": "Zulu army"}],
        features=features,
    )
