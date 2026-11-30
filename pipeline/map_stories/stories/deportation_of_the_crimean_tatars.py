"""Deportation of the Crimean Tatars, 1944 (with its aftermath to 1991) — map story builder (schema 3, migration).
Sources: Wikipedia "Deportation of the Crimean Tatars" (sections Background, Deportation, Mortality and death toll,
Rehabilitation, Repatriation), read through `brief` and `research`.
Anchors: Crimean towns from OSM/Wikidata points via `places`; Tashkent, Orenburg, Saratov, Yoshkar-Ola likewise.
Reconstructed: the rail lines (the article gives only the origin, the 3,200 km length and the destinations), the cordon
and the regions of settlement, the Azov sinking site and the Arabat Spit."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

SIMFEROPOL = (34.102, 44.952)
SEVASTOPOL = (33.522, 44.605)
YALTA = (34.169, 44.499)
BAKHCHYSARAI = (33.849, 44.745)
FEODOSIA = (35.375, 45.034)
DZHANKOY = (34.393, 45.712)
KERCH = (36.467, 45.356)
PEREKOP = (33.694, 46.162)
MELITOPOL = (35.37, 46.84)     # approximate, on the Crimea-Rostov rail axis
ROSTOV = (39.725, 47.261)
SARATOV = (46.035, 51.530)
ORENBURG = (55.098, 51.767)
AKTOBE = (57.2, 50.28)
ARALSK = (61.67, 46.8)
KYZYLORDA = (65.5, 44.85)
TURKESTAN = (68.25, 43.3)
TASHKENT = (69.279, 41.312)
KAZAN = (49.11, 55.79)
YOSHKAR = (47.887, 56.632)
ARABAT = (35.2, 45.6)          # Arabat Spit, conjectural centre
AZOV_SINK = (36.5, 46.05)      # "middle of the Azov Sea", conjectural

CRIMEA_BOX = [SEVASTOPOL, YALTA, FEODOSIA, KERCH, DZHANKOY, PEREKOP, BAKHCHYSARAI]

TO_PEREKOP = [DZHANKOY, (34.0, 46.0), PEREKOP]
TO_ROSTOV = [PEREKOP, (34.6, 46.5), MELITOPOL, (37.5, 47.1), ROSTOV]
TO_SARATOV = [ROSTOV, (42.0, 48.6), (44.0, 49.8), SARATOV]
TO_ORENBURG = [SARATOV, (50.0, 51.8), ORENBURG]
TO_ARAL = [ORENBURG, AKTOBE, (59.5, 48.5), ARALSK]
TO_TASHKENT = [ARALSK, KYZYLORDA, TURKESTAN, TASHKENT]
TO_NORTH = [SARATOV, (47.5, 53.2), KAZAN, YOSHKAR]

USSR = ("Soviet Union", "Q15180")
TATARS = ("Crimean Tatars", "Q117458")
CRIMEA = ("Crimea", "Q7835")
UZBEK = ("Uzbek Soviet Socialist Republic", "Q484578")
NKVD = ("NKVD", "Q182449")
RSFSR = ("Russian Soviet Federative Socialist Republic", "Q2184")
BERIA = ("Lavrentiy Beria", "Q141829")
STALIN = ("Joseph Stalin", "Q855")
KHRUSH = ("Nikita Khrushchev", "Q35314")
WW2 = ("World War II", "Q362")


def build() -> dict:
    st = Story()

    st.step("crimea-1944", "Crimea after the Axis retreat", "April 1944", """The Crimean Tatars had ruled the Crimean Khanate until Russia annexed it in 1783; in 1940 they numbered about 218,000, some 19 percent of the Crimean Autonomous Republic. Under the German and Romanian occupation they were divided: thousands served in the Red Army and with the partisans, while others joined German-sponsored units or Muslim Committees. Six Crimean Tatars were named Heroes of the Soviet Union. In April 1944 the Red Army drove the Axis out of Crimea. Most collaborators had already been evacuated by the retreating Wehrmacht, and many Soviet officials rejected claims of mass Tatar treason, but Muslim Committees organised from Berlin by Turkic foreigners worried a government already wary of Turkey.""",
            date=when(1944, 4), camera={"center": [34.4, 45.3], "zoom": 6.3},
            entities=[ent(*CRIMEA, role="the peninsula", show=True), ent(*TATARS, role="the people targeted"),
                      ent(*USSR, role="ordered the deportation", show=True), ent(*WW2, role="the war")])
    st.state("crimea-region", active=True, area=hull(*CRIMEA_BOX, km=30))
    for c in ("simferopol", "sevastopol", "yalta", "bakhchysarai", "dzhankoy"):
        st.state(c, active=True)
    st.put("tatars", start=list(BAKHCHYSARAI), at=list(BAKHCHYSARAI))

    st.step("order", "The order", "May 1944", """On 10 May 1944 Lavrentiy Beria recommended to Stalin that the Crimean Tatars be deported away from the border regions for their "traitorous actions". Stalin then issued State Defence Committee order No. 5859ss, which provided for their resettlement. The NKVD secured some 5,000 armed agents, the NKGB added 20,000 armed men, and a few thousand regular soldiers joined them. Two of Stalin's directives from May 1944 show that many parts of the Soviet government, from financing to transit, were involved.""",
            date=when(1944, 5), camera={"center": [34.4, 45.3], "zoom": 6.3},
            entities=[ent(*BERIA, role="proposed and supervised it"), ent(*STALIN, role="issued the order"),
                      ent(*NKVD, role="carried it out", show=True)])
    st.put("nkvd", start=list(SIMFEROPOL), at=list(SIMFEROPOL))

    st.step("roundup", "House to house", "18 May 1944", """Beginning on 18 May, NKVD agents went from house to house, mostly in the countryside, collecting Crimean Tatars at gunpoint; each family could take up to 500 kg of belongings. Children, women and the elderly, Communist Party members and Red Army soldiers were all taken. Only Crimean Tatar women married to men of ethnic groups that were not being punished escaped. Villagers made up most of those seized: just 18,983 of the exiles came from cities. Even the family of Uzeir Abduramanov, a Crimean Tatar Hero of the Soviet Union, was deported.""",
            date=when(1944, 5), camera={"center": [34.4, 45.3], "zoom": 6.6},
            entities=[ent(*NKVD, role="rounded up families", show=True), ent(*TATARS, role="deported")])
    st.put("nkvd", at=list(BAKHCHYSARAI), move="march", via=[(33.95, 44.85)])
    st.state("crimea-region", state="contested")
    st.note(offset(SIMFEROPOL, east=70_000, north=-10_000), "Rounded up at gunpoint", "event")

    st.step("loading", "Loading the trains", "18–20 May 1944", """Families were forced into sealed cattle trains, in theory fifty people to a wagon with their property, though one witness said there were 133 in hers. A single hole in the floor served as the toilet, and the doors were opened only rarely. The operation lasted just three days, to 20 May. In all at least 228,392 people were deported from Crimea, at least 191,044 of them Crimean Tatars in 47,000 families. Around 80,000 houses and 360,000 acres of land were left behind.""",
            date=when(1944, 5), camera={"center": [34.4, 45.5], "zoom": 6.6},
            entities=[ent(*NKVD, role="loaded the trains", show=True)])
    st.put("tatars", at=list(DZHANKOY), move="march", via=[(34.0, 45.2)]); conj(st)

    st.step("leaving-crimea", "Weeks in sealed wagons", "Late May 1944", """The trains carried the deportees out of Crimea on a journey of several weeks in overcrowded wagons, with very little food or water. The doors and windows were bolted shut, some pregnant women gave birth inside the cars, and typhus spread among the deportees. The Crimean Tatars called the railcars "crematoria on wheels". At least 7,889 of them died during the journey, about 4 percent of their people.""",
            date=when(1944, 5, end=(1944, 6)), camera={"center": [37.0, 47.0], "zoom": 5.2},
            entities=[ent(*USSR, role="ran the transport", show=True)])
    st.state("route", active=True, line=chain(TO_PEREKOP, TO_ROSTOV))
    st.put("tatars", at=list(ROSTOV), move="migrate", via=TO_PEREKOP[1:] + TO_ROSTOV[1:-1]); conj(st)
    st.state("crimea-region", state="abandoned")

    st.step("across-russia", "The long haul east", "Late May–June 1944", """Most deportees were bound for the Uzbek republic; others went to the Mari Autonomous Republic, the Kazakh republic and other remote regions of the Russian republic. Some witnesses said they travelled for 24 consecutive days. In the Kazakh republic the guards unlocked the doors only to throw the dead out beside the track.""",
            date=when(1944, 5, end=(1944, 6)), camera={"center": [48.0, 50.0], "zoom": 4.3},
            entities=[ent(*RSFSR, role="received deportees", show=True)])
    st.state("route", line=chain(TO_PEREKOP, TO_ROSTOV, TO_SARATOV, TO_ORENBURG))
    st.state("route-north", active=True, line=chain(TO_NORTH))
    st.put("tatars", at=list(ORENBURG), move="migrate", via=TO_SARATOV[1:] + TO_ORENBURG[1:-1]); conj(st)
    st.put("north", start=list(SARATOV), at=list(YOSHKAR), move="migrate", via=TO_NORTH[1:-1]); conj(st)
    st.state("saratov", active=True)

    st.step("central-asia", "Arrival in Uzbekistan", "29 May–8 June 1944", """The first trains reached the Uzbek republic on 29 May, and most had arrived by 8 June. Only there were the deportees let out of the sealed cars, and some were sent on to other places in Central Asia. Of the Crimean Tatars deported, 151,136 were sent to the Uzbek republic, 8,597 to the Mari republic, 4,286 to the Kazakh republic and 29,846 to other remote regions of the Russian republic. As 7,889 had died in transit, the NKVD registered 183,155 living arrivals. Uzbek locals, who had heard they were "traitors" and "fascist collaborators", threw stones at them, even at their children, and several assaults, some of them fatal, followed in later years.""",
            date=when(1944, 6), camera={"center": [64.0, 43.0], "zoom": 4.7},
            entities=[ent(*UZBEK, role="main place of exile", show=True), ent(*TATARS, role="settled as special settlers")])
    st.state("route", line=chain(TO_PEREKOP, TO_ROSTOV, TO_SARATOV, TO_ORENBURG, TO_ARAL, TO_TASHKENT))
    st.state("tashkent", active=True)
    st.put("tatars", at=list(TASHKENT), move="migrate", via=TO_ARAL[1:] + TO_TASHKENT[1:-1]); conj(st)
    st.hide("north"); st.hide("nkvd")

    st.step("special-settlers", "Special settlers", "Summer 1944", """The deportees were placed under the special-settlement regime as second-class citizens: they could not leave their assigned area or attend prestigious universities, and had to report regularly to the commandant's office. Many did forced labour in coal mines and construction battalions under NKVD supervision, eleven to twelve hours a day, seven days a week, for 200 to 400 grams of bread a day. Housing was insufficient, and some had to live in mud huts without doors or windows. Deaths were highest in the first five years: Soviet archives record 13,592 Crimean Tatars dead in exile between May 1944 and January 1945 and a further 13,183 during 1945, and the full toll is disputed because the NKVD kept incomplete records. In Crimea the authorities confiscated about 500,000 cattle and 40,000 tons of agricultural provisions, and Crimean Tatar place names were changed to Russian ones.""",
            date=when(1944, 7), camera={"center": [67.5, 41.0], "zoom": 5.4},
            entities=[ent(*UZBEK, role="the exile republic", show=True), ent(*NKVD, role="administered the settlements")])

    st.step("azov", "The Arabat Spit and the Azov boat", "20 July 1944", """On 4 July the NKVD reported to Stalin that the resettlement was complete, but it then found that one of its units had forgotten to deport people from the Arabat Spit. Instead of preparing another transfer by train, on 20 July the NKVD put hundreds of Crimean Tatars on an old boat, took it to the middle of the Sea of Azov and sank it. Those who did not drown were finished off with machine guns. On 14 July the State Defence Committee had authorised the settlement of 51,000 people, mostly Russians, on 17,000 empty collective farms in Crimea.""",
            date=when(1944, 7), camera={"center": [35.4, 45.6], "zoom": 7.2},
            entities=[ent(*NKVD, role="sank the boat", show=True)])
    st.hide("tatars")
    st.put("nkvd", start=list(BAKHCHYSARAI), at=list(ARABAT), move="march", via=[(34.6, 45.2)]); conj(st)
    st.state("arabat", active=True)
    st.note(AZOV_SINK, "Boat sunk, 20 July (approximate)", "death", conjectural=True)
    st.state("crimea-region", state="abandoned")

    st.step("abolished", "A people erased from the map", "1945–1950s", """On 30 June 1945 the Crimean Autonomous Republic was abolished. The term Crimean Tatar was banished from the Soviet lexicon, Muslim graveyards and religious sites were demolished or turned to secular use, and in the censuses of 1959, 1970 and 1979 many Crimean Tatars were forbidden to register as such and could declare themselves only as Tatars. In 1954 Khrushchev allowed Crimea to be included in the Ukrainian republic. A directive of 28 April 1956 ended the deportees' registration as special settlers, but they were still not allowed back to Crimea. When Khrushchev condemned Stalin's deportations in 1956 and most exiled peoples were allowed home, the Crimean Tatars, with the Soviet Germans and the Meskhetian Turks, were kept in exile.""",
            date=when(1945, 6), camera={"center": [40.0, 46.0], "zoom": 3.8},
            entities=[ent(*KHRUSH, role="released others, not them"), ent(*USSR, role="abolished the autonomy", show=True)])
    st.state("crimea-region", state="abandoned")
    st.hide("nkvd")

    st.step("petitions", "Petitions and the 1967 decree", "1957–1968", """From the 1950s the exiles petitioned for return, collecting 6,000 signatures in 1957 and 25,000 in 1961. Mustafa Dzhemilev, six months old at the deportation, grew up in Uzbekistan, became an activist for the right of return and spent a total of 17 years in Soviet prisons. In September 1967 a decree acknowledged that the charge of treason against the whole nation was "unreasonable", yet spoke only of citizens of Tatar nationality who had "taken root" in the Uzbek republic and gave no right of return. Groups who went back to Crimea on their own in 1968 were turned away: the authorities deported 6,000 of them again, though 577 families obtained permission to stay.""",
            date=when(1957), camera={"center": [48.0, 44.0], "zoom": 3.4},
            entities=[ent(*TATARS, role="petitioned to return"), ent(*USSR, role="refused return", show=True)])
    st.put("tatars", start=list(TASHKENT), at=list(TASHKENT))
    st.state("tashkent", active=True)

    st.step("return", "The return, 1989–1992", "1989–1992", """Under Gorbachev's perestroika a Tatar protest near the Kremlin in 1987 led to the Gromyko Commission, which found against Tatar claims, but a second commission recommended a renewed autonomy. On 14 November 1989 the Supreme Soviet declared the deportations a crime and the ban on return null and void. Dzhemilev came back that year, and at least 166,000 others had followed by January 1992. In 1991 a Russian law rehabilitated all repressed peoples. The return was fraught: there were Russian nationalist protests and clashes near Yalta that needed the army, local authorities were reluctant to help with jobs or housing, and about 100,000 who came back after Ukraine's independence faced obstacles to citizenship, including a costly bureaucratic process.""",
            date=when(1989, 1, end=(1992, 1)), camera={"center": [50.0, 44.5], "zoom": 3.6},
            entities=[ent(*TATARS, role="returned home"), ent(*CRIMEA, role="the homeland", show=True)])
    st.state("route-return", active=True, line=chain(list(reversed(TO_TASHKENT)), list(reversed(TO_ARAL)), list(reversed(TO_ORENBURG)), list(reversed(TO_SARATOV)), list(reversed(TO_ROSTOV)), list(reversed(TO_PEREKOP))))
    st.put("tatars", at=list(SIMFEROPOL), move="migrate", via=[ARALSK, ORENBURG, SARATOV, ROSTOV, PEREKOP]); conj(st)
    st.state("crimea-region", state="recovered")

    features = [
        city("simferopol", SIMFEROPOL, "Simferopol", name="Simferopol", kind="city"),
        city("sevastopol", SEVASTOPOL, "Sevastopol", name="Sevastopol", kind="port"),
        city("yalta", YALTA, "Yalta", name="Yalta", kind="port"),
        city("bakhchysarai", BAKHCHYSARAI, "Bakhchysarai", name="Bakhchysarai", kind="town"),
        city("dzhankoy", DZHANKOY, "Dzhankoy", name="Dzhankoy", kind="town"),
        city("saratov", SARATOV, "Saratov", name="Saratov", kind="city"),
        city("tashkent", TASHKENT, "Tashkent", name="Tashkent", kind="city"),
        city("arabat", ARABAT, "Arabat Spit", name="Arabat Spit", kind="site"),
        march("route", "Deportation rail route, 1944 (reconstructed)", chain(TO_PEREKOP), route_kind="migration"),
        march("route-north", "Northern branch to the Mari republic (reconstructed)", chain(TO_NORTH), route_kind="migration"),
        march("route-return", "Return to Crimea, 1989–92 (reconstructed)", chain(TO_PEREKOP), route_kind="migration"),
        region("crimea-region", "extent", "Crimea, Tatar homeland", hull(*CRIMEA_BOX, km=30), side="tatars"),
    ]
    return st.doc(
        schema=3, slug="deportation-of-the-crimean-tatars", kind="migration",
        entity={"name": "deportation of the Crimean Tatars", "wikidata": "Q1775286"},
        title="Deportation of the Crimean Tatars, 1944", date_label="1944 (aftermath to 1992)", year=1944,
        period={"start": {"year": 1944, "month": 4}, "end": {"year": 1992, "month": 1}},
        camera={"center": [45.0, 46.0], "zoom": 3.4},
        intro="""Between 18 and 20 May 1944 the Soviet security services deported the entire Crimean Tatar population of the peninsula, at least 191,044 people, in sealed cattle trains to the Uzbek republic, almost 3,200 km away, and to other remote regions. Moscow presented it as collective punishment for wartime collaboration, though by various estimates about 40,000 Tatars fought in the Red Army against roughly 20,000 who served the Axis, and most collaborators had left with the Germans. Several modern scholars see other motives: a plan to gain access to the Dardanelles and territory in Turkey, where the Tatars' Turkic kin lived, or a wish to clear minorities from the border regions. Nearly 8,000 died on the trains and tens of thousands more in exile, and the ban on their return was lifted only in 1989.""",
        outcome="The main operation removed the Crimean Tatars from Crimea in three days, 18–20 May 1944; they stayed in exile until the ban on return was voided in 1989, and at least 166,000 had gone back by January 1992.",
        uncertainty="The rail routes (loading at Dzhankoy, the line by Perekop, Rostov, Saratov and Orenburg, the northern branch), the Tashkent terminus, the return line and the NKVD movements are reconstructions; places of settlement inside the Uzbek republic are not specified. The Azov sinking site and the Arabat Spit marker are approximate; the Crimean homeland is a conjectural outline around named towns, not a border. Counts differ by category: at least 191,044 Crimean Tatars, at least 228,392 deportees of all groups, 183,155 Tatars registered alive on arrival. The 20,000 Axis and 40,000 Red Army figures are unattributed estimates. The exile death toll is disputed: Soviet archives give 13,592 Crimean Tatar deaths in exile from May 1944 to January 1945 and 13,183 more in 1945 (given together as at least 27,000); the 1949 count of 44,887 excess deaths in five years (elsewhere 44,125 or 32,107) covers all deportees from Crimea. Estimates include 34,300 (Dalchat Ediev), 40,000 to 44,000 (Brian Glyn Williams) and 40,000 to 80,000 (Hannibal Travis), and shares of 22% (the KGB), 27% (an NKVD report) and 46% (Crimean Tatar estimates). Returns: at least 166,000 by January 1992, around a quarter of a million in 1989–94, 260,000 from the late 1980s. Ukraine (2015) and seven other countries by 2025 recognised the deportation as genocide, as do scholars such as Timothy Snyder; a minority, including Alexander Statiev and Amir Weiner, dispute the label, Statiev finding no intent to exterminate.",
        legend=[{"swatch": "#15803d", "label": "Crimean Tatars: route and homeland (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Soviet state and NKVD", "style": "fill"}],
        sources=[{"title": "Deportation of the Crimean Tatars — Wikipedia", "url": "https://en.wikipedia.org/wiki/Deportation_of_the_Crimean_Tatars", "kind": "web"}],
        sides=[{"id": "tatars", "name": "Crimean Tatars", "color": "#15803d", "polity": {"name": TATARS[0], "wikidata": TATARS[1]}},
               {"id": "soviet", "name": "Soviet state", "color": "#b91c1c", "polity": {"name": USSR[0], "wikidata": USSR[1]}}],
        units=[{"id": "tatars", "side": "tatars", "kind": "group", "label": "Crimean Tatar deportees"},
               {"id": "north", "side": "tatars", "kind": "group", "label": "Northern branch"},
               {"id": "nkvd", "side": "soviet", "kind": "army", "label": "NKVD and NKGB force"}],
        features=features,
    )
