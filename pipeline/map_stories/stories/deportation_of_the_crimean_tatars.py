"""Deportation of the Crimean Tatars, 1944 (with its aftermath to 1991) — map story builder (schema 3, migration).
Sources: Wikipedia "Deportation of the Crimean Tatars" (sections Background, Deportation, Mortality and death toll,
Rehabilitation, Repatriation), read through `brief` and `research`.
Anchors: Crimean towns from OSM/Wikidata points via `places`; Tashkent, Samarkand, Fergana, Orenburg, Saratov, Yoshkar-Ola likewise.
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
SAMARKAND = (66.976, 39.655)
FERGANA = (71.791, 40.376)
KAZAN = (49.11, 55.79)
YOSHKAR = (47.887, 56.632)
ARABAT = (35.2, 45.6)          # Arabat Spit, conjectural centre
AZOV_SINK = (35.75, 45.7)      # "middle of the Azov Sea", conjectural

CRIMEA_BOX = [SEVASTOPOL, YALTA, FEODOSIA, KERCH, DZHANKOY, PEREKOP, BAKHCHYSARAI]
UZBEK_BOX = [TASHKENT, SAMARKAND, FERGANA]

TO_PEREKOP = [DZHANKOY, (34.0, 46.0), PEREKOP]
TO_ROSTOV = [PEREKOP, (34.6, 46.5), MELITOPOL, (37.5, 47.1), ROSTOV]
TO_SARATOV = [ROSTOV, (42.0, 48.6), (44.0, 49.8), SARATOV]
TO_ORENBURG = [SARATOV, (50.0, 51.8), ORENBURG]
TO_ARAL = [ORENBURG, AKTOBE, (59.5, 48.5), ARALSK]
TO_TASHKENT = [ARALSK, KYZYLORDA, TURKESTAN, TASHKENT]
TO_SAMARKAND = [TASHKENT, (68.0, 40.3), SAMARKAND]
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

    st.step("crimea-1944", "Crimea after the Axis retreat", "April 1944", """The Crimean Tatars had held their own khanate until 1783, and by 1944 they were about a fifth of the peninsula's people, roughly 218,000 in 1940. Through the occupation they were split: thousands served in the Red Army and the partisans, while others joined German-sponsored units or Muslim Committees. In April 1944 the Red Army drove the Axis out of Crimea. Most collaborators had by then left with the Wehrmacht, but the Soviet leadership, already wary of Turkey and of a Turkic border population, began to treat the Tatars as a single guilty people.""",
            date=when(1944, 4), camera={"center": [34.4, 45.3], "zoom": 6.3},
            entities=[ent(*CRIMEA, role="the peninsula", show=True), ent(*TATARS, role="the people targeted"),
                      ent(*USSR, role="ordered the deportation", show=True), ent(*WW2, role="the war's Crimean campaign")])
    st.state("crimea-region", active=True, area=hull(*CRIMEA_BOX, km=30))
    for c in ("simferopol", "sevastopol", "yalta", "bakhchysarai", "dzhankoy"):
        st.state(c, active=True)
    st.put("tatars", start=list(BAKHCHYSARAI), at=list(BAKHCHYSARAI))

    st.step("order", "The order", "May 1944", """On 10 May 1944 Lavrentiy Beria recommended to Stalin that the Crimean Tatars be removed from the border zone for their supposed treason. Stalin answered with the State Defence Committee order No. 5859ss, which provided for their resettlement. Planners set aside rolling stock and money, and the NKVD gathered some 5,000 of its own agents, 20,000 armed security men from the NKGB and a few thousand soldiers. The scale of the machinery shows how much of the Soviet state was drawn into a three-day operation.""",
            date=when(1944, 5), camera={"center": [34.4, 45.3], "zoom": 6.3},
            entities=[ent(*BERIA, role="proposed and supervised it"), ent(*STALIN, role="signed the order"),
                      ent(*NKVD, role="carried it out", show=True)])
    st.put("nkvd", start=list(SIMFEROPOL), at=list(SIMFEROPOL))

    st.step("roundup", "Dawn on 18 May", "18 May 1944", """Beginning on 18 May, NKVD and NKGB men went from house to house, mostly in villages, and gave families minutes to leave, with up to 500 kg of belongings each. Party members and Red Army soldiers were taken along with everyone else. Only Tatar women married to men of other nationalities escaped. Villagers made up most of those seized: just 18,983 of the exiles came from towns. The men and women who had fought for the Soviet side, six of them Heroes of the Soviet Union, were not spared.""",
            date=when(1944, 5), camera={"center": [34.4, 45.3], "zoom": 6.6},
            entities=[ent(*NKVD, role="rounded up families", show=True), ent(*TATARS, role="deported")])
    st.put("nkvd", at=list(BAKHCHYSARAI), move="march", via=[(33.95, 44.85)])
    st.state("crimea-region", state="contested")
    st.note(offset(SIMFEROPOL, east=70_000, north=-10_000), "Families given minutes to pack", "event")

    st.step("loading", "Loading the trains", "19–20 May 1944", """Families were driven to railway stations such as Dzhankoy and packed into sealed freight cars, officially fifty to a wagon, though one witness counted 133 in hers. A single hole in the floor served as the toilet, and the doors were opened only rarely. By 20 May the operation was declared finished, and no Tatar remained on the peninsula. In all at least 228,392 people were deported, 191,044 of them Crimean Tatars in about 47,000 families. Around 80,000 homes and 360,000 acres were left behind.""",
            date=when(1944, 5), camera={"center": [34.4, 45.5], "zoom": 6.6},
            entities=[ent(*NKVD, role="guarded the stations", show=True)])
    st.put("tatars", at=list(DZHANKOY), move="march", via=[(34.0, 45.2)]); conj(st)
    st.state("dzhankoy", state="captured", by="soviet")

    st.step("leaving-crimea", "North across Perekop", "Late May 1944", """The trains left the peninsula over the narrow Perekop isthmus and ran north and east along the Sea of Azov coast towards Rostov. The route is not documented in detail here; this line follows the railway network of the time and is a reconstruction. Whole journeys took weeks, with almost no food or water, and typhus spread through the wagons. The deportees remembered the wagons as crematoria on wheels. The article counts 7,889 who died in transit before arrival.""",
            date=when(1944, 5, end=(1944, 6)), camera={"center": [37.0, 47.0], "zoom": 5.2},
            entities=[ent(*USSR, role="ran the transport", show=True)])
    st.state("route", active=True, line=chain(TO_PEREKOP, TO_ROSTOV))
    st.put("tatars", at=list(ROSTOV), move="migrate", via=TO_PEREKOP[1:] + TO_ROSTOV[1:-1]); conj(st)
    st.state("crimea-region", state="abandoned")

    st.step("across-russia", "Across the Volga steppe", "June 1944", """From Rostov the trains turned east towards the Volga at Saratov, then the line forked. Most wagons kept to the south-east, through Orenburg and across Kazakhstan, while others went north to the Mari Autonomous Republic and further regions of the Russian republic. In Kazakhstan the guards unlocked doors only to throw out the dead beside the track. Some deportees were routed on to other destinations and had to continue travelling. The lines drawn here are a reconstruction from the rail map.""",
            date=when(1944, 6), camera={"center": [48.0, 50.0], "zoom": 4.3},
            entities=[ent(*RSFSR, role="took the northern deportees", show=True)])
    st.state("route", line=chain(TO_PEREKOP, TO_ROSTOV, TO_SARATOV, TO_ORENBURG))
    st.state("route-north", active=True, line=chain(TO_NORTH))
    st.put("tatars", at=list(ORENBURG), move="migrate", via=TO_SARATOV[1:] + TO_ORENBURG[1:-1]); conj(st)
    st.put("north", start=list(SARATOV), at=list(YOSHKAR), move="migrate", via=TO_NORTH[1:-1]); conj(st)
    st.state("saratov", active=True)

    st.step("central-asia", "Arrival in Uzbekistan", "29 May–8 June 1944", """The first trains reached the Uzbek republic on 29 May, and most had arrived by 8 June. Of the Tatars deported, 151,136 were sent to Uzbekistan, 8,597 to the Mari republic, 4,286 to Kazakhstan and 29,846 to other remote parts of the Russian republic. Transit had killed 7,889, so the NKVD registered 183,155 living arrivals. Many were hosted in mud huts, and local people, told they were fascist traitors, sometimes threw stones at the newcomers.""",
            date=when(1944, 6), camera={"center": [64.0, 43.0], "zoom": 4.7},
            entities=[ent(*UZBEK, role="main place of exile", show=True), ent(*TATARS, role="settled as special settlers")])
    st.state("route", line=chain(TO_PEREKOP, TO_ROSTOV, TO_SARATOV, TO_ORENBURG, TO_ARAL, TO_TASHKENT))
    st.state("uzbek-region", active=True, area=hull(*UZBEK_BOX, km=120))
    for c in ("tashkent", "samarkand", "fergana"):
        st.state(c, active=True)
    st.put("tatars", at=list(TASHKENT), move="migrate", via=TO_ARAL[1:] + TO_TASHKENT[1:-1]); conj(st)
    st.hide("north"); st.hide("nkvd")

    st.step("special-settlers", "Special settlers", "Summer 1944", """On arrival the deportees became special settlers: they could not leave their district, had to report to a commandant and were barred from prestigious schools. Many worked twelve-hour days in mines and construction under NKVD watch for 200 to 400 grams of bread a day. The mortality of the exile years is disputed because the NKVD kept incomplete records. In Crimea the authorities confiscated about 500,000 cattle and 40,000 tons of food, and the Tatar place names were later replaced with Russian ones.""",
            date=when(1944, 7), camera={"center": [67.5, 41.0], "zoom": 5.4},
            entities=[ent(*UZBEK, role="the exile republic", show=True), ent(*NKVD, role="administered the settlements")])
    st.put("tatars", at=list(SAMARKAND), move="migrate", via=[(68.0, 40.3)]); conj(st)

    st.step("azov", "The Arabat Spit and the Azov boat", "20 July 1944", """On 4 July the NKVD told Stalin the resettlement was complete, but one unit had overlooked the Arabat Spit. Rather than arrange more trains, on 20 July the NKVD put hundreds of Crimean Tatars on an old boat, took it out into the Sea of Azov and sank it. Those who did not drown were shot with machine guns. The article gives no exact position, so the marker is conjectural. Around the same time, on 14 July, the State Defence Committee approved moving 51,000 settlers, mostly Russians, into the emptied collective farms.""",
            date=when(1944, 7), camera={"center": [35.4, 45.6], "zoom": 7.2},
            entities=[ent(*NKVD, role="sank the boat", show=True)])
    st.hide("tatars")
    st.put("nkvd", start=list(BAKHCHYSARAI), at=list(ARABAT), move="march", via=[(34.6, 45.2)]); conj(st)
    st.state("arabat", active=True, state="destroyed")
    st.note(AZOV_SINK, "Boat sunk, 20 July (approximate)", "death", conjectural=True)
    st.state("crimea-region", state="abandoned")

    st.step("abolished", "A people erased from the map", "1945–1950s", """On 30 June 1945 the Crimean Autonomous Republic was abolished, and the name Crimean Tatar vanished from the Soviet vocabulary: mosques and cemeteries were demolished or repurposed, and in the censuses of 1959, 1970 and 1979 Crimean Tatars could register only as Tatars. In 1954 Khrushchev transferred Crimea to the Ukrainian republic. When he condemned Stalin's deportations in 1956 and most exiled peoples were allowed home, the Crimean Tatars, with Soviet Germans and Meskhetian Turks, were kept in exile.""",
            date=when(1945, 6), camera={"center": [40.0, 46.0], "zoom": 3.8},
            entities=[ent(*KHRUSH, role="released others, not them"), ent(*USSR, role="abolished the autonomy", show=True)])
    st.state("crimea-region", state="held")
    st.hide("nkvd")

    st.step("petitions", "Petitions and the 1967 decree", "1957–1968", """From the 1950s the exiles petitioned for return, collecting 6,000 signatures in 1957 and 25,000 in 1961. Mustafa Dzhemilev, an infant at the deportation, became the movement's best-known activist and spent about seventeen years in Soviet custody. In September 1967 a decree called the treason charge unfounded, yet spoke only of Tatars who had taken root in Uzbekistan and gave no right of return. Groups who went back to Crimea in 1968 were turned away, and about 6,000 were deported again; 577 families won permission to stay.""",
            date=when(1957), camera={"center": [48.0, 44.0], "zoom": 3.4},
            entities=[ent(*TATARS, role="petitioned to return"), ent(*USSR, role="refused return", show=True)])
    st.put("tatars", start=list(TASHKENT), at=list(TASHKENT))
    st.state("tashkent", state="contested")

    st.step("return", "The return, 1989–1992", "1989–1992", """After Gorbachev's reforms a Tatar protest near the Kremlin in 1987 led to two commissions, the second recommending a renewed autonomy. In 1989 the ban on the return of deported peoples was voided and the Supreme Soviet declared the deportations criminal. Dzhemilev came back that year, and at least 166,000 others had followed by January 1992. In 1991 a Russian law rehabilitated all repressed peoples. Returning families met poor housing, hostile local authorities and, with the end of the Soviet Union, citizenship obstacles under Ukraine.""",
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
        city("samarkand", SAMARKAND, "Samarkand", name="Samarkand", kind="city"),
        city("fergana", FERGANA, "Fergana", name="Fergana", kind="city"),
        city("arabat", ARABAT, "Arabat Spit", name="Arabat Spit", kind="site"),
        march("route", "Deportation rail route, 1944 (reconstructed)", chain(TO_PEREKOP), route_kind="migration"),
        march("route-north", "Northern branch to the Mari republic (reconstructed)", chain(TO_NORTH), route_kind="migration"),
        march("route-return", "Return to Crimea, 1989–92 (reconstructed)", chain(TO_PEREKOP), route_kind="migration"),
        region("crimea-region", "extent", "Crimea, Tatar homeland", hull(*CRIMEA_BOX, km=30), side="tatars"),
        region("uzbek-region", "extent", "Main area of exile in Uzbekistan", hull(*UZBEK_BOX, km=120), side="soviet"),
    ]
    return st.doc(
        schema=3, slug="deportation-of-the-crimean-tatars", kind="migration",
        entity={"name": "deportation of the Crimean Tatars", "wikidata": "Q1775286"},
        title="Deportation of the Crimean Tatars, 1944", date_label="1944 (aftermath to 1992)", year=1944,
        period={"start": {"year": 1944, "month": 4}, "end": {"year": 1992, "month": 1}},
        camera={"center": [45.0, 46.0], "zoom": 3.4},
        intro="""Between 18 and 20 May 1944 the Soviet security services deported the entire Crimean Tatar population of the peninsula, at least 191,044 people, in sealed freight cars to Uzbekistan and other remote regions, some 3,200 km away. Moscow justified it as punishment for wartime collaboration, though about 40,000 Tatars fought in the Red Army against roughly 20,000 who served the Axis, and most collaborators had left with the Germans. Some historians see strategic motives instead, such as concern over Turkey and border minorities. Thousands died on the trains and more in exile, and the survivors were allowed home only from 1989. This map follows the operation from the roundup to the return.""",
        outcome="Crimea was emptied of Tatars in three days; they stayed in exile until 1989, when more than 166,000 began going home by 1992.",
        uncertainty="The rail lines, the northern branch, the cordon movements and the return line are reconstructions from the rail network and the destinations the article lists. The Arabat Spit and the Azov sinking positions are approximate, as the article gives none. The exile-era death toll is disputed. Deportee counts differ between categories (191,044 Tatars; 228,392 total deportees from Crimea; 183,155 registered on arrival). Regions are conjectural hulls around named towns, not borders.",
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
