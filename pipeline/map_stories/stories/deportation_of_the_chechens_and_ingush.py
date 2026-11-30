"""Deportation of the Chechens and Ingush, 1944-1991 — map story builder (schema 3, migration).
Sources: Wikipedia, "Deportation of the Chechens and Ingush", read through `brief` and `research`.
Anchors: towns from OSM/Wikidata points (Grozny, Nazran, Mozdok, Malgobek, Kizlyar, Astrakhan, Aralsk, Kyzylorda,
Karaganda, Bishkek, Almaty); Khaibakh from its own P625 (Q776377).
Reconstructed: the rail routes (the article gives only the origin, a transit of about a month and the receiving
republics), the settlement areas in Kazakhstan and Kyrgyzstan, and the extent of the dissolved republic."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

GROZNY = (45.693, 43.320)
NAZRAN = (44.754, 43.232)
KHAIBAKH = (45.350, 42.883)   # P625 Q776377
MOZDOK = (44.654, 43.736)
MALGOBEK = (44.587, 43.513)
KIZLYAR = (46.714, 43.855)
ASTRAKHAN = (48.033, 46.350)
ATYRAU = (51.914, 47.107)
ARALSK = (61.661, 46.798)
KYZYLORDA = (65.504, 44.843)
TARAZ = (71.37, 42.90)        # approximate, on the likely line to Frunze (conjectural)
KARAGANDA = (73.106, 49.842)
PAVLODAR = (76.946, 52.286)
KOKSHETAU = (69.381, 53.285)
BISHKEK = (74.604, 42.869)
KG_W = offset(BISHKEK, east=-70_000, north=-15_000)   # illustrative Chuy valley points, kept inside the Kirghiz SSR
KG_E = offset(BISHKEK, east=60_000, north=-25_000)
KG_S = offset(BISHKEK, north=-45_000)
ALMATY = (76.946, 43.236)
GUDERMES = (46.096, 43.349)
NAURSKAYA = (45.312, 43.651)  # DB point Q2025001, seat of the Naur district
SHELKOVSKAYA = (46.333, 43.509)  # DB point Q906612, Shelkovsky district
ARTEZIAN = (46.670, 44.945)   # OSM village north of Kizlyar; keeps the reconstructed line on land

LEG_A = [GROZNY, GUDERMES, KIZLYAR]
LEG_B = [KIZLYAR, ARTEZIAN, ASTRAKHAN]
LEG_C = [ASTRAKHAN, (50.0, 46.6), ATYRAU, (56.0, 47.6), ARALSK]
LEG_KZ = [ARALSK, (68.0, 47.0), KARAGANDA]
LEG_KG = [ARALSK, KYZYLORDA, TARAZ, BISHKEK]

USSR = ("Soviet Union", "Q15180")
CHE = ("Chechens", "Q31230")
ING = ("Ingush people", "Q485010")
NKVD = ("NKVD", "Q182449")
KAZ = ("Kazakh Soviet Socialist Republic", "Q168811")
STALIN = ("Joseph Stalin", "Q855")
BERIA = ("Lavrentiy Beria", "Q141829")
KHRU = ("Nikita Khrushchev", "Q35314")
KHAI = ("Khaibakh massacre", "Q776377")
RSFSR = ("Russian Soviet Federative Socialist Republic", "Q2184")
DAG = ("Dagestan ASSR", "Q1157215")
GEO = ("Georgian SSR", "Q130229")


def build() -> dict:
    st = Story()
    st.step("republic", "A republic under watch", "February 1944", """The 1939 census registered 407,690 Chechens and 92,074 Ingush in the Soviet Union. Their republic was the Checheno-Ingush ASSR, formed in 1936 from two autonomous oblasts. Soviet authorities had faced a rising led by Khasan Israilov since 1940 and accused the two peoples of collaboration with Germany, a charge never proven in a Soviet court and rejected by several historians. German troops never reached Grozny. Since October 1943 about a hundred thousand troops and operatives had been moved in, officially to repair roads and bridges, and lodged in homes.""",
            date=when(1944, 2), camera={"center": [45.6, 43.3], "zoom": 6.4},
            entities=[ent(*USSR, role="issued the order", show=True), ent(*CHE, role="deported people"), ent(*ING, role="deported people"), ent(*NKVD, role="carried out the operation")])
    st.state("grozny", active=True); st.state("nazran", active=True); st.state("mozdok", active=True)
    st.state("republic", active=True, state="held", area=hull(GROZNY, NAZRAN, MALGOBEK, GUDERMES, KHAIBAKH, km=18))
    st.put("nkvd", start=list(MOZDOK), at=list(GROZNY), move="march")
    st.put("home", start=list(GROZNY), at=list(GROZNY))
    st.note(offset(NAZRAN, east=20_000, north=25_000), "Troops billeted since Oct 1943", "event")

    st.step("roundup", "Operation Lentil begins", "23 February 1944", """On 23 February 1944, Red Army Day, the NKVD began Operation Lentil, called Aardakh, the Exodus, by many Chechens. Beria, who had arrived in Grozny on 20 February, supervised it, with Ivan Serov and Bogdan Kobulov. Troops went house to house and gave families 15 to 30 minutes to pack. The plan called for 300,000 people from the lowlands in three days and 150,000 from the mountains afterwards. Beria reported that 94,741 people had been removed by 11 p.m. on the first day. About 19,000 officers and 100,000 soldiers took part, and some 500 people were deported by mistake.""",
            date=when(1944, 2, end=(1944, 2)),
            entities=[ent(*BERIA, role="supervised the operation"), ent(*STALIN, role="approved the operation"), ent(*NKVD, role="carried it out")])
    st.state("lowland", active=True, state="contested", area=hull(GROZNY, NAZRAN, GUDERMES, MALGOBEK, km=18))
    st.put("nkvd", at=list(NAZRAN), move="march")
    st.put("home", at=list(GUDERMES), move="migrate")
    conj(st)

    st.step("khaibakh", "Khaibakh", "27 February 1944", """In the mountain village of Khaibakh about 700 people were locked in a barn and burned to death on the orders of NKVD General Mikheil Gveshiani, whom Beria reportedly praised and promised a medal. Under Beria's verbal order that anyone deemed untransportable be killed on the spot, the old, the ill and the infirm were shot or left to starve. Some 6,000 people were stuck in the snow in the Galanchozh district. Soldiers also shot people who resisted, protested or walked too slowly. A 1990 commission concluded that the Khaibakh massacre took place; the historian Pavel Polyan later judged the key telegram doubtful and the event unproven, and Russia's Ministry of Culture has called it a falsification.""",
            date=when(1944, 2, end=(1944, 2)), camera={"center": [45.4, 42.95], "zoom": 8.0},
            entities=[ent(*KHAI, role="massacre site")])
    st.state("khaibakh", active=True, state="destroyed")
    st.put("nkvd", at=list(KHAIBAKH), move="march")

    st.step("loading", "Onto the freight cars", "23 February to 13 March 1944", """People were taken by truck to railheads and loaded into unheated freight cars, 40 to 45 to a car. The deportation used 180 special trains and about 14,200 freight cars plus 1,000 flat cars over 23 February to 13 March, almost 350 cars a day. 478,479 people were resettled in the Aardakh, 387,229 Chechens and 91,250 Ingush; 40 to 50 percent were children. Each family could take up to 500 kg. Livestock went to collective farms elsewhere.""",
            date=when(1944, 2, end=(1944, 3)), camera={"center": [47.5, 44.6], "zoom": 5.6},
            entities=[ent(*CHE, role="deported"), ent(*ING, role="deported")])
    st.state("rail1", active=True, line=chain(LEG_A, LEG_B))
    st.state("kizlyar", active=True); st.state("astrakhan", active=True)
    st.put("trainkz", start=list(GROZNY), at=list(ASTRAKHAN), move="migrate", via=LEG_A[1:] + LEG_B[1:-1])
    st.put("trainkg", start=list(GROZNY), at=list(ASTRAKHAN), move="migrate", via=LEG_A[1:] + LEG_B[1:-1])
    st.hide("home"); st.hide("nkvd")
    conj(st)

    st.step("transit", "A month on the rails", "March 1944", """The transit lasted almost a month and covered nearly 2,000 miles. Wagons were locked from outside, without light, heating or water. Food came only sporadically, the dead were buried in the snow at stops, and typhus spread. Local people at stations were reportedly forbidden to help. Some Russian sources claim that 1,272 people died in transit.""",
            date=when(1944, 3), camera={"center": [62.0, 46.0], "zoom": 3.9})
    st.state("rail1", line=chain(LEG_A, LEG_B, LEG_C))
    st.state("railkz", active=True, line=chain(LEG_KZ))
    st.state("railkg", active=True, line=chain(LEG_KG))
    st.state("aralsk", active=True)
    st.put("trainkz", at=list(ARALSK), move="migrate", via=LEG_C[1:-1])
    st.put("trainkg", at=list(ARALSK), move="migrate", via=LEG_C[1:-1])
    conj(st)

    st.step("arrival", "To the Kazakh and Kirghiz SSRs", "March 1944", """The trains discharged people in places with little shelter or food. 239,768 Chechens and 78,479 Ingush were sent to the Kazakh SSR, and 70,089 Chechens and 2,278 Ingush to the Kirghiz SSR, with smaller numbers to the Uzbek SSR, the Tajik SSR and the Russian SFSR. In Kirghizia only 5,000 of 31,000 families had housing by 1 September 1944, and some lived in tents.""",
            date=when(1944, 3, end=(1944, 4)), camera={"center": [70.0, 46.5], "zoom": 3.7},
            entities=[ent(*KAZ, role="main receiving republic", show=True), ent(*RSFSR, role="some deportees settled")])
    st.state("kazzone", active=True, state="held", area=hull(KYZYLORDA, KARAGANDA, KOKSHETAU, PAVLODAR, ALMATY, km=60))
    st.state("kyrzone", active=True, state="held", area=hull(BISHKEK, KG_W, KG_E, KG_S, km=12))
    st.state("karaganda", active=True); st.state("bishkek", active=True)
    st.put("trainkz", at=list(KARAGANDA), move="migrate", via=LEG_KZ[1:-1])
    st.put("trainkg", at=list(BISHKEK), move="migrate", via=LEG_KG[1:-1])
    conj(st)

    st.step("dissolved", "A republic erased", "March 1944", """With the population gone, the Checheno-Ingush ASSR was dissolved and became Grozny Oblast, which also took the Kizlyar and Naur districts. Parts went to North Ossetia (part of the Prigorodny District), the Georgian SSR and the Dagestan ASSR; the Georgian SSR grew from 69,300 to 76,400 square kilometres. A number of Chechen and Ingush place names were replaced with Russian ones, mosques were destroyed, books and manuscripts were burned, villages were razed and cemeteries bulldozed. Oil output fell more than tenfold in 1944 compared with 1943.""",
            date=when(1944, 3, end=(1944, 12)), camera={"center": [45.7, 43.4], "zoom": 6.2},
            entities=[ent(*DAG, role="received land"), ent(*GEO, role="received land"), ent(*RSFSR, role="Grozny Oblast formed", show=True)])
    st.hide("trainkz"); st.hide("trainkg")
    st.state("republic", state="destroyed")
    st.state("groblast", active=True, state="new", area=hull(GROZNY, GUDERMES, KIZLYAR, NAURSKAYA, km=25))

    st.step("sweeps", "Searching the rest of the USSR", "May 1944", """In May 1944 Beria ordered the NKVD to search the whole Soviet Union for remaining Chechens and Ingush, 'not leaving a single one'. A further 4,146 were found in Dagestan, Azerbaijan, Georgia, Krasnodar Krai and the Rostov and Astrakhan oblasts. Chechens and Ingush serving in the Red Army were discharged and sent to Central Asia. With these additions the number of deportees grew to 493,269, while Beria told Stalin in July 1944 that 496,460 had been deported. Only Chechen and Ingush women married to members of other peoples were spared, though Russian wives of Chechen or Ingush men were deported unless they divorced.""",
            date=when(1944, 5, end=(1944, 7)), camera={"center": [44.5, 44.0], "zoom": 4.6},
            entities=[ent(*BERIA, role="ordered the search")])

    st.step("settlement", "Special settlement", "1944 to 1948", """Deportees were placed under the regime of special settlement: no wire, but anyone aged 16 or over reported monthly to the NKVD, and escape meant the gulag. Heavy labour on construction sites, mines and factories was paid in food coupons. Estimates of deaths differ widely: the NKVD records 144,704 deaths among Chechens, Ingush, Karachays and Balkars in 1944-48, Pohl estimates 123,000 Chechen and Ingush deaths by 1949, Ediev gives 125,500 Chechens and 20,300 Ingush, and Chechen historians claim 400,000 from a higher number of deportees. Dunlop's 200,000 measures population loss, including births that did not happen. The NKVD figure amounts to a death rate of 23.7 percent across the four peoples; Ediev's figures are 30.8 percent of the Chechen and 21.3 percent of the Ingush deportees.""",
            date=when(1944, 8, end=(1948, 11)), camera={"center": [70.0, 46.5], "zoom": 3.7})
    st.state("kazzone", state="infected")
    st.state("kyrzone", state="infected")

    st.step("decree", "Permanent exile", "26 November 1948", """On 26 November 1948 the Presidium of the Supreme Soviet decreed permanent exile for the deported peoples, among them the Chechens and Ingush, Crimean Tatars, Germans, Balkars and Kalmyks. Settlers could not travel beyond three kilometres of their place of residence, and public mention of the deportations was prohibited. The settlers were the target of various provocations in the Kazakh SSR: in May 1955 a coal-mine worker at Ekibastuz fought a Chechen colleague, and the fight escalated into a pogrom in which Russian hooligans attacked a police station sheltering Chechens who had fled. By April 1957 about 415,000 Chechens and Ingush lived in the Kazakh and Kirghiz republics.""",
            date=when(1948, 11, end=(1955, 12)), camera={"center": [70.0, 46.5], "zoom": 3.7})

    st.step("thaw", "Stalin's death and rehabilitation", "1953 to 1957", """Stalin died on 5 March 1953; Beria and Kobulov were arrested in June and executed that December on unrelated charges. Khrushchev condemned the mass deportations in his secret speech of February 1956. On 16 July 1956 the Presidium lifted the special-settlement restrictions, and in January 1957 the Council of Ministers allowed free travel. Some people had begun returning in 1954 and were sent back; between 25,000 and 30,000 returned in 1956 alone. The exile had lasted 13 years.""",
            date=when(1953, 3, end=(1957, 1)), camera={"center": [60.0, 46.0], "zoom": 3.2},
            entities=[ent(*KHRU, role="denounced the deportations"), ent(*USSR, show=True)])

    st.step("return", "The return", "1957 to 1959", """More than 50,000 families returned in 1957. They found homes and farms run down and often occupied by other peoples, and mountain areas still restricted, so many settled in the lowlands. Conflict with Ossetians over the Prigorodny District began. The authorities paused the flow in summer 1957. By 1959, 58.2 percent of Chechens and 45.3 percent of Ingush had come back, and by 1970 the figures reached 83.0 and 72.1 percent living in the republic. Some Chechens stayed in Kyrgyzstan, and about 100,000 still lived in Kazakhstan in 2010.""",
            date=when(1957, 1, end=(1959, 12)), camera={"center": [58.0, 46.0], "zoom": 3.3})
    st.state("railback", active=True, line=chain(list(reversed(LEG_C)), list(reversed(LEG_B)), list(reversed(LEG_A))))
    st.put("returnees", start=list(ARALSK), at=list(GROZNY), move="migrate", via=[ATYRAU, ASTRAKHAN, KIZLYAR])
    conj(st)

    st.step("restored", "The republic restored", "1957 to 1958", """In January 1957 the Supreme Soviet of the RSFSR re-instated the Chechen-Ingush ASSR and abolished Grozny Oblast; another account dates the restoration, by a decree from Moscow, to 1958. North Ossetia kept the Prigorodny District and Psedakh, and the Georgian SSR kept the Darial Gorge, amounting to the loss of about a sixth of Ingushetia's land. The Kizlyar district passed to the Dagestan ASSR, while the Naur and Shelkovsky districts on the left bank of the Terek stayed with the republic, which also received the Itum-Kalinsky district from the Georgian SSR as compensation. In August 1958 a riot by Russians in Grozny, after a fatal fight, demanded the restoration of Grozny Oblast or the re-deportation of Chechens and Ingush, and was put down. Russians made up 49 percent of the republic by 1959.""",
            date=when(1957, 1, end=(1958, 12)), camera={"center": [45.6, 43.3], "zoom": 6.4},
            entities=[ent(*RSFSR, show=True), ent(*GEO, role="kept the Darial Gorge"), ent(*DAG, role="received the Kizlyar district")])
    st.state("groblast", active=False)
    st.state("republic", active=True, state="recovered", area=hull(GROZNY, NAZRAN, MALGOBEK, GUDERMES, KHAIBAKH, NAURSKAYA, SHELKOVSKAYA, km=16))
    st.state("grozny", state="recovered")

    st.step("recognition", "Rehabilitation law", "26 April 1991", """On 26 April 1991 the Supreme Soviet of the Russian Soviet Federative Socialist Republic, under Boris Yeltsin, passed the law On the Rehabilitation of Repressed Peoples. Its second article condemned mass deportations as Stalin's policy of defamation and genocide. Scholars including Nicolas Werth, Philipp Ther and Adam Jones describe the deportation as genocide, and the European Parliament recognised it as an act of genocide in 2004. The Chechen separatist government also recognised it as genocide.""",
            date=when(1991, 4, end=(1991, 4)), camera={"center": [45.6, 43.3], "zoom": 6.4},
            entities=[ent(*RSFSR, role="passed the rehabilitation law", show=True)])

    features = [
        city("grozny", GROZNY, "Grozny", name="Grozny", kind="city"),
        city("nazran", NAZRAN, "Nazran", name="Nazran", kind="town"),
        city("mozdok", MOZDOK, "Mozdok", name="Mozdok", kind="town"),
        city("kizlyar", KIZLYAR, "Kizlyar", name="Kizlyar", kind="town"),
        city("astrakhan", ASTRAKHAN, "Astrakhan", name="Astrakhan", kind="city"),
        city("aralsk", ARALSK, "Aralsk", name="Aralsk", kind="town"),
        city("karaganda", KARAGANDA, "Karaganda", name="Karaganda", kind="city"),
        city("bishkek", BISHKEK, "Frunze (Bishkek)", name="Bishkek", kind="city"),
        site("khaibakh", KHAIBAKH, "Khaibakh, 27 February 1944", "Khaibakh massacre", "Q776377"),
        march("rail1", "Special trains from Grozny to Aralsk (reconstructed)", chain(LEG_A, LEG_B, LEG_C), route_kind="migration"),
        march("railkz", "Branch to the Kazakh steppe (reconstructed)", chain(LEG_KZ), route_kind="migration"),
        march("railkg", "Branch to Frunze (reconstructed)", chain(LEG_KG), route_kind="migration"),
        march("railback", "Return routes 1956-59 (reconstructed)", chain(LEG_C, LEG_B, LEG_A), route_kind="migration"),
        region("republic", "extent", "Checheno-Ingush ASSR (approximate extent)", hull(GROZNY, NAZRAN, MALGOBEK, GUDERMES, KHAIBAKH, km=18), side="v"),
        region("lowland", "front", "Lowland round-up zone (approximate)", hull(GROZNY, NAZRAN, GUDERMES, MALGOBEK, km=18), side="s"),
        region("groblast", "extent", "Grozny Oblast, 1944 (approximate)", hull(GROZNY, GUDERMES, KIZLYAR, NAURSKAYA, km=25), side="s"),
        region("kazzone", "spread", "Settlement zone, Kazakh SSR (illustrative)", hull(KYZYLORDA, KARAGANDA, KOKSHETAU, PAVLODAR, ALMATY, km=60), side="v"),
        region("kyrzone", "spread", "Settlement zone, Kirghiz SSR (illustrative)", hull(BISHKEK, KG_W, KG_E, KG_S, km=12), side="v"),
    ]
    return st.doc(
        schema=3, slug="deportation-of-the-chechens-and-ingush", kind="migration",
        entity={"name": "Deportation of the Chechens and Ingush", "wikidata": "Q654363"},
        title="Operation Lentil: the deportation of the Chechens and Ingush, 1944", date_label="1944–1991", year=1944,
        period={"start": {"year": 1944, "month": 2}, "end": {"year": 1991, "month": 4}},
        camera={"center": [55.0, 46.0], "zoom": 3.0},
        intro="""On 23 February 1944, during the Second World War, the Soviet government began deporting the whole Chechen and Ingush population of the North Caucasus to Central Asia. The order came from NKVD chief Lavrentiy Beria with Stalin's approval, and the operation, code-named Lentil, was prepared from at least October 1943. 478,479 people were carried on 180 special trains, mostly to the Kazakh and Kirghiz republics, and the Checheno-Ingush ASSR was dissolved. The Soviet government accused the two peoples of collaborating with Germany, a charge never proven in a Soviet court; officially the repression answered "armed resistance to Soviet power". The story follows the round-up, the rail journey, the years of special settlement, the return after 1956 and the 1991 rehabilitation law.""",
        outcome="""478,479 people were deported in the operation and 496,460 by Beria's July 1944 count; of about 496,000, at least a quarter died. Most archival and scholarly counts give 100,000 to 150,000 deaths; Chechen sources claim 400,000. The republic was re-instated in 1957, or 1958 by another account.""",
        uncertainty="""The rail routes via Astrakhan, Atyrau and Aralsk, with branches to the Kazakh steppe and to Frunze (now Bishkek), the settlement zones in the Kazakh and Kirghiz SSRs, the extents of the republic and of Grozny Oblast, the lowland round-up zone and the return routes are reconstructed; only the origin, a transit of almost a month and the receiving republics are recorded. The restoration of the republic is dated to January 1957, when the Supreme Soviet of the RSFSR re-instated it and abolished Grozny Oblast, and in another account to 1958, by a decree from Moscow. One account has it restored in its 1936 borders while listing land that North Ossetia and the Georgian SSR kept; another says the pre-1944 borders were not preserved. Death figures differ: NKVD archives and scholars such as Pohl and Ediev give roughly 100,000 to 150,000 deaths, Dunlop's 200,000 includes lost births, and Chechen historians claim 400,000 from a higher estimate of deportees. The Khaibakh massacre was affirmed by a 1990 commission but is doubted by Pavel Polyan, who questions the Gveshiani telegram, and denied by Russia's Ministry of Culture. Historians such as Moshe Gammer, Ben Fowkes and Tony Wood reject the charge of collaboration with Germany, which was never proven in a Soviet court.""",
        legend=[{"swatch": "#b91c1c", "label": "Deportation route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Area of the Chechens and Ingush", "style": "fill"},
                {"swatch": "#475569", "label": "Soviet operation", "style": "fill"}],
        sources=[{"title": "Deportation of the Chechens and Ingush — Wikipedia", "url": "https://en.wikipedia.org/wiki/Deportation_of_the_Chechens_and_Ingush", "kind": "web"}],
        sides=[{"id": "s", "name": "Soviet state (NKVD)", "color": "#475569", "polity": {"name": USSR[0], "wikidata": USSR[1]}},
               {"id": "v", "name": "Chechens and Ingush", "color": "#1d4ed8"}],
        units=[{"id": "nkvd", "side": "s", "kind": "army", "label": "NKVD troops"},
               {"id": "home", "side": "v", "kind": "group", "label": "Chechen and Ingush population"},
               {"id": "trainkz", "side": "v", "kind": "group", "label": "Trains to the Kazakh SSR"},
               {"id": "trainkg", "side": "v", "kind": "group", "label": "Trains to the Kirghiz SSR"},
               {"id": "returnees", "side": "v", "kind": "group", "label": "Returnees"}],
        features=features,
    )
