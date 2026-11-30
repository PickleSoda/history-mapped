"""The Battle of Kursk, July-August 1943 — map story builder (schema 3, campaign).

Anchors: Kursk, Oryol, Belgorod, Kharkiv, Oboyan, Prokhorovka and the battle
of Prokhorovka from Wikidata P625 (via `research`); Ponyri, Maloarkhangelsk,
Zmiyovka, Bolkhov, Karachev, Bryansk, Tomarovka, Yakovlevo, Olkhovatka
(Ольховатка, 14 km SW of Ponyri, near Teploye) and Akhtyrka from OSM through
`places`; Bogodukhov from Wikidata. The Hagen line is a conjectural point. Facts come from the Wikipedia articles
"Battle of Kursk", "Battle of Prokhorovka", "Operation Kutuzov" and
"Belgorod-Kharkov offensive operation" read through `research`. Every route
and shaded area is a reconstruction: hulls around named places, not front
lines, and the march lines run through the towns the text names.
"""

from pipeline.map_stories.geo import hull_region, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
KURSK = (36.18722, 51.73722)         # Kursk P625
ORYOL = (36.06944, 52.96861)         # Oryol P625
BELGOROD = (36.58734, 50.59556)      # Belgorod (OSM)
KHARKIV = (36.23101, 49.99232)       # Kharkiv (OSM)
OBOYAN = (36.26371, 51.20885)        # Oboyan P625
PROKHOROVKA = (36.73333, 51.03333)   # Prokhorovka P625
PROKHOROVKA_FIELD = (36.675, 51.017)  # Battle of Prokhorovka P625
PONYRI = (36.30209, 52.31922)        # Ponyri (OSM)
OLKHOVATKA = (36.12519, 52.25659)    # OSM (Ольховатка), 13.8 km SW of Ponyri
MALOARKHANGELSK = (36.50947, 52.40077)  # OSM
ZMIYOVKA = (36.37307, 52.66717)      # OSM
BOLKHOV = (36.00223, 53.44899)       # OSM
KARACHEV = (34.98259, 53.12218)      # OSM
BRYANSK = (34.36683, 53.24238)       # OSM
HAGEN = (34.6, 53.25)                # conjectural: the Hagen line east of Bryansk
TOMAROVKA = (36.23224, 50.68302)     # OSM
YAKOVLEVO = (36.45261, 50.85338)     # OSM
BOGODUKHOV = (35.51639, 50.16083)    # Wikidata Q889930 point
AKHTYRKA = (34.88689, 50.31154)      # OSM (Okhtyrka)
DMITROVSK = (35.14572, 52.50942)     # OSM

# ── campaign lines ───────────────────────────────────────────────────────────
G_NORTH = [(36.3, 52.52), (36.33, 52.42), PONYRI, (36.2, 52.29), OLKHOVATKA]
G_SS = [(36.4, 50.62), YAKOVLEVO, (36.5, 50.95), (36.62, 51.0)]
G_XLVIII = [(36.2, 50.65), (36.2, 50.85), (36.22, 51.0)]
KUT_N = [(35.6, 53.85), (35.8, 53.65), BOLKHOV]
KUT_N2 = [(35.6, 53.85), (35.8, 53.65), BOLKHOV, (36.05, 53.22), ORYOL]
KUT_E = [(37.15, 53.15), (36.7, 53.05), ORYOL]
KUT_W = [(35.6, 53.85), (35.4, 53.55), (35.2, 53.3), KARACHEV, (34.7, 53.22), HAGEN]
R_W = [(36.3, 50.92), TOMAROVKA, (35.95, 50.45)]
R_W2 = [(36.3, 50.92), TOMAROVKA, (35.95, 50.45), BOGODUKHOV]
R_E = [BELGOROD, (36.6, 50.3)]
R_E2 = [BELGOROD, (36.6, 50.3), (36.4, 50.12)]
R_E3 = [BELGOROD, (36.6, 50.3), (36.4, 50.12), KHARKIV]


def _line(*segments: list) -> list:
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts)


def _hull(*pts, km: float = 10) -> list:
    return hull_region(list(pts), km, max_points=32)


# ── regions (schematic hulls around named places) ───────────────────────────
SALIENT = _hull((34.8, 51.6), (35.2, 52.35), PONYRI, (36.8, 52.0), (36.95, 51.3), BELGOROD, TOMAROVKA, (35.4, 50.85), km=12)
OREL_SALIENT = _hull(ORYOL, BOLKHOV, KARACHEV, HAGEN, DMITROVSK, ZMIYOVKA, (36.9, 53.3), km=15)
DE_NORTH_5 = _hull((36.1, 52.45), (36.65, 52.45), (36.15, 52.37), (36.3, 52.35), km=3)
DE_NORTH_10 = _hull((36.0, 52.45), (36.7, 52.45), (36.12, 52.32), PONYRI, km=3)
DE_SOUTH_5 = _hull((36.2, 50.62), (36.7, 50.62), YAKOVLEVO, (36.3, 50.85), km=5)
DE_SOUTH_11 = _hull((36.1, 50.6), (36.85, 50.6), (36.62, 50.99), (36.3, 51.0), (36.15, 50.9), km=5)
RU_OREL = _hull(ORYOL, BOLKHOV, KARACHEV, ZMIYOVKA, (36.9, 53.2), (35.2, 52.55), km=12)
RU_SOUTH_8 = _hull(BELGOROD, TOMAROVKA, (36.2, 50.2), (35.8, 50.3), (36.5, 50.35), km=10)
RU_SOUTH_9 = _hull(BELGOROD, TOMAROVKA, BOGODUKHOV, AKHTYRKA, (36.2, 50.2), km=12)
RU_SOUTH_10 = _hull(BELGOROD, TOMAROVKA, BOGODUKHOV, AKHTYRKA, KHARKIV, km=12)

GERMANY = ("Nazi Germany", "Q7318")
USSR = ("Soviet Union", "Q15180")


def polities(de_role: str | None = None, ru_role: str | None = None) -> list[dict]:
    return [ent(*GERMANY, role=de_role, show=True), ent(*USSR, role=ru_role, show=True)]


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    # 1 ── March–June 1943
    st.step("salient", "A salient and two plans", "March – June 1943", """
        When exhaustion and the spring thaw ended the winter fighting in mid-March, a great bulge was left in the front around Kursk, with
        the German Orel salient to its north and the ground around Kharkov to its south. Manstein proposed in
        March to pinch it off, and on 15 April Hitler ordered the operation, called Citadel: Model's 9th Army
        would drive south from the north face, Hoth's 4th Panzer Army and Army Detachment Kempf north from the
        south. Moscow knew the plan through its spy networks. Zhukov urged letting the Germans attack first, and
        the Stavka agreed in April. Belts of trenches, mines and anti-tank guns went up in depth, with a strong
        reserve held behind.""",
        date=when(1943, 3, end=(1943, 6)), camera={"center": [36.0, 51.8], "zoom": 6.3},
        entities=polities("planned the offensive", "chose to defend first")
        + [ent("Battle of Kursk", "Q130861", role="July-August 1943"), ent("Operation Citadel", "Q12136088", role="the German plan"),
           ent("Kursk", "Q3159", role="centre of the salient"), ent("Erich von Manstein", "Q57135", role="proposed the pincer"),
           ent("Georgy Zhukov", "Q124617", role="urged a defence in depth"), ent("Stavka", "Q540951", role="chose to defend first"),
           ent("Lucy spy ring", "Q48995547", role="warned Moscow of the plan")])
    for fid in ("kursk", "orel", "belgorod", "kharkiv"):
        st.state(fid, active=True)
    st.state("kursk-salient", active=True)
    st.state("orel-salient", active=True)
    st.put("g-9army", at=offset(ZMIYOVKA, east=-4_000, north=-2_000))
    st.put("g-4pz", at=offset(BELGOROD, east=-12_000, north=4_000))
    st.put("g-ss", at=offset(BELGOROD, east=2_000, north=6_000))
    st.put("s-central", at=offset(KURSK, east=-10_000, north=22_000))
    st.put("s-voronezh", at=offset(OBOYAN, east=4_000, north=-2_000))
    st.note(offset(KURSK, east=-45_000, north=-5_000), "Soviet belts of trenches and mines, built April-July", "event")

    # 2 ── 5–6 July, north
    st.step("north", "5 July: the northern pincer", "5–6 July 1943", """
        At 05:30 on 5 July Model's 9th Army attacked the Central Front under Rokossovsky with nine infantry
        divisions and one panzer division, keeping most of its armour back to exploit a breach. Heavily mined
        ground covered by artillery fire and the fortified positions of the 15th Rifle Division slowed the
        advance. A three-hour tank battle cost the Soviets 42 tanks, while the Germans lost two Tigers and had
        five more immobilised, yet the rest of the 13th Army's 29th Rifle Corps moved up and sealed the breach.
        On the first day the Germans advanced 8 to 9.7 kilometres and reached Ponyri, in the second belt; by
        6 July the attack frontage had shrunk from 45 to 40 kilometres.""",
        date=when(1943, 7, 5, end=(1943, 7, 6)), camera={"center": [36.3, 52.3], "zoom": 8.0},
        entities=polities() + [ent("Walter Model", "Q70536", role="9th Army, northern pincer"),
                               ent("Konstantin Rokossovsky", "Q40482", role="Central Front"), ent("Central Front", "Q190500", role="held the north face"),
                               ent("Army Group Centre", "Q158260", role="supplied the northern pincer")])
    st.state("citadel-north", active=True, line=_line(G_NORTH[:3]))
    st.state("german-north", active=True, area=DE_NORTH_5)
    st.state("ponyri", active=True, state="contested")
    st.put("g-9army", move="attack", via=G_NORTH[1:2], at=offset(PONYRI, east=0, north=1_000), mlabel="Citadel, north face")
    conj()
    st.put("s-central", at=offset(PONYRI, east=-1_000, north=-14_000), state="engaged")
    for uid in ("g-4pz", "g-ss", "s-voronezh"):
        st.hide(uid)

    # 3 ── 5–6 July, south
    st.step("south", "5 July: the southern pincer", "5–6 July 1943", """
        On the south face Manstein's main attack was delivered by Hoth's 4th Panzer Army. The II SS Panzer Corps opened its
        attack at dawn with 494 tanks and assault guns, 42 of them Tigers, on a twelve-kilometre front and
        broke the first Soviet belt by 09:00. The XLVIII Panzer Corps, with Grossdeutschland, was held up by
        minefields and marshy ground. By evening both had driven a wedge into the 6th Guards Army, but the
        1st SS Division had lost about 30 tanks and Totenkopf made little ground. Vatutin's Voronezh Front,
        drawing in tank reserves, held the second belt into 6 July.""",
        date=when(1943, 7, 5, end=(1943, 7, 6)), camera={"center": [36.4, 50.9], "zoom": 8.0},
        entities=polities() + [ent("Hermann Hoth", "Q57150", role="4th Panzer Army"), ent("Paul Hausser", "Q57181", role="II SS Panzer Corps"),
                               ent("Nikolai Vatutin", "Q299364", role="Voronezh Front"), ent("Army Group South", "Q266893", role="supplied the southern pincer"),
                               ent("Belgorod", "Q3323", role="start of the southern thrust")])
    st.state("citadel-ss", active=True, line=_line(G_SS[:3]))
    st.state("citadel-xlviii", active=True, line=_line(G_XLVIII[:2]))
    st.state("german-south", active=True, area=DE_SOUTH_5)
    st.state("yakovlevo", active=True, state="contested")
    st.hide("g-9army")
    st.hide("s-central")
    st.put("g-ss", start=offset(BELGOROD, east=2_000, north=6_000), move="attack", via=G_SS[1:3], at=offset(YAKOVLEVO, east=2_000, north=3_000), mlabel="II SS Panzer Corps")
    conj()
    st.put("g-4pz", start=offset(BELGOROD, east=-12_000, north=4_000), move="attack", via=G_XLVIII[1:2], at=offset(OBOYAN, east=-2_000, north=-26_000), mlabel="XLVIII Panzer Corps")
    conj()
    st.put("s-voronezh", at=offset(OBOYAN, east=4_000, north=-2_000), state="engaged")

    # 4 ── 7–11 July
    st.step("ponyri-oboyan", "Ponyri, Olkhovatka and the road to Prokhorovka", "7–11 July 1943", """
        In the north Model piled his effort onto Ponyri and the heights near Olkhovatka. Ponyri changed
        hands several times in house-to-house fighting that the troops called a small Stalingrad, and a
        concerted attack by about 300 tanks and assault guns on 10 July failed to take Olkhovatka. By then the
        German advance there had been halted. In the south Stalin's Stavka sent its reserves forward, among them
        Rotmistrov's 5th Guards Tank Army, which began moving to Prokhorovka on 7 July, while the II SS
        Panzer Corps pushed on to within three kilometres of the village on 11 July.""",
        date=when(1943, 7, 7, end=(1943, 7, 11)), camera={"center": [36.4, 51.7], "zoom": 6.8},
        entities=polities() + [ent("Pavel Rotmistrov", "Q776856", role="5th Guards Tank Army"), ent("Oboyan", "Q72656", role="axis of the XLVIII Panzer Corps"),
                               ent("Steppe Front", "Q1347332", role="strategic reserve")])
    st.state("citadel-north", line=_line(G_NORTH))
    st.state("citadel-ss", line=_line(G_SS))
    st.state("citadel-xlviii", line=_line(G_XLVIII))
    st.state("german-north", area=DE_NORTH_10)
    st.state("german-south", area=DE_SOUTH_11)
    st.state("ponyri", state="contested")
    st.state("olkhovatka", active=True, state="held", held_by="ussr")
    st.state("oboyan", active=True)
    st.state("prokhorovka", active=True)
    st.put("g-9army", start=offset(PONYRI, east=0, north=1_000), move="attack", via=[PONYRI], at=offset(OLKHOVATKA, east=-3_000, north=7_000), mlabel="Ponyri and Olkhovatka")
    st.put("g-ss", move="attack", via=G_SS[2:3], at=offset(PROKHOROVKA, east=-8_000, north=-3_000))
    st.put("g-4pz", move="attack", at=offset(OBOYAN, east=-1_000, north=-12_000))
    conj()
    st.put("s-5gta", start=offset(PROKHOROVKA, east=120_000, north=-8_000), move="march", via=[(37.8, 51.0)],
           at=offset(PROKHOROVKA, east=10_000, north=0), mlabel="to Prokhorovka")
    conj()

    # 5 ── 12 July, Prokhorovka
    st.step("prokhorovka", "Prokhorovka", "12 July 1943", """
        On 12 July the II SS Panzer Corps was to resume its advance on Prokhorovka, while Rotmistrov's tank
        army, moved overnight to an assembly area just behind the village, was ordered forward at 08:30. Massed
        Soviet armour came down the slopes toward the II SS Panzer Corps. To the north, along the Psel, the
        3rd SS Panzer Division was engaged by the 33rd Guards Rifle Corps and lost half its armour reaching
        the Kartashyovka-Prokhorovka road. Elsewhere the Soviet attacks were thrown back by Leibstandarte and
        Das Reich. The Soviet counter-attack failed with heavy losses, but the SS corps did not take the
        village, and the German drive north stopped there.""",
        date=when(1943, 7, 12), camera={"center": [36.7, 51.0], "zoom": 8.6},
        entities=polities() + [ent("Battle of Prokhorovka", "Q541506", role="12 July"), ent("Prokhorovka", "Q258359", role="the village"),
                               ent("Paul Hausser", "Q57181", role="II SS Panzer Corps"), ent("Pavel Rotmistrov", "Q776856", role="5th Guards Tank Army")])
    st.state("prokhorovka-field", active=True, state="contested")
    st.put("g-ss", move="attack", at=offset(PROKHOROVKA_FIELD, east=-2_500, north=-1_500), state="engaged")
    conj()
    st.put("s-5gta", move="attack", at=offset(PROKHOROVKA_FIELD, east=2_500, north=1_500), state="engaged")
    st.put("g-4pz", state="ready")
    st.hide("g-9army")
    st.hide("s-central")
    st.note(offset(PROKHOROVKA_FIELD, east=8_000, north=-12_000), "Armour battle that stopped the German drive", "clash")

    # 6 ── 12–17 July
    st.step("halt-kutuzov", "Citadel halted, Kutuzov launched", "12–17 July 1943", """
        On 12 July, with the northern thrust halted, the Soviets attacked the Orel salient behind Model's
        army. Operation Kutuzov hit it from the north and east, with Bagramyan's 11th Guards Army leading the
        Western Front. Hitler then summoned Kluge and Manstein to his headquarters in East Prussia: the Western
        Allies had landed in Sicily on the night of 9-10 July, and he ordered the offensive stopped. Manstein pressed on in the south on 14 July
        with Operation Roland, but on 17 July the II SS Panzer Corps was ordered to withdraw, and on 18 July
        the 9th Army was back where it had started.""",
        date=when(1943, 7, 12, end=(1943, 7, 17)), camera={"center": [36.1, 52.5], "zoom": 6.0},
        entities=polities("called off Citadel", "began the counter-offensive")
        + [ent("Operation Kutuzov", "Q672571", role="against the Orel salient, from 12 July"), ent("Allied invasion of Sicily", "Q217981", role="landed 9-10 July"),
           ent("Operation Roland", "Q30638281", role="14-17 July, southern face"), ent("Günther von Kluge", "Q57141", role="Army Group Centre"),
           ent("Bryansk Front", "Q921618", role="east face of the Orel salient"), ent("Western Front", "Q848492", role="north face of the Orel salient")])
    st.state("citadel-north", active=False)
    st.state("citadel-xlviii", active=False)
    st.state("citadel-ss", active=False)
    st.state("german-north", active=False)
    st.state("kutuzov-north", active=True, line=_line(KUT_N))
    st.state("kutuzov-east", active=True, line=_line(KUT_E))
    st.put("s-west", start=offset(BOLKHOV, east=-25_000, north=45_000), move="attack", via=KUT_N[1:2], at=offset(BOLKHOV, east=-12_000, north=15_000), mlabel="Western Front: 11th Guards Army")
    conj()
    st.put("s-bryansk", start=offset(ORYOL, east=100_000, north=15_000), move="attack", via=[(36.8, 53.1)], at=offset(ORYOL, east=60_000, north=2_000), mlabel="Bryansk Front")
    conj()
    st.put("g-2pz", at=offset(KARACHEV, east=30_000, north=-2_000))
    st.put("g-ss", start=offset(PROKHOROVKA_FIELD, east=-2_500, north=-1_500), move="retreat", via=[(36.55, 50.9)], at=offset(BELGOROD, east=-10_000, north=6_000), state="ready", mlabel="withdraws 17 July")
    conj()

    # 7 ── 18 July – 18 August
    st.step("orel", "Orel and the Hagen line", "18 July – 18 August 1943", """
        In the second phase of Kutuzov the Soviets committed their reserve tank armies, and 3rd Guards Tank Army drove for
        Orel while the 4th Tank Army pushed through the northern breach. Model sent most of his panzers to
        shore up the 2nd Panzer Army, and Hitler forbade retreat. By 26 July the Germans began to fall back
        to the Hagen position east of Bryansk. Bolkhov was liberated on 29 July, the battle for Orel began on
        4 August and the city fell after one day of fighting. By 18 August the Soviets reached the Hagen line,
        and the counter-offensive was growing into a general advance.""",
        date=when(1943, 7, 18, end=(1943, 8, 18)), camera={"center": [35.5, 53.2], "zoom": 6.6},
        entities=polities("evacuated the Orel salient", "liberated Orel, 5 August")
        + [ent("Oryol", "Q3118", role="liberated 5 August"), ent("Operation Kutuzov", "Q672571", role="12 July - 18 August"),
           ent("Markian Popov", "Q462301", role="Bryansk Front"), ent("Vasily Sokolovsky", "Q48032", role="Western Front")])
    st.state("kutuzov-north", line=_line(KUT_N2))
    st.state("kutuzov-karachev", active=True, line=_line(KUT_W))
    st.state("kutuzov-east", line=_line(KUT_E))
    st.state("orel-salient", active=False)
    st.state("kursk-salient", active=False)
    st.state("soviet-orel", active=True, area=RU_OREL)
    st.state("orel", state="captured", held_by="ussr", label="Oryol (liberated 5 Aug)")
    st.state("bolkhov", active=True, state="captured", held_by="ussr", label="Bolkhov (29 Jul)")
    st.state("karachev", active=True)
    st.state("bryansk", active=True)
    for uid in ("g-4pz", "g-ss", "s-voronezh", "s-5gta"):
        st.hide(uid)
    st.put("s-west", move="attack", via=KUT_W[1:-1], at=offset(HAGEN, east=14_000, north=-3_000), mlabel="to the Hagen line")
    conj()
    st.put("s-bryansk", move="attack", via=KUT_E[1:-1], at=offset(ORYOL, east=-4_000, north=-3_000), mlabel="Orel, 5 Aug")
    st.put("g-2pz", move="retreat", via=[offset(KARACHEV, east=0, north=-4_000)], at=offset(BRYANSK, east=-6_000, north=-4_000), mlabel="back to the Hagen line")
    conj()

    # 8 ── 3–7 August
    st.step("rumyantsev", "Rumyantsev: Belgorod", "3–7 August 1943", """
        On 3 August the Voronezh and Steppe Fronts opened Operation Polkovodets Rumyantsev against the
        northern wing of Army Group South, a blow Moscow regarded as its main offensive of 1943. After the
        losses of Citadel the start had been delayed for refitting. Two tank armies broke through between the
        4th Panzer Army and Army Detachment Kempf near Tomarovka and Belgorod; by 5 August the Soviets had
        advanced some 60 kilometres into the German rear and liberated Belgorod. By 7 August they had reached
        the Akhtyrka-Bogodukhov line on the Merla and formed a deep bulge in the German front.""",
        date=when(1943, 8, 3, end=(1943, 8, 7)), camera={"center": [36.1, 50.5], "zoom": 7.4},
        entities=polities("lost Belgorod", "second phase of the counter-offensive")
        + [ent("Belgorod-Kharkov offensive operation", "Q709484", role="Operation Polkovodets Rumyantsev"), ent("Belgorod", "Q3323", role="liberated 5 August"),
           ent("Ivan Konev", "Q185024", role="Steppe Front"), ent("Nikolai Vatutin", "Q299364", role="Voronezh Front")])
    st.state("kutuzov-karachev", active=True)
    st.state("german-south", active=False)
    st.state("belgorod", state="captured", held_by="ussr", label="Belgorod (liberated 5 Aug)")
    st.state("rumyantsev-west", active=True, line=_line(R_W))
    st.state("rumyantsev-east", active=True, line=_line(R_E))
    st.state("soviet-south", active=True, area=RU_SOUTH_8)
    st.state("tomarovka", active=True)
    st.put("s-voronezh", start=offset(OBOYAN, east=4_000, north=-2_000), move="attack", via=R_W[1:-1], at=offset(R_W[-1], east=0, north=4_000), state="engaged", mlabel="Voronezh Front")
    conj()
    st.put("s-steppe", start=offset(BELGOROD, east=25_000, north=15_000), move="attack", via=[BELGOROD], at=offset(R_E[-1], east=0, north=10_000), mlabel="Steppe Front")
    conj()
    for uid in ("s-west", "s-bryansk", "g-2pz"):
        st.hide(uid)
    st.note(offset(TOMAROVKA, east=-30_000, north=-12_000), "Front broken between Tomarovka and Belgorod", "event")

    # 9 ── 7–20 August
    st.step("bogodukhov", "Bogodukhov and Akhtyrka", "7–20 August 1943", """
        The Germans rushed reserves south from Orel and north from the Donbas. Seven panzer and motorised
        divisions made up the III Panzer Corps, and Grossdeutschland delayed the 40th Army by a day, but
        these could not stop the advance. After nine days the Das Reich and Totenkopf SS divisions arrived
        and counter-attacked near Bogodukhov, northwest of Kharkov, destroying many Soviet tanks. The
        5th Guards Tank Army was committed too, and the tank armies lost over 800 of their 1,112 tanks. A
        German counter-thrust on 18-20 August trapped parts of two Soviet armies near Akhtyrka, though many
        broke out at heavy cost.""",
        date=when(1943, 8, 7, end=(1943, 8, 20)), camera={"center": [35.8, 50.3], "zoom": 7.6},
        entities=polities()
        + [ent("Erich von Manstein", "Q57135", role="Army Group South"), ent("Hermann Hoth", "Q57150", role="4th Panzer Army"),
           ent("Werner Kempf", "Q60896", role="Army Detachment Kempf")])
    st.state("rumyantsev-west", line=_line(R_W2))
    st.state("rumyantsev-east", line=_line(R_E2))
    st.state("soviet-south", area=RU_SOUTH_9)
    st.state("bogodukhov", active=True, state="contested")
    st.put("s-voronezh", move="attack", via=[(35.8, 50.3)], at=offset(BOGODUKHOV, east=6_000, north=6_000), mlabel="tank armies near Bogodukhov")
    conj()
    st.put("s-steppe", move="advance", via=[(36.6, 50.3)], at=offset(R_E2[-1], east=2_000, north=6_000))
    st.put("g-ss", start=offset(BELGOROD, east=-10_000, north=6_000), move="march", via=[(35.9, 50.25)], at=offset(BOGODUKHOV, east=-3_000, north=-8_000), state="engaged", mlabel="Das Reich and Totenkopf")
    conj()
    st.hide("g-4pz")

    # 10 ── 23 August
    st.step("kharkov", "Kharkov and the turn of the war", "23 August 1943", """
        After the setback west of Kharkov the Red Army turned on the city. The Soviets call the operation
        the Belgorod-Kharkov offensive; to the Germans it was the Fourth Battle of Kharkov. After heavy fighting
        Kharkov was liberated on 23 August. The deepest German advance had been 8-12 kilometres in the north
        and 35 in the south, the Wehrmacht had lost heavily in men and tanks and lacked strategic reserves, and
        the Red Army, whose counter-offensives were its first successful summer offensives of the war, held
        the strategic initiative until the end of the war.""",
        date=when(1943, 8, 23), camera={"center": [36.0, 51.0], "zoom": 6.2},
        entities=polities("never again launched a major eastern offensive", "kept the strategic initiative")
        + [ent("Kharkiv", "Q42308", role="liberated 23 August"), ent("Battle of Kursk", "Q130861", role="the largest battle of the war")])
    st.state("rumyantsev-east", line=_line(R_E3))
    st.state("soviet-south", area=RU_SOUTH_10)
    st.state("bogodukhov", state=None)
    st.state("kharkiv", state="captured", held_by="ussr", label="Kharkiv (liberated 23 Aug)")
    st.hide("g-ss")
    st.put("s-steppe", move="attack", via=[(36.4, 50.12)], at=offset(KHARKIV, east=-2_000, north=3_000), mlabel="Steppe Front")
    st.put("s-voronezh", move="march", at=offset(BOGODUKHOV, east=-12_000, north=-4_000))
    conj()

    # ── features ────────────────────────────────────────────────────────────
    def city(fid: str, at, label: str, side: str, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "city", "label": label, "at": list(at), "side": side, "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        return f

    def site(fid: str, at, label: str, name: str, qid: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "site", "label": label, "at": list(at), "entity": ent(name, qid), "active": False, **extra}

    def region(fid: str, kind: str, label: str, side: str, area: list, **extra) -> dict:
        return {"id": fid, "kind": "region", "region_kind": kind, "label": label, "side": side, "area": area,
                "active": False, "conjectural": True, **extra}

    def march(fid: str, label: str, side: str, line: list, kind: str = "campaign", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        city("kursk", KURSK, "Kursk", "ussr", "Kursk", "Q3159"),
        city("orel", ORYOL, "Oryol (Orel)", "germany", "Oryol", "Q3118"),
        city("belgorod", BELGOROD, "Belgorod", "germany", "Belgorod", "Q3323"),
        city("kharkiv", KHARKIV, "Kharkiv (Kharkov)", "germany", "Kharkiv", "Q42308"),
        city("oboyan", OBOYAN, "Oboyan", "ussr", "Oboyan", "Q72656"),
        city("prokhorovka", PROKHOROVKA, "Prokhorovka", "ussr", "Prokhorovka, Belgorod Oblast", "Q258359"),
        city("ponyri", PONYRI, "Ponyri", "ussr"),
        city("olkhovatka", OLKHOVATKA, "Olkhovatka", "ussr"),
        city("yakovlevo", YAKOVLEVO, "Yakovlevo", "ussr"),
        city("bolkhov", BOLKHOV, "Bolkhov", "germany"),
        city("karachev", KARACHEV, "Karachev", "germany"),
        city("bryansk", BRYANSK, "Bryansk", "germany"),
        city("tomarovka", TOMAROVKA, "Tomarovka", "germany"),
        city("bogodukhov", BOGODUKHOV, "Bogodukhov", "ussr"),
        site("prokhorovka-field", PROKHOROVKA_FIELD, "Prokhorovka, 12 July", "Battle of Prokhorovka", "Q541506"),
        region("kursk-salient", "extent", "The Kursk salient", "ussr", SALIENT),
        region("orel-salient", "extent", "German Orel salient", "germany", OREL_SALIENT),
        region("german-north", "front", "German gains, northern face", "germany", DE_NORTH_5),
        region("german-south", "front", "German gains, southern face", "germany", DE_SOUTH_5),
        region("soviet-orel", "front", "Ground retaken from the Orel salient", "ussr", RU_OREL),
        region("soviet-south", "front", "Ground retaken, Belgorod to Kharkov", "ussr", RU_SOUTH_8),
        march("citadel-north", "Citadel: 9th Army, from 5 July", "germany", _line(G_NORTH[:3])),
        march("citadel-ss", "Citadel: II SS Panzer Corps, from 5 July", "germany", _line(G_SS[:3])),
        march("citadel-xlviii", "Citadel: XLVIII Panzer Corps, from 5 July", "germany", _line(G_XLVIII[:2])),
        march("kutuzov-north", "Operation Kutuzov, from the north", "ussr", _line(KUT_N)),
        march("kutuzov-east", "Operation Kutuzov, from the east", "ussr", _line(KUT_E)),
        march("kutuzov-karachev", "Kutuzov: towards Karachev and the Hagen line", "ussr", _line(KUT_W)),
        march("rumyantsev-west", "Rumyantsev: Voronezh Front", "ussr", _line(R_W)),
        march("rumyantsev-east", "Rumyantsev: Steppe Front", "ussr", _line(R_E)),
    ]

    return st.doc(
        schema=3,
        slug="battle-of-kursk",
        kind="campaign",
        entity={"name": "Battle of Kursk", "wikidata": "Q130861"},
        title="The Battle of Kursk, July–August 1943",
        date_label="July-August 1943",
        year=1943,
        period={"start": {"year": 1943, "month": 3}, "end": {"year": 1943, "month": 8, "day": 23}},
        camera={"center": [36.0, 51.5], "zoom": 5.8},
        intro=(
            "In the summer of 1943 the Germans tried to cut off the Kursk salient, a bulge in the Eastern Front left by "
            "the winter fighting. Operation Citadel opened on 5 July, with Model's 9th Army attacking from the north and "
            "Hoth's 4th Panzer Army from the south. The Soviets, forewarned, had built deep belts of trenches, mines and "
            "anti-tank guns and held back strong reserves. The northern thrust was halted within a week, in the south the "
            "tank battle at Prokhorovka stopped the II SS Panzer Corps on 12 July, and Hitler called off the offensive "
            "soon after as the Allies landed in Sicily. The Red Army then went over to the attack in Operation Kutuzov "
            "against Orel and in Operation Rumyantsev against Belgorod and Kharkov. The story follows the build-up, the "
            "two pincers, the counter-offensives and the passing of the strategic initiative. Routes and shaded areas "
            "are reconstructions."
        ),
        outcome="Soviet victory. Citadel failed after gains of 8-12 km in the north and 35 km in the south; Orel, Belgorod and Kharkov were retaken, and the Red Army kept the initiative.",
        uncertainty=(
            "The routes are reconstructions drawn through named towns: the German jump-off lines, the "
            "approach lines of the 5th Guards Tank Army, and the Soviet axes towards Orel, Karachev, Belgorod and "
            "Kharkov are schematic. The shaded areas are hulls around named places, not front lines, and the fronts "
            "moved daily. The Hagen line is an approximate point east of Bryansk; the positions of the unit markers "
            "are conjectural. Accounts differ on when Hitler summoned Kluge and Manstein to call off Citadel: on the "
            "evening of 12 July in one, on 13 July in another. Casualty and tank figures differ widely between Soviet "
            "archival figures, German records and later estimates. David Glantz takes Grigoriy Krivosheyev's "
            "archive-based Soviet figures as the most reliable, while Roman Töppel holds official Soviet losses 40 per "
            "cent too low; for German losses, German medical data give 165,314 to 203,000 men, an estimate from German "
            "unit strengths 380,000 to 430,000, and Chris Bellamy and Max Hastings over half a million killed, "
            "wounded, missing or captured. At Prokhorovka, Rotmistrov later put German losses "
            "at 350-400 tanks on 12 July and a Soviet General Staff study at 300 tanks and 20 assault guns for 12-16 "
            "July, while German unit records show much smaller losses."
        ),
        legend=[
            {"swatch": "#475569", "label": "Offensive axis (reconstructed)", "style": "line"},
            {"swatch": "#b91c1c", "label": "Ground held or retaken (approximate)", "style": "fill"},
        ],
        sources=[
            {"title": "Battle of Kursk - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Kursk", "kind": "web"},
            {"title": "Battle of Prokhorovka - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Prokhorovka", "kind": "web"},
            {"title": "Operation Kutuzov - Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Kutuzov", "kind": "web"},
            {"title": "Belgorod-Kharkov offensive operation - Wikipedia", "url": "https://en.wikipedia.org/wiki/Belgorod%E2%80%93Kharkov_offensive_operation", "kind": "web"},
        ],
        sides=[
            {"id": "germany", "name": "Germany", "color": "#475569", "polity": {"name": "Nazi Germany", "wikidata": "Q7318"},
             "commanders": [{"name": "Erich von Manstein", "wikidata": "Q57135", "role": "Army Group South"},
                            {"name": "Walter Model", "wikidata": "Q70536", "role": "9th Army; the Orel area"},
                            {"name": "Hermann Hoth", "wikidata": "Q57150", "role": "4th Panzer Army"},
                            {"name": "Günther von Kluge", "wikidata": "Q57141", "role": "Army Group Centre"}]},
            {"id": "ussr", "name": "Soviet Union", "color": "#b91c1c", "polity": {"name": "Soviet Union", "wikidata": "Q15180"},
             "commanders": [{"name": "Georgy Zhukov", "wikidata": "Q124617", "role": "Stavka coordinator"},
                            {"name": "Konstantin Rokossovsky", "wikidata": "Q40482", "role": "Central Front"},
                            {"name": "Nikolai Vatutin", "wikidata": "Q299364", "role": "Voronezh Front"},
                            {"name": "Ivan Konev", "wikidata": "Q185024", "role": "Steppe Front"},
                            {"name": "Pavel Rotmistrov", "wikidata": "Q776856", "role": "5th Guards Tank Army"}]},
        ],
        units=[
            {"id": "g-9army", "side": "germany", "kind": "army", "label": "9th Army (Model)"},
            {"id": "g-4pz", "side": "germany", "kind": "army", "label": "4th Panzer Army, XLVIII Corps"},
            {"id": "g-ss", "side": "germany", "kind": "army", "label": "II SS Panzer Corps"},
            {"id": "g-2pz", "side": "germany", "kind": "army", "label": "2nd Panzer Army"},
            {"id": "s-central", "side": "ussr", "kind": "army", "label": "Central Front (Rokossovsky)"},
            {"id": "s-voronezh", "side": "ussr", "kind": "army", "label": "Voronezh Front (Vatutin)"},
            {"id": "s-5gta", "side": "ussr", "kind": "army", "label": "5th Guards Tank Army"},
            {"id": "s-west", "side": "ussr", "kind": "army", "label": "Western Front (Sokolovsky)"},
            {"id": "s-bryansk", "side": "ussr", "kind": "army", "label": "Bryansk Front (Popov)"},
            {"id": "s-steppe", "side": "ussr", "kind": "army", "label": "Steppe Front (Konev)"},
        ],
        features=features,
    )
