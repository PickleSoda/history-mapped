"""Soviet–Afghan War, 1979–1989 — map story builder (schema 3, war).
Sources: the Wikipedia article "Soviet–Afghan War" (Q83085), read through `brief` and `research`.
Anchors: Kabul, Herat, Termez, Bala Hissar from their P625; other towns from `places` (OSM).
Reconstructed: every march, withdrawal and refugee route, the unit positions, the Panjshir, Nuristan and Hazarajat areas.

SUPPORT:
requests-1979: Soviet–Afghan War > Soviet deployment, 1979
kabul-prepared: Soviet–Afghan War > Soviet deployment, 1979
crossing: Soviet–Afghan War > Soviet invasion and palace coup
tajbeg: Soviet–Afghan War > Soviet invasion and palace coup
unrest-1980: Soviet–Afghan War > Soviet invasion and palace coup; Soviet invasion and palace coup > December 1979 – February 1980: Occupation and national unrest
cities-and-valleys: Soviet–Afghan War > Soviet military operations against Afghan guerrillas; Mujahideen insurrection
pakistan-base: Soviet–Afghan War > Mujahideen insurrection; Refugees; Lead
khost-1983: Soviet–Afghan War > Mujahideen insurrection
gorbachev-najibullah: Soviet–Afghan War > April 1985 – January 1987: Exit strategy; May 1986 – 1988: Najibullah and his reforms; Stinger missiles and the "Stinger effect"; Mohammad Najibullah > Rise to power: 1985–1986
reconciliation-1987: Soviet–Afghan War > April 1985 – January 1987: Exit strategy; May 1986 – 1988: Najibullah and his reforms; January 1987 – February 1989: Withdrawal
geneva-1988: Soviet–Afghan War > April 1988: The Geneva Accords; Negotiations for a coalition; Geneva Accords (1988) > lead; Mohammad Najibullah > lead
first-half-out: Soviet–Afghan War > January 1987 – February 1989: Withdrawal; 40th Army > Second formation (OKSVA)
last-column: Soviet–Afghan War > January 1987 – February 1989: Withdrawal; Operation Typhoon (1989) > lead; 40th Army > Second formation (OKSVA)
(reconciliation-1987 also: Operation Magistral > lead; geneva-1988 also: Geneva Accords (1988) > lead; aftermath map: Ahmad Shah Massoud > Fall of the Afghan communist regime (1992))
jalalabad-1989: Soviet–Afghan War > Mujahideen insurrection; January 1987 – February 1989: Withdrawal; Negotiations for a coalition; Impact
aftermath: Soviet–Afghan War > Fall of Najibullah government, 1992; Impact > Refugees; Casualties and destruction in Afghanistan; lead
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region

# ── places (lon, lat) ──
KABUL = (69.166, 34.533)        # P625
HERAT = (62.203, 34.342)        # P625
TERMEZ = (67.278, 37.224)       # P625
BAGRAM = (69.234, 34.933)       # places (OSM town)
BALA_HISSAR = (69.192, 34.506)  # P625
TAJBEG = (69.114, 34.455)       # places (OSM building)
KANDAHAR = (65.716, 31.621)     # places (OSM city)
PESHAWAR = (71.579, 34.012)     # places (OSM)
JALALABAD = (70.460, 34.430)    # places (OSM)
KHOST = (69.921, 33.339)        # places (OSM city)
GARDEZ = (69.224, 33.601)       # places (OSM city)
KUSHKA = (62.325, 35.274)       # places (OSM)
SHINDAND = (62.157, 33.306)     # places (OSM town)
SALANG = (69.037, 35.314)       # places (OSM saddle)
MAZAR = (67.111, 36.709)        # places (OSM)
PANJSHIR = (69.505, 35.302)     # places (OSM locality)
TORKHAM = (71.100, 34.121)      # places (OSM town)

# Reconstructed segments (conjectural)
NORTH = [TERMEZ, (67.42, 37.18), MAZAR, (67.69, 36.69), (68.02, 36.26), (68.7, 35.94), SALANG, (69.17, 35.0), KABUL]
WEST1 = [KUSHKA, (62.3, 34.8), HERAT]
WEST2 = [HERAT, SHINDAND, (62.11, 32.37), (64.57, 31.82), KANDAHAR]
TO_PAK = [KABUL, (69.9, 34.4), JALALABAD, TORKHAM, PESHAWAR]
TO_IRAN = [HERAT, (61.6, 34.5), (61.1, 34.65)]

SU = ("Soviet Union", "Q15180")
DRA = ("Democratic Republic of Afghanistan", "Q476757")
MUJ = ("Afghan mujahideen", "Q21000730")


def _pt(p, dlon, dlat):
    return [p[0] + dlon, p[1] + dlat]


def build() -> dict:
    st = Story()

    st.step("requests-1979", "Requests for troops, 1979", "March – December 1979",
            """After the Saur Revolution of 1978 the Kabul government faced revolt in the provinces. After Soviet technicians were killed in Herat in March 1979, Afghan requests for Soviet help began; on 14 April Kabul asked for 15 to 20 helicopters with their crews, and from July it asked repeatedly for regiments and whole divisions. Moscow was in no hurry: Kosygin and Gromyko opposed intervention. A Soviet airborne battalion arrived at Bagram on 7 July, disguised as technical specialists, to guard Taraki. In September Amin seized power and Taraki was killed, and Soviet leaders came to see Amin as destabilising the country.""",
            date=when(1979, 3, end=(1979, 12)),
            camera={"center": [66.5, 34.2], "zoom": 5.0},
            entities=[ent(*SU, role="the patron state", show=True), ent(*DRA, role="the Kabul government", show=True),
                      ent("1979 Herat uprising", "Q4578716", role="rising in March 1979"),
                      ent("Nur Muhammad Taraki", "Q299559", role="General Secretary until Amin's coup"),
                      ent("Hafizullah Amin", "Q63831", role="Taraki's successor")])
    for f in ("kabul", "herat", "bagram"):
        st.state(f, active=True)
    st.put("sov-air", start=list(BAGRAM), at=list(BAGRAM))

    st.step("kabul-prepared", "Moscow decides, Kabul is isolated", "September – December 1979",
            """In Moscow in the autumn of 1979, Andropov, Gromyko and Ustinov pressed hardest for intervention, arguing that Amin had lost control and that a radical Islamist government in Kabul might spread radicalism into Soviet Central Asia. They expected a short stay that would replace Amin with Babrak Karmal. Marshal Ogarkov's warning of a protracted guerrilla war was dismissed. Between 9 and 12 November a Spetsnaz battalion in Afghan uniform was brought to Kabul, and it moved to Tajbeg Palace, where Amin was settling. Afghan armour was steered into maintenance cycles and links beyond Kabul were cut.""",
            date=when(1979, 9, end=(1979, 12)),
            camera={"center": [67.5, 35.0], "zoom": 5.6},
            entities=[ent(*SU, role="the Politburo and KGB", show=True), ent(*DRA, show=True),
                      ent("Yuri Andropov", "Q44071", role="KGB chairman"),
                      ent("Dmitriy Ustinov", "Q48067", role="Defence Minister"),
                      ent("Leonid Brezhnev", "Q765165", role="General Secretary")])
    st.state("tajbeg", active=True)
    st.put("sov-air", at=list(TAJBEG), move="march", via=[(69.2, 34.75)])
    conj(st)
    st.note(_pt(TAJBEG, 0.45, 0.05), "Spetsnaz battalion, 9-12 Nov", "event")

    st.step("crossing", "The 40th Army crosses the border", "25–27 December 1979",
            """Ustinov ordered the 40th Army across the frontier at 15:00 on 25 December. Troops entered along two ground routes and one air corridor: ground forces under Marshal Sergey Sokolov came in from the north on 27 December, and that morning the 103rd Guards Airborne Division landed at Bagram. The initial force is put at about 80,000 soldiers with 1,800 tanks and 2,000 armoured vehicles, rising above 100,000 with two later divisions. Amin had moved his offices to Tajbeg Palace; according to Colonel General Tukharinov and Merimsky, he had himself asked for Soviet military help in northern Afghanistan on 17 December.""",
            date=when(1979, 12, 25, end=(1979, 12, 27)),
            camera={"center": [65.5, 35.0], "zoom": 5.2},
            entities=[ent(*SU, role="invading state", show=True), ent(*DRA, show=True),
                      ent("Cold War", "Q8683", role="the wider confrontation")])
    for f in ("termez", "kushka", "r-north", "r-west"):
        st.state(f, active=True)
    st.state("r-north", line=chain(NORTH))
    st.state("r-west", line=chain(WEST1))
    st.put("sov-n", start=list(TERMEZ), at=list(KABUL), move="march", via=NORTH[1:-1])
    conj(st)
    st.put("sov-w", start=list(KUSHKA), at=list(HERAT), move="march", via=WEST1[1:-1])
    conj(st)

    st.step("tajbeg", "Storm-333 and a new leader", "27–28 December 1979",
            """On the evening of 27 December about 700 Soviet troops in Afghan uniform, including KGB and GRU special forces, seized government, military and media buildings in Kabul. At 19:00 the Zenith Group destroyed the communications hub, and at 19:15 the assault on Tajbeg Palace began. Amin was killed as planned, and the operation was complete by the morning of the 28th. Moscow's version was that a revolutionary committee had tried and executed him; that committee then installed Babrak Karmal. Soviet airborne troops secured the capital and disarmed Afghan units without opposition.""",
            date=when(1979, 12, 27, end=(1979, 12, 28)),
            camera={"center": [69.15, 34.55], "zoom": 9.0},
            entities=[ent(*SU, show=True), ent(*DRA, show=True),
                      ent("Hafizullah Amin", "Q63831", role="killed at Tajbeg Palace"),
                      ent("Babrak Karmal", "Q63827", role="installed as leader")])
    st.state("tajbeg", state="captured", by="sov")
    st.state("kabul", state="captured", by="sov")
    st.put("sov-air", at=list(KABUL), move="march")
    st.note(_pt(TAJBEG, 0.0, -0.025), "Amin killed, 27 Dec", "death")

    st.step("unrest-1980", "Unrest in the cities", "January – February 1980",
            """The occupation widened the revolt. On 1 January 1980 Soviet paratroopers ordered the Afghan 26th Airborne Regiment at Bala Hissar to disarm; it refused and fired, and 700 Afghan paratroopers were killed or captured. In Kandahar, a few days after the invasion, civilians rose against Soviet soldiers, who fell back on their garrison. In Kabul attacks on Soviet soldiers became common, with soldiers roaming the city often killed in broad daylight, and during the 3 Hoot uprising on 22 February Soviet soldiers killed hundreds of protesters. Karmal demanded that the 40th Army to put down the rebellion because his own army had proved untrustworthy.""",
            date=when(1980, 1, end=(1980, 2)),
            camera={"center": [67.5, 33.5], "zoom": 5.6},
            entities=[ent(*SU, show=True), ent(*DRA, show=True),
                      ent("Babrak Karmal", "Q63827", role="head of government"),
                      ent(*MUJ, role="the rising resistance")])
    for f in ("balahissar", "kandahar"):
        st.state(f, active=True)
    st.state("balahissar", state="contested")
    st.put("sov-w", at=list(KANDAHAR), move="march", via=WEST2[1:-1])
    conj(st)
    st.state("r-west", line=chain(WEST1, WEST2))
    st.put("muj-e", start=list(PESHAWAR), at=list(PESHAWAR))

    st.step("cities-and-valleys", "Cities held, countryside contested", "1980 – 1985",
            """The Soviets held the cities and main roads, notably the Termez–Kabul axis, while the mujahideen waged guerrilla war from the mountains; almost 80 percent of the country was outside government control. Nine offensives between 1980 and 1985 entered the Panjshir Valley, where Ahmad Shah Massoud led the resistance, without improving government control. Herat and Kandahar were always partly held by the resistance, and Nuristan and Hazarajat were largely untouched by the fighting. The Soviets bombed villages near attacks, used KHAD for intelligence and bribed local leaders. Olivier Roy counts at least 4,000 mujahideen bases after four years.""",
            date=when(1980, 3, end=(1985, 12)),
            camera={"center": [67.3, 34.5], "zoom": 5.6},
            entities=[ent(*SU, show=True), ent(*DRA, show=True), ent(*MUJ, role="resistance groups"),
                      ent("Ahmad Shah Massoud", "Q200029", role="Panjshir commander")])
    for f in ("panjshir", "reg-pj", "reg-nur", "reg-haz"):
        st.state(f, active=True)
    st.put("muj-pj", start=list(PANJSHIR), at=list(PANJSHIR))

    st.step("pakistan-base", "Pakistan as a base, refugees to Pakistan and Iran", "1980 – 1985",
            """Pakistan's North-West Frontier Province became a base for the resistance. The CIA channelled aid through Pakistani intelligence in Operation Cyclone, with Saudi Arabia, the United Kingdom, China, Egypt and others also helping. In May 1985 the seven principal rebel organisations formed the Seven Party Mujahideen Alliance. Volunteers known as Afghan Arabs came too; an estimated 2,000 fought at any one time, compared with about 250,000 Afghan fighters and 125,000 Soviet troops. Over the whole war 5.5 million Afghans, a third of the pre-war population, were made refugees, fleeing to Pakistan or Iran.""",
            date=when(1980, 6, end=(1985, 12)),
            camera={"center": [66.5, 34.3], "zoom": 5.2},
            entities=[ent(*MUJ, role="supplied through Pakistan"),
                      ent("Operation Cyclone", "Q1585785", role="CIA aid programme"),
                      ent(*DRA, show=True), ent(*SU, show=True)])
    for f in ("peshawar", "torkham", "r-pak", "r-iran"):
        st.state(f, active=True)
    st.state("r-pak", line=chain(TO_PAK))
    st.state("r-iran", line=chain(TO_IRAN))
    st.put("refugees", start=list(KABUL), at=list(PESHAWAR), move="migrate", via=TO_PAK[1:-1])
    conj(st)
    st.note([60.9, 34.2], "To Iran", "label")

    st.step("khost-1983", "The siege of Khost", "July 1983",
            """According to Olivier Roy, tribal fighting forces, called lashkar, could quickly reach more than 10,000 men when large Soviet assaults came in the eastern provinces or when the mujahideen besieged towns, as at Khost in Paktia in July 1983. But in sieges these traditional surges of manpower, customary right after the harvest, proved obsolete against well dug-in defenders with modern weapons; lashkars were notoriously short-lived, and few sieges succeeded. Heavy fighting also took place in the provinces next to Pakistan, where towns and outposts were repeatedly besieged. Large Soviet operations broke the sieges, but the mujahideen returned once the troops left.""",
            date=when(1983, 7),
            camera={"center": [69.6, 33.8], "zoom": 7.0},
            entities=[ent(*MUJ, role="besieging lashkar"), ent(*DRA, role="garrison", show=True), ent(*SU, show=True)])
    for f in ("khost", "gardez"):
        st.state(f, active=True)
    st.state("khost", state="contested")
    st.put("muj-e", at=list(KHOST), move="march", via=[(70.7, 33.6)])
    conj(st)

    st.step("gorbachev-najibullah", "Gorbachev, Najibullah and the Stinger", "1985 – 1986",
            """Gorbachev became General Secretary in 1985. The first step of the exit strategy was to shift the fighting to the Afghan armed forces, built up to an official strength of 302,000 in 1986 though plagued by desertion, while Soviet forces gave artillery, air and technical support. In May 1986 Mohammad Najibullah, former head of KHAD, replaced Karmal as PDPA General Secretary. In September 1986 the mujahideen began using the Stinger missile. Many Western analysts credit it with most of the over 350 Soviet and Afghan government aircraft shot down in the last two years of the war. Many Russian analysts are dismissive of its impact, a Russian general said the United States greatly exaggerated the losses, and Soviet figures give 35 planes and 63 helicopters destroyed by all causes in 1987–88; Gorbachev said in 2010 that the Stinger did not influence his decisions.""",
            date=when(1985, 3, end=(1986, 12)),
            camera={"center": [66.5, 34.3], "zoom": 5.2},
            entities=[ent("Mikhail Gorbachev", "Q30487", role="Soviet General Secretary"),
                      ent("Mohammad Najibullah", "Q207728", role="PDPA General Secretary from May 1986"),
                      ent("Babrak Karmal", "Q63827", role="replaced as party leader"),
                      ent(*SU, show=True), ent(*DRA, show=True)])

    st.step("reconciliation-1987", "National Reconciliation and the announcement", "1987 – January 1988",
            """At the start of 1987 Najibullah launched National Reconciliation, offering talks with the mujahideen and a role for other parties; a six-month ceasefire had begun in December 1986. In May 1987 an Afghan government force attacked well-entrenched mujahideen positions in Arghandab District; the defenders held and the attackers suffered heavy casualties. On 20 July 1987 the withdrawal of Soviet troops was announced. In November a loya jirga chosen by the authorities passed a new constitution. From late November 1987 to early January 1988 Operation Magistral, one of the last Soviet offensive operations, cleared the road between Gardez and Khost.""",
            date=when(1987, 1, end=(1988, 1)),
            camera={"center": [66.5, 33.8], "zoom": 5.4},
            entities=[ent("Mohammad Najibullah", "Q207728", role="President"),
                      ent(*DRA, show=True), ent(*SU, show=True), ent(*MUJ, role="resistance groups"),
                      ent("Operation Magistral", "Q2702724", role="road-clearing sweep, 1987–88")])
    st.note([65.6, 31.85], "Arghandab, May 1987", "clash")
    for f in ("khost", "gardez"):
        st.state(f, active=True)
    st.note([(GARDEZ[0] + KHOST[0]) / 2, (GARDEZ[1] + KHOST[1]) / 2 + 0.12], "Magistral, Gardez to Khost", "event")

    st.step("geneva-1988", "The Geneva Accords", "April 1988",
            """After lengthy negotiations, Afghanistan and Pakistan signed the Geneva Accords in 1988, agreeing to non-interference in each other's territory and to allow Afghan refugees to return voluntarily; the Soviet Union and the United States agreed to halt their own interference. The accords set a timetable for full Soviet withdrawal under a United Nations mission. But the United States reneged on an agreement of December 1985 to stop the supply of arms to the mujahideen through Pakistan once the Soviet withdrawal was complete, and the accords were supplanted with a contradictory understanding that the arms supply would continue. After the withdrawal the Soviet Union still supported Najibullah with economic and military aid, while Pakistan and the United States continued their support for the mujahideen. The mujahideen were not parties to the accords, and the accords did not adequately address who would govern afterwards. Pakistan, whose President Zia-ul-Haq wanted a conservative Islamic ally in power in Kabul, had refused the former king Zahir Shah a visa for talks with the mujahideen.""",
            date=when(1988, 4),
            camera={"center": [66.5, 34.0], "zoom": 5.0},
            entities=[ent(*SU, show=True), ent(*DRA, show=True), ent("Cold War", "Q8683", role="superpower easing"),
                      ent("Geneva Accords (1988)", "Q957806", role="signed 14 April 1988")])

    st.step("first-half-out", "The first half leaves", "15 May – 16 August 1988",
            """The first half of the Soviet contingent was withdrawn between 15 May and 16 August 1988. To ensure safe passage, the Soviets negotiated ceasefires with local mujahideen commanders. The 40th Army's units concentrated in its two largest garrisons, Kabul and Shindand, which were to leave last, and along the withdrawal highways, Shindand to Kushka in the west and Kabul to Termez in the east. On 5 November the withdrawal was suspended because of attacks on Soviet troops.""",
            date=when(1988, 5, end=(1988, 11)),
            camera={"center": [65.0, 33.5], "zoom": 5.4},
            entities=[ent(*SU, show=True), ent(*DRA, show=True)])
    st.state("r-out", active=True)
    st.state("shindand", active=True)
    st.put("sov-w", at=list(SHINDAND), move="retreat", via=[(64.57, 31.82), (62.11, 32.37)])
    conj(st)

    st.step("last-column", "Typhoon and the last crossing", "15 November 1988 – 15 February 1989",
            """The second half of the contingent left between 15 November and 15 February 1989, with ceasefires negotiated along the way; the withdrawal was generally peaceful except for Operation Typhoon. Defence Minister Yazov ordered the 40th Army to break its agreement with Ahmad Shah Massoud, who commanded a large force in the Panjshir Valley, and attack his forces; General Gromov objected but obeyed. Typhoon began on 23 January and lasted three days, striking Massoud's fighters in Parwan, Baghlan and Kunduz provinces with long-range artillery and missiles, and numerous civilian casualties were reported. Massoud had not threatened the withdrawal and did not attack Soviet forces after the agreement was broken; the attack was a defeat for his forces. The last Soviet troops left on schedule on 15 February 1989; the army commander, Boris Gromov, was the last to cross back, at Termez.""",
            date=when(1988, 11, 15, end=(1989, 2, 15)),
            camera={"center": [66.0, 35.4], "zoom": 5.5},
            entities=[ent(*SU, role="withdrawing", show=True), ent(*DRA, show=True),
                      ent("Ahmad Shah Massoud", "Q200029", role="attacked in Typhoon")])
    st.hide("sov-air")
    st.put("sov-n", at=list(TERMEZ), move="retreat", via=list(reversed(NORTH[1:-1])))
    conj(st)
    st.put("sov-w", at=list(KUSHKA), move="retreat", via=[HERAT, (62.3, 34.8)])
    conj(st)
    st.note(_pt(PANJSHIR, -0.2, 0.15), "Typhoon, from 23 Jan 1989", "clash")

    st.step("jalalabad-1989", "Jalalabad, spring 1989", "March 1989",
            """After the Soviets left, the Afghan government forces were expected not to resist the mujahideen for long. An Interim Afghan Government, formed in exile in 1988–89 as an alliance of mujahideen groups, saw the defeat of the Kabul government as the way to peace; this confidence, sharpened by distrust of the United Nations, virtually guaranteed its refusal to accept a political compromise. In the March 1989 battle for Jalalabad the mujahideen besieged the city, with Afghan Arab volunteers among them. Government forces, though demoralised by the Soviet departure, broke the siege and won the first major government victory in years; this success renewed the government's determination and let it survive three more years. In 1990 its forces also launched successful assaults on fortified complexes at Paghman.""",
            date=when(1989, 3),
            camera={"center": [69.8, 34.2], "zoom": 7.0},
            entities=[ent(*DRA, show=True), ent(*MUJ, role="besieging Jalalabad")])
    st.hide("sov-w")
    st.hide("sov-n")
    st.state("jalalabad", active=True)
    st.state("jalalabad", state="contested")
    st.put("muj-e", at=list(JALALABAD), move="march", via=[(70.3, 33.9)])
    conj(st)

    st.step("aftermath", "Fall of the Kabul government", "1992 and after",
            """Najibullah remained in power until 15 April 1992, when he stepped down as mujahideen forces moved into Kabul in the first Afghan civil war. Blocked from flying to India at the airport, he took refuge in a United Nations compound. After a four-year power struggle among the victors, the Taliban took Kabul. The war left between one and three million Afghans dead, with civilian deaths estimated at 562,000 to 2,000,000. By 1988, 3.3 million Afghan refugees were in Pakistan and close to two million in Iran. Official fatalities of the Soviet armed forces, border and internal troops came to 14,453; in reports by the Russian General Staff, the 40th Army's dead exceeded 26,000.""",
            date=when(1992, 4, end=(1996, 9)),
            camera={"center": [67.0, 34.0], "zoom": 5.0},
            entities=[ent("Mohammad Najibullah", "Q207728", role="President until April 1992"),
                      ent(*MUJ, role="entered Kabul in April 1992")])
    st.state("kabul", state="captured", by="muj")
    st.put("muj-pj", at=[69.17, 34.70], move="march", via=[(69.4, 34.95)])
    conj(st)

    features = [
        city("kabul", KABUL, "Kabul", name="Kabul", qid="Q5838"),
        city("herat", HERAT, "Herat", name="Herat", qid="Q45313"),
        city("termez", TERMEZ, "Termez", name="Termez", qid="Q491879"),
        city("kandahar", KANDAHAR, "Kandahar"),
        city("bagram", BAGRAM, "Bagram", kind="site"),
        city("kushka", KUSHKA, "Kushka"),
        city("shindand", SHINDAND, "Shindand"),
        city("peshawar", PESHAWAR, "Peshawar"),
        city("torkham", TORKHAM, "Torkham"),
        city("jalalabad", JALALABAD, "Jalalabad"),
        city("khost", KHOST, "Khost"),
        city("gardez", GARDEZ, "Gardez"),
        city("panjshir", PANJSHIR, "Panjshir Valley", kind="site"),
        city("balahissar", BALA_HISSAR, "Bala Hissar", name="Bala Hissar", qid="Q804581", kind="building"),
        city("tajbeg", TAJBEG, "Tajbeg Palace", kind="building"),
        march("r-north", "Northern column, Termez to Kabul (reconstructed)", chain(NORTH), side="sov"),
        march("r-west", "Western column, Kushka to Kandahar (reconstructed)", chain(WEST1), side="sov"),
        march("r-out", "Withdrawal of the western column (reconstructed)", chain(WEST1, WEST2), side="sov"),
        march("r-pak", "Refugee road to Pakistan (reconstructed)", chain(TO_PAK), route_kind="migration"),
        march("r-iran", "Refugee road toward Iran (reconstructed)", chain(TO_IRAN), route_kind="migration"),
        region("reg-pj", "front", "Panjshir Valley, resistance area", hull(PANJSHIR, (69.8, 35.4), (69.3, 35.15), km=18), side="muj"),
        region("reg-nur", "extent", "Nuristan, little touched by fighting", hull((70.6, 35.2), (71.2, 35.6), km=30), side="muj"),
        region("reg-haz", "extent", "Hazarajat, little touched by fighting", hull((66.0, 34.3), (67.8, 34.8), (66.8, 33.8), km=35), side="muj"),
    ]
    return st.doc(
        schema=3, slug="sovietafghan-war", kind="war",
        entity={"name": "Soviet–Afghan War", "wikidata": "Q83085"},
        title="Soviet–Afghan War, 1979–1989", date_label="1979–1989", year=1979,
        period={"start": {"year": 1979, "month": 3}, "end": {"year": 1996, "month": 9}},
        camera={"center": [66.5, 34.2], "zoom": 5.0},
        intro="""The Soviet–Afghan War was fought in Afghanistan from December 1979 to February 1989 between the Soviet Union with the Afghan government and the rebelling Afghan mujahideen. After a coup in 1978 and revolts across the country, Moscow sent the 40th Army in on 25 December 1979, killed Hafizullah Amin in Kabul and installed Babrak Karmal. The Soviets held the cities and roads; the mujahideen held much of the countryside and drew aid through Pakistan from the United States, Saudi Arabia, the United Kingdom, China and others. Under Gorbachev the Soviet Union sought a way out, agreed the Geneva Accords in 1988 and withdrew by 15 February 1989. The Kabul government fell in 1992. Between one and three million Afghans died and millions fled.""",
        outcome="The Soviet Union withdrew by 15 February 1989; the Kabul government fought on until April 1992, when the mujahideen took Kabul and a second civil war began.",
        uncertainty="""The starting points of the two ground routes of December 1979 (Termez and Kushka) and their roads, the column movements, the refugee roads and all unit positions are reconstructed. The Panjshir, Nuristan and Hazarajat areas are approximate. The reasons for the Soviet decision to invade are not entirely clear; the journalist Patrick Brogan saw it as being sucked in, as the United States was in Vietnam. Moscow's claim that Amin was a CIA agent is widely discredited, and his own request for Soviet help in the north is reported by Colonel General Tukharinov and Merimsky. The Stinger's effect is disputed between Western and Russian analysts. The timing of the second half of the withdrawal varies: one account has it run from 15 November 1988 to 15 February 1989, another says little was withdrawn from September to December 1988, while the Najibullah government tried to keep part of the 40th Army, and that the withdrawal resumed on 27 January 1989. Typhoon's toll is given as 600 of Massoud's fighters killed and wounded, or, by Soviet estimates, over 600 killed; over a thousand civilians in the north are reported killed in it. Afghan deaths are put at between one and three million, or at about three million; civilian deaths are estimated at 562,000 to 2,000,000. Official Soviet fatalities came to 14,453, while in reports by the Russian General Staff the 40th Army's dead exceeded 26,000. Refugees are put at 5.5 million, or 6.2 million in another estimate.""",
        legend=[{"swatch": "#b91c1c", "label": "Soviet and Afghan government forces", "style": "dot"},
                {"swatch": "#15803d", "label": "Mujahideen", "style": "dot"},
                {"swatch": "#b91c1c", "label": "Soviet routes (reconstructed)", "style": "line"},
                {"swatch": "#6b7280", "label": "Refugee roads (reconstructed)", "style": "line"}],
        sources=[{"title": "Soviet–Afghan War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Soviet–Afghan_War", "kind": "web"},
                 {"title": "40th Army — Wikipedia", "url": "https://en.wikipedia.org/wiki/40th_Army", "kind": "web"},
                 {"title": "Operation Magistral — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Magistral", "kind": "web"},
                 {"title": "Operation Typhoon (1989) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Typhoon_(1989)", "kind": "web"},
                 {"title": "Geneva Accords (1988) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Geneva_Accords_(1988)", "kind": "web"},
                 {"title": "Ahmad Shah Massoud — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ahmad_Shah_Massoud", "kind": "web"},
                 {"title": "Mohammad Najibullah — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mohammad_Najibullah", "kind": "web"}],
        sides=[{"id": "sov", "name": "Soviet Union and Afghan government", "color": "#b91c1c",
                "polity": {"name": SU[0], "wikidata": SU[1]}},
               {"id": "muj", "name": "Afghan mujahideen", "color": "#15803d"}],
        units=[{"id": "sov-air", "side": "sov", "kind": "army", "label": "Soviet airborne and special forces"},
               {"id": "sov-n", "side": "sov", "kind": "army", "label": "40th Army, northern column"},
               {"id": "sov-w", "side": "sov", "kind": "army", "label": "40th Army, western column"},
               {"id": "muj-pj", "side": "muj", "kind": "group", "label": "Massoud's fighters"},
               {"id": "muj-e", "side": "muj", "kind": "group", "label": "Pakistan-based fighters"},
               {"id": "refugees", "side": "muj", "kind": "group", "label": "Afghan refugees"}],
        features=features,
    )
