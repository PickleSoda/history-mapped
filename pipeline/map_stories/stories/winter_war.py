"""Winter War, 1939-1940 — map story builder (schema 3, war).

Sources: the Winter War article (brief and research), read through the toolkit.
Anchors: Helsinki, Vyborg, Terijoki, Salla, Pechenga, Suomussalmi, Ilomantsi, Sortavala, Hanko, Kuhmo, Oulu from OSM/Wikidata
points via `places`; Suomussalmi and Petsamo battle sites from Wikidata P625.
Reconstructed: marching arrows, front lines, ceded area, and the sites of Taipale, Summa, Tolvajarvi, Kollaa and Raate
(placed approximately), all marked conjectural.

SUPPORT:
mainila: Winter War > Shelling of Mainila and Soviet intentions; Winter War > lead
invasion: Winter War > Start of invasion and political operations; Winter War > Soviet military plan
border-zone: Winter War > First battles and Soviet advance to Mannerheim Line
taipale: Winter War > First battles and Soviet advance to Mannerheim Line; Winter War > Battles of the Mannerheim Line
ladoga: Winter War > Battles in Ladoga Karelia and North Karelia; Winter War > First battles and Soviet advance to Mannerheim Line
suomussalmi: Winter War > Battles in Kainuu; Winter War > First battles and Soviet advance to Mannerheim Line
lapland: Winter War > Battles in Finnish Lapland
summa-1: Winter War > Battles of the Mannerheim Line
mottis: Winter War > Battles in Ladoga Karelia and North Karelia; Winter War > Soviet offensive on the Karelian Isthmus
summa-2: Winter War > Soviet offensive on the Karelian Isthmus
vyborg: Winter War > End of war in March
treaty: Winter War > Moscow Peace Treaty; Winter War > End of war in March
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

LENINGRAD = (30.316, 59.939)
HELSINKI = (24.944, 60.167)
VYBORG = (28.744, 60.709)
TERIJOKI = (29.707, 60.197)
SALLA = (28.667, 66.832)
KEMIJARVI = (27.433, 66.716)
PECHENGA = (31.212, 69.548)
SUOMUSSALMI = (28.915, 64.885)
KUHMO = (29.520, 64.126)
ILOMANTSI = (30.932, 62.673)
SORTAVALA = (30.691, 61.703)
HANKO = (22.968, 59.825)
OULU = (25.470, 65.012)
MOSCOW = (37.617, 55.751)
TAIPALE = (30.42, 60.65)      # approximate: between Suvanto (Q2656924) and the Taipale river mouth (Burnaya Q2992698)
SUMMA = (29.012, 60.507)      # Battle of Summa Q3486941 P625
TOLVAJARVI = (31.488, 62.288)  # Battle of Tolvajarvi Q639989 P625
KOLLAA = (32.256, 62.028)     # Battle of Kollaa Q934266 P625
RAATE = (29.66, 64.81)        # hamlet P625 via places
PETSAMO_SITE = (30.567, 69.25)  # Wikidata P625

FIN = ("Finland", "Q33")
SOV = ("Soviet Union", "Q15180")

ISTH_SOV = [LENINGRAD, (29.7, 60.35), (29.4, 60.4), SUMMA]
LAD_SOV = [(32.9, 62.0), (32.6, 62.03), (32.35, 62.03)]
KAI_SOV = [(31.2, 64.9), (30.2, 64.85), RAATE, SUOMUSSALMI]
SALLA_SOV = [(30.3, 66.8), (29.4, 66.8), SALLA]
PET_SOV = [(32.5, 69.6), (31.9, 69.55), PECHENGA]


def build() -> dict:
    st = Story()

    st.step("mainila", "A border incident and Soviet demands", "26 November 1939",
            """On 26 November 1939 a shelling was reported near the Soviet village of Mainila, close to the Finnish border. Moscow said Finnish artillery had killed four border guards and wounded nine, and demanded an apology and a Finnish withdrawal 20 to 25 km from the frontier. Finland denied responsibility and proposed a joint inquiry. Several Finnish and Russian historians have since concluded that the shelling was carried out from the Soviet side by an NKVD unit, to give the Soviets a pretext to leave the non-aggression pact, though the question still divides Russian historiography. The Soviet Union had earlier demanded that Finland cede border land, citing the protection of Leningrad, only 32 km from the frontier, and Finland had refused.""",
            date=when(1939, 11, end=(1939, 11)),
            camera={"center": [28.0, 61.5], "zoom": 5.0},
            entities=[ent(*FIN, role="refused the Soviet demands", show=True),
                      ent(*SOV, role="made the demands", show=True)])
    st.state("leningrad", active=True)
    st.state("viipuri", active=True)
    st.state("helsinki", active=True)

    st.step("invasion", "The Red Army crosses the border", "30 November 1939",
            """On 30 November 1939 Soviet forces invaded Finland without a declaration of war, with 21 divisions of about 450,000 men, and bombed Helsinki. Moscow had expected a victory within weeks. Mannerheim became commander-in-chief and Risto Ryti replaced Cajander as head of government. The Soviets installed a puppet government under Otto Wille Kuusinen, the Finnish Democratic Republic, also called the Terijoki Government after Terijoki, the first settlement taken. Finland took the matter to the League of Nations, which expelled the Soviet Union on 14 December. Soviet forces attacked on the Karelian Isthmus, north of Lake Ladoga, in North Karelia and Kainuu, at Salla in Lapland and at the Arctic port of Petsamo.""",
            date=when(1939, 11, end=(1939, 12)),
            camera={"center": [28.0, 63.5], "zoom": 4.2},
            entities=[ent(*SOV, role="attacker", show=True), ent(*FIN, role="defender", show=True),
                      ent("Finnish Democratic Republic", "Q62519", role="Soviet puppet government"),
                      ent("Carl Gustaf Emil Mannerheim", "Q152306", role="commander-in-chief")])
    st.state("terijoki", active=True, state="captured", by="su")
    st.put("su-isth", start=list(LENINGRAD), at=[29.7, 60.35], move="advance")
    st.put("su-lad", start=list(LAD_SOV[0]), at=list(LAD_SOV[0]))
    st.put("su-kai", start=[31.2, 64.9], at=[31.2, 64.9])
    st.put("su-sal", start=[30.3, 66.8], at=[30.3, 66.8])
    st.put("su-pet", start=[32.5, 69.6], at=[32.5, 69.6])
    st.put("fi-isth", start=[29.45, 60.42], at=[29.45, 60.42])
    st.put("fi-lad", start=[32.45, 62.05], at=[32.45, 62.05])
    st.put("fi-kai", start=[29.5, 64.9], at=[29.5, 64.9])
    st.put("fi-sal", start=[28.6, 66.4], at=[28.6, 66.4])
    st.put("fi-pet", start=[31.0, 69.45], at=[31.0, 69.45])
    st.state("front-isth", active=True, line=chain([LENINGRAD, (29.7, 60.35)]))
    conj(st)

    st.step("border-zone", "Delaying actions before the Mannerheim Line", "December 1939",
            """On the Karelian Isthmus about 250,000 Red Army soldiers faced 130,000 Finns. The Finns put about 21,000 men in front of the Mannerheim Line to delay and wear down the attackers before they reached it. Soviet tanks caused the most confusion at first, since the Finns had few anti-tank weapons. Logs and crowbars in the bogie wheels, and then the Molotov cocktail, mass-produced by the Alko company, answered them. Eighty Soviet tanks were destroyed in the border-zone fighting. By 6 December all the Finnish covering forces had withdrawn to the Mannerheim Line, which lay roughly 30 to 75 km from the border.""",
            date=when(1939, 12, end=(1939, 12)),
            camera={"center": [29.0, 60.6], "zoom": 7.0},
            entities=[ent(*FIN, show=True), ent(*SOV, show=True)])
    st.put("su-isth", at=[29.15, 60.44], move="advance", via=[[29.4, 60.4]])
    st.put("fi-isth", at=list(SUMMA), move="retreat")
    st.state("front-isth", line=chain(ISTH_SOV))
    conj(st)

    st.step("taipale", "Taipale: the first assault on the Line", "6–14 December 1939",
            """The first major Soviet attack on the Mannerheim Line came at Taipale, between Lake Ladoga, the Taipale river and the Suvanto waterway. The Finns had slightly higher and drier ground and had prepared fire plans for the Finnish artillery. After a forty-hour Soviet barrage the infantry crossed open ground and was repulsed with heavy losses. From 6 to 12 December a single division kept trying; then artillery, tanks and the 150th Rifle Division were brought up, and an attack on 14 December was thrown back as well. One hour-long assault left 1,000 dead and 27 tanks on the ice.""",
            date=when(1939, 12, end=(1939, 12)),
            camera={"center": [30.1, 60.65], "zoom": 7.5},
            entities=[ent(*FIN, show=True), ent(*SOV, show=True)])
    st.state("taipale-site", active=True)
    st.put("su-isth", at=[30.42, 60.59], start=[30.40, 60.52], move="advance")
    st.put("fi-isth", at=[30.40, 60.68], start=[30.40, 60.68])
    conj(st)

    st.step("ladoga", "Tolvajärvi and Kollaa in Ladoga Karelia", "December 1939",
            """North of Lake Ladoga the Red Army's strength surprised Finnish headquarters. Two Finnish divisions, with three support brigades, totalled over 30,000 men; the Soviets sent a division down nearly every road toward the border and had a 3:1 advantage in men, 5:1 in artillery, and air supremacy. Finnish units fell back to the Kollaa stream on 7 December, where ridges up to ten metres high gave a line that held until the war's end: Kollaa kestää, Kollaa holds. To the north, at Tolvajärvi, a much smaller Finnish force under Paavo Talvela defeated the Soviet 139th Division, supported by the 56th, on 11 or 12 December, the first Finnish victory of the war.""",
            date=when(1939, 12, end=(1939, 12)),
            camera={"center": [31.9, 62.0], "zoom": 7.0},
            entities=[ent(*FIN, show=True), ent(*SOV, show=True)])
    st.state("tolvajarvi-site", active=True)
    st.state("kollaa-site", active=True)
    st.put("su-lad", at=list(LAD_SOV[2]), move="advance", via=[list(LAD_SOV[1])])
    st.put("fi-lad", at=[32.15, 62.03], move="retreat")
    st.hide("fi-isth")
    conj(st)

    st.step("suomussalmi", "Suomussalmi and the Raate road", "December 1939 – January 1940",
            """In Kainuu the Finns did not expect a large attack, but the Red Army committed two divisions to cross the wilderness, take Oulu and cut Finland in two. Two roads led to Suomussalmi, the Juntusranta road to the north and the Raate road to the south. The Soviet 44th and parts of the 163rd Rifle Division, some 14,000 men, were almost destroyed in a Finnish ambush on the Raate road. A small unit blocked the advance, while Colonel Hjalmar Siilasvuo's 9th Division cut the retreat, split the column into mottis and destroyed them in detail. The Soviets suffered 7,000 to 9,000 casualties there, the Finnish units 400.""",
            date=when(1939, 12, end=(1940, 1)),
            camera={"center": [29.5, 64.7], "zoom": 7.0},
            entities=[ent("Battle of Suomussalmi", "Q477095", role="Finnish victory", show=False),
                      ent(*FIN, show=True), ent(*SOV, show=True)])
    st.state("suomussalmi-site", active=True)
    st.state("kuhmo", active=True)
    st.put("su-kai", at=list(SUOMUSSALMI), move="advance", via=KAI_SOV[1:3])
    st.put("fi-kai", at=[29.4, 64.8], move="attack")
    conj(st)

    st.step("lapland", "Salla and Petsamo in the far north", "December 1939",
            """In Lapland the Finns had expected only patrols, and the Soviets sent full divisions. At Salla the 88th and 122nd Divisions, together 35,000 men, advanced easily to the fork toward Kemijärvi and Pelkosenniemi. On 17 December a Soviet northern group was outflanked by a Finnish battalion, and the 122nd retreated, leaving much heavy equipment. The Finns reinforced their line in front of Kemijärvi, which held; after a Finnish counter-attack the Soviets fell back to a new line, where they stayed for the rest of the war. In the Arctic the Soviet 104th Division attacked the Finnish cover company at Petsamo, the Finns abandoned the port and fought delaying actions, hitting supply lines in the dark.""",
            date=when(1939, 12, end=(1939, 12)),
            camera={"center": [29.5, 68.0], "zoom": 5.0},
            entities=[ent("Battle of Petsamo", "Q2981215", role="Soviet capture of the Arctic port"),
                      ent(*FIN, show=True), ent(*SOV, show=True)])
    st.state("salla", active=True)
    st.state("petsamo-site", active=True)
    st.state("pechenga", active=True, state="captured", by="su")
    st.put("su-sal", at=list(SALLA), move="advance", via=SALLA_SOV[1:2])
    st.put("su-pet", at=list(PECHENGA), move="advance", via=PET_SOV[1:2])
    st.put("fi-sal", at=list(KEMIJARVI), move="retreat")
    st.put("fi-pet", at=[30.4, 69.1], move="retreat")
    st.hide("su-lad")
    conj(st)

    st.step("summa-1", "The first battle of Summa", "16–22 December 1939",
            """On 16 December Soviet units reached the Finnish line at Summa near Viipuri, where the Finns had built 41 reinforced-concrete bunkers, the strongest part of the Line. A planning error left a gap about one kilometre wide at the Munasuo swamp. On 19 December Soviet tanks broke through, but poor co-operation between arms meant they could not exploit it, and the Finns, who had no proper anti-tank weapons, stayed in their trenches. The tanks, stranded behind the line, struck strongpoints at random until they were destroyed, 20 tanks in all. By 22 December the Finns had won. A Finnish counter-attack under Harald Öhquist on 23 December failed, with 1,300 Finnish men lost.""",
            date=when(1939, 12, end=(1939, 12)),
            camera={"center": [29.0, 60.55], "zoom": 8.0},
            entities=[ent("Harald Öhquist", "Q2727101", role="Finnish corps commander"),
                      ent(*FIN, show=True), ent(*SOV, show=True)])
    st.state("summa-site", active=True)
    st.state("viipuri", state="held")
    st.put("su-isth", at=[29.08, 60.47], start=[29.2, 60.42], move="advance")
    st.put("fi-isth", at=list(SUMMA), start=list(SUMMA))
    st.hide("su-kai"); st.hide("fi-kai"); st.hide("fi-sal"); st.hide("fi-pet")
    conj(st)

    st.step("mottis", "Mottis and trench warfare", "January 1940",
            """In January the Isthmus front was quieter, but Soviet bombardments wore down the defenders, who sheltered in their fortifications by day and repaired them by night. Finnish artillery was ordered to fire only at direct ground threats because ammunition was short, and over 3,000 Finns were lost in trench warfare. North of Lake Ladoga, from 6 to 16 January the Finns resumed their offensive and divided Soviet divisions into smaller mottis. The encircled Soviet troops dug in and waited for air supply rather than breaking out. Short of men and heavy weapons, the Finns often attacked only the most dangerous pockets. In North Karelia the Soviets had decided to withdraw by the end of December.""",
            date=when(1940, 1, end=(1940, 1)),
            camera={"center": [30.8, 61.2], "zoom": 6.5},
            entities=[ent(*FIN, show=True), ent(*SOV, show=True)])
    st.state("motti", active=True, area=_motti())
    st.put("su-lad", start=list(LAD_SOV[2]), at=list(LAD_SOV[2]))
    st.put("fi-lad", start=[31.6, 61.76], at=[31.65, 61.67], move="attack")
    conj(st)

    st.step("summa-2", "The February breakthrough at Summa", "February 1940",
            """On 1 February the Soviets stepped up artillery and air bombardment on the Isthmus. After ten days of constant barrage they broke through in the second battle of Summa. Attacks were now screened by smoke, heavy artillery and armour, though infantry still charged in dense formations. By 11 February the Red Army had about 460,000 men, 3,350 guns, 3,000 tanks and 1,300 aircraft there, against eight Finnish divisions of about 150,000. Strongpoints fell one by one, and on 15 February Mannerheim authorised a general retreat of II Corps to a fallback line. On the eastern side the Finns kept the Soviets stalled at Taipale.""",
            date=when(1940, 2, end=(1940, 2)),
            camera={"center": [28.9, 60.65], "zoom": 8.0},
            entities=[ent("Carl Gustaf Emil Mannerheim", "Q152306", role="authorised the retreat"),
                      ent(*FIN, show=True), ent(*SOV, show=True)])
    st.state("front-isth", line=chain(ISTH_SOV + [(28.96, 60.55)]))
    st.put("su-isth", at=[28.96, 60.55], start=[29.08, 60.47], move="attack")
    st.put("fi-isth", at=[28.88, 60.63], start=list(SUMMA), move="retreat")
    st.hide("su-lad"); st.hide("fi-lad")
    conj(st)

    st.step("vyborg", "Viipuri and the road to peace", "March 1940",
            """On 5 March the Red Army advanced 10 to 15 km beyond the Mannerheim Line, entered the suburbs of Viipuri and set up a beachhead on the western Gulf of Viipuri. The Finns proposed an armistice on 6 March; the Soviets, wanting to keep up the pressure, declined. The Finnish delegation reached Moscow on 7 March and found Stalin absent and the demands raised. By 9 March artillery ammunition was exhausted and the hoped-for Franco-British expedition would not arrive in time, since Norway and Sweden had not granted passage. President Kallio reluctantly agreed to sign.""",
            date=when(1940, 3, end=(1940, 3)),
            camera={"center": [28.5, 60.7], "zoom": 8.0},
            entities=[ent("Kyösti Kallio", "Q209441", role="Finnish president who accepted the terms"),
                      ent(*FIN, show=True), ent(*SOV, show=True)])
    st.state("viipuri", state="contested")
    st.state("front-isth", line=chain(ISTH_SOV + [(28.96, 60.55), (28.80, 60.67)]))
    st.put("su-isth", at=[28.80, 60.67], start=[28.96, 60.55], move="attack")
    st.put("fi-isth", at=[28.72, 60.76], start=[28.88, 60.63], move="retreat")
    conj(st)

    st.step("treaty", "The Moscow Peace Treaty", "12–13 March 1940",
            """The Moscow Peace Treaty was signed on 12 March 1940 and a cease-fire took effect at noon Leningrad time the next day. Finland ceded the Karelian Isthmus and most of Ladoga Karelia, including Viipuri, together with part of Salla, the Rybachy Peninsula and four Gulf of Finland islands, about nine per cent of its territory. Hanko was leased to the Soviet Union as a base for 30 years. Petsamo, taken in the war, was returned. Between 422,000 and 450,000 Karelians were evacuated. The terms went beyond the pre-war Soviet demands. Finland kept its independence; the puppet Finnish Democratic Republic was reabsorbed into the Soviet Union.""",
            date=when(1940, 3, end=(1940, 3)),
            camera={"center": [28.0, 63.0], "zoom": 4.6},
            entities=[ent("Moscow Peace Treaty", "Q695285", role="ended the war"),
                      ent(*FIN, show=True), ent(*SOV, show=True)])
    st.state("ceded", active=True, area=_ceded())
    st.state("hanko", active=True)
    st.state("viipuri", state="captured", by="su")
    st.state("pechenga", state="recovered")
    st.state("front-isth", active=False)
    st.hide("su-isth"); st.hide("fi-isth"); st.hide("su-kai"); st.hide("su-sal"); st.hide("su-pet")

    features = [
        city("leningrad", LENINGRAD, "Leningrad", name="Saint Petersburg", qid="Q656", kind="city"),
        city("helsinki", HELSINKI, "Helsinki", name="Helsinki", kind="city"),
        city("viipuri", VYBORG, "Viipuri", name="Vyborg", kind="city"),
        city("terijoki", TERIJOKI, "Terijoki", name="Zelenogorsk", kind="town"),
        city("salla", SALLA, "Salla", name="Salla", kind="village"),
        city("kuhmo", KUHMO, "Kuhmo", name="Kuhmo", kind="town"),
        city("pechenga", PECHENGA, "Petsamo", name="Pechenga", kind="port"),
        city("hanko", HANKO, "Hanko", name="Hanko", kind="port"),
        city("taipale-site", TAIPALE, "Taipale", kind="site", conjectural=True),
        city("tolvajarvi-site", TOLVAJARVI, "Tolvajärvi", kind="site", conjectural=True),
        city("kollaa-site", KOLLAA, "Kollaa", kind="site", conjectural=True),
        site("suomussalmi-site", SUOMUSSALMI, "Suomussalmi", "Battle of Suomussalmi", "Q477095"),
        site("petsamo-site", PETSAMO_SITE, "Petsamo, 1939–40", "Battle of Petsamo", "Q2981215"),
        city("summa-site", SUMMA, "Summa", kind="site", conjectural=True),
        march("front-isth", "Soviet advance on the Isthmus", chain(ISTH_SOV), route_kind="campaign"),
        region("motti", "front", "Soviet pockets north of Ladoga", _motti(), side="fi"),
        region("ceded", "extent", "Territory ceded in March 1940", _ceded(), side="su"),
    ]
    return st.doc(
        schema=3, slug="winter-war", kind="war",
        entity={"name": "Winter War", "wikidata": "Q134949"},
        title="The Winter War, 1939–1940", date_label="1939–1940", year=1939,
        period={"start": {"year": 1939, "month": 11}, "end": {"year": 1940, "month": 3}},
        camera={"center": [28.0, 63.0], "zoom": 4.4},
        intro="""On 30 November 1939 the Soviet Union invaded Finland, three months after the Second World War began in Europe, after Finland refused to cede border territory that Moscow said it needed to secure Leningrad. The Red Army expected a victory in weeks, and most sources conclude that Moscow meant to take all of Finland, though some dispute this. Instead Finnish defenders, fighting in the forests and snow at temperatures as low as minus 43 degrees Celsius, stopped the attackers on the Karelian Isthmus, north of Lake Ladoga, at Suomussalmi and in Lapland for more than two months. A reorganised Red Army broke through at Summa in February 1940, and the Moscow Peace Treaty ended the war on 13 March, with Finland ceding about nine per cent of its territory but keeping its independence.""",
        outcome="Finland kept its independence but ceded the Karelian Isthmus, most of Ladoga Karelia and other land; the Soviet Union was expelled from the League of Nations.",
        uncertainty="""Arrows, front lines, unit positions and battle sites are approximate reconstructions, and the ceded area is a rough hull around named places, not the treaty line. Estimates of Soviet strength range widely (425,000 to 760,000 men; 2,514 to 6,541 tanks); the February build-up is given as 600,000 soldiers in 25 to 26 divisions, the Isthmus strength on 11 February as about 460,000. Historians disagree on whether Stalin aimed at conquering all of Finland: Dan Reiter and István Ravasz point to plans for regime change or for restoring the Tsarist borders, while William R. Trotter, Bradley Lightbody, A. Chubaryan and Stephen Kotkin argue against full conquest. The Tolvajärvi victory is dated 11 or 12 December; one account has the battle begin on 12 December and last about a week and a half. On the Raate road the Soviet force is given as about 14,000 or as 13,962 to 25,000; Soviet losses as 7,000 to 9,000 casualties, as 7,000 to 9,000 killed and 1,300 captured (Finnish estimates) or as 4,674 casualties (Soviet figures); Finnish losses as 400, or as 310 killed, 618 wounded and 92 missing. For the whole Suomussalmi battle, 12,972 to 29,100 Soviet and 2,700 Finnish casualties are given. Molotov ended the puppet government on 29 January 1940; it was dissolved into the Karelo-Finnish SSR when the treaty was signed. Soviet propaganda claimed the Mannerheim Line was as strong as the Maginot Line or stronger; Finnish historians have belittled its strength.""",
        legend=[{"swatch": "#b91c1c", "label": "Soviet advance (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Finnish positions", "style": "dot"},
                {"swatch": "#b91c1c", "label": "Territory ceded in 1940", "style": "fill"}],
        sources=[{"title": "Winter War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Winter_War", "kind": "web"}],
        sides=[{"id": "fi", "name": "Finland", "color": "#1d4ed8", "polity": {"name": "Finland", "wikidata": "Q33"}},
               {"id": "su", "name": "Soviet Union", "color": "#b91c1c", "polity": {"name": "Soviet Union", "wikidata": "Q15180"}}],
        units=[{"id": "su-isth", "side": "su", "kind": "army", "label": "Soviet forces, Karelian Isthmus"},
               {"id": "su-lad", "side": "su", "kind": "army", "label": "Soviet 8th Army, Ladoga Karelia"},
               {"id": "su-kai", "side": "su", "kind": "army", "label": "Soviet 44th and 163rd Divisions"},
               {"id": "su-sal", "side": "su", "kind": "army", "label": "Soviet 88th and 122nd Divisions"},
               {"id": "su-pet", "side": "su", "kind": "army", "label": "Soviet 104th Mountain Division"},
               {"id": "fi-isth", "side": "fi", "kind": "army", "label": "Finnish defenders, Isthmus"},
               {"id": "fi-lad", "side": "fi", "kind": "army", "label": "Finnish 12th and 13th Divisions"},
               {"id": "fi-kai", "side": "fi", "kind": "army", "label": "Finnish 9th Division"},
               {"id": "fi-sal", "side": "fi", "kind": "army", "label": "Finnish Lapland Group"},
               {"id": "fi-pet", "side": "fi", "kind": "army", "label": "Finnish cover company"}],
        features=features,
    )


def _ceded():
    return hull((28.55, 60.50), VYBORG, (29.7, 60.25), TAIPALE, (30.35, 61.1), SORTAVALA,
                KOLLAA, TOLVAJARVI, (30.2, 61.9), (29.3, 61.5), (28.7, 61.0), km=8)


def _motti():
    # north of the Lake Ladoga coastal road between Pitkaranta (Q179454) and Salmi (Q2642406); approximate
    return hull((31.50, 61.63), (31.72, 61.53), (31.90, 61.45), (31.95, 61.53), (31.65, 61.69), km=5)
