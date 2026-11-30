"""Battle of Kiev (1941), July-September 1941 — map story builder (schema 3, campaign).
Sources: Wikipedia "Battle of Kiev (1941)" read through `brief` and `research`.
Anchors: Kyiv (P625) and town points from OSM/Wikidata through `places`.
Reconstructed: the army lines, the pincer routes between named towns, the extent of the pocket."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

KIEV = (30.5236, 50.45)
CHERNOBYL = (30.23, 51.27)   # approximate; article says 110 km north of Kiev
SMOLENSK = (32.047, 54.779)
GOMEL = (31.013, 52.424)
STARODUB = (32.760, 52.585)
NOVGOROD_S = (33.278, 52.004)
KOROP = (32.952, 51.567)
KONOTOP = (33.207, 51.240)
ROMNY = (33.488, 50.742)
LOKHVYTSIA = (33.274, 50.360)
LUBNY = (33.003, 50.012)
KHOROL = (33.27, 49.78)      # approximate (conjectural)
KREMENCHUK = (33.431, 49.093)
PRYLUKY = (32.387, 50.595)
BORYSPIL = (30.951, 50.351)
BILA_TSERKVA = (30.116, 49.797)
UMAN = (30.220, 48.750)
POLTAVA = (34.551, 49.590)
CHERNIHIV = (31.294, 51.494)
KHARKIV = (36.231, 49.992)
MOSCOW = (37.632, 55.752)
KOZELETS = (31.117, 50.916)
PYRIATYN = (32.501, 50.236)
ORZHYTSIA = (32.700, 49.787)
KANIV_E = (31.6, 49.8)        # east bank opposite Kaniv (approximate)
DRYUK = (33.139, 50.251)     # Driukivshchyna, ~15 km SW of Lokhvytsia
IRPEN = (30.1, 50.42)         # approximate: the Irpen line west of Kiev
DNIPRO = (35.042, 48.468)     # Dnipropetrovsk bridgehead, 25 August

DE = ("Nazi Germany", "Q7318")
SU = ("Soviet Union", "Q15180")

PG2_A = [STARODUB, NOVGOROD_S]
PG2_B = [NOVGOROD_S, KOROP, KONOTOP]
PG2_C = [KONOTOP, ROMNY, LOKHVYTSIA]
PG1_A = [KREMENCHUK, KHOROL, LUBNY]
PG1_B = [LUBNY, LOKHVYTSIA]
PG2_ALL = PG2_A + PG2_B[1:] + PG2_C[1:]
PG1_ALL = PG1_A + PG1_B[1:]


def build() -> dict:
    st = Story()
    st.step("debate", "Kiev as a prize, or not", "July 1941", """Army Group South had attacked Ukraine on 22 June, and the battle for Kiev is dated from 7 July. Kirponos's Southwestern Front was ordered back to the Stalin Line, but German armour broke through at Zhitomir and on 10 July reached the Irpen River, 15 km west of Kiev. On 9 July Army Group South and the army high command had made destroying the Red Army west of the Dnieper the main aim and treated Kiev as secondary. Hitler, advised by Brauchitsch, did not want panzers wasted on an assault, and on 10 July Halder forbade sending them toward the city except to scout. By 13 July reconnaissance showed that Kiev's fortifications and garrison left no chance of a surprise attack.""",
            date=when(1941, 7), camera={"center": [31.5, 50.9], "zoom": 5.6},
            entities=[ent(*DE, role="invader", show=True), ent(*SU, role="defender", show=True),
                      ent("Gerd von Rundstedt", "Q70527", role="commanded Army Group South"),
                      ent("Mikhail Kirponos", "Q390171", role="commanded the Southwestern Front"),
                      ent("Kyiv", "Q1899", role="the focal point")])
    st.state("kiev", active=True, state="held", by="su")
    st.put("swf", start=[29.2, 50.0], at=[30.9, 50.2], move="retreat", via=[[30.0, 50.1]])
    conj(st)
    st.put("pg1", at=list(IRPEN))
    st.state("front", active=True)

    st.step("turnsouth", "Hitler turns the armour south", "21-25 August 1941", """With the drive on Moscow stalled, Hitler ordered on 21 August that the German 2nd Army and Panzer Group 2 go south into Ukraine. Guderian, who had been promised that his group would stay whole, found that one corps had been kept back near Smolensk, and he lost the argument with Bock. On 25 August his panzers resumed their advance through Gomel and Starodub, driving the Soviet Central Front back in disarray toward the Desna. By the end of August the Southwestern Front stood in a great triangle with its apex west of Kiev, its strongest formations deployed in the west and both long flanks open.""",
            date=when(1941, 8, end=(1941, 8)),
            camera={"center": [31.8, 51.8], "zoom": 5.4},
            entities=[ent(*DE, show=True), ent(*SU, show=True),
                      ent("Heinz Guderian", "Q70560", role="commanded Panzer Group 2")])
    st.put("pg2", start=list(SMOLENSK), at=list(STARODUB), move="advance", via=[list(GOMEL)])
    conj(st)
    st.state("pg2route", active=True, line=chain(PG2_A))
    st.state("front", active=False)

    st.step("dnieper", "The 6th Army reaches the Dnieper", "23-26 August 1941", """On 23 August the German 6th Army crossed the Dnieper in the north, after the Soviet 5th Army had withdrawn with Stavka's consent. The 5th Army could not blow the wooden bridge behind it, but Kirponos's Il-2 aircraft later burned it with incendiaries, leaving the troops who had crossed isolated in the marshes between the Dnieper and the Desna for ten days. On 26 August the 6th Army's XVII Corps took Chernobyl, about 110 km north of Kiev. In the same days Guderian's 3rd Panzer Division captured intact a long bridge over the Desna at Novgorod-Seversky. Far to the south, the 13th Panzer Division had taken a 900-metre bridge over the Dnieper at Dnipropetrovsk on 25 August.""",
            date=when(1941, 8, end=(1941, 8)),
            camera={"center": [31.9, 50.25], "zoom": 5.0},
            entities=[ent(*DE, show=True), ent(*SU, show=True),
                      ent("Southwestern Front", "Q1469548", role="Soviet front")])
    st.put("a6", start=[28.8, 50.9], at=list(CHERNOBYL), move="advance", via=[[29.5, 51.1]])
    conj(st)
    st.put("pg2", at=list(NOVGOROD_S), move="advance")
    st.put("pg1", at=list(DNIPRO), move="advance", via=[list(BILA_TSERKVA), [32.5, 48.5]])
    conj(st)
    st.state("pg2route", line=chain(PG2_A))
    st.state("desna", active=True, state="captured", by="de")

    st.step("kremenchuk", "A second bridgehead in the south", "31 August - 7 September 1941", """South of Kiev the German 17th Army seized a crossing at Derievka near Kremenchuk on 31 August, and Panzer Group 1 reinforced the bridgehead on 4 September. Budyonny ordered the Soviet 38th Army to destroy it. In the north Guderian, rested and resupplied, resumed the advance on 31 August, pushed back the Bryansk Front and crossed the Seym by 7 September. German tank strength was low, but both pincers now stood on the flanks of a Southwestern Front that held a line of more than 800 km.""",
            date=when(1941, 8, end=(1941, 9)),
            camera={"center": [32.3, 50.6], "zoom": 5.2},
            entities=[ent(*DE, show=True), ent(*SU, show=True),
                      ent("Paul Ludwig Ewald von Kleist", "Q57137", role="commanded Panzer Group 1"),
                      ent("Semyon Budyonny", "Q242474", role="commanded the Southwestern direction")])
    st.put("pg1", at=list(KREMENCHUK), move="advance", via=[[34.3, 48.6], [33.7, 48.9]])
    conj(st)
    st.put("pg2", at=list(KONOTOP), move="advance", via=[list(KOROP)])
    st.state("pg2route", line=chain(PG2_A, PG2_B))
    st.state("kremenchuk", active=True, state="captured", by="de")

    st.step("refused", "Stalin will not give up Kiev", "7-15 September 1941", """As the threat grew, Kirponos asked on 7 September to pull his forces north of Kiev back behind the Desna. After Chernigov fell to the German 2nd Army on 8 September, Stavka agreed on 9 September to withdraw the 5th Army and the right wing of the 37th east of the river. On 11 September Budyonny warned Stalin that only strong reserves could stop an encirclement and asked to fall back some 250 km to the Psyol; Stalin instead ordered Kirponos not to give up Kiev without Stavka's leave, fearing a repeat of the Uman encirclement. On 13 September Timoshenko replaced Budyonny and kept the front in place; only on 15 September did he ask for an immediate withdrawal.""",
            date=when(1941, 9), camera={"center": [32.0, 50.4], "zoom": 5.6},
            entities=[ent(*SU, show=True), ent(*DE, show=True),
                      ent("Semyon Timoshenko", "Q191702", role="replaced Budyonny on 13 September"),
                      ent("Mikhail Kirponos", "Q390171", role="front commander"),
                      ent("Chernihiv", "Q157053", role="fell to the German 2nd Army on 8 September")])
    st.state("kiev", state="held")

    st.step("breakoutsouth", "Kleist breaks out toward Lubny", "12-14 September 1941", """From the Kremenchuk bridgehead the 16th Panzer Division moved about 20 km north on or after 12 September and reached Khorol, 230 km southeast of Kiev, by evening, capturing the headquarters of the Soviet 38th Army, though its commander got away. The 14th Panzer Division reached Lubny, 30 km farther north, and seized 1,500 prisoners, 600 trucks and 70 guns. The thrust opened a gap between the Soviet 38th and 6th Armies. At 18:00 on 14 September a battle group of the 18th Panzer Division met engineers of the 16th north of Lubny, a symbolic first link between the pincers.""",
            date=when(1941, 9), camera={"center": [32.8, 50.3], "zoom": 6.2},
            entities=[ent(*DE, show=True),
                      ent("Paul Ludwig Ewald von Kleist", "Q57137", role="Panzer Group 1")])
    st.put("pg1", at=list(LUBNY), move="advance", via=[list(KHOROL)])
    conj(st)
    st.put("pg2", at=list(ROMNY), move="advance")
    st.state("pg1route", active=True, line=chain(PG1_A))
    st.state("pg2route", line=chain(PG2_A, PG2_B, [KONOTOP, ROMNY]))

    st.step("ringclosed", "The ring closes at Lokhvytsia", "16 September 1941", """On 16 September the 3rd and 16th Panzer Divisions fully joined south of Lokhvytsia, some 200 km east of Kiev, closing a ring of about 20,000 km². The Soviet 5th, 21st, 26th and 37th Armies were inside it, with the 38th also reported as trapped. Panzer Groups 1 and 2 formed its eastern wall, and the German 2nd and 6th Armies its western side. A small 3rd Panzer Division battle group had already taken Lokhvytsia and its bridge over the Sula. At Poltava that day Timoshenko told Bagramian, the front's chief of operations, that the withdrawal must begin at once, but he would not put the order in writing.""",
            date=when(1941, 9), camera={"center": [32.2, 50.4], "zoom": 6.0},
            entities=[ent(*DE, show=True), ent(*SU, show=True),
                      ent("Southwestern Front", "Q1469548", role="encircled")])
    st.put("pg1", at=[33.25, 50.17])
    st.put("pg2", at=list(LOKHVYTSIA), move="advance")
    st.state("pg1route", line=chain(PG1_A, PG1_B))
    st.state("pg2route", line=chain(PG2_A, PG2_B, PG2_C))
    st.state("pocket", active=True)
    st.state("lokhvytsia", active=True, state="captured", by="de")
    st.state("poltava", active=True)

    st.step("kievfalls", "Kiev is taken", "16-24 September 1941", """The assault on Kiev began on 16 September, when the XXIX Corps of the 6th Army, led by the 71st and 296th Infantry Divisions with some assault guns, broke into the Soviet positions. Stalin's speeches were broadcast over loudspeakers to stiffen the defenders. German forces took the city on 19 September, although fighting continued until 24 September. The retreating Soviets evacuated important materials and wrecked the railways, and on 19 September the 99th Light Division found explosive traps in large buildings.""",
            date=when(1941, 9), camera={"center": [30.8, 50.4], "zoom": 7.0},
            entities=[ent("Kyiv", "Q1899", role="city assaulted"), ent(*DE, show=True), ent(*SU, show=True)])
    st.put("a6", at=[30.4, 50.45], move="attack")
    st.state("kiev", state="captured", by="de")

    st.step("breakouts", "Breakouts and the death of Kirponos", "17-21 September 1941", """Kirponos got leave to quit Kiev only on the night of 17 September, hours after he had ordered the 5th, 21st and 37th Armies to attack east on his own. The breakouts were chaotic: masses of infantry with little artillery. On 18 September a Soviet attack from the east came within 1 km of Romny, Panzer Group 2's headquarters, until parts of the SS Das Reich and 4th Panzer Divisions held the town; Guderian then moved his headquarters to Konotop. On the evening of 20 September Kirponos's column was caught near Dryukovshchina, southwest of Lokhvytsia, and he was killed by a mortar shell. The commissar Burmystenko also died. On 21 September a Soviet attack encircled a German regiment of the XI Corps.""",
            date=when(1941, 9), camera={"center": [32.6, 50.5], "zoom": 6.4},
            entities=[ent("Mikhail Kirponos", "Q390171", role="killed during the breakout"),
                      ent("Mykhailo Burmystenko", "Q4099764", role="commissar, killed 20 September"),
                      ent("Heinz Guderian", "Q70560", role="held Romny")])
    st.put("swf", at=[33.05, 50.28], move="attack", via=[list(PYRIATYN)])
    conj(st)
    st.put("pg2", at=list(ROMNY))
    st.note((33.62, 50.75), "Soviet attack from the east stopped at Romny", "clash")
    st.note(DRYUK, "Kirponos killed near Dryukovshchina, 20 September", "death")

    st.step("pocketdestroyed", "The pocket is cut apart", "19-26 September 1941", """The Germans split the pocket and destroyed the parts one by one. By 19 September it formed three areas: the largest around Boryspil, held mostly by the 37th Army, a circle west of Orzhitsa with the 26th Army, and a zone between Piryatin and Lokhvytsia with the remnants of the 5th Army and Kirponos's command. The 5th and 21st Armies were beaten by 23 September and the 26th Army by 26 September. The Luftwaffe's 5th Air Corps flew over 1,400 sorties between 12 and 21 September, destroying nearly 2,200 motor vehicles.""",
            date=when(1941, 9, end=(1941, 9)), camera={"center": [32.0, 50.2], "zoom": 6.2},
            entities=[ent(*DE, show=True), ent(*SU, show=True)])
    st.state("pocket", active=False)
    st.state("pkbor", active=True)
    st.state("pkorz", active=True)
    st.state("pkpyr", active=True)
    st.state("boryspil", active=True)

    st.step("aftermath", "Largest encirclement in history", "26 September - 2 October 1941", """By 2 October only about 15,000 men had broken out, among them Vlasov, Kostenko, Kuznetsov and Bagramian; Budyonny, Timoshenko and Khrushchev escaped by aircraft. Losses are disputed. One count gives the front 700,544 casualties, 616,304 of them killed, captured or missing; German reports claimed about 665,000 prisoners, while the Soviet official history thought more than 222,000 unlikely. German losses are given as 128,670, though clear figures are lacking. The diversion delayed the German advance on Moscow, which resumed on 30 September, and Kiev stayed under German occupation.""",
            date=when(1941, 9, end=(1941, 10)), camera={"center": [32.3, 50.6], "zoom": 5.4},
            entities=[ent(*DE, show=True), ent(*SU, show=True),
                      ent("Battle of Moscow", "Q151290", role="began next")])
    st.hide("swf")
    st.put("a6", at=list(KIEV))
    for pk in ("pkbor", "pkorz", "pkpyr"):
        st.state(pk, active=False)

    features = [
        city("kiev", KIEV, "Kiev", name="Kyiv", qid="Q1899", kind="city"),
        city("poltava", POLTAVA, "Poltava", name="Poltava", kind="city"),
        city("boryspil", BORYSPIL, "Boryspil", name="Boryspil", kind="town"),
        city("lokhvytsia", LOKHVYTSIA, "Lokhvytsia", name="Lokhvytsia", kind="town"),
        city("kremenchuk", KREMENCHUK, "Kremenchuk bridgehead", name="Kremenchuk", kind="town"),
        city("desna", NOVGOROD_S, "Novgorod-Seversky", name="Novhorod-Siverskyi", kind="town"),
        march("pg2route", "Panzer Group 2 from the north", chain(PG2_ALL), side="de", route_kind="campaign"),
        march("pg1route", "Panzer Group 1 from the south", chain(PG1_ALL), side="de", route_kind="campaign"),
        region("front", "front", "Soviet-held ground south of Kiev, July", hull(KIEV, KANIV_E, UMAN, BILA_TSERKVA, km=20), side="su"),
        region("pocket", "front", "The Kiev pocket (reconstructed)", hull(KIEV, KOZELETS, (32.0, 50.85), LOKHVYTSIA, LUBNY, ORZHYTSIA, KANIV_E, km=10), side="su"),
        region("pkbor", "front", "Boryspil pocket (37th Army)", hull(BORYSPIL, (31.35, 50.2), km=20), side="su"),
        region("pkorz", "front", "Pocket west of Orzhytsia (26th Army)", hull((32.35, 49.82), (32.55, 49.86), km=12), side="su"),
        region("pkpyr", "front", "Piryatin-Lokhvytsia pocket", hull(PYRIATYN, LOKHVYTSIA, km=12), side="su"),
    ]
    return st.doc(
        schema=3, slug="battle-of-kiev-1941", kind="campaign",
        entity={"name": "Battle of Kiev (1941)", "wikidata": "Q162284"},
        title="Battle of Kiev, 1941: the great encirclement", date_label="July - September 1941", year=1941,
        period={"start": {"year": 1941, "month": 7}, "end": {"year": 1941, "month": 10}},
        camera={"center": [32.0, 50.8], "zoom": 5.4},
        intro="In the summer of 1941 the German invasion of the Soviet Union stalled on the road to Moscow, and Hitler chose instead to destroy the Soviet Southwestern Front in Ukraine. Army Group South pressed from the west and, with a bridgehead at Kremenchuk, from the south, while Guderian's Panzer Group 2 turned south from Army Group Centre through Gomel, across the Desna and on to Romny. Stalin refused repeated requests to give up Kiev and fall back to the Psyol. On 16 September the two armoured pincers met near Lokhvytsia, some 200 km east of the city, and shut in four to five Soviet armies. The pocket was cut up and destroyed by 26 September, the largest encirclement in the history of warfare by troops trapped.",
        outcome="German victory: the Southwestern Front was destroyed, Kiev fell on 19 September, and the push on Moscow followed.",
        uncertainty="The pincer routes between named towns, the Soviet front and pocket extents and unit positions are reconstructions, and the positions given for Khorol and Chernobyl are approximate. The pocket is reconstructed from its stated area of about 20,000 km² and its span of 200 km east to west from the link-up point to Kiev, although the link-up is also given as 120 km southeast of Kiev. The Khorol and Lubny advances are dated only as following 12 September. The 38th Army is listed among the armies trapped inside the ring but also as attacking from outside it, and the battle is dated both from 7 July and from 23 August. Loss figures differ widely between German and Soviet accounts.",
        legend=[{"swatch": "#1d4ed8", "label": "German advance (reconstructed)", "style": "line"},
                {"swatch": "#dc2626", "label": "Soviet front or pocket (approximate)", "style": "fill"}],
        sources=[{"title": "Battle of Kiev (1941) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Kiev_(1941)", "kind": "web"}],
        sides=[{"id": "de", "name": "Germany", "color": "#1d4ed8", "polity": {"name": DE[0], "wikidata": DE[1]}},
               {"id": "su", "name": "Soviet Union", "color": "#dc2626", "polity": {"name": SU[0], "wikidata": SU[1]}}],
        units=[{"id": "pg1", "side": "de", "kind": "army", "label": "Panzer Group 1 (Kleist)"},
               {"id": "pg2", "side": "de", "kind": "army", "label": "Panzer Group 2 (Guderian)"},
               {"id": "a6", "side": "de", "kind": "army", "label": "German 6th Army"},
               {"id": "swf", "side": "su", "kind": "army", "label": "Southwestern Front"}],
        features=features,
    )
