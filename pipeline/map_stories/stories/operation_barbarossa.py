"""Operation Barbarossa, 22 June - 5 December 1941 - map story builder (schema 3, campaign).
Sources: the Wikipedia articles on Operation Barbarossa, the Battle of Smolensk, the Battle of Uman, the Battle of Kiev,
the Siege of Leningrad, the Battle of Moscow, read through `brief` and `research`.
Anchors: city points from the places lookup (OSM); battle sites from their P625 (Smolensk, Uman, Kyiv, Leningrad).
Reconstructed: every army-group route, unit position between named places, and the shaded Axis-held areas.

SUPPORT:
border: Operation Barbarossa > lead; Operation Barbarossa > German preparations
opening: Operation Barbarossa > Invasion; Operation Barbarossa > Belorussia
minsk: Operation Barbarossa > Belorussia
baltic: Operation Barbarossa > Baltic countries
southwest: Operation Barbarossa > Ukraine and Moldavia
arctic: Operation Barbarossa > Northern Finland; Operation Barbarossa > Northeast Finland
rear: Operation Barbarossa > German preparations; Operation Barbarossa > War crimes
smolensk: Battle of Smolensk (1941) > lead; Operation Barbarossa > Belorussia
uman: Operation Barbarossa > Offensive towards central Russia; Battle of Uman > lead; Battle of Uman > Prelude
leningrad: Operation Barbarossa > Leningrad; Operation Barbarossa > Karelia; Siege of Leningrad > lead
kyiv: Operation Barbarossa > Kiev; Operation Barbarossa > Offensive towards central Russia; Battle of Kiev (1941) > lead; Battle of Kiev (1941) > Destruction of the pocket
azov: Operation Barbarossa > Sea of Azov
typhoon: Operation Barbarossa > Battle of Moscow; Battle of Moscow > lead; Battle of Moscow > Battles of Vyazma and Bryansk; Battle of Bryansk > lead
mud: Operation Barbarossa > Battle of Moscow; Battle of Moscow > Failed pincer
moscow: Operation Barbarossa > Battle of Moscow; Operation Barbarossa > Aftermath; Battle of Moscow > Failed pincer
"""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# places (lon, lat)
BREST = (23.685, 52.094)
BIALYSTOK = (23.147, 53.128)
MINSK = (27.562, 53.902)
VILNIUS = (25.283, 54.687)
KAUNAS = (23.904, 54.898)
DAUGAVPILS = (26.516, 55.871)
RIGA = (24.105, 56.949)
PSKOV = (28.334, 57.817)
PSKOV_N = (28.7, 58.1)         # conjectural: north of Pskov, short of the Luga line (9 July)
LUGA = (29.85, 58.74)          # conjectural: the Luga River line
LENINGRAD_W = (29.9, 59.65)    # conjectural: southern approaches, "within 11 km" in September
LENINGRAD = (30.319, 59.930)   # Siege of Leningrad P625
SHLISSELBURG = (31.034, 59.940)
SMOLENSK = (32.045, 54.783)    # Battle of Smolensk P625
VYAZMA = (34.285, 55.210)
BRYANSK = (34.367, 53.242)
ORYOL = (36.100, 52.968)
MOZHAYSK = (36.021, 55.506)
KHIMKI = (37.440, 55.892)
MOSCOW = (37.617, 55.751)
TULA = (37.618, 54.193)
LVIV = (24.032, 49.842)
UMAN_BATTLE = (30.667, 48.583)  # Battle of Uman P625
KYIV = (30.516, 50.454)         # Battle of Kiev P625
KREMENCHUK = (33.4, 49.07)      # conjectural Dnieper crossing
KHARKIV = (36.231, 49.992)
IASI = (27.584, 47.162)
PETSAMO = (31.212, 69.548)
MURMANSK = (33.075, 68.971)
SALLA = (29.196, 66.969)       # Kuoloyarvi P625: old Salla, Soviet side of the 1940 border
PEREKOP = (33.693, 46.162)     # Perekop P625: the isthmus into the Crimea

AGN0 = (22.0, 55.1)
AGC0 = (22.9, 52.3)
AGS0 = (23.0, 50.6)
NOR1_0 = (29.9, 69.5)
NOR2_0 = (27.3, 66.8)
LITSA = (32.0, 69.35)          # conjectural
KAYRALY = (30.2, 66.75)        # conjectural
FIN0 = (28.6, 61.3)
FIN1 = (30.0, 60.6)            # conjectural: old frontier on the isthmus
DESNA = (33.3, 51.8)           # conjectural
EAST_KYIV = (33.0, 50.2)       # conjectural meeting point
AZOV_N = (36.0, 47.9)          # conjectural: north of the Sea of Azov
MOS_W = (36.7, 55.7)

AGN1 = [AGN0, KAUNAS, DAUGAVPILS]
AGN2 = [DAUGAVPILS, PSKOV, LUGA]
AGN3 = [LUGA, (30.0, 59.2), LENINGRAD_W]
AGC1 = [AGC0, BREST, (25.5, 52.9), MINSK]
AGC2 = [MINSK, (29.8, 54.2), SMOLENSK]
AGC3 = [SMOLENSK, VYAZMA, MOZHAYSK]
AGC4 = [MOZHAYSK, (37.0, 55.82)]
AGS1 = [AGS0, (26.0, 50.5), (29.7, 50.3)]
PG1A = [(29.7, 50.3), (30.2, 49.4), UMAN_BATTLE]
PG1B = [UMAN_BATTLE, KREMENCHUK, EAST_KYIV]
PG1C = [EAST_KYIV, (34.8, 48.7), AZOV_N]
PG2A = [SMOLENSK, (33.0, 53.2), DESNA, EAST_KYIV]
PG2B = [EAST_KYIV, (34.5, 51.6), ORYOL]
NOR1 = [NOR1_0, PETSAMO, LITSA]
NOR2 = [NOR2_0, SALLA, KAYRALY]

DE = ("Nazi Germany", "Q7318")
SU = ("Soviet Union", "Q15180")
RO = ("Kingdom of Romania", "Q203493")
FI = ("Finland", "Q33")
HU = ("Kingdom of Hungary", "Q171150")
SK = ("Slovak Republic", "Q154401")

BORDER_PTS = [KAUNAS, RIGA, PSKOV, MINSK, (28.0, 48.6), LVIV, BREST]


def build() -> dict:
    st = Story()
    mid_a = hull(*BORDER_PTS, km=20)
    # reconstructed Axis-held ground from September, joined from small hulls so the shading
    # does not bridge the unconquered ground between the Leningrad and Moscow fronts
    KYIV_ZONE = merge_rings(hull(RIGA, LUGA, (34.0, 54.5), (34.5, 50.8), KREMENCHUK, (30.0, 48.0), LVIV, BREST, KAUNAS, km=25),
                            hull(PSKOV, LUGA, LENINGRAD_W, km=20))
    AZOV_ZONE = merge_rings(KYIV_ZONE, hull(KREMENCHUK, (34.5, 50.8), KHARKIV, AZOV_N, (30.0, 48.0), km=25),
                            hull((30.0, 48.0), AZOV_N, PEREKOP, km=15))
    TYPHOON_ZONE = merge_rings(AZOV_ZONE, hull((34.0, 54.5), SMOLENSK, VYAZMA, BRYANSK, ORYOL, (34.5, 50.8), km=25))
    MUD_ZONE = merge_rings(TYPHOON_ZONE, hull(VYAZMA, MOZHAYSK, (37.0, 53.6), ORYOL, BRYANSK, km=25))
    MOSCOW_ZONE = merge_rings(MUD_ZONE, hull(VYAZMA, MOZHAYSK, (37.0, 55.82), km=8))

    # 1
    st.step("border", "Armies on the border", "Before 22 June 1941", """By the third week of February 1941, 680,000 German soldiers had gathered on the Romanian-Soviet frontier, and in all upwards of 3 million German troops and about 690,000 Axis soldiers were secretly moved to the Soviet border regions. Eventually 3.8 million Axis personnel stood on a front of about 2,900 kilometres, split into Army Norway and Army Groups North, Centre and South. Their goal was to take the country west of a line from Arkhangelsk to Astrakhan. Stalin doubted that Germany would attack only two years after the Molotov-Ribbentrop Pact, and Soviet preparation was slow. The start, planned for 15 May, slipped to 22 June.""",
            date=when(1941, 6),
            entities=[ent(*DE, role="invading power", show=True), ent(*SU, role="invaded power", show=True),
                      ent(*RO, role="ally of Germany", show=True), ent(*FI, role="ally of Germany", show=True),
                      ent(*HU, role="ally of Germany"), ent(*SK, role="ally of Germany")])
    for fid in ("agnroute", "agcroute", "agsroute"):
        st.state(fid, active=True)
    st.state("agnroute", line=chain([AGN0, AGN0]))
    st.put("agn", at=list(AGN0))
    st.put("agc", at=list(AGC0))
    st.put("agsn", at=list(AGS0))
    st.put("agss", at=[26.8, 47.0])
    st.put("nor1", at=list(NOR1_0))
    st.put("nor2", at=list(NOR2_0))
    st.put("fin", at=list(FIN0))
    st.put("nw", at=[23.5, 55.8])
    st.put("w", at=list(BIALYSTOK))
    st.put("sw", at=[24.6, 50.2])

    # 2
    st.step("opening", "The attack of 22 June", "22 June 1941", """At about 01:00 on Sunday 22 June, Soviet border districts were alerted by a directive to bring forces to readiness while avoiding provocations, but most units had not received it when the attack began. A German deserter had crossed the lines the evening before and warned of an attack; Stalin was told, but apparently took it for disinformation. At about 03:15 the Axis opened with the bombing of major cities in Soviet-occupied Poland and an artillery barrage along the whole front, and air raids reached as far as Kronstadt and Sevastopol. In the first hours the Luftwaffe destroyed the Western Front's air force on the ground, and on the same day 2nd Panzer Group crossed the Bug and bypassed the fortress at Brest.""",
            date=when(1941, 6, 22),
            entities=[ent(*DE, show=True), ent(*SU, show=True), ent("Adolf Hitler", "Q352", role="ordered the invasion"),
                      ent("Joseph Stalin", "Q855", role="Soviet leader")])
    st.put("agc", at=[23.6, 52.2], move="attack")
    st.put("agn", at=[22.9, 55.0], move="attack")
    st.put("agsn", at=[24.0, 50.5], move="attack")
    st.state("brest", active=True)
    st.note(offset_pt(BREST, -60), "Bug crossed; Brest bypassed", "event")

    # 3
    st.step("minsk", "Encirclement at Minsk", "22 June - early July 1941", """Army Group Centre struck from Poland into Belorussia. The 2nd Panzer Group drove on Minsk and the 3rd towards Vilnius, which its forward units reached on the evening of 23 June. The Western Front's armoured counterstroke towards Grodno on 24-25 June ran into infantry, anti-tank fire and air attack and was beaten by the night of 25 June. On 27 June the two panzer groups met near Minsk, which fell the next day, enclosing most of the Western Front in two pockets, near Bialystok and west of Minsk. German reports claimed 324,000 prisoners. Stalin relieved the front commander, Pavlov, on 30 June; he was tried and executed on 22 July.""",
            date=when(1941, 6, 22, end=(1941, 7)),
            entities=[ent("Battle of Białystok–Minsk", "Q327061", role="encirclement battle"),
                      ent("Dmitry Pavlov", "Q342557", role="Western Front commander"),
                      ent("Fedor von Bock", "Q70534", role="Army Group Centre commander")])
    st.state("agcroute", line=chain(AGC1))
    st.put("agc", at=[27.3, 53.85], move="advance", via=[(25.5, 52.9)])
    st.put("w", at=[25.3, 53.1], move="retreat")
    st.state("minsk", active=True, state="captured", by="de")
    st.state("bialystok", active=True)
    st.state("axiszone", active=True, area=hull(KAUNAS, BREST, MINSK, VILNIUS, km=25))

    # 4
    st.step("baltic", "Through the Baltic to Pskov", "22 June - 9 July 1941", """Army Group North attacked the Soviet Northwestern Front and broke through its 8th and 11th Armies. A Soviet counterattack by two mechanised corps against 4th Panzer Group was defeated. On 26 June Manstein's LVI Panzer Corps reached the Western Dvina first and took a bridgehead, so the Soviet river line could not be held, and on 29 June the front was told to fall back to the Stalin Line. Army Group North attacked that line on 2 July and took Pskov on 8 July. The 4th Panzer Group had by then advanced about 450 kilometres and stood about 250 kilometres from Leningrad. On 9 July it began its attack on the Luga River defences.""",
            date=when(1941, 6, 22, end=(1941, 7)),
            entities=[ent("Army Group North", "Q163084", role="axis group"),
                      ent("Wilhelm Ritter von Leeb", "Q70546", role="Army Group North commander")])
    st.hide("w")
    st.state("agnroute", line=chain(AGN1, [DAUGAVPILS, PSKOV, PSKOV_N]))
    st.put("agn", at=list(PSKOV_N), move="advance", via=[KAUNAS, DAUGAVPILS, PSKOV])
    st.put("nw", at=list(LUGA), move="retreat", via=[DAUGAVPILS])
    conj(st)
    st.state("pskov", active=True, state="captured", by="de")
    st.state("axiszone", area=hull(*BORDER_PTS[:-1], BREST, PSKOV_N, km=25))

    # 5
    st.step("southwest", "Tank battles in Ukraine and Moldavia", "22 June - 9 July 1941", """Only the northern section of Army Group South attacked on 22 June, and the terrain slowed its assault. The 1st Panzer Group and 6th Army broke through the Soviet 5th Army. From the night of 23 June Soviet mechanised corps hit the 1st Panzer Group's flanks, but they went in piecemeal and were defeated. A larger counterattack on 26 June by three more corps, fielding 1,649 tanks, was beaten off in four days, and on 30 June Stavka ordered the Southwestern Front back to the Stalin Line. In the south, the Romanian 3rd and 4th Armies and the German 11th Army entered Soviet Moldavia on 2 July, but their advance stalled on 9 July between the Prut and the Dniester.""",
            date=when(1941, 6, 22, end=(1941, 7)),
            entities=[ent("Army Group South", "Q266893", role="axis group"),
                      ent("Gerd von Rundstedt", "Q70527", role="Army Group South commander"),
                      ent(*RO, role="supplied the southern section", show=True)])
    st.state("agsroute", line=chain(AGS1))
    st.put("agsn", at=[29.7, 50.3], move="advance", via=[(26.0, 50.5)])
    conj(st)
    st.put("sw", at=[30.25, 50.4], move="retreat", via=[(26.5, 50.1)])
    st.put("agss", at=[28.4, 47.8], start=[26.8, 47.0], move="advance")
    st.state("iasi", active=True)
    st.state("axiszone", area=hull(*BORDER_PTS[:-1], BREST, PSKOV_N, (28.4, 47.8), (29.7, 50.2), km=25))

    # 6
    st.step("arctic", "The Arctic front", "29 June - August 1941", """Finland had asked to stay neutral unless attacked first. German aircraft used Finnish air bases from 22 June and Germany occupied the Petsamo area the same day. The Soviet Union bombed Finnish cities on 25 June, and that night the Finnish parliament decided on war. Operation Silver Fox aimed at Murmansk by two thrusts. Mountain Corps Norway crossed at Petsamo on 29 June and was halted in mid-July at the Litsa River, where the front stagnated. A second thrust took Salla on 8 July and was stopped near Kayraly; the Finnish III Corps reached Kestenga on 7 August before Soviet reinforcements ended the advance. The main Finnish army began to retake Karelia.""",
            date=when(1941, 6, 29, end=(1941, 8)),
            entities=[ent(*FI, role="entered the war on 25 June", show=True),
                      ent("Operation Silver Fox", "Q313442", role="drive on Murmansk"),
                      ent("Carl Gustaf Emil Mannerheim", "Q152306", role="Finnish commander")])
    st.state("norroute", active=True, line=chain(NOR1))
    st.state("nor2route", active=True, line=chain(NOR2))
    st.put("nor1", at=list(LITSA), move="advance", via=[PETSAMO])
    st.put("nor2", at=list(KAYRALY), move="advance", via=[SALLA])
    conj(st)
    st.state("petsamo", active=True, state="captured", by="de")
    st.state("salla", active=True, state="captured", by="de")
    st.state("murmansk", active=True)

    # 7
    st.step("rear", "Plans for the occupied east", "From June 1941", """The campaign was also planned as an ideological war. Generalplan Ost planned the removal of the native Slavic peoples by mass deportation, Germanisation, enslavement and genocide. German forces in the rear, mostly Waffen-SS and Einsatzgruppen units, were to counter partisan activity in conquered territory and to execute captured Soviet political commissars and Jews. On 17 June Heydrich briefed Einsatzgruppen commanders on eliminating Jews in Soviet territories. Holocaust historian Raul Hilberg puts the number of Jews murdered by the mobile killing operations at 1,400,000; by the end of July the Germans were regularly killing women and children. An estimated two million Soviet prisoners of war died of starvation during Barbarossa alone. Collective punishment was authorised against partisan attacks: where a perpetrator could not be quickly identified, burning villages and mass executions were considered acceptable reprisals.""",
            date=when(1941, 7),
            entities=[ent(*DE, role="occupying power", show=True), ent(*SU, role="occupied", show=True)])
    st.state("occupied", active=True, area=hull(KAUNAS, BREST, MINSK, PSKOV, LVIV, RIGA, km=20))
    for uid in ("nor1", "nor2", "fin"):
        st.hide(uid)
    for fid in ("norroute", "nor2route", "petsamo", "salla", "murmansk"):
        st.state(fid, active=False)

    # 8
    st.step("smolensk", "Smolensk and the supply problem", "10 July - 10 September 1941", """On 29 June Hitler, through Brauchitsch, had told Bock to halt the panzers until the infantry caught up, but Guderian ignored the instruction with the tacit support of Bock and Halder, and the panzer groups resumed their offensive on 2 July. The next battle was fought around Smolensk, about 400 kilometres west of Moscow; the Ostheer had advanced 500 kilometres in the 18 days since the invasion. Just east of the city the Soviet 16th, 19th and 20th Armies were encircled and destroyed, though many men of the 19th and 20th Armies escaped. The battle was a German operational success, but supply lines were stretched to the limit. Soviet counterattacks failed yet slowed the Germans and bought time.""",
            date=when(1941, 7),
            entities=[ent("Battle of Smolensk", "Q162357", role="encirclement battle"),
                      ent("Army Group Centre", "Q158260", role="axis group"),
                      ent("Walther von Brauchitsch", "Q57140", role="army commander-in-chief")])
    st.state("agcroute", line=chain(AGC1, AGC2))
    st.put("agc", at=[32.5, 54.7], move="advance", via=[(29.8, 54.2)])
    conj(st)
    st.state("smolenskbattle", active=True, state="contested")
    st.state("axiszone", area=hull(*BORDER_PTS[:-1], BREST, PSKOV_N, SMOLENSK, (29.7, 50.2), (28.4, 47.8), km=25))

    # 9
    st.step("uman", "Uman", "15 July - 8 August 1941", """By mid-July German forces were within a few kilometres of Kyiv, below the Pripyat Marshes. The 1st Panzer Group then went south while the 17th Army struck east, and Soviet armies were trapped near Uman. The battle ran from 15 July to 8 August. While the pocket was eliminated, the tanks turned north and crossed the Dnieper. The advance of the German 11th Army from the Soviet-Romanian border had meanwhile been held up by Soviet counterblows, and its attack from the south towards Vinnytsia was postponed. By August the Luftwaffe's serviceable strength was shrinking as the Soviet air force recovered, and it struggled to keep local air superiority.""",
            date=when(1941, 7, end=(1941, 8)),
            entities=[ent("Battle of Uman", "Q327078", role="encirclement battle")])
    st.put("pg1", at=list(UMAN_BATTLE), start=[29.7, 50.3], move="advance", via=[(30.2, 49.4)])
    conj(st)
    st.state("umanbattle", active=True, state="contested")
    st.state("agsroute", line=chain(AGS1, PG1A))

    # 10
    st.step("leningrad", "Towards Leningrad", "August - September 1941", """For the final attack on Leningrad, 4th Panzer Group was reinforced with tanks from Army Group Centre. On 8 August the panzers broke through, and by the end of the month 4th Panzer Group was within 48 kilometres of the city; the Finns had pushed southeast on both sides of Lake Ladoga to the old frontier. About 400,000 residents worked on fortifications, and 160,000 joined the Red Army. On 7 September the 20th Motorised Division took Shlisselburg, and the land routes to the city were cut. Hitler ordered the city destroyed with no prisoners taken, and Army Group North began its final push on 9 September, reaching within 11 kilometres. Casualties mounted and the push slowed, so Hitler ordered the city starved rather than stormed. The siege lasted over two years.""",
            date=when(1941, 8, end=(1941, 9)),
            entities=[ent("Siege of Leningrad", "Q151860", role="siege begun in September"),
                      ent(*FI, role="advanced to the old frontier", show=True)])
    st.state("agnroute", line=chain(AGN1, AGN2, AGN3))
    st.put("agn", at=list(LENINGRAD_W), move="advance", via=[LUGA, (30.0, 59.2)])
    st.put("nw", at=[30.4, 59.8], move="retreat")
    st.put("fin", at=list(FIN1), move="advance")
    conj(st)
    st.state("axiszone", area=hull(*BORDER_PTS[:-1], BREST, LUGA, LENINGRAD_W, SMOLENSK, (29.7, 50.2), (28.4, 47.8), km=20))
    st.state("leningradsiege", active=True, state="contested")
    st.state("shlisselburg", active=True, state="captured", by="de")

    # 11
    st.step("kyiv", "The Kyiv encirclement", "August - 26 September 1941", """Before an attack on Moscow, Hitler's armies finished the operation at Kyiv. Half of Army Group Centre swung south behind the Kyiv position: the 2nd Panzer Group, diverted from the centre, crossed the Desna, while Army Group South moved north from its Dnieper bridgehead. The encirclement was complete on 16 September, and about ten days of fighting followed; Kyiv itself was taken on 19 September. Official German reports claimed about 665,000 prisoners, while the official Soviet history judged it unlikely that there were more than 222,000. The 5th, 21st, 26th and 37th Armies, with 43 divisions, were destroyed. Some German units had lost upwards of 75 percent of their men, but the victory encouraged the belief that Operation Typhoon, the attack on Moscow, could still succeed.""",
            date=when(1941, 8, end=(1941, 9)),
            entities=[ent("Battle of Kiev", "Q162284", role="encirclement battle"),
                      ent("Kyiv", "Q1899", role="capital of the Ukrainian SSR")])
    st.hide("sw")
    st.put("pg2", at=list(EAST_KYIV), start=list(SMOLENSK), move="advance", via=[(33.0, 53.2), DESNA])
    conj(st)
    st.put("pg1", at=[32.6, 50.1], move="advance", via=[KREMENCHUK])
    conj(st)
    st.state("kyivbattle", active=True, state="captured", by="de")
    st.state("axiszone", area=KYIV_ZONE)

    st.state("occupied", active=True, area=hull(RIGA, PSKOV, SMOLENSK, EAST_KYIV, UMAN_BATTLE, LVIV, BREST, KAUNAS, km=20))

    # 12
    st.step("azov", "Sea of Azov and the Donbas", "26 September - October 1941", """With Kyiv taken, Army Group South advanced east and south towards the Donbas industrial region and the Crimea. On 26 September two Soviet armies of the Southern Front attacked on the northern shore of the Sea of Azov against elements of the German 11th Army, which was advancing into the Crimea. On 1 October Kleist's 1st Panzer Army swept south to encircle them. By 7 October the Soviet 9th and 18th Armies were cut off, and four days later they were destroyed, with 106,332 men captured. Two-thirds of the Southern Front's troops were dead or captured in four days. That opened the way to Kharkov, taken on 24 October, and the Donbas the same month.""",
            date=when(1941, 9, end=(1941, 10)),
            entities=[ent("Army Group South", "Q266893", role="axis group", show=False)])
    st.state("agsroute", line=chain(AGS1, PG1A, PG1B, PG1C))
    st.put("pg1", at=list(AZOV_N), move="advance", via=[(34.5, 49.0)])
    conj(st)
    st.put("agsn", at=list(KHARKIV), move="advance", via=[(32.0, 50.0), (34.0, 50.2)])
    conj(st)
    st.hide("agss")
    st.put("a11", at=[33.8, 45.95], start=[33.55, 46.5], move="advance", via=[PEREKOP])
    conj(st)
    st.state("kharkiv", active=True, state="captured", by="de")
    st.state("axiszone", area=AZOV_ZONE)

    st.state("occupied", active=True, area=hull(RIGA, PSKOV, SMOLENSK, EAST_KYIV, KHARKIV, AZOV_N, UMAN_BATTLE, LVIV, BREST, KAUNAS, km=20))

    # 13
    st.step("typhoon", "Operation Typhoon", "30 September - October 1941", """After Kyiv the Red Army no longer outnumbered the Germans, and Stalin could field 800,000 men in 83 divisions at Moscow, of which no more than 25 were fully effective. Operation Typhoon began on 30 September. The 2nd Panzer Group, returning from the south, took Oryol, and three days later pushed on to Bryansk, where the Soviet 3rd and 13th Armies were encircled. To the north, the 3rd and 4th Panzer Groups took Vyazma and trapped four armies. The pocket yielded over 500,000 prisoners, bringing the total since the invasion to three million, and left the Soviets 90,000 men and 150 tanks for Moscow's defence. On 13 October 3rd Panzer Group came within 140 kilometres, and Moscow was put under martial law.""",
            date=when(1941, 10),
            entities=[ent("Battle of Moscow", "Q151290", role="Typhoon was its German offensive"),
                      ent("Battle of Bryansk", "Q4870577", role="encirclement battle")])
    st.hide("pg1")
    st.put("pg2", at=list(ORYOL), move="advance", via=[(34.5, 51.6)])
    conj(st)
    st.put("agc", at=list(VYAZMA), move="advance", via=[(33.2, 54.9)])
    conj(st)
    st.put("mos", at=list(MOS_W), start=list(MOS_W))
    st.state("agcroute", line=chain(AGC1, AGC2, [SMOLENSK, VYAZMA]))
    st.state("oryol", active=True, state="captured", by="de")
    st.state("bryansk", active=True, state="captured", by="de")
    st.state("vyazma", active=True, state="captured", by="de")
    st.state("axiszone", area=TYPHOON_ZONE)

    st.state("occupied", active=True, area=hull(RIGA, PSKOV, VYAZMA, ORYOL, KHARKIV, AZOV_N, UMAN_BATTLE, LVIV, BREST, KAUNAS, km=20))

    # 14
    st.step("mud", "Mud, a pause and the last push", "October - November 1941", """Almost from the start of Typhoon the weather worsened: rain and then snow turned the unpaved roads to mud, which slowed the Germans, while the Soviet T-34, with its wider tracks, coped better. Supply deteriorated and on 31 October the army command halted Typhoon to reorganise. In little over a month the Soviets raised eleven new armies, including 30 divisions of Siberian troops freed from the Far East after intelligence said Japan was no threat, and over 1,000 tanks and 1,000 aircraft arrived. When the ground froze the Germans resumed on 15 November, with only 135,000 of 600,000 trucks still running. In the south, near Tula, Siberian units with the 49th and 50th Armies inflicted a defeat on the 2nd Panzer Group on 22 November. In the north, 4th Panzer Group pushed the Soviet 16th Army back and crossed the Moscow Canal.""",
            date=when(1941, 10, end=(1941, 11)),
            entities=[ent("Georgy Zhukov", "Q124617", role="Soviet commander at Moscow"),
                      ent("Moscow", "Q649", role="Soviet capital")])
    st.put("agc", at=list(MOZHAYSK), move="advance")
    st.put("pg2", at=[37.0, 53.6], move="advance", via=[(36.5, 53.2)])
    conj(st)
    st.put("mos", at=[37.35, 55.76], move="retreat")
    conj(st)
    st.state("tula", active=True, state="contested")
    st.state("mozhaysk", active=True)
    st.state("axiszone", area=MUD_ZONE)
    st.state("agcroute", line=chain(AGC1, AGC2, AGC3))

    # 15
    st.step("moscow", "At the gates of Moscow", "2-5 December 1941", """On 2 December part of the 258th Infantry Division advanced to within 24 kilometres of Moscow, and a reconnaissance battalion reached Khimki, about 8 kilometres from the city and some 30 kilometres from the Kremlin, the closest German approach to Moscow. The Wehrmacht was not equipped for severe winter warfare, and weather had largely grounded the Luftwaffe. Newly created Soviet units of over 500,000 men halted the offensive by 5 December, and the same day a counterattack of some 1.1 million men and 58 divisions began. It halted on 7 January 1942, having pushed the German armies back 100 to 250 kilometres. The German Army's invasion had cost over 830,000 men, and on 19 December Hitler relieved Brauchitsch and took command himself.""",
            date=when(1941, 12),
            entities=[ent("Battle of Moscow", "Q151290", role="battle won by the Soviet side"),
                      ent("Georgy Zhukov", "Q124617", role="Soviet commander"),
                      ent(*SU, role="repelled the attack", show=True)])
    st.put("agc", at=[37.0, 55.82], move="advance")
    st.put("mos", at=[37.2, 55.78], move="attack")
    conj(st)
    st.state("axiszone", area=MOSCOW_ZONE)
    st.state("khimki", active=True, state="contested")
    st.state("moscow", active=True, state="held")
    st.state("agcroute", line=chain(AGC1, AGC2, AGC3, AGC4))

    features = [
        city("brest", BREST, "Brest", name="Brest"),
        city("bialystok", BIALYSTOK, "Białystok", name="Białystok"),
        city("minsk", MINSK, "Minsk", name="Minsk", qid="Q2280"),
        city("pskov", PSKOV, "Pskov", name="Pskov"),
        city("iasi", IASI, "Iași", name="Iași"),
        city("petsamo", PETSAMO, "Petsamo", name="Petsamo"),
        city("salla", SALLA, "Salla", name="Kuoloyarvi", qid="Q4247371"),
        city("murmansk", MURMANSK, "Murmansk", name="Murmansk"),
        city("shlisselburg", SHLISSELBURG, "Shlisselburg", name="Shlisselburg"),
        city("kharkiv", KHARKIV, "Kharkiv", name="Kharkiv"),
        city("oryol", ORYOL, "Oryol", name="Oryol"),
        city("bryansk", BRYANSK, "Bryansk", name="Bryansk"),
        city("vyazma", VYAZMA, "Vyazma", name="Vyazma", qid="Q102307"),
        city("mozhaysk", MOZHAYSK, "Mozhaysk", name="Mozhaysk"),
        city("tula", TULA, "Tula", name="Tula"),
        city("khimki", KHIMKI, "Khimki", name="Khimki"),
        city("moscow", MOSCOW, "Moscow", name="Moscow", qid="Q649"),
        site("smolenskbattle", SMOLENSK, "Smolensk", "Battle of Smolensk", "Q162357"),
        site("umanbattle", UMAN_BATTLE, "Uman", "Battle of Uman", "Q327078"),
        site("kyivbattle", KYIV, "Kyiv", "Battle of Kiev", "Q162284"),
        site("leningradsiege", LENINGRAD, "Leningrad", "Siege of Leningrad", "Q151860"),
        march("agnroute", "Army Group North (reconstructed)", chain(AGN1, AGN2, AGN3), side="de"),
        march("agcroute", "Army Group Centre (reconstructed)", chain(AGC1, AGC2, AGC3, AGC4), side="de"),
        march("agsroute", "Army Group South (reconstructed)", chain(AGS1, PG1A, PG1B, PG1C), side="de"),
        march("norroute", "Mountain Corps Norway (reconstructed)", chain(NOR1), side="de"),
        march("nor2route", "Salla thrust (reconstructed)", chain(NOR2), side="de"),
        region("axiszone", "extent", "Axis-held ground (approximate)", mid_a, side="de"),
        region("occupied", "extent", "Rear areas under German administration (approximate)",
               hull(KAUNAS, BREST, MINSK, PSKOV, LVIV, RIGA, km=20), side="de"),
    ]
    return st.doc(
        schema=3, slug="operation-barbarossa", kind="campaign",
        entity={"name": "Operation Barbarossa", "wikidata": "Q83055"},
        title="Operation Barbarossa, 1941", date_label="22 June - 5 December 1941", year=1941,
        period={"start": {"year": 1941, "month": 6}, "end": {"year": 1941, "month": 12}},
        camera={"center": [31.0, 58.5], "zoom": 3.9},
        intro="On Sunday 22 June 1941 Nazi Germany and several European allies invaded the Soviet Union along a front of about 2,900 kilometres. More than 3.8 million Axis troops took part. The goal was to seize the territory up to a line between Arkhangelsk and Astrakhan, destroy the Red Army in the border region, and take the agricultural and mineral resources of Ukraine and Belorussia and the oil of the Caucasus. The invasion also put into action Nazi Germany's ideological goals of eradicating communism and repopulating the western Soviet Union with Germans under Generalplan Ost, which planned the removal of the native Slavic peoples by mass deportation, Germanisation, enslavement and genocide. Three army groups struck towards Leningrad, Moscow and Kyiv, while Army Norway and the Finnish army fought in the Arctic and in Karelia. By early December the advance had stalled in front of Moscow and the Red Army counterattacked.",
        outcome="The Axis took large areas but failed to destroy the Soviet Union or reach the Arkhangelsk-Astrakhan line, and the Red Army's counterattack began on 5 December.",
        uncertainty="Army-group routes, unit positions between named places, the shaded areas, the Dnieper crossing and the Litsa and Kayraly positions are reconstructed. Strength ranges: 3,350-3,795 German tanks; 2,770-4,389 German aircraft (2,770-5,369 in the Axis frontline count); 2.6-2.9 million Soviet personnel. Smolensk is dated 10 July-10 September in Soviet histories, 8-31 July in German historiography and 8 July-5 August by the OKH. The Uman pocket held three Soviet armies by one account, the 6th and 12th Armies by another. Kyiv is dated from 23 August or from 7 July to 26 September. At Kyiv, Soviet losses are given as 452,720 men and 3,867 guns and mortars; another account has 452,700 men and 2,642 guns and mortars trapped in the pocket and 700,544 Southwestern Front casualties, including 480,000 prisoners. Leningrad's land routes were cut on 7 September by one account, on 8 September, when the siege began, by another. Typhoon is dated from 30 September or from 2 October. Oryol falls before Bryansk in one account; in another a German corps moves on to Oryol after Bryansk. German assessments put Vyazma and Bryansk prisoners at 673,000, recent research at 514,000. Shirer argued the Balkan delay jeopardised the campaign; Beevor wrote that most historians accept it made little difference. Casualties are put at over 8 million in all; total military casualties at over 1,000,000 Axis and 4,500,000 Soviet. The toll of two million prisoners of war starved during Barbarossa is an estimate.",
        legend=[{"swatch": "#374151", "label": "Axis advance (reconstructed)", "style": "line"},
                {"swatch": "#9ca3af", "label": "Area held by the Axis (approximate)", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Soviet forces", "style": "dot"}],
        sources=[{"title": "Operation Barbarossa - Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Barbarossa", "kind": "web"},
                 {"title": "Battle of Smolensk (1941) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Smolensk_(1941)", "kind": "web"},
                 {"title": "Battle of Kiev (1941) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Kiev_(1941)", "kind": "web"},
                 {"title": "Battle of Uman - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Uman", "kind": "web"},
                 {"title": "Siege of Leningrad - Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Leningrad", "kind": "web"},
                 {"title": "Battle of Moscow - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Moscow", "kind": "web"}],
        sides=[{"id": "de", "name": "Axis", "color": "#374151", "polity": {"name": DE[0], "wikidata": DE[1]}},
               {"id": "su", "name": "Soviet Union", "color": "#b91c1c", "polity": {"name": SU[0], "wikidata": SU[1]}}],
        units=[
            {"id": "agn", "side": "de", "kind": "army", "label": "Army Group North"},
            {"id": "agc", "side": "de", "kind": "army", "label": "Army Group Centre"},
            {"id": "agsn", "side": "de", "kind": "army", "label": "Army Group South"},
            {"id": "agss", "side": "de", "kind": "army", "label": "11th Army and Romanian armies"},
            {"id": "a11", "side": "de", "kind": "army", "label": "German 11th Army"},
            {"id": "pg1", "side": "de", "kind": "army", "label": "1st Panzer Group"},
            {"id": "pg2", "side": "de", "kind": "army", "label": "2nd Panzer Group"},
            {"id": "nor1", "side": "de", "kind": "army", "label": "Mountain Corps Norway"},
            {"id": "nor2", "side": "de", "kind": "army", "label": "XXXVI Corps and Finnish III Corps"},
            {"id": "fin", "side": "de", "kind": "army", "label": "Finnish Army"},
            {"id": "nw", "side": "su", "kind": "army", "label": "Northwestern Front"},
            {"id": "w", "side": "su", "kind": "army", "label": "Western Front"},
            {"id": "sw", "side": "su", "kind": "army", "label": "Southwestern Front"},
            {"id": "mos", "side": "su", "kind": "army", "label": "Moscow defenders"},
        ],
        features=features,
    )


def offset_pt(p, km):
    """A point `km` kilometres east (negative: west) of p."""
    return [p[0] + km / 66.0, p[1]]
