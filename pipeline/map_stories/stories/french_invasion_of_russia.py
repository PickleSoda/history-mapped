"""French invasion of Russia, 1812 — map story builder (schema 3, campaign).
Sources: the Wikipedia article "French invasion of Russia" (sections on the crossing, Vilnius, Smolensk,
Borodino, Moscow and the retreat), read through `brief` and `research`; town points from OSM/Wikidata
(`places`), battle sites from their P625 (Borodino, Smolensk, Maloyaroslavets, Berezina).
Reconstructed: every march line (waypoints along the main roads), the unit positions between named places,
Bagration's and Barclay's retreat lines, and the hulls of ground held by the French."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

KAUNAS = (23.904, 54.898)
VILNIUS = (25.283, 54.687)
MINSK = (27.562, 53.902)
MIR = (26.466, 53.454)
MOGILEV = (30.343, 53.909)
POLOTSK = (28.768, 55.485)
VITEBSK = (30.207, 55.193)
SMOLENSK = (32.046, 54.781)
KRASNY = (31.439, 54.569)
ORSHA = (30.429, 54.511)
DOROGOBUZH = (33.299, 54.915)
VYAZMA = (34.300, 55.210)
BORODINO = (35.817, 55.517)
MOZHAYSK = (36.021, 55.506)
MOSCOW = (37.617, 55.751)
TARUTINO = (36.93, 55.11)
PODOLSK = (37.545, 55.431)
PAKHRA = (37.273, 55.430)   # Krasnaya Pakhra, on the way from Podolsk to Tarutino
ASHMYANY = (25.937, 54.425)
BERAZINO = (28.994, 53.835)  # Davout's crossing of the Berezina on the way to Mogilev
LIOZNA = (30.796, 55.023)
LYUBAVICHI = (30.956, 54.833)
RASASNA = (30.879, 54.644)  # Dnieper crossing, 14 August
BOBR = (29.274, 54.342)
TAURAGE = (22.290, 55.253)  # Tauroggen
MALO = (36.458, 55.022)
BEREZINA = (28.355, 54.325)
BORISOV = (28.512, 54.224)
SMORGON = (26.398, 54.482)
TILSIT = (21.888, 55.081)
KONIGSBERG = (20.509, 54.711)
RIGA = (24.105, 56.949)
GRODNO = (23.834, 53.683)
DRISSA = (28.00, 55.78)

# Waypoints (reconstructed along the roads)
ADV1 = [(23.4, 54.85), KAUNAS, VILNIUS]
ADV2 = [VILNIUS, (27.3, 55.0), (28.8, 55.0), VITEBSK]
ADV3 = [VITEBSK, LIOZNA, LYUBAVICHI, RASASNA, KRASNY, SMOLENSK]
ADV4 = [SMOLENSK, DOROGOBUZH, VYAZMA, BORODINO, MOZHAYSK, MOSCOW]
RET1 = [MOSCOW, (37.0, 55.35), MALO]
RET2 = [MALO, MOZHAYSK, VYAZMA, DOROGOBUZH, SMOLENSK]
RET3 = [SMOLENSK, KRASNY, ORSHA, BORISOV, BEREZINA]
RET4 = [BEREZINA, SMORGON, VILNIUS, KAUNAS]
RIGHT1 = [(22.9, 53.1), GRODNO, MIR, MINSK, MOGILEV]
DAVOUT = [VILNIUS, ASHMYANY, MINSK, BERAZINO, MOGILEV]
# Ground held: the western hull, and from Moscow on a corridor along the Smolensk-Moscow road only
WEST = hull(KAUNAS, VILNIUS, MINSK, MOGILEV, SMOLENSK, VITEBSK, POLOTSK, km=45)
ROAD = hull(SMOLENSK, DOROGOBUZH, VYAZMA, MOZHAYSK, MOSCOW, km=20)
# November: the depots at Polotsk, Vitebsk and Minsk are lost; only the retreat road is held
RETREAT_ROAD = merge_rings(hull(SMOLENSK, KRASNY, ORSHA, BORISOV, km=25), hull(BORISOV, SMORGON, VILNIUS, KAUNAS, km=25))
FR = ("First French Empire", "Q71084")
RU = ("Russian Empire", "Q34266")
WAR = ("Duchy of Warsaw", "Q152115")
P = lambda p: [p[0], p[1]]


def build() -> dict:
    st = Story()

    st.step("neman", "Across the Neman", "24 June 1812",
            """On 24 June 1812 the first wave of the Grande Armée, drawn from France and its allies and put by different historians
at 400,000 to 500,000 men, began to cross the Neman. Around noon Napoleon crossed with the Imperial Guard on one of three pontoon
bridges near Kaunas, and Murat's cavalry and three corps followed toward Vilnius. Macdonald's corps, half of it Prussian,
crossed downstream at Tilsit; Jerome Bonaparte's wing would cross later, near Grodno in the south. Opposite stood Barclay de
Tolly's First Western Army around Vilnius and Bagration's Second Army to the south, together about 180,000 to 220,000 men. When
the news reached Barclay, orders went out to Bagration and Platov to take the offensive.""",
            date=when(1812, 6, 24), camera={"center": [25.0, 54.5], "zoom": 5.4},
            entities=[ent(*FR, role="invaders", show=True), ent(*RU, role="defender", show=True),
                      ent(*WAR, role="launch base", show=True), ent("Napoleon", "Q517", role="commander")])
    st.state("route", active=True, line=chain(ADV1[:2]))
    st.state("kaunas", active=True)
    st.state("vilnius", active=True)
    st.state("tilsit", active=True)
    st.state("grodno", active=True)
    st.put("main", at=P(ADV1[0]))
    st.put("right", at=P(RIGHT1[0]))
    st.put("mac", at=P(TILSIT))
    st.put("north", at=P((24.2, 55.0)))
    st.put("rus1", at=P(VILNIUS))
    st.put("rus2", at=P((24.6, 53.0)))

    st.step("vilnius", "The empty road to Vilnius", "28 June 1812",
            """Napoleon pushed on over dirt tracks through birch woods and marshes, in stifling heat and heavy rain. He reached
Vilnius on 28 June after only light skirmishing, but more than 5,000 dead horses lay in his wake, and for lack of horses up to a
hundred guns and five hundred artillery wagons had to be left behind. Barclay had already withdrawn toward Drissa. Napoleon
expected Balashov to sue for peace, but Balashov demanded that the French recross the Neman before any talks. On the night of
29 June a violent thunderstorm turned the roads to mire and threw the supply trains on the Vilnius-Kaunas road into disorder.
Typhus appeared among the troops within days of the crossing.""",
            date=when(1812, 6, 25, end=(1812, 6, 30)), entities=[ent(*FR, show=True), ent(*RU, show=True)])
    st.state("route", line=chain(ADV1))
    st.put("main", at=P(VILNIUS), move="advance")
    st.put("right", at=P(GRODNO), move="march")
    st.put("north", at=P((25.6, 55.0)), move="march")
    st.put("rus1", at=P(DRISSA), move="retreat", via=[P((26.5, 55.3))])
    st.put("mac", at=P((22.4, 55.6)), move="march")
    conj(st)
    st.note(P((24.6, 54.8)), "Thunderstorm 29-30 June; supply trains stall", "event")

    st.step("minsk", "Bagration slips away", "July 1812",
            """Davout's First Corps left Vilnius on 1 July and took Minsk a week later, trying to cut Bagration off from Barclay.
Jerome's wing crossed near Grodno on 1 July and advanced slowly, and on 6 July Napoleon secretly gave Davout command of the
right wing. The Battle of Mir was a tactical victory for the Russians, as Jerome let Platov escape by committing too few of
Poniatowski's troops; criticised by Davout, Jerome went home at the end of the month. Davout crossed the Berezina and defeated
Bagration at Mogilev, but the Second Army was not cut off and moved on toward Smolensk.""",
            date=when(1812, 7, 1, end=(1812, 7, 31)), entities=[ent(*FR, show=True), ent("Louis-Nicolas Davout", "Q158778", role="commanded the right wing"),
                      ent(*RU, show=True)])
    st.state("route2", active=True, line=chain(DAVOUT))
    st.state("minsk", active=True)
    st.state("mogilev", active=True)
    st.put("right", at=P(MOGILEV), move="march", via=[P(MIR), P(MINSK)])
    st.put("rus2", at=P((29.8, 53.3)), move="retreat", via=[P((27.0, 52.6))])
    conj(st)

    st.step("vitebsk", "Vitebsk and the northern flank", "July - August 1812",
            """Napoleon marched on Vitebsk, where the first sizable clash came at Ostrovno on 25 July, but Barclay again drew away
toward Smolensk. In the north Oudinot and St-Cyr, with Bavarians among them, kept Wittgenstein at a distance around Polotsk
for two months and never saw Moscow. Macdonald's corps, half of it Prussian, edged into Courland toward Riga without taking
it. The French now held a wide band of Lithuania and Belarus, but each week of forced marching cost thousands of men to
sickness, desertion and lack of fodder.""",
            date=when(1812, 7, 25, end=(1812, 8, 10)), camera={"center": [28.0, 55.0], "zoom": 5.2},
            entities=[ent(*FR, show=True), ent(*RU, show=True)])
    st.state("route", line=chain(ADV1, ADV2))
    st.state("vitebsk", active=True)
    st.state("polotsk", active=True)
    st.state("riga", active=True)
    st.state("held", active=True, area=hull(VILNIUS, MINSK, VITEBSK, POLOTSK, KAUNAS, km=45))
    st.put("main", at=P(VITEBSK), move="advance", via=[P(ADV2[1]), P(ADV2[2])])
    st.put("north", at=P(POLOTSK), move="march", via=[P((27.2, 55.2))])
    st.put("mac", at=P((24.6, 56.4)), move="march", via=[P((23.0, 56.0))])
    st.put("rus1", at=P((31.2, 54.95)), move="retreat", via=[P(VITEBSK)])
    conj(st)

    st.step("smolensk", "Smolensk", "16-18 August 1812",
            """On 14 August the French crossed the Dnieper, and Ney and Murat won the first battle at Krasny. At Smolensk Barclay's
and Bagration's armies had finally joined, and Davout's corps rejoined the main army. After fighting on 16-18 August, Barclay
withdrew his troops from the burning city in the middle of the night, and the Russians left to the east. Junot, sent to bypass
the Russian flank, lost his way and arrived late at Valutino. The French held the city, but the Russian armies remained
intact, and Napoleon was now far from his base on the Neman.""",
            date=when(1812, 8, 16, end=(1812, 8, 18)), camera={"center": [31.0, 54.8], "zoom": 6.0},
            entities=[ent("Battle of Smolensk", "Q1071578", role="battle"), ent(*FR, show=True), ent(*RU, show=True)])
    st.state("route", line=chain(ADV1, ADV2, ADV3))
    st.state("smolensk-site", active=True)
    st.state("held", area=WEST)
    st.put("main", at=P(SMOLENSK), move="advance", via=[P(p) for p in ADV3[1:-1]])
    st.put("right", at=P((31.7, 54.5)), move="march", via=[P(ORSHA)])
    st.put("rus2", at=P((32.5, 54.75)), move="retreat", via=[P((31.2, 53.8))])
    st.put("rus1", at=P((32.6, 54.82)), move="retreat")
    st.hide("mac")
    conj(st)

    st.step("borodino", "Borodino", "7 September 1812",
            """Kutuzov, who had replaced Barclay as commander-in-chief after Smolensk, made a stand at Borodino, west of Mozhaysk.
There on 7 September more than 250,000 men fought the bloodiest single day of the Napoleonic Wars, with at least 70,000
casualties. The French took the main positions but failed to destroy the Russian army, and Napoleon would not commit his Guard.
About a third of his men were dead or wounded. Bagration was mortally wounded and died later in the month. Kutuzov withdrew the
next day, leaving the road to Moscow open.""",
            date=when(1812, 9, 7), camera={"center": [35.6, 55.4], "zoom": 7.0},
            entities=[ent("Battle of Borodino", "Q184320", role="the campaign's largest battle"), ent("Mikhail Kutuzov", "Q185801", role="Russian commander"),
                      ent("Pyotr Bagration", "Q239260", role="Russian general, mortally wounded"), ent(*FR, show=True), ent(*RU, show=True)])
    st.state("route", line=chain(ADV1, ADV2, ADV3, ADV4[:4]))
    st.state("borodino-site", active=True, state="contested")
    st.hide("rus2")
    st.hide("right")
    st.hide("north")
    st.put("main", at=P((35.76, 55.49)), move="advance", via=[P(DOROGOBUZH), P(VYAZMA)])
    st.put("rus1", at=P((35.88, 55.53)), move="retreat", via=[P((34.0, 55.1))])
    conj(st)

    st.step("moscow", "Moscow", "14 September 1812",
            """The Russian council at Fili on 13 September agreed to give up Moscow without a fight, and the city of roughly 270,000
people was evacuated. Napoleon entered on the 14th, expecting a delegation that never came. Within 48 hours three quarters of
Moscow was reduced to ashes by arson. The occupation led Alexander I to decide that France and Russia could not live in peace,
and no peace offer came. Kutuzov withdrew to the southeast of the city, then turned west toward Podolsk, and on 19 September
Murat lost sight of him.""",
            date=when(1812, 9, 14, end=(1812, 9, 19)), camera={"center": [36.8, 55.4], "zoom": 7.0},
            entities=[ent("Moscow", "Q649", role="occupied city"), ent("Joachim Murat", "Q151173", role="vanguard commander"), ent(*FR, show=True), ent(*RU, show=True)])
    st.state("route", line=chain(ADV1, ADV2, ADV3, ADV4))
    st.state("moscow", active=True, state="burning")
    st.state("held", area=merge_rings(WEST, ROAD))
    st.put("main", at=P(MOSCOW), move="advance", via=[P(MOZHAYSK)])
    st.put("rus1", at=P(PODOLSK), move="retreat", via=[P((37.85, 55.55))])
    conj(st)

    st.step("tarutino", "Waiting in Moscow", "September - October 1812",
            """Kutuzov camped at Tarutino from 3 October, controlling the roads to Kaluga and Medyn, and refused a general battle.
From there he could draw food and reinforcements from the southern provinces, watch the arms workshops at Tula and Briansk, and
keep touch with Tormasov and Chichagov. Napoleon stayed five weeks hoping for a reply from the tsar, encouraged by the fine,
warm autumn. Murat, facing Kutuzov, complained of the lack of food and fodder and lost some 200 men a day as prisoners, and on
18 October Bennigsen surprised his camp at Winkovo.""",
            date=when(1812, 10, 3, end=(1812, 10, 18)), camera={"center": [36.8, 55.4], "zoom": 7.0},
            entities=[ent("Mikhail Kutuzov", "Q185801", role="avoided battle"), ent(*FR, show=True), ent(*RU, show=True)])
    st.state("tarutino", active=True)
    st.put("rus1", at=P(TARUTINO), move="march", via=[P(PAKHRA)])
    conj(st)

    st.step("maloyaroslavets", "Maloyaroslavets", "19-24 October 1812",
            """On 19 October Napoleon left Moscow with about 108,000 men, his cavalry almost destroyed. He aimed south by the Old
Kaluga road, through untouched country and away from his own devastated line of advance. At Maloyaroslavets on 24 October
Kutuzov blocked that way, and the French turned back to the Smolensk road they had already ravaged. From this point the retreat
was a race against hunger, while Cossacks under Platov, Orlov-Denisov and Davydov struck at stragglers and foragers.""",
            date=when(1812, 10, 19, end=(1812, 10, 26)), camera={"center": [36.8, 55.3], "zoom": 7.2},
            entities=[ent("Battle of Maloyaroslavets", "Q598090", role="battle"), ent("Mikhail Kutuzov", "Q185801", role="blocked the road"), ent(*FR, show=True), ent(*RU, show=True)])
    st.state("route-ret", active=True, line=chain(RET1))
    st.state("malo-site", active=True, state="contested")
    st.state("held", area=merge_rings(WEST, hull(SMOLENSK, DOROGOBUZH, VYAZMA, MOZHAYSK, km=20)))
    st.put("main", at=P(MALO), move="retreat", via=[P((37.0, 55.35))])
    st.put("rus1", at=P((36.3, 54.95)), move="march")
    conj(st)

    st.step("smolensk-road", "The Smolensk road in the snow", "November 1812",
            """Back along the old road, the army met defeats at Vyazma and Krasny, and from 6 November snow and frost trapped men,
guns and transport. At Dorogobuzh in early November Napoleon heard that General Malet had tried a coup in France. The Russians seized the depots at
Polotsk, Vitebsk and Minsk. Cavalrymen walked, guns and wagons were abandoned, and horses were eaten. The union with Victor,
Oudinot and Dabrowski at the Bobr brought the numbers back to about 49,000 combatants and 40,000 stragglers.""",
            date=when(1812, 11, 1, end=(1812, 11, 24)), camera={"center": [32.5, 54.9], "zoom": 5.8},
            entities=[ent(*FR, show=True), ent(*RU, show=True)])
    st.state("route-ret", line=chain(RET1, RET2, RET3[:4]))
    st.state("krasny", active=True)
    st.state("orsha", active=True)
    st.state("held", area=RETREAT_ROAD)
    st.put("main", at=P(ORSHA), move="retreat", via=[P(MOZHAYSK), P(VYAZMA), P(DOROGOBUZH), P(SMOLENSK), P(KRASNY)])
    st.put("rus1", at=P((32.5, 54.7)), move="pursuit", via=[P((34.6, 55.0)), P((33.3, 54.8))])
    conj(st)
    st.put("north", start=P((28.8, 55.1)), at=P(BOBR), state="ready", move="march", via=[P((29.0, 54.75))])
    conj(st)

    st.step("berezina", "The Berezina", "26-29 November 1812",
            """At Borisov the Russians had destroyed the bridge over the Berezina. A thaw left the ice unsafe, so Eblé's engineers
bridged the river upstream at Studienka from 25 November, while Wittgenstein closed in from the north and Chichagov's army held
the far bank. Russian guns and attacks on both banks cost the remnants heavily: David Chandler put the toll at 20,000 to 30,000
combatants and probably as many as 30,000 non-combatants. Some 40,000 men got away with Napoleon, so the escape can be called a
French strategic success, but it was the last major battle of the campaign, and from the Berezina the retreat became flight.""",
            date=when(1812, 11, 26, end=(1812, 11, 29)), camera={"center": [28.40, 54.29], "zoom": 8.8},
            entities=[ent("Battle of the Berezina", "Q555839", role="last major battle of the campaign"), ent(*FR, show=True), ent(*RU, show=True)])
    st.state("route-ret", line=chain(RET1, RET2, RET3))
    st.state("berezina-site", active=True, state="contested")
    st.state("borisov", active=True)
    st.state("held", active=False)
    st.put("main", at=P(BEREZINA), move="retreat", via=[P(BOBR), P(BORISOV)])
    st.hide("north")  # joined the main army at the Bobr
    st.hide("rus1")  # Kutuzov's main army stayed some 64 km east and was not engaged
    st.put("witt", start=P((28.8, 54.85)), at=P((28.50, 54.30)), move="pursuit", via=[P((28.6, 54.55))])
    conj(st)
    st.put("chich", start=P((28.25, 54.12)), at=P((28.30, 54.28)), move="march")  # west bank, south of Brili
    conj(st)

    st.step("end", "Out of Russia", "December 1812",
            """The survivors struggled west through Smorgon and Vilnius to the Neman, and on 14 December the main army left
Russian territory. Counts vary widely: one estimate has only 112,000 of 612,000 combatants coming back to the frontier, and
the 19th-century historian Bogdanovich put Russian dead at about 210,000. On 18 December Macdonald fell back toward
Konigsberg with Wittgenstein in pursuit, and at the end of the month his Prussian general Yorck, isolated, accepted the
neutralisation of his troops, a decision with enormous consequences.""",
            date=when(1812, 12, 1, end=(1812, 12, 31)), camera={"center": [25.0, 54.8], "zoom": 5.4},
            entities=[ent("Ludwig Yorck von Wartenburg", "Q65432", role="Prussian general who neutralised his corps"), ent(*FR, show=True), ent(*RU, show=True)])
    st.state("route-ret", line=chain(RET1, RET2, RET3, RET4))
    st.state("konigsberg", active=True)
    st.put("main", at=P(KAUNAS), move="retreat", via=[P(SMORGON), P(VILNIUS)])
    st.put("mac", start=P((24.6, 56.4)), at=P(KONIGSBERG), state="ready", move="retreat", via=[P((22.4, 55.2))])
    st.put("rus1", at=P(VILNIUS), state="ready", move="pursuit", via=[P(BORISOV), P(SMORGON)])
    conj(st)
    st.put("witt", at=P(TAURAGE), move="pursuit", via=[P(VILNIUS)])
    conj(st)
    st.hide("chich")

    features = [
        city("kaunas", KAUNAS, "Kaunas", name="Kaunas", kind="city"),
        city("vilnius", VILNIUS, "Vilnius", name="Vilnius", qid="Q216", kind="city"),
        city("tilsit", TILSIT, "Tilsit", name="Tilsit", kind="town"),
        city("grodno", GRODNO, "Grodno", name="Grodno", kind="city"),
        city("minsk", MINSK, "Minsk", name="Minsk", kind="city"),
        city("mogilev", MOGILEV, "Mogilev", name="Mogilev", kind="city"),
        city("vitebsk", VITEBSK, "Vitebsk", name="Vitebsk", kind="city"),
        city("polotsk", POLOTSK, "Polotsk", name="Polotsk", kind="city"),
        city("riga", RIGA, "Riga", name="Riga", kind="city"),
        city("moscow", MOSCOW, "Moscow", name="Moscow", qid="Q649", kind="city"),
        city("krasny", KRASNY, "Krasny", name="Krasny", kind="town"),
        city("orsha", ORSHA, "Orsha", name="Orsha", kind="town"),
        city("borisov", BORISOV, "Borisov", name="Borisov", kind="town"),
        city("konigsberg", KONIGSBERG, "Konigsberg", name="Königsberg", qid="Q4120832", kind="city"),
        city("tarutino", TARUTINO, "Tarutino camp", name="Tarutino", kind="site"),
        site("smolensk-site", (32.05, 54.783), "Battle of Smolensk, 1812", "Battle of Smolensk", "Q1071578"),
        site("borodino-site", (35.817, 55.517), "Battle of Borodino, 1812", "Battle of Borodino", "Q184320"),
        site("malo-site", (36.458, 55.022), "Battle of Maloyaroslavets, 1812", "Battle of Maloyaroslavets", "Q598090"),
        site("berezina-site", (28.355, 54.325), "Battle of the Berezina, 1812", "Battle of the Berezina", "Q555839"),
        march("route", "Grande Armee advance, June-September", chain(ADV1, ADV2, ADV3, ADV4), route_kind="campaign"),
        march("route2", "Davout's march to Minsk and Mogilev, July", chain(DAVOUT), route_kind="campaign"),
        march("route-ret", "Retreat, October-December", chain(RET1, RET2, RET3, RET4), route_kind="campaign"),
        region("held", "extent", "Ground held behind the French line", hull(VILNIUS, MINSK, VITEBSK, POLOTSK, KAUNAS, km=45), side="f"),
    ]
    return st.doc(
        schema=3, slug="french-invasion-of-russia", kind="campaign",
        entity={"name": "French Invasion of Russia", "wikidata": "Q179250"},
        title="French invasion of Russia, 1812", date_label="June - December 1812", year=1812,
        period={"start": {"year": 1812, "month": 6, "day": 24}, "end": {"year": 1812, "month": 12}},
        camera={"center": [29.5, 55.0], "zoom": 4.6},
        intro="""On 24 June 1812 Napoleon crossed the Neman with the largest army Europe had yet seen, a multinational Grande Armee
of roughly 400,000 to 500,000 men, to force the Russian Empire back into the blockade of Britain. The Russians, outnumbered at the start,
refused a decisive battle and drew the invaders deep into Belarus and western Russia. Smolensk fell in August, and the bloody
stand at Borodino on 7 September opened the way to Moscow, which Napoleon entered on 14 September. But the city burned, the tsar
did not negotiate, and the army that left on 19 October was worn away on the road back by hunger, Cossack raids and, from
November, snow and frost. Follow the advance, the
capture of Moscow and the long retreat to the Neman.""",
        outcome="Russian victory: the Grande Armee was destroyed, with around a million soldiers and civilians dead, and Napoleon's hold on central Europe began to loosen.",
        uncertainty="""All march lines and unit positions between named places are reconstructed from the road network and the narrative, as is the
hull of ground held by the French. Bagration's and Barclay's retreat paths, the north-flank positions near Polotsk and Riga and
the Tarutino camp point and the Wittgenstein and Chichagov positions at the Berezina are approximate. Strengths and casualties vary widely between sources: the French and allied
total is given as 600,000-685,000 men and losses as 580,000-630,000, while Russian casualties are given as about 410,000, with about
210,000 dead (Bogdanovich); another count puts Russian losses at about 250,000 men. One estimate, without a named source, has about
40,000 of Napoleon's army saved at the Berezina, while another count gives 33,000 as the French strength there. Kutuzov's appointment in place of
Barclay is dated 20 August in one account and 29 August in another, so the story gives no day.""",
        legend=[{"swatch": "#1d4ed8", "label": "French and allied advance and retreat (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Ground held by the French", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Russian armies", "style": "dot"}],
        sources=[{"title": "French invasion of Russia — Wikipedia", "url": "https://en.wikipedia.org/wiki/French_invasion_of_Russia", "kind": "web"},
                 {"title": "Battle of the Berezina — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Berezina", "kind": "web"},
                 {"title": "Council at Fili — Wikipedia", "url": "https://en.wikipedia.org/wiki/Council_at_Fili", "kind": "web"}],
        sides=[{"id": "f", "name": "Grande Armee", "color": "#1d4ed8", "polity": {"name": FR[0], "wikidata": FR[1]}},
               {"id": "r", "name": "Russian Empire", "color": "#b91c1c", "polity": {"name": RU[0], "wikidata": RU[1]}}],
        units=[{"id": "main", "side": "f", "kind": "army", "label": "Napoleon and the main army"},
               {"id": "right", "side": "f", "kind": "army", "label": "Right wing (Jerome, then Davout)"},
               {"id": "north", "side": "f", "kind": "army", "label": "Oudinot and St-Cyr"},
               {"id": "mac", "side": "f", "kind": "army", "label": "Macdonald's left wing"},
               {"id": "rus1", "side": "r", "kind": "army", "label": "Barclay, then Kutuzov"},
               {"id": "rus2", "side": "r", "kind": "army", "label": "Bagration's Second Army"},
               {"id": "witt", "side": "r", "kind": "army", "label": "Wittgenstein"},
               {"id": "chich", "side": "r", "kind": "army", "label": "Chichagov"}],
        features=features,
    )
