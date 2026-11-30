"""The Battle of Stalingrad, 1942-43 — map story builder (schema 3, campaign).

Operational scale: Case Blue and the Don bend, the bombing and the city
fighting, the thin Axis flanks, Operation Uranus and the Kalach encirclement,
the airlift, Winter Storm, Little Saturn and the surrender.

Anchors: town and site points from each article's Wikidata P625 via `research`
(Kalach-na-Donu, Mamayev Kurgan, Volgograd Tractor Plant, Surovikino, Kletskaya,
Verkhny Mamon, Voronezh, Rostov, Kharkiv, Sevastopol, the Battle of Kalach);
Kotelnikovo, Tatsinskaya, Millerovo, Gumrak, Pitomnik, Bokovskaya, Verkhnekumsky
and Oblivskaya from OSM through `places`. Facts from the Wikipedia article
"Battle of Stalingrad", read through `research` (Background, Prelude, Initial
attack, September city battles, Fighting in the industrial district, Air
attacks, Weakness on the Axis flanks, Operation Uranus, Sixth Army surrounded,
Operation Winter Storm, Operation Little Saturn, Soviet victory). Every march
line, the Uranus pincers, the shaded fronts and all unit positions are
reconstructions (`conjectural`): the sources name towns, not tracks.
"""

from pipeline.map_stories.geo import hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
STALINGRAD = (44.51472, 48.70861)      # Volgograd P625
MAMAYEV = (44.53528, 48.74139)         # Mamayev Kurgan P625
TRACTOR = (44.60611, 48.80222)         # Volgograd Tractor Plant P625
RYNOK = (44.65195, 48.84117)           # Rynok (OSM), northern suburb
SARPA_S = (44.45, 48.45)               # south of the city, schematic
GUMRAK = (44.37753, 48.7778)           # Gumrak (OSM)
PITOMNIK = (44.2085, 48.73416)         # Pitomnik (OSM locality)
KALACH = (43.53333, 48.68333)          # Kalach-na-Donu P625
KALACH_BATTLE = (43.48182, 48.70999)   # Battle of Kalach P625
SUROVIKINO = (42.84415, 48.60514)      # OSM
KLETSKAYA = (43.06194, 49.31472)       # P625; Don bridgehead area, Uranus north
VERKHNY_MAMON = (40.39667, 50.16778)   # P625; Little Saturn bridgehead
BOKOVSKAYA = (41.83474, 49.22886)      # OSM
TATSINSKAYA = (41.28086, 48.19387)     # OSM
MILLEROVO = (40.39185, 48.91963)       # OSM
KOTELNIKOVO = (43.14109, 47.63323)     # OSM
VERKHNEKUMSKY = (43.43833, 48.0900)    # Wikidata point via places
TSIMLYANSK = (42.1, 47.6)              # conjectural waypoint on the road
VORONEZH = (39.21056, 51.67167)        # P625
ROSTOV = (39.71, 47.2225)              # P625
KHARKOV = (36.23111, 49.9925)          # P625
KHARKOV_BATTLE = (37.12812, 49.22999)  # Second Battle of Kharkov P625
SEVASTOPOL = (33.54111, 44.60472)      # Siege of Sevastopol P625
MAYKOP = (40.08333, 44.6)              # P625
SARPA_LAKES = (44.35, 48.0)            # conjectural start of the southern pincer
CHERTKOVO = (40.14915, 49.37998)       # OSM; where the Italian survivors joined the panzers
LYUDNIKOV = (44.58646, 48.77329)       # OSM memorial, "Lyudnikov's Island"

# ── march lines in marching order ───────────────────────────────────────────
SIX_1 = [(37.3, 49.6), (38.5, 49.3), (39.5, 49.0), MILLEROVO]
SIX_2 = [MILLEROVO, (41.6, 48.8), SUROVIKINO, KALACH]
SIX_3 = [KALACH, (43.9, 49.0), (44.3, 49.0), RYNOK]
FOUR_1 = [(39.4, 51.3), (40.0, 50.0), MILLEROVO]
FOUR_2 = [MILLEROVO, (41.0, 48.2), TSIMLYANSK, KOTELNIKOVO]
FOUR_3 = [KOTELNIKOVO, (43.8, 48.1), SARPA_S]
URANUS_N = [KLETSKAYA, (43.25, 49.0), (43.4, 48.85), KALACH]
URANUS_S = [SARPA_LAKES, (43.95, 48.25), (43.7, 48.5), KALACH]
AIRLIFT = [TATSINSKAYA, (42.9, 48.65), PITOMNIK]
STORM = [KOTELNIKOVO, (43.3, 47.9), VERKHNEKUMSKY, (43.80, 48.18)]  # ends just over the Myshkova (OSM ~48.13-48.16)
SATURN = [VERKHNY_MAMON, (41.0, 49.7), BOKOVSKAYA, (41.5, 48.7), TATSINSKAYA]


def _line(*segments: list) -> list:
    """Join waypoint segments (each starting where the last ended) into one route line."""
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts)


def _hull(*pts, km: float = 35) -> list:
    return hull_region(list(pts), km, max_points=32)


# ── regions (schematic hulls around places the sources name) ────────────────
AXIS_JULY = _hull(VORONEZH, VERKHNY_MAMON, MILLEROVO, ROSTOV, (37.5, 49.7), (38.3, 48.2), km=22)
AXIS_AUG = _hull(VORONEZH, VERKHNY_MAMON, KLETSKAYA, SUROVIKINO, KOTELNIKOVO, TSIMLYANSK, ROSTOV, (38.3, 48.2), km=20)
CITY_SEP = _hull((44.38, 48.55), (44.50, 48.62), (44.46, 48.70), (44.40, 48.75), km=3)
CITY_NOV = _hull((44.38, 48.55), (44.51, 48.62), (44.52, 48.72), (44.60, 48.80), (44.52, 48.84), (44.40, 48.82), km=2)
BANK_NOV = merge_rings(_hull((44.519, 48.712), (44.540, 48.740), (44.562, 48.760), (44.578, 48.774), km=0.6),
                       _hull((44.625, 48.822), (44.643, 48.840), km=0.6))
CAULDRON = _hull((43.85, 48.68), (44.2, 48.9), RYNOK, (44.49, 48.63), (44.2, 48.55), km=3)  # east of the Don and of Kalach
CAULDRON_JAN = _hull((44.12, 48.74), (44.3, 48.84), (44.6, 48.81), (44.47, 48.66), (44.25, 48.62), km=2)  # inside CAULDRON
POCKETS = merge_rings(_hull((44.47, 48.66), (44.505, 48.70), (44.515, 48.712), (44.49, 48.72), km=1.2),  # south of Mamayev (Paulus)
                      _hull((44.535, 48.755), (44.56, 48.775), km=1.2),                                 # central (Heitz)
                      _hull((44.58, 48.795), (44.60, 48.81), km=1.2))                                   # northern (Strecker)
ROM3_FRONT = _hull(KLETSKAYA, (42.0, 49.2), BOKOVSKAYA, km=25)
ROM4_FRONT = _hull(VERKHNEKUMSKY, (44.2, 47.5), KOTELNIKOVO, km=25)
ITALY_FRONT = _hull(BOKOVSKAYA, VERKHNY_MAMON, (41.0, 50.0), km=25)
SATURN_GAIN = _hull(VERKHNY_MAMON, BOKOVSKAYA, TATSINSKAYA, MILLEROVO, km=15)

GERMANY = ("German Reich", "Q1206012")
USSR = ("Soviet Union", "Q15180")


def polities(ger_role: str | None = None, ussr_role: str | None = None) -> list[dict]:
    return [ent(*GERMANY, role=ger_role, show=True), ent(*USSR, role=ussr_role, show=True)]


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    # 1 ── May–June 1942
    st.step("kharkov", "Kharkov and the plan for the summer", "May–June 1942", """
        After the winter battles before Moscow, Hitler turned the 1942 summer campaign on the south. Army Group
        South was to drive into the Caucasus for the oil of Maykop and Grozny, while a second group swung east to
        the Volga, to block the river traffic that linked the Caucasus and the Caspian to central Russia and to
        disrupt the Lend-Lease supplies coming through Persia. Stalin, who expected the blow at Moscow, let
        Timoshenko try an offensive out of the Izyum salient on 12 May. The Germans pinched it off at the Second
        Battle of Kharkov and wrecked a large Soviet force, and the defeat left the Soviets vulnerable in the
        south when Case Blue, itself delayed by the battle, finally opened.""",
        date=when(1942, 5, end=(1942, 6)), camera={"center": [39.0, 49.0], "zoom": 4.9},
        entities=polities("Case Blue planned", "Southwestern Front beaten at Kharkov")
        + [ent("Case Blue", "Q158287", role="the summer offensive of 1942"),
           ent("Second Battle of Kharkov", "Q155620", role="Soviet offensive crushed, May"),
           ent("Army Group B", "Q157572", role="the group sent east to the Volga")])
    for fid in ("kharkov", "rostov", "maykop", "voronezh"):
        st.state(fid, active=True)
    st.state("kharkov-battle", active=True)
    st.put("sixth-army", at=offset(KHARKOV, east=60_000, north=-30_000))
    st.note(offset(MAYKOP, east=0, north=-35_000), "Oil of Maykop and Grozny: the aim of Case Blue", "label")

    # 2 ── 28 June – mid July
    st.step("case-blue", "Case Blue: the sprint to the Don", "28 June – mid-July 1942", """
        Case Blue opened on 28 June and met little resistance on the open steppe. Two pockets were closed and
        destroyed, one north-east of Kharkov on 2 July and a second round Millerovo a week later, and Voronezh
        fell on 6 July to the Hungarian Second Army and the Fourth Panzer Army. Sevastopol, whose siege had held
        back units needed for the offensive, surrendered in early July. Hitler then switched Hoth's Fourth Panzer
        Army south, where it jammed the roads with the First Panzer Army, a tangle thought to have delayed the
        advance by at least a week; he then sent it back to the attack on Stalingrad alongside Paulus's Sixth
        Army.""",
        date=when(1942, 6, 28, end=(1942, 7, 16)), camera={"center": [39.5, 49.4], "zoom": 5.2},
        entities=polities("Army Group South advances", "retreats across the steppe")
        + [ent("Siege of Sevastopol", "Q154860", role="ended early July"),
           ent("Friedrich Paulus", "Q57160", role="commands the Sixth Army"),
           ent("Hermann Hoth", "Q57150", role="commands the Fourth Panzer Army"),
           ent("Kingdom of Hungary", "Q600018", role="Second Army at Voronezh", show=True),
           ent("Voronezh", "Q3426", role="taken 6 July")])
    st.state("case-blue-gain", active=True, area=AXIS_JULY)
    st.state("six-march", active=True, line=_line(SIX_1))
    st.state("four-march", active=True, line=_line(FOUR_1))
    st.put("sixth-army", move="march", via=SIX_1[1:-1], at=offset(MILLEROVO, east=30_000, north=0), mlabel="Kharkov to the Don")
    conj()
    st.put("fourth-panzer", at=offset(VORONEZH, east=0, north=-60_000))
    st.put("hungarian-2nd", at=offset(VORONEZH, east=0, north=-20_000), mlabel="Hungarian Second Army")
    st.state("millerovo", active=True)
    st.state("sevastopol", active=True, state="captured", held_by="axis", label="Sevastopol (fell 4 July)")
    st.note(offset(MILLEROVO, east=-30_000, north=40_000), "Pocket round Millerovo, July", "clash")

    # 3 ── 17 July – 22 August
    st.step("don-bend", "The Don bend and Kalach", "17 July – 22 August 1942", """
        German units first met the Stalingrad Front on 17 July in the great bend of the Don. On 23 July Hitler
        widened the goal to take the city that bore Stalin's name, and on 27 July Stalin's Order No. 227 made any
        commander who ordered an unauthorised retreat answerable to a military tribunal. The fight for Kalach on
        the Don cost the Germans many tanks, but the Soviet line was pushed back across the river. The Don and
        Volga lie only 65 km apart here, and the Germans left their supply depots behind the Don. Italian,
        Romanian and Hungarian armies were stretched along the long northern flank. On 1 August Yeryomenko took
        command of the Southeastern Front.""",
        date=when(1942, 7, 17, end=(1942, 8, 22)), camera={"center": [42.5, 48.9], "zoom": 6.4},
        entities=polities("Sixth Army reaches the Don", "Stalingrad Front defends the bend")
        + [ent("Battle of Kalach", "Q1645870", role="Soviet bridgehead west of Kalach, 25 July – 11 August"),
           ent("Stalingrad Front", "Q1469267", role="Soviet front in the Don bend"),
           ent("Andrey Yeryomenko", "Q48084", role="took command 1 August"),
           ent("Kingdom of Italy", "Q172579", role="Eighth Army guards the Don", show=True),
           ent("Kingdom of Romania", "Q203493", role="armies on the flanks", show=True),
           ent("Kalach-na-Donu", "Q102435", role="Don crossing")])
    st.state("case-blue-gain", area=AXIS_AUG)
    st.state("six-march", line=_line(SIX_1, SIX_2))
    st.state("four-march", line=_line(FOUR_1, FOUR_2))
    st.state("kalach-battle", active=True, state="contested")
    st.state("kalach", active=True)
    st.state("kotelnikovo", active=True)
    st.put("sixth-army", move="march", via=SIX_2[1:-1], at=offset(KALACH, east=-22_000, north=0), mlabel="to the Don at Kalach")
    conj()
    st.put("fourth-panzer", move="march", via=FOUR_1[1:] + FOUR_2[1:-1], at=offset(KOTELNIKOVO, east=-8_000, north=6_000))
    conj()
    st.hide("hungarian-2nd")
    st.put("stalingrad-front", at=offset(KALACH, east=12_000, north=-8_000), mlabel="Soviet defence of the bend")
    st.note(offset(KALACH, east=-35_000, north=30_000), "Kalach: heavy German tank losses", "clash")

    # 4 ── 23 August – 12 September
    st.step("volga", "The bombing and the breakthrough to the Volga", "23 August – 12 September 1942", """
        On 23 August the Luftwaffe dropped some 1,000 tons of bombs and reduced much of Stalingrad to rubble, and
        the same day the 16th Panzer Division broke out of its Don bridgehead and drove across the steppe to the
        Volga, reaching the northern suburbs and the tractor factory by afternoon. Soviet reports counted 955
        killed and 1,181 wounded by the bombing between 23 and 26 August; other estimates put the civilian dead at
        40,000 or as many as 70,000, though these may be exaggerated. By the end of August the Sixth Army held the
        river north of the city, and on 2 September its wing met the Fourth Panzer Army near the Tsaritsa. Soviet
        attacks on the German northern flank round Kotluban, begun in late August, were thrown back at heavy cost
        but slowed the German assault, and by 12 September the defenders had fallen back into the city.""",
        date=when(1942, 8, 23, end=(1942, 9, 12)), camera={"center": [44.1, 48.8], "zoom": 7.9},
        entities=polities("Sixth Army reaches the Volga", "62nd Army falls back into the city")
        + [ent("Battle of Stalingrad", "Q38789", role="the city bombed from 23 August"),
           ent("Volgograd", "Q914", role="Stalingrad, bombed 23 August"),
           ent("Volgograd Tractor Factory", "Q2562433", role="reached by 16th Panzer")])
    st.state("six-march", line=_line(SIX_1, SIX_2, SIX_3))
    st.state("four-march", line=_line(FOUR_1, FOUR_2, FOUR_3))
    st.state("stalingrad", active=True, state="contested")
    st.state("tractor", active=True)
    st.state("kalach-battle", state=None)
    st.state("city-german", active=True, area=CITY_SEP, label="German ground by early September")
    st.put("sixth-army", move="march", via=SIX_3[1:-1], at=offset(RYNOK, east=-18_000, north=4_000), mlabel="23 August: to the Volga")
    conj()
    st.put("fourth-panzer", move="march", via=FOUR_3[1:-1], at=offset(SARPA_S, east=-12_000, north=4_000), mlabel="from the south, to meet the Sixth Army")
    conj()
    st.put("stalingrad-front", move="retreat", via=[(44.0, 48.7)], at=offset(STALINGRAD, east=-18_000, north=-2_000), state="wavering")
    st.note(offset(TRACTOR, east=-15_000, north=15_000), "23 Aug: 16th Panzer on the Volga at Rynok", "event")

    # 5 ── 13–27 September
    st.step("city", "House by house: the centre and Mamayev Kurgan", "13–27 September 1942", """
        Chuikov's 62nd Army, down to about 20,000 men and 90 tanks, was ordered to hold the city at all costs. The
        battle for the city itself began on 13 September, and in the attack of 14 September one division went for
        Mamayev Kurgan, the hill that overlooks the city, another for the central railway station and the landing
        stage on the Volga. Rodimtsev's 13th Guards Rifle Division was hurried across the river and sent to
        counter-attack at the hill and the station, taking particularly heavy losses. The hill changed hands again
        and again, about fifty men held the grain elevator for five days, and a platoon fortified Pavlov's House.
        By 27 September the Germans held the south of the city, but the Soviets kept the centre, the north and the
        ferries.""",
        date=when(1942, 9, 13, end=(1942, 9, 27)), camera={"center": [44.52, 48.72], "zoom": 10.4},
        entities=polities("assault on the city", "62nd Army holds the bank")
        + [ent("Vasily Chuikov", "Q157594", role="commands the 62nd Army"),
           ent("Mamayev Kurgan", "Q820002", role="hill fought over repeatedly"),
           ent("Volgograd", "Q914", role="Stalingrad")])
    st.state("mamayev", active=True, state="contested")
    st.state("city-german", area=CITY_SEP)
    st.hide("stalingrad-front")
    st.put("sixth-army", at=offset(STALINGRAD, east=-9_000, north=2_000), state="engaged", mlabel="Sixth Army in the city")
    st.hide("fourth-panzer")
    st.put("chuikov", start=offset(STALINGRAD, east=6_500, north=1_000), move="advance", via=[offset(STALINGRAD, east=2_500, north=1_000)], at=offset(STALINGRAD, east=-900, north=2_000), state="engaged", mlabel="13th Guards ferried over")
    st.note(offset(MAMAYEV, east=-2_200, north=-600), "Mamayev Kurgan changes hands many times", "clash")

    # 6 ── 27 September – mid-November
    st.step("factories", "The factories and the last strips of bank", "27 September – mid-November 1942", """
        From the end of September the fight moved north to the great industrial district, where the Red October,
        Barrikady and tractor works had become fortresses. Chuikov called 14 October, when a Stuka and artillery
        storm preceded a German attack on the tractor works, the worst day of the battle; the assault reached the
        Volga and split the 62nd Army in two. Fighting raged inside the Barrikady works until the end of October,
        and in November the remnants of Lyudnikov's division held out on a patch behind it. By November the
        Germans held 90 percent of the ruined city and had split the remaining Soviet forces into two narrow
        pockets on the west bank, and ice floes on the Volga now kept boats and tugs from supplying them.""",
        date=when(1942, 9, 28, end=(1942, 11, 17)), camera={"center": [44.55, 48.74], "zoom": 10.2},
        entities=polities("holds 90 percent of the city", "clings to the west bank")
        + [ent("Volgograd Tractor Factory", "Q2562433", role="stormed 14 October"),
           ent("Vasily Chuikov", "Q157594", role="commander of the defence")])
    st.state("city-german", area=CITY_NOV, label="German ground, November")
    st.state("bank-soviet", active=True, area=BANK_NOV)
    st.state("mamayev", state="contested")
    st.put("sixth-army", at=offset(STALINGRAD, east=-6_000, north=6_000), state="engaged")
    st.put("chuikov", at=offset(STALINGRAD, east=1_300, north=1_000), state="engaged", mlabel="strips of the bank")
    st.note(offset(TRACTOR, east=1_500, north=1_500), "14 October: assault reaches the Volga", "clash")
    st.note(LYUDNIKOV, "Lyudnikov's Island holds out", "event")

    # 7 ── 1–18 November
    st.step("flanks", "The thin flanks", "1–18 November 1942", """
        All German attention was on the city, and the long flanks stood on weak allied armies. Romania's Third
        Army lay on the Don north-west of Stalingrad; on the southern flank the front south-west of Kotelnikovo
        was held only by the Romanian Fourth Army, and beyond it a single German division, the 16th Motorised
        Infantry, covered 400 km. The Don bridgeheads the Soviets kept on the right bank gave them a ready
        springboard. On 10 November Paulus asked to pull the Sixth Army back behind the Don and was refused.
        Zhukov and Vasilevsky had meanwhile massed armies in the steppe north and south of the city. Operation
        Mars was prepared against Army Group Centre, some 1,000 km to the north-west.""",
        date=when(1942, 11, 1, end=(1942, 11, 18)), camera={"center": [42.8, 48.9], "zoom": 6.6},
        entities=polities("overstretched on the flanks", "builds the counter-offensive")
        + [ent("Kingdom of Romania", "Q203493", role="Third and Fourth Armies on the flanks", show=True),
           ent("Kingdom of Italy", "Q172579", role="Eighth Army on the Don", show=True),
           ent("Georgy Zhukov", "Q124617", role="planned the counter-offensive"),
           ent("Aleksandr Vasilevsky", "Q150894", role="planned the counter-offensive"),
           ent("Operation Mars", "Q311787", role="parallel offensive far to the north")])
    st.state("city-german", active=False)
    st.state("bank-soviet", active=False)
    st.state("rom3-front", active=True, area=ROM3_FRONT)
    st.state("rom4-front", active=True, area=ROM4_FRONT)
    st.put("romanian-3rd", at=offset(KLETSKAYA, east=-30_000, north=-2_000))
    st.put("romanian-4th", at=offset(VERKHNEKUMSKY, east=30_000, north=-30_000))
    st.put("stalingrad-front", start=offset(SARPA_LAKES, east=-5_000, north=-30_000), at=offset(SARPA_LAKES, east=0, north=-10_000), state="ready", mlabel="Stalingrad Front massing")
    st.put("don-front", at=offset(KLETSKAYA, east=22_000, north=15_000), mlabel="Don Front")
    st.put("southwest-front", at=offset(KLETSKAYA, east=-10_000, north=22_000), mlabel="Southwestern Front")
    st.note(offset(KOTELNIKOVO, east=-25_000, north=-30_000), "One German division holds 400 km of front", "label")

    # 8 ── 19–23 November
    st.step("uranus", "Operation Uranus", "19–23 November 1942", """
        On the morning of 19 November Vatutin's Southwestern Front attacked out of the Don bridgeheads with three
        armies, and the Romanian Third Army, thinly held and short of anti-tank weapons, was overrun. The next day
        a second offensive struck south of Stalingrad against the Romanian Fourth Army, whose infantry were swept
        aside by tanks. The two pincers raced across the steppe and met on 23 November at Kalach, on the Don,
        closing the ring. About 330,000 Axis personnel are counted in the pocket, Germans, Romanians, Italians and
        Croats, among them 40,000 to 65,000 Hilfswillige, auxiliaries recruited from Soviet prisoners and
        civilians; another count gives between 250,000 and 300,000. German commanders thought the trapped forces
        should break out, but Hitler designated the forces between the Don and the Volga "Fortress Stalingrad" and
        ordered an all-round defence.""",
        date=when(1942, 11, 19, end=(1942, 11, 23)), camera={"center": [43.6, 48.7], "zoom": 7.3},
        entities=polities("Sixth Army encircled", "counter-offensive: the pincers")
        + [ent("Operation Uranus", "Q155008", role="19-23 November"),
           ent("Nikolai Vatutin", "Q299364", role="Southwestern Front, northern pincer"),
           ent("Southwestern Front", "Q1469548", role="northern pincer"),
           ent("Stalingrad Front", "Q1469267", role="southern pincer"),
           ent("Kalach-na-Donu", "Q102435", role="where the pincers met, 23 November")])
    st.state("rom3-front", active=False)
    st.state("rom4-front", active=False)
    st.state("uranus-north", active=True, line=_line(URANUS_N))
    st.state("uranus-south", active=True, line=_line(URANUS_S))
    st.state("kalach", state="captured", held_by="soviet", label="Kalach (pincers met, 23 Nov)")
    st.state("case-blue-gain", active=False)
    st.state("six-march", active=False)
    st.state("four-march", active=False)
    st.put("southwest-front", move="advance", via=URANUS_N[1:-1], at=offset(KALACH, east=-3_000, north=6_000), mlabel="from the bridgeheads")
    conj()
    st.put("stalingrad-front", move="advance", via=URANUS_S[1:-1], at=offset(KALACH, east=4_000, north=-6_000), state="ready", mlabel="south of the city")
    conj()
    st.put("romanian-3rd", state="routed", at=offset(KLETSKAYA, east=-12_000, north=-18_000))
    st.put("romanian-4th", state="routed", at=offset(VERKHNEKUMSKY, east=25_000, north=-12_000))
    st.put("sixth-army", at=offset(STALINGRAD, east=-30_000, north=8_000), state="engaged", mlabel="Sixth Army trapped")
    st.put("fourth-panzer", at=offset(STALINGRAD, east=-18_000, north=-14_000), state="engaged", mlabel="Fourth Panzer Army, partly")
    st.note(offset(KALACH, east=-45_000, north=22_000), "Romanian Third Army overrun, 19 Nov", "clash")

    # 9 ── 24 November – 11 December
    st.step("kessel", "The cauldron and the airlift", "24 November – 11 December 1942", """
        Hitler would not allow a break-out. Instead he gave the new Army Group Don to Manstein, who was to relieve
        the Sixth Army, and promised the army supplies from the air. It needed 750 tons a day; the airlift
        delivered only 105. Conditions inside the pocket came to recall the trench warfare of the First World War:
        men lay in the open steppe, short of fuel, ammunition, rations and sanitation, and dysentery spread. The
        transports flew from Tatsinskaya and other airfields to Pitomnik, one of the pocket's airfields, in the
        face of a revived Red Air Force; by the time the airlift ended the Luftwaffe had lost nearly 500 aircraft,
        266 of them Ju 52s.""",
        date=when(1942, 11, 24, end=(1942, 12, 11)), camera={"center": [43.7, 48.75], "zoom": 7.6},
        entities=polities("Sixth Army surrounded", "tightens the ring")
        + [ent("Erich von Manstein", "Q57135", role="commands Army Group Don"),
           ent("Army Group Don", "Q318342", role="formed to relieve the pocket"),
           ent("Friedrich Paulus", "Q57160", role="commands the trapped Sixth Army"),
           ent("Konstantin Rokossovsky", "Q40482", role="commands the Don Front")])
    st.state("kessel", active=True, area=CAULDRON, label="The Stalingrad pocket")
    st.state("pitomnik", active=True)
    st.state("tatsinskaya", active=True)
    st.state("airlift", active=True, line=route(*AIRLIFT))
    st.state("uranus-north", active=False)
    st.state("uranus-south", active=False)
    st.hide("romanian-3rd")
    st.hide("romanian-4th")
    st.put("sixth-army", at=offset(GUMRAK, east=-10_000, north=-4_000), mlabel="Sixth Army (pocket)")
    st.hide("fourth-panzer")
    st.put("airlift-unit", start=offset(TATSINSKAYA, east=4_000, north=0), move="advance", via=[AIRLIFT[1]], at=offset(PITOMNIK, east=3_000, north=0), mlabel="Luftwaffe airlift: 105 tons a day")
    st.put("don-front", move="advance", via=[offset(KLETSKAYA, east=22_000, north=-10_000)], at=offset(KALACH, east=-5_000, north=22_000), state="engaged", mlabel="Don Front closes in")
    conj()
    st.put("southwest-front", at=offset(KALACH, east=-15_000, north=6_000), state="ready")
    st.put("stalingrad-front", at=offset(KALACH, east=10_000, north=-10_000), state="ready")
    st.note(offset(PITOMNIK, east=-5_000, north=-18_000), "Needed 750 tons a day; about 105 arrived", "event")

    # 10 ── 12–23 December
    st.step("winter-storm", "Winter Storm: Manstein's relief attempt", "12–23 December 1942", """
        On 12 December the LVII Panzer Corps of Hoth's depleted Fourth Panzer Army attacked north-east from
        Kotelnikovo, about 160 km from the Sixth Army; a thrust from the Chir front, little more than 60 km away,
        was ruled out by Soviet attacks. The corps started weak, with two Romanian cavalry divisions and a 23rd
        Panzer Division of no more than thirty serviceable tanks, and was joined by the 6th Panzer Division from
        France. By 18 December the spearhead was within 48 km of the Sixth Army. Paulus did not break out: his
        tanks had fuel for about 30 km, the order was to hold the Volga, and only an explicit order would unleash
        Operation Thunderclap. On 23 December the attempt was abandoned.""",
        date=when(1942, 12, 12, end=(1942, 12, 23)), camera={"center": [43.6, 48.3], "zoom": 7.8},
        entities=polities("relief attempt fails", "holds the ring")
        + [ent("Operation Winter Storm", "Q698170", role="12-23 December"),
           ent("Hermann Hoth", "Q57150", role="Fourth Panzer Army"),
           ent("Erich von Manstein", "Q57135", role="planned the relief"),
           ent("Kingdom of Romania", "Q203493", role="cavalry divisions in LVII Panzer Corps", show=True)])
    st.state("winter-storm", active=True, line=_line(STORM))
    st.hide("southwest-front")
    st.state("kotelnikovo", state="contested")
    st.put("relief-army", start=offset(KOTELNIKOVO, east=-10_000, north=4_000), move="advance", via=STORM[1:-1], at=offset(STORM[-1], east=-3_000, north=-3_000), mlabel="within 48 km, 18 Dec")
    conj()
    st.put("sixth-army", at=offset(GUMRAK, east=-10_000, north=-4_000), mlabel="Sixth Army stands fast")
    st.note(offset(STORM[-1], east=18_000, north=14_000), "Paulus held: fuel for about 30 km", "event")

    # 11 ── 16 December – 31 December
    st.step("little-saturn", "Operation Little Saturn", "16–31 December 1942", """
        On 16 December the Southwestern Front struck the Italian Eighth Army along the middle Don, out of the
        Mamon bridgehead, with 15 divisions and at least 100 tanks. Outnumbered by about nine to one, the
        Cosseria and Ravenna divisions fought well at first, but their lines broke and on 19 December the
        Italian command ordered a withdrawal. The Soviet armour took Tatsinskaya, the airfield for the airlift,
        on 24 December, and the Germans had to fly from farther away. On 23 December Manstein turned to
        defence, and on 31 December Army Group A was ordered to withdraw from the Caucasus.""",
        date=when(1942, 12, 16, end=(1942, 12, 31)), camera={"center": [41.6, 49.2], "zoom": 6.9},
        entities=polities("Don front broken", "advances to Tatsinskaya")
        + [ent("Operation Little Saturn", "Q52315", role="from 16 December"),
           ent("Tatsinskaya Raid", "Q715663", role="airfield taken 24 December"),
           ent("Kingdom of Italy", "Q172579", role="Eighth Army broken on the Don", show=True),
           ent("Verkhny Mamon", "Q4108700", role="Soviet bridgehead")])
    st.state("italy-front", active=True, area=ITALY_FRONT)
    st.state("saturn", active=True, line=_line(SATURN))
    st.state("saturn-gain", active=True, area=SATURN_GAIN, label="Ground taken by Little Saturn")
    st.state("tatsinskaya", state="captured", held_by="soviet", label="Tatsinskaya (taken 24 Dec)")
    st.state("winter-storm", active=False)
    st.state("kotelnikovo", state=None)
    st.state("airlift", active=False)
    st.hide("relief-army")
    st.put("italian-8th", start=offset(VERKHNY_MAMON, east=-15_000, north=-15_000), move="retreat", via=[(40.3, 49.75)], at=offset(CHERTKOVO, east=8_000, north=6_000), state="routed", mlabel="towards Chertkovo")
    conj()
    st.put("southwest-front", start=offset(VERKHNY_MAMON, east=10_000, north=-5_000), move="advance", via=SATURN[1:-1], at=offset(TATSINSKAYA, east=2_000, north=6_000), state="ready", mlabel="Little Saturn")
    conj()
    st.hide("airlift-unit")
    st.note(offset(VERKHNY_MAMON, east=-20_000, north=-20_000), "Italian divisions fall back, 19 December", "clash")

    # 12 ── 7–26 January 1943
    st.step("koltso", "The ultimatum and the final assault", "7–26 January 1943", """
        On 7 January the Red Army offered Paulus terms, with food, medical care and repatriation after the war
        guaranteed, and he asked Hitler's leave to accept; Hitler refused. On 10 January the assault began under
        the heaviest bombardment of the war to that point, nearly 7,000 guns and mortars. The Germans fell back
        towards the city. Pitomnik airfield fell on 16 January and Gumrak on the night of 21-22 January, and the
        flight school at Stalingradskaya had its last landing on 23 January. On 26 January the German forces in
        the city were split into two pockets, north and south of Mamayev Kurgan.""",
        date=when(1943, 1, 7, end=(1943, 1, 26)), camera={"center": [44.2, 48.75], "zoom": 9.0},
        entities=polities("pocket squeezed", "Don Front's Operation Koltso")
        + [ent("Konstantin Rokossovsky", "Q40482", role="Don Front: offered the terms"),
           ent("Friedrich Paulus", "Q57160", role="refused to surrender without Hitler's leave"),
           ent("Mamayev Kurgan", "Q820002", role="where the pocket was split, 26 January")])
    st.state("kessel", area=CAULDRON_JAN, label="The shrinking pocket")
    st.state("pitomnik", state="captured", held_by="soviet", label="Pitomnik (lost 16 Jan)")
    st.state("gumrak", active=True, state="captured", held_by="soviet", label="Gumrak (lost 21-22 Jan)")
    st.state("tatsinskaya", state=None)
    st.state("italy-front", active=False)
    st.state("saturn", active=False)
    st.state("saturn-gain", active=False)
    st.hide("airlift-unit")
    st.hide("italian-8th")
    st.put("sixth-army", at=offset(STALINGRAD, east=-10_000, north=2_000), mlabel="Sixth Army in the ruins")
    st.put("don-front", move="advance", via=[offset(GUMRAK, east=-20_000, north=14_000)], at=offset(GUMRAK, east=-9_000, north=8_000), mlabel="Operation Koltso")
    conj()
    st.hide("southwest-front")
    st.hide("stalingrad-front")
    st.note(offset(GUMRAK, east=-18_000, north=-10_000), "10 Jan: nearly 7,000 guns open fire", "event")

    # 13 ── 28 January – 2 February
    st.step("surrender", "The surrender", "28 January – 2 February 1943", """
        On 28 January the pocket was cut into three. Hitler made Paulus a field marshal on 30 January, in the hope
        that a Prussian marshal would never surrender. On 31 January the southern pocket collapsed and Soviet
        troops reached the cellar of the ruined department store where Paulus had his headquarters. Paulus was
        captured but refused to order the northern pocket to give up, and Heitz's central pocket surrendered the
        same day. General Strecker's northern group held out till 2 February. About 91,000 exhausted, ill, wounded
        and starving prisoners were taken, among them 22 generals, and sent on forced marches to the camps.""",
        date=when(1943, 1, 28, end=(1943, 2, 2)), camera={"center": [44.5, 48.74], "zoom": 10.0},
        entities=polities("Sixth Army destroyed", "victory at Stalingrad")
        + [ent("Battle of Stalingrad", "Q38789", role="ended 2 February 1943"),
           ent("Friedrich Paulus", "Q57160", role="field marshal 30 January; captured 31 January"),
           ent("Vasily Chuikov", "Q157594", role="62nd Army, renamed 8th Guards"),
           ent("Konstantin Rokossovsky", "Q40482", role="Don Front")])
    st.state("kessel", area=POCKETS, label="The last pockets")
    st.state("stalingrad", state="captured", held_by="soviet", label="Stalingrad (Soviet again, 2 Feb)")
    st.put("sixth-army", state="captured", by="soviet", at=offset(STALINGRAD, east=-1_500, north=0), mlabel="surrendered 31 Jan – 2 Feb")
    st.put("chuikov", at=offset(STALINGRAD, east=1_000, north=3_000), state="ready")
    st.hide("don-front")
    st.note(offset(MAMAYEV, east=-4_000, north=-2_800), "31 Jan: Paulus taken in the department store", "capture")

    # ── features ────────────────────────────────────────────────────────────
    def city(fid: str, at, label: str, side: str, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "city", "label": label, "at": list(at), "side": side, "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        return f

    def site(fid: str, at, label: str, name: str, qid: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "site", "label": label, "at": list(at), "entity": ent(name, qid), "active": False, **extra}

    def plain(fid: str, at, label: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "site", "label": label, "at": list(at), "active": False, **extra}

    def region(fid: str, kind: str, label: str, side: str, area: list, **extra) -> dict:
        return {"id": fid, "kind": "region", "region_kind": kind, "label": label, "side": side, "area": area,
                "active": False, "conjectural": True, **extra}

    def march(fid: str, label: str, side: str, line: list, kind: str = "campaign", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        city("kharkov", KHARKOV, "Kharkov", "axis", "Kharkiv", "Q42308"),
        city("rostov", ROSTOV, "Rostov", "axis", "Rostov-on-Don", "Q908"),
        city("voronezh", VORONEZH, "Voronezh", "axis", "Voronezh", "Q3426"),
        city("maykop", MAYKOP, "Maykop", "soviet"),
        city("sevastopol", SEVASTOPOL, "Sevastopol", "soviet"),
        city("millerovo", MILLEROVO, "Millerovo", "axis"),
        city("kalach", KALACH, "Kalach", "axis", "Kalach-na-Donu", "Q102435"),
        city("kotelnikovo", KOTELNIKOVO, "Kotelnikovo", "axis"),
        city("stalingrad", STALINGRAD, "Stalingrad", "soviet", "Volgograd", "Q914"),
        city("tatsinskaya", TATSINSKAYA, "Tatsinskaya airfield", "axis"),
        site("kharkov-battle", KHARKOV_BATTLE, "Second Kharkov, May 1942", "Second Battle of Kharkov", "Q155620"),
        site("kalach-battle", KALACH_BATTLE, "Kalach, July 1942", "Battle of Kalach", "Q1645870"),
        site("mamayev", MAMAYEV, "Mamayev Kurgan", "Mamayev Kurgan", "Q820002"),
        site("tractor", TRACTOR, "Tractor Factory", "Volgograd Tractor Factory", "Q2562433"),
        plain("pitomnik", PITOMNIK, "Pitomnik airfield"),
        plain("gumrak", GUMRAK, "Gumrak airfield"),
        region("case-blue-gain", "extent", "Ground overrun by Case Blue", "axis", AXIS_JULY),
        region("city-german", "front", "German ground in the city", "axis", CITY_SEP),
        region("bank-soviet", "front", "Soviet strips on the west bank", "soviet", BANK_NOV),
        region("rom3-front", "front", "Romanian Third Army's front", "axis", ROM3_FRONT),
        region("rom4-front", "front", "Romanian Fourth Army's front", "axis", ROM4_FRONT),
        region("italy-front", "front", "Italian Eighth Army's front", "axis", ITALY_FRONT),
        region("kessel", "front", "The Stalingrad pocket", "axis", CAULDRON),
        region("saturn-gain", "extent", "Ground taken by Little Saturn", "soviet", SATURN_GAIN),
        march("six-march", "Sixth Army, summer 1942", "axis", _line(SIX_1)),
        march("four-march", "Fourth Panzer Army, summer 1942", "axis", _line(FOUR_1)),
        march("uranus-north", "Uranus: the northern pincer", "soviet", _line(URANUS_N)),
        march("uranus-south", "Uranus: the southern pincer", "soviet", _line(URANUS_S)),
        march("airlift", "The airlift", "axis", route(*AIRLIFT), kind="voyage"),
        march("winter-storm", "Winter Storm", "axis", _line(STORM)),
        march("saturn", "Little Saturn", "soviet", _line(SATURN)),
    ]

    return st.doc(
        schema=3,
        slug="battle-of-stalingrad",
        kind="campaign",
        entity={"name": "Battle of Stalingrad", "wikidata": "Q38789"},
        title="The Battle of Stalingrad, 1942–43",
        date_label="1942 – February 1943",
        year=1942,
        period={"start": {"year": 1942, "month": 5}, "end": {"year": 1943, "month": 2}},
        camera={"center": [42.0, 49.0], "zoom": 5.3},
        intro=(
            "The Battle of Stalingrad was fought on the Eastern Front from July 1942 to February 1943, between Nazi "
            "Germany and its allies and the Soviet Union, for a Volga city that was an industrial centre, a river port "
            "and the namesake of Stalin. It grew out of Case Blue, the German summer offensive that was meant to reach "
            "the oil of the Caucasus. Paulus's Sixth Army reached the Volga in August, and for three months the sides "
            "fought through the ruined city, house by house and factory by factory. On 19 November the Red Army "
            "launched Operation Uranus against the weak Romanian armies on the flanks and closed a ring at Kalach. "
            "Manstein's relief attempt failed, the airlift fell far short, and the Sixth Army surrendered in the "
            "first days of February. The defeat is generally seen as the turning point of the war in Europe."
        ),
        outcome="Soviet victory: the Sixth Army was destroyed, the German summer offensive ended, and the strategic initiative on the Eastern Front passed to the Red Army.",
        uncertainty=(
            "Every march line, the Uranus pincers, Winter Storm's start-line, the airlift corridor and the Little Saturn "
            "thrust are reconstructions through named towns, and unit positions are schematic; the shaded fronts are "
            "schematic hulls, not frontlines, and Pitomnik and Gumrak are placed approximately. Counts of "
            "those trapped differ: about 330,000 Axis personnel, including 40,000 to 65,000 Hiwi auxiliaries, with about "
            "210,000 Germans; some 290,000; between 250,000 and 300,000; or 250,000 of the Sixth Army and parts of the "
            "Fourth Panzer Army. The pocket is given as 50 km east to west by 40 km north to south, and also as nearly 80 "
            "km from Stalingrad to Kalach. Of the Germans trapped, some 105,000 are counted as surrendering; the "
            "prisoners taken at the end are put at about 91,000, and 235,000 German and allied troops were captured over "
            "the whole battle. The Uranus pincers met at Kalach on 23 November in one account; another has Kalach taken "
            "on 22 November and the link-up near Sovetsky on 23 November. The airlift's daily need is given as 750 tons, "
            "and also as at least 680 tonnes (750 short tons). Winter Storm's closest approach, 48 km, is dated 18 and "
            "also 19 December. Soviet reports give 955 killed and 1,181 wounded in the bombing of 23–26 August; estimates "
            "of 40,000 or as many as 70,000 civilian dead may be exaggerated."
        ),
        legend=[
            {"swatch": "#374151", "label": "Axis advance or front (reconstructed)", "style": "line"},
            {"swatch": "#b91c1c", "label": "Soviet advance or front (reconstructed)", "style": "line"},
        ],
        sources=[
            {"title": "Battle of Stalingrad — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Stalingrad", "kind": "web"},
            {"title": "Operation Uranus — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Uranus", "kind": "web"},
            {"title": "Operation Winter Storm — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Winter_Storm", "kind": "web"},
            {"title": "Operation Little Saturn — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Little_Saturn", "kind": "web"},
        ],
        sides=[
            {"id": "axis", "name": "Germany and its allies", "color": "#374151", "polity": {"name": "German Reich", "wikidata": "Q1206012"},
             "commanders": [{"name": "Friedrich Paulus", "wikidata": "Q57160", "role": "Sixth Army"},
                            {"name": "Erich von Manstein", "wikidata": "Q57135", "role": "Army Group Don"},
                            {"name": "Hermann Hoth", "wikidata": "Q57150", "role": "Fourth Panzer Army"}]},
            {"id": "soviet", "name": "The Soviet Union", "color": "#b91c1c", "polity": {"name": "Soviet Union", "wikidata": "Q15180"},
             "commanders": [{"name": "Georgy Zhukov", "wikidata": "Q124617", "role": "Stavka planner"},
                            {"name": "Vasily Chuikov", "wikidata": "Q157594", "role": "62nd Army"},
                            {"name": "Konstantin Rokossovsky", "wikidata": "Q40482", "role": "Don Front"},
                            {"name": "Nikolai Vatutin", "wikidata": "Q299364", "role": "Southwestern Front"}]},
        ],
        units=[
            {"id": "sixth-army", "side": "axis", "kind": "army", "label": "Sixth Army (Paulus)"},
            {"id": "fourth-panzer", "side": "axis", "kind": "army", "label": "Fourth Panzer Army (Hoth)"},
            {"id": "hungarian-2nd", "side": "axis", "kind": "army", "label": "Hungarian Second Army"},
            {"id": "italian-8th", "side": "axis", "kind": "army", "label": "Italian Eighth Army"},
            {"id": "romanian-3rd", "side": "axis", "kind": "army", "label": "Romanian Third Army"},
            {"id": "romanian-4th", "side": "axis", "kind": "army", "label": "Romanian Fourth Army"},
            {"id": "relief-army", "side": "axis", "kind": "army", "label": "LVII Panzer Corps (Winter Storm)"},
            {"id": "airlift-unit", "side": "axis", "kind": "group", "label": "Luftwaffe airlift"},
            {"id": "stalingrad-front", "side": "soviet", "kind": "army", "label": "Stalingrad Front"},
            {"id": "chuikov", "side": "soviet", "kind": "army", "label": "62nd Army (Chuikov)"},
            {"id": "don-front", "side": "soviet", "kind": "army", "label": "Don Front (Rokossovsky)"},
            {"id": "southwest-front", "side": "soviet", "kind": "army", "label": "Southwestern Front (Vatutin)"},
        ],
        features=features,
    )
