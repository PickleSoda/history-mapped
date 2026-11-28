"""Battle of Moscow, 1941-42 — map story builder (schema 3, campaign).
Sources: Wikipedia "Battle of Moscow", read through `brief` and `research`.
Anchors: towns from OpenStreetMap-derived `places` points; Moscow, Tula and Vyazma from their Wikidata P625.
Reconstructed: army start positions, every advance and counter-offensive line, the front hulls and the pockets."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region

MOSCOW = (37.6175, 55.7506)
TULA = (37.617, 54.2)
VYAZMA = (34.285, 55.210)
BRYANSK = (34.366, 53.279)
MTSENSK = (36.576, 53.279)
KALININ = (35.895, 56.860)
MOZHAISK = (36.021, 55.506)
MALOYA = (36.459, 55.012)
NARO = (36.724, 55.384)
VOLOK = (35.958, 56.036)
KALUGA = (36.260, 54.510)
KLIN = (36.735, 56.335)
SOLN = (36.978, 56.185)
ISTRA = (36.860, 55.915)
KRASPOL = (37.426, 56.024)  # OSM suburb of Lobnya
KASHIRA = (38.150, 54.837)
VENEV = (38.266, 54.350)
STALINO = (38.29, 54.01)
RZHEV = (34.329, 56.257)
KHIMKI = (37.440, 55.892)
SUKH = (35.339, 54.101)

# reconstructed start positions, 1 Oct 1941
START_3PZ = (32.6, 55.2)
START_4PZ = (32.85, 53.95)
START_2PZ = (33.9, 51.67)
SEVSK = (34.5, 52.15)

# reconstructed areas: the Vyazma pocket lies just west of the town, the Bryansk ring around Bryansk
POCKET_V = hull((33.2, 55.3), (33.6, 55.55), (34.05, 55.4), (34.0, 55.05), (33.4, 54.95), km=18)
POCKET_B = hull((33.8, 53.55), (34.6, 53.5), (34.55, 52.95), (33.75, 52.9), km=18)
FRONT_START = hull((31.8, 56.0), (32.5, 56.0), (32.85, 55.2), (33.95, 51.6), (32.5, 51.6), (31.5, 54.0), km=15)
# German-held band in late November: a bulge to Klin and Krasnaya Polyana north-west of Moscow only
FRONT_NOV = merge_rings(hull(KALININ, VOLOK, KLIN, SOLN, KRASPOL, ISTRA, km=8),
                        hull(KALININ, VOLOK, MOZHAISK, NARO, MALOYA, (37.0, 53.9), km=16))
DE = ("Nazi Germany", "Q7318")
SU = ("Soviet Union", "Q15180")
ARMY_GRP = ("Army Group Centre", "Q158260")
WEST = ("Western Front", "Q848492")
BRY = ("Bryansk Front", "Q921618")
RESERVE = ("Reserve Front", "Q2599920")
A50 = ("50th Army", "Q4031673")
A49 = ("49th Army", "Q4031542")
A32 = ("32nd Army", "Q4030873")
P3 = ("3rd Panzer Army", "Q223458")
P4 = ("4th Panzer Army", "Q168248")
P2 = ("2nd Panzer Army", "Q210404")
ZHUKOV = ("Georgy Zhukov", "Q124617")
BOCK = ("Fedor von Bock", "Q70534")
STALIN = ("Joseph Stalin", "Q855")
HITLER = ("Adolf Hitler", "Q352")
BRAU = ("Walther von Brauchitsch", "Q57140")
RZHEV_Q = ("Battles of Rzhev", "Q261776")
MOSC_Q = ("Moscow", "Q649")
TULA_Q = ("Tula", "Q2770")
VYAZ_Q = ("Vyazma", "Q102307")

# route segments
N1 = [START_3PZ, (33.4, 55.95), (34.5, 55.8), VYAZMA, RZHEV, KALININ]  # round the north of the pocket
N2 = [KALININ, (36.2, 56.6), KLIN, SOLN, KRASPOL]
C1 = [START_4PZ, (33.9, 54.4), (34.45, 54.65), VYAZMA, MOZHAISK]  # up the east side of the pocket
C2 = [MOZHAISK, NARO, (37.0, 55.5)]
S1 = [START_2PZ, SEVSK, BRYANSK, MTSENSK, (36.9, 53.8), (37.4, 54.15)]
S2 = [(37.4, 54.15), STALINO, VENEV, KASHIRA]


def build() -> dict:
    st = Story()

    st.step("plans", "Hitler turns back to Moscow", "September 1941", """After the Kiev pocket cost the Red Army
        nearly 700,000 men, Hitler turned his attention to Moscow and gave Army Group Centre the task of taking
        the capital. Operation Typhoon committed three infantry armies, three panzer groups and an air fleet;
        German strength is put at anywhere from about 1.2 to nearly 2 million men. Facing them, the Western,
        Reserve and Bryansk Fronts held a line based on Vyazma and Bryansk, with about 1,250,000 men. Guderian
        wrote that fuel was short at the start and that some of his destroyed tanks had not been replaced.""",
            date=when(1941, 9, end=(1941, 9)),
            camera={"center": [35.0, 54.8], "zoom": 5.0},
            entities=[ent(*DE, role="attacker", show=True), ent(*SU, role="defender", show=True),
                      ent(*ARMY_GRP, role="German force for Typhoon"), ent(*BOCK, role="Army Group Centre commander"),
                      ent(*HITLER, role="overruled his generals earlier, then chose Moscow")])
    st.state("front", active=True, area=FRONT_START)
    st.put("p3", start=list(START_3PZ), at=list(START_3PZ))
    st.put("p4", start=list(START_4PZ), at=list(START_4PZ))
    st.put("p2", start=list(START_2PZ), at=list(START_2PZ))
    st.put("swest", start=[33.6, 55.25], at=[33.6, 55.25])
    st.put("sbry", start=[33.95, 53.05], at=[33.95, 53.05])

    st.step("typhoon", "Typhoon opens: the pincers close", "30 September – 10 October 1941", """The German
        advance resumed on 30 September, though some accounts date Typhoon from 2 October. The Fourth Panzer
        Group drove through the middle almost unopposed and divided, part going north to join the Third, part
        south to meet the Second near Bryansk. The defences were still being built and were overrun. On 10
        October the Third and Fourth Panzer Groups met at Vyazma, sealing several Soviet armies in a pocket just
        west of the city; a second ring formed around Bryansk. Surrounded units fought on and some broke out in
        small groups.""",
            date=when(1941, 9, end=(1941, 10)),
            camera={"center": [34.6, 54.4], "zoom": 5.4},
            entities=[ent(*P3, role="northern pincer"), ent(*P4, role="central pincer"),
                      ent(*P2, role="southern pincer"), ent(*WEST, role="encircled at Vyazma"),
                      ent(*BRY, role="encircled at Bryansk"), ent(*VYAZ_Q, role="site of the main pocket")])
    st.state("routen", active=True, line=chain(N1[:4]))
    st.state("routec", active=True, line=chain(C1[:4]))
    st.state("routes", active=True, line=chain(S1[:3]))
    st.state("vyazma", active=True, state="captured", by="de")
    st.state("bryansk", active=True, state="captured", by="de")
    st.state("pocketv", active=True, area=POCKET_V)
    st.state("pocketb", active=True, area=POCKET_B)
    st.put("p3", at=[34.35, 55.32], move="advance", via=[(33.4, 55.95), (34.5, 55.8)])
    st.put("p4", at=[34.4, 55.12], move="advance", via=[(33.9, 54.4), (34.45, 54.65)])
    st.put("p2", at=list(BRYANSK), move="advance", via=[SEVSK])
    st.put("swest", state="destroyed")
    st.put("sbry", state="destroyed")
    conj(st)
    st.note((34.0, 55.75), "Vyazma pocket sealed 10 Oct", "event")

    st.step("mtsensk", "Mud, T-34s and a thin Soviet screen", "6–12 October 1941", """On 6 October the 4th Panzer
        Division ran into an ambush near Mtsensk, where T-34s hidden in woods hit Panzer IVs from the flanks.
        The shock was great enough for the Wehrmacht to order a special investigation, but in 2012
        Niklas Zetterling argued that only one battlegroup was engaged and that the Germans lost just
        nine tanks. On 7 October the first snow melted into mud and slowed the panzers. The encircled armies
        tied down 28 German divisions, and Moscow gained time to bring in divisions from Siberia and the Far
        East.""",
            date=when(1941, 10, end=(1941, 10)),
            camera={"center": [36.2, 54.6], "zoom": 5.8},
            entities=[ent(*P2, role="checked near Mtsensk"), ent(*TULA_Q, role="next objective of Second Panzer")])
    st.state("routes", line=chain(S1[:4]))
    st.state("mtsensk", active=True, state="contested")
    st.hide("swest")
    st.hide("sbry")
    st.put("p2", at=list(MTSENSK), move="advance")
    st.put("sline", start=[36.0, 55.3], at=[36.0, 55.3])
    st.put("stula", start=list(TULA), at=list(TULA))
    conj(st)

    st.step("zhukov", "Zhukov takes the capital's defence", "10–17 October 1941", """Zhukov, recalled from
        Leningrad on 6 October, took command of the Western and Reserve Fronts on 10 October and ordered all
        available forces onto a strengthened Mozhaisk line. On 15 October Stalin sent the party, the General
        Staff and government offices to Kuibyshev, now Samara, and on 16–17 October much of Moscow's
        population tried to flee by train and road. Stalin himself publicly stayed in the city, which somewhat
        calmed the panic.""",
            date=when(1941, 10, end=(1941, 10)),
            entities=[ent(*ZHUKOV, role="took command 10 October"), ent(*STALIN, role="stayed in Moscow"),
                      ent(*SU, role="defender", show=True), ent(*MOSC_Q, role="capital under threat", show=True),
                      ent(*RESERVE, role="merged under Zhukov")])
    # German-held band in mid-October, short of the Mozhaisk line, which the Germans took on 18 October
    st.state("front", area=hull((34.3, 56.5), (34.8, 56.6), (35.3, 55.9), (36.6, 54.0), (35.2, 54.2), VYAZMA, km=14))
    st.state("moscow", active=True, state="held")
    st.state("mozhaiskline", active=True, area=hull((35.6, 56.6), VOLOK, MOZHAISK, MALOYA, KALUGA, km=14))
    st.put("sline", at=list(MOZHAISK), move="march")
    conj(st)

    st.step("mozhaisk", "The Mozhaisk line is broken", "13–31 October 1941", """On 13 October the Germans
        resumed the advance. They first bypassed the line, reaching Kalinin and Kaluga by 14 October, then
        attacked it head-on and took Mozhaisk and Maloyaroslavets on 18 October, Naro-Fominsk on 21 October and
        Volokolamsk on 27 October. Only some 90,000 Soviet soldiers held the line. Zhukov fell back behind the
        Nara. Guderian reached the outskirts of Tula on 26 October, was beaten off on 29 October, and on 31
        October the German army command halted offensive operations.""",
            date=when(1941, 10, end=(1941, 10)),
            camera={"center": [36.5, 55.4], "zoom": 6.0},
            entities=[ent(*P3, role="northern pincer"), ent(*P4, role="broke the line"),
                      ent(*P2, role="stopped at Tula"), ent(*A50, role="defended Tula with civilians"),
                      ent(*A49, role="defended Kaluga"), ent(*TULA_Q, role="held", show=True)])
    st.state("routen", line=chain(N1))
    st.state("routec", line=chain(C1, C2[:2]))
    st.state("routes", line=chain(S1))
    st.state("pocketv", active=False)
    st.state("pocketb", active=False)
    st.state("kalinin", active=True, state="captured", by="de")
    st.state("mozhaisk", active=True, state="captured", by="de")
    st.state("kaluga", active=True, state="captured", by="de")
    st.state("tula", active=True, state="held")
    st.state("front", area=hull(KALININ, VOLOK, MOZHAISK, NARO, MALOYA, KALUGA, (37.0, 53.9), km=20))
    st.put("p3", at=list(KALININ), move="advance", via=[RZHEV])
    st.put("p4", at=list(NARO), move="advance", via=[MOZHAISK])
    st.put("p2", at=[37.3, 54.2], move="attack", via=[(36.9, 53.8)])
    st.put("sline", at=[37.0, 55.6], move="retreat")
    st.put("stula", state="engaged")
    conj(st)

    st.step("pause", "A pause, a parade and frozen ground", "31 October – 15 November 1941", """The German command stood
        down to prepare a second offensive. Only a third of German motor vehicles ran, infantry divisions
        stood at a third to a half of strength, and warm clothing had not arrived. Stalin ordered the traditional parade in Red Square on 7 November, and the
        troops marched from it to the front. His preemptive counterattacks, made over Zhukov's objections,
        mostly failed and cost reserves. Soviet defence now stood in three rings around the city. By 15
        November the mud had frozen.""",
            date=when(1941, 10, end=(1941, 11)),
            entities=[ent(*MOSC_Q, role="parade held 7 November", show=True), ent(*STALIN, role="ordered the parade"),
                      ent(*SU, role="defender", show=True)])
    st.state("front", area=hull(KALININ, VOLOK, MOZHAISK, NARO, MALOYA, (37.0, 53.9), km=16))
    st.state("mozhaiskline", active=False)
    st.put("p2", state="ready")
    st.put("stula", state="ready")
    st.put("sshock", start=[38.5, 56.5], at=[38.0, 56.0], move="march")
    conj(st)

    st.step("north", "The northern pincer reaches Klin", "15–28 November 1941", """On 15 November the German
        tank armies attacked toward Klin, where reserves had been moved away for Stalin's counterattack at
        Volokolamsk. The front split between the 16th and 30th Armies. Klin fell on 23 November,
        Solnechnogorsk by 24 November, and Istra by 24 or 25 November. On 24 November the Istra reservoir dam
        was blown, and on 28 November six reservoirs and the Ivankovo reservoir were drained, partly flooding
        some 30 to 40 villages. A bridgehead over the Moscow-Volga Canal was thrown back by the 1st Shock
        Army.""",
            date=when(1941, 11, end=(1941, 11)),
            entities=[ent(*P3, role="advanced on Klin"), ent(*P4, role="northern pincer"),
                      ent(*ZHUKOV, role="held the front")])
    st.state("routen", line=chain(N1, N2))
    st.state("klin", active=True, state="captured", by="de")
    st.state("solnechnogorsk", active=True, state="captured", by="de")
    st.state("istra", active=True, state="captured", by="de")
    st.state("front", area=FRONT_NOV)
    st.put("p3", at=list(KRASPOL), move="advance", via=[KLIN, SOLN])
    st.put("p4", at=list(ISTRA), move="advance")
    st.put("sshock", at=[37.65, 56.25], move="attack")
    conj(st)

    st.step("south", "The southern pincer stalls at Tula and Kashira", "18 November – 1 December 1941", """On 18
        November Guderian's Second Panzer Army resumed the drive to encircle Tula, but its tired, unwarmed
        troops made only 5 to 10 km a day and were exposed to flank attacks from the 49th and 50th Armies. It
        took Stalinogorsk on 22 November and moved toward Kashira from 25 November. The 1st Guards Cavalry
        Corps, with armour and rocket launchers, threw it back about 40 km. Tula held. On 1 December a thrust
        along the Minsk highway near Naro-Fominsk also failed.""",
            date=when(1941, 11, end=(1941, 12)),
            entities=[ent(*P2, role="southern pincer"), ent(*A50, role="held Tula"), ent(*A49, role="flank attacks"),
                      ent(*TULA_Q, role="never taken", show=True)])
    st.state("routes", line=chain(S1, S2))
    st.state("stalinogorsk", active=True, state="captured", by="de")
    st.state("kashira", active=True, state="contested")
    st.put("p2", at=list(VENEV), move="advance", via=[STALINO])
    st.put("scav", start=[38.9, 54.9], at=list(KASHIRA), move="attack")
    conj(st)

    st.step("closest", "Within sight of Moscow", "27 November – 5 December 1941", """Just northwest of Moscow the
        Germans reached Krasnaya Polyana, little more than 29 km from the Kremlin, where officers could make out
        some of the capital's buildings through binoculars. On 2 December a reconnaissance battalion reached
        Khimki, the closest approach of the campaign. Both armies were badly depleted, some regiments down to
        150 to 200 riflemen. Europe's winter of 1941–42 was the coldest of the century, more than 130,000
        frostbite cases were reported among German soldiers, and on 5 December Guderian halted his troops,
        writing that the offensive had failed.""",
            date=when(1941, 11, end=(1941, 12)),
            entities=[ent(*MOSC_Q, role="closest approach 2 December", show=True), ent(*P3, role="northern pincer"),
                      ent(*BOCK, role="reported −45 °C on 30 November")])
    st.state("khimki", active=True, state="contested")
    st.state("kraspol", active=True, state="contested")
    st.note((37.44, 55.86), "Reconnaissance battalion at Khimki, 2 Dec", "event")

    st.step("counter", "The Soviet counter-offensive begins", "5–15 December 1941", """Stalin had moved over 18
        divisions, 1,700 tanks and 1,500 aircraft west after Richard Sorge reported that Japan was not about to
        invade. On 5 December the Kalinin Front attacked, and the Western and North-Western Fronts followed the
        next day. German intelligence had judged the Soviet reserves exhausted. Soviet forces retook
        Solnechnogorsk on 12 December and Klin on 15 December, while Guderian fell back toward Venev and
        Sukhinichi. Hitler's Directive 39 on 8 December ordered a defensive stance.""",
            date=when(1941, 12, end=(1941, 12)),
            entities=[ent(*ZHUKOV, role="planned the offensive"), ent(*WEST, role="attacked 6 December"),
                      ent(*HITLER, role="ordered a defence 8 December"), ent(*SU, role="counterattacking", show=True)])
    st.state("klin", state="held")
    st.state("solnechnogorsk", state="held")
    st.state("khimki", active=False)
    st.state("kraspol", active=False)
    st.state("kashira", state="held")
    st.state("front", area=hull(KALININ, (36.3, 56.35), (36.75, 55.9), NARO, MALOYA, (37.0, 54.0), MOZHAISK,
                                VOLOK, km=10))
    st.state("countern", active=True, line=chain([KRASPOL, SOLN, KLIN]))
    st.put("p3", at=[36.35, 56.28], move="retreat", via=[SOLN, KLIN])
    st.put("p4", at=list(VOLOK), move="retreat", via=[ISTRA])
    st.put("p2", at=list(SUKH), move="retreat", via=[(37.0, 54.2), (36.0, 54.1)])
    st.put("sshock", at=list(SOLN), move="attack")
    st.put("scav", at=list(VENEV), move="attack")
    conj(st)

    st.step("relief", "Tula relieved, Hitler forbids retreat", "14–28 December 1941", """Tula was relieved on 16
        December and the German XXXV Corps, covering Guderian's southern flank, was encircled and destroyed.
        On 14 December Halder and Kluge allowed a limited withdrawal west of the Oka, but on 20 December Hitler
        cancelled it and ordered every patch of ground held. Brauchitsch was removed on 19 December, Guderian
        and Hoepner by 25 December, and Bock officially for medical reasons. Soviet armies took Naro-Fominsk on
        26 December and Kaluga on 28 December.""",
            date=when(1941, 12, end=(1941, 12)),
            camera={"center": [37.0, 54.9], "zoom": 6.4},
            entities=[ent(*HITLER, role="took personal command"), ent(*BRAU, role="dismissed 19 December"),
                      ent(*TULA_Q, role="relieved 16 December", show=True), ent(*P2, role="Guderian dismissed")])
    st.state("kaluga", state="held")
    st.state("tula", state="recovered")
    st.state("mozhaisk", state="contested")
    st.state("counters", active=True, line=chain([KASHIRA, VENEV, (37.6, 54.2), KALUGA]))
    st.state("kalinin", state="recovered")
    st.state("istra", state="recovered")
    st.state("front", area=hull((35.6, 56.5), (36.1, 55.85), (36.3, 55.45), MALOYA, (35.9, 54.6), SUKH, (35.0, 55.3),
                                km=14))
    st.put("p3", at=[35.85, 56.3], move="retreat")
    conj(st)
    st.put("p4", at=[35.4, 55.6], move="retreat")
    st.put("stula", at=[37.3, 54.2], move="attack")
    st.put("sline", at=list(NARO), move="attack")
    conj(st)

    st.step("halt", "The offensive runs out of strength", "1–7 January 1942", """In the centre Soviet progress was
        slow: Maloyaroslavets fell on 2 January after ten days of fighting. Reserves ran low, and the offensive
        halted on 7 January, having pushed the Germans back 100 to 250 km from Moscow. A thrust to outflank
        the northern wing met strong opposition near Rzhev and formed a salient that lasted until March 1943.
        On 5 January Stalin announced a general spring offensive on several fronts, against Zhukov's
        objections.""",
            date=when(1942, 1, end=(1942, 1)),
            camera={"center": [35.8, 55.2], "zoom": 6.2},
            entities=[ent(*RZHEV_Q, role="followed on the northern flank"), ent(*STALIN, role="ordered further offensives"),
                      ent(*SU, role="held Moscow", show=True), ent(*DE, role="driven back 100 to 250 km", show=True)])
    st.state("maloya", active=True, state="held")
    st.state("rzhev", active=True, state="contested")
    st.state("front", area=hull(RZHEV, (35.2, 56.1), MOZHAISK, SUKH, (34.5, 54.5), VYAZMA, km=14))
    st.put("p3", at=[34.95, 56.0], move="retreat")
    conj(st)
    st.put("sline", at=list(MALOYA), move="attack")
    st.put("sshock", at=[35.6, 56.1], move="attack", via=[VOLOK])
    conj(st)

    features = [
        city("moscow", MOSCOW, "Moscow", side="su", name="Moscow", qid="Q649", kind="city"),
        city("tula", TULA, "Tula", side="su", name="Tula", qid="Q2770", kind="city"),
        city("vyazma", VYAZMA, "Vyazma", name="Vyazma", qid="Q102307", kind="city"),
        city("bryansk", BRYANSK, "Bryansk", kind="city"),
        city("mtsensk", MTSENSK, "Mtsensk", kind="town"),
        city("kalinin", KALININ, "Kalinin", kind="city"),
        city("mozhaisk", MOZHAISK, "Mozhaisk", kind="town"),
        city("kaluga", KALUGA, "Kaluga", kind="city"),
        city("klin", KLIN, "Klin", kind="town"),
        city("solnechnogorsk", SOLN, "Solnechnogorsk", kind="town"),
        city("istra", ISTRA, "Istra", kind="town"),
        city("kashira", KASHIRA, "Kashira", kind="town"),
        city("stalinogorsk", STALINO, "Stalinogorsk", kind="town"),
        city("khimki", KHIMKI, "Khimki", kind="town"),
        city("kraspol", KRASPOL, "Krasnaya Polyana", kind="village"),
        city("maloya", MALOYA, "Maloyaroslavets", kind="town"),
        city("rzhev", RZHEV, "Rzhev", kind="town"),
        march("routen", "Third Panzer Group advance (reconstructed)", chain(N1, N2), side="de"),
        march("routec", "Fourth Panzer Group and 4th Army advance (reconstructed)", chain(C1, C2), side="de"),
        march("routes", "Second Panzer Army advance (reconstructed)", chain(S1, S2), side="de"),
        march("countern", "Soviet counter-offensive, north (reconstructed)", chain([KRASPOL, SOLN, KLIN]), side="su"),
        march("counters", "Soviet counter-offensive, south (reconstructed)", chain([KASHIRA, VENEV, (37.6, 54.2), KALUGA]), side="su"),
        region("front", "front", "Front line (reconstructed)", FRONT_START, side="de"),
        region("pocketv", "affected", "Vyazma pocket", POCKET_V, side="su"),
        region("pocketb", "affected", "Bryansk pocket", POCKET_B, side="su"),
        region("mozhaiskline", "extent", "Mozhaisk defence line (reconstructed)", hull((35.6, 56.6), VOLOK, MOZHAISK, MALOYA, KALUGA, km=14), side="su"),
    ]
    # route features carry the full line at the end; state lines grow earlier
    return st.doc(
        schema=3, slug="battle-of-moscow", kind="campaign",
        entity={"name": "Battle of Moscow", "wikidata": "Q151290"},
        title="Battle of Moscow, 1941-42: Operation Typhoon and the Soviet counter-offensive",
        date_label="Oct 1941 – Jan 1942", year=1941,
        period={"start": {"year": 1941, "month": 9}, "end": {"year": 1942, "month": 1}},
        camera={"center": [35.8, 55.0], "zoom": 5.2},
        intro="""In autumn 1941 Army Group Centre launched Operation Typhoon, the German offensive to take
            Moscow. Panzer groups north, centre and south broke the Soviet fronts at Vyazma and Bryansk between
            30 September and 10 October, taking hundreds of thousands of prisoners, then pushed through the
            Mozhaisk line and on to within sight of the capital. Mud, fuel shortages, a rebuilt
            Western Front under Zhukov and the Tula garrison slowed them, and in early December, in severe cold
            and with both armies badly depleted, the German advance stopped. On 5 December Soviet armies,
            strengthened by divisions from Siberia and the Far East, struck back and drove the Germans 100 to
            250 km from the city by 7 January 1942.""",
        outcome="""A Soviet victory: Moscow was held and the German armies thrown back, ending hopes of a quick
            victory in the east.""",
        uncertainty="""Unit start positions, every advance line and counter-offensive line, the front hulls, the pockets
            and the Mozhaisk line are reconstructions from the narrative, not surveyed boundaries. German and
            Soviet strength and loss figures differ widely between sources. Operation Typhoon is usually dated
            from 30 September 1941, sometimes from 2 October. Sources disagree on the day the Germans resumed
            their advance against the Mozhaisk line (13 or 15 October) and on how severe the Mtsensk reversal was.
            Temperature records also vary. The story stops at the end of the counter-offensive and does not
            follow later Rzhev fighting in detail.""",
        legend=[{"swatch": "#444444", "label": "German advance (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Soviet counter-offensive (reconstructed)", "style": "line"},
                {"swatch": "#9ca3af", "label": "German-held ground (reconstructed)", "style": "fill"}],
        sources=[{"title": "Battle of Moscow — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Moscow", "kind": "web"}],
        sides=[{"id": "de", "name": "Germany", "color": "#444444", "polity": {"name": DE[0], "wikidata": DE[1]}},
               {"id": "su", "name": "Soviet Union", "color": "#b91c1c", "polity": {"name": SU[0], "wikidata": SU[1]}}],
        units=[{"id": "p3", "side": "de", "kind": "army", "label": "3rd Panzer Group"},
               {"id": "p4", "side": "de", "kind": "army", "label": "4th Panzer Group"},
               {"id": "p2", "side": "de", "kind": "army", "label": "2nd Panzer Army"},
               {"id": "swest", "side": "su", "kind": "army", "label": "Western and Reserve Fronts"},
               {"id": "sbry", "side": "su", "kind": "army", "label": "Bryansk Front"},
               {"id": "sline", "side": "su", "kind": "army", "label": "16th, 5th and 43rd Armies"},
               {"id": "stula", "side": "su", "kind": "army", "label": "50th Army at Tula"},
               {"id": "sshock", "side": "su", "kind": "army", "label": "1st Shock Army"},
               {"id": "scav", "side": "su", "kind": "army", "label": "1st Guards Cavalry Corps"}],
        features=features,
    )
