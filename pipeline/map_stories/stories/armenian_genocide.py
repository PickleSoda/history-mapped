"""Armenian genocide, 1915-1923 -- deportation routes, map story builder (schema 3, event).
Sources: the Wikipedia article "Armenian genocide" (sections Onset, Systematic deportations, Destination,
International reaction, End of World War I), read through `brief` and `research`.
Anchors: towns from OSM/Wikidata points (places tool); Istanbul, vilayet centres from the brief.
Reconstructed: every convoy route (the article names towns, gorges and camps but traces no lines), the
regions of mass deportation and the camp zone. Numbers are given as ranges where the sources differ."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

ISTANBUL = (28.976, 41.006)
ADRIANOPLE = (26.559, 41.676)
VAN = (43.395, 38.501)
BITLIS = (42.108, 38.402)
ERZURUM = (41.273, 39.906)
ERZINCAN = (39.491, 39.747)
KEMAH = (38.97, 39.36)       # approximate, Kemah gorge on the upper Euphrates (conjectural)
SIVAS = (37.017, 39.750)
HARPUT = (39.252, 38.705)
MALATYA = (38.319, 38.349)
DIYARBAKIR = (40.236, 37.916)
ADANA = (35.325, 36.986)
KONYA = (32.492, 37.873)
ANKARA = (32.854, 39.921)
ALEPPO = (37.164, 36.199)
RAQQA = (39.009, 35.950)
MESKENE = (38.110, 35.987)
DEIR = (40.150, 35.333)
RASAYN = (40.070, 36.850)
MOSUL = (43.100, 36.344)
YEREVAN = (44.513, 40.178)
TRABZON = (39.730, 41.005)
MUDROS = (25.202, 39.873)
FIRINCILAR = (38.1, 38.15)   # approximate, plain south of Malatya (conjectural)

CIL1 = [ADANA, (34.0, 37.3), KONYA]
EAST1 = [ERZURUM, ERZINCAN, (39.1, 39.3), HARPUT]
EAST2 = [HARPUT, MALATYA, FIRINCILAR]
VAN1 = [VAN, BITLIS, (41.2, 38.2), DIYARBAKIR]
WEST1 = [ANKARA, (32.7, 38.9), KONYA, (33.8, 37.4), ADANA, (36.4, 36.7), ALEPPO]
DES1 = [ALEPPO, MESKENE, RAQQA, DEIR]
DES2 = [ALEPPO, (38.6, 36.5), RASAYN, (40.0, 36.2), DEIR]

OTT = ("Ottoman Empire", "Q12560")
CUP = ("Committee of Union and Progress", "Q1559352")
SO = ("Ottoman Special Organization", "Q1815654")
ARM = ("Armenians", "Q79797")
TALAAT = ("Talaat Pasha", "Q315888")


def build() -> dict:
    st = Story()
    st.step("sarikamish", "Defeat and first massacres", "December 1914 - January 1915", """The Ottoman Empire entered the First World War in October 1914. In the winter forces under Enver Pasha, the Minister of War, tried to encircle the Russian Caucasus Army and were routed at Sarikamish, losing more than 60,000 men. Retreating troops destroyed dozens of Armenian villages in Bitlis vilayet and massacred their inhabitants. Enver publicly blamed Armenians for the defeat, a view that became a consensus among CUP leaders; discounting reports that most Armenians were loyal, they decided that the Armenians had to be eliminated to save the empire. Massacres of Armenian men near Baskale in Van vilayet began in December.""",
            date=when(1914, 12, end=(1915, 1)), camera={"center": [41.5, 39.5], "zoom": 5.2},
            entities=[ent(*OTT, role="state under the CUP", show=True), ent(*CUP, role="ruling party"), ent("World War I", "Q361", role="wider war"),
                      ent("Caucasus campaign", "Q523154", role="front in the east")])
    st.state("van", active=True)
    st.state("bitlis", active=True)
    st.state("erzurum", active=True)
    st.state("front", active=True, area=hull(ERZURUM, VAN, (42.6, 40.3), (43.4, 40.0), km=45))
    st.note((42.0, 40.6), "Sarikamish: Ottoman rout, over 60,000 lost", "event")

    st.step("cilicia", "Cilicia: the first deportations", "February - April 1915", """In February 1915 Djemal Pasha, commander of the Fourth Army, proposed removing Armenians from Cilicia, naming Alexandretta, Dortyol, Adana, Hadjin, Zeytun and Sis. They were relocated to the area around Konya in central Anatolia. That month the CUP leaders also decided to disarm Armenians serving in the army and move them into labour battalions, where they were systematically executed, although many skilled workers were spared until 1916. In late March or early April the CUP Central Committee decided on the large-scale removal of Armenians from areas near the front lines.""",
            date=when(1915, 2, end=(1915, 4)), camera={"center": [34.0, 37.8], "zoom": 5.4},
            entities=[ent(*OTT, show=True), ent(*ARM, role="deported community")])
    st.state("cilroute", active=True, line=chain(CIL1))
    st.state("adana", active=True)
    st.state("konya", active=True)
    st.put("cilicia", start=list(ADANA), at=list(KONYA), move="march", via=CIL1[1:-1])
    conj(st)

    st.step("van", "Van and the arrests of 24 April", "April 1915", """On 18 April the governor of Van, Djevdet Bey, ordered Armenians to hand over their arms. Armenians fortified themselves in Van and repelled the Ottoman attack that began on 20 April, while Armenians in surrounding villages were massacred on Djevdet's orders. Russian forces took Van on 18 May and found 55,000 corpses in the province, around half its prewar Armenian population. During the night of 23-24 April hundreds of Armenian political activists, intellectuals and community leaders were arrested in Constantinople and across the empire on Talaat's order; most were later killed. Talaat also ordered the Armenians moved from Cilicia deported again, to the Syrian desert.""",
            date=when(1915, 4, end=(1915, 5)), camera={"center": [37.0, 39.5], "zoom": 4.6},
            entities=[ent(*OTT, show=True), ent(*TALAAT, role="Interior Minister"), ent("Van vilayet", "Q3975923", role="site of the siege", show=True),
                      ent("Istanbul", "Q406", role="arrests of 23-24 April")])
    st.state("istanbul", active=True, state="contested")
    st.state("van", state="contested")
    st.state("cilroute", line=chain(CIL1, [KONYA, (33.8, 37.4), ADANA, (36.4, 36.7), ALEPPO]))
    st.put("cilicia", at=list(ALEPPO), move="march", via=[(33.8, 37.4), ADANA, (36.4, 36.7)])
    conj(st)
    st.note((29.6, 41.5), "24 April: leaders arrested in the capital", "event")

    st.step("orders", "Orders for the eastern provinces", "May 1915", """On 23 May 1915 Talaat ordered the deportation of all Armenians in Van, Bitlis and Erzerum. On 24 May Russia, Britain and France jointly condemned the Ottoman Empire for what they called crimes against humanity and civilization and warned that perpetrators would be held accountable. To give a cover of legality to the deportation, already well underway in the eastern provinces and Cilicia, the Council of Ministers approved the Temporary Law of Deportation, which allowed authorities to deport anyone deemed suspect. The Ottoman government tried to keep journalists and photographers away, yet substantiated reports reached Western newspapers.""",
            date=when(1915, 5, end=(1915, 5)), camera={"center": [41.5, 39.0], "zoom": 5.0},
            entities=[ent(*OTT, show=True), ent(*TALAAT, role="issued the orders"),
                      ent("Erzurum vilayet", "Q1366246", show=True), ent("Bitlis vilayet", "Q1587075", show=True)])
    st.state("regioneast", active=True, state="contested", area=hull(VAN, BITLIS, ERZURUM, ERZINCAN, km=60))
    st.state("erzurum", state="contested")
    st.state("bitlis", state="contested")

    st.step("marches-east", "The marches from the east", "June - July 1915", """On 21 June Talaat ordered the deportation of Armenians throughout the empire. Men were usually separated from the convoys within the first days and executed at sites near roads, in gorges or by water. At least 150,000 Armenians passed through Erzindjan, where transit camps fed a killing site at the Kemah gorge. More than 500,000 passed the Firincilar plain south of Malatya, among the deadliest places. Women and children, the great majority of deportees, were driven on hard marches through the mountains without food or water; those who could not keep up were left to die or shot. Around 99 percent of those deported from Erzerum did not reach their destination.""",
            date=when(1915, 6, end=(1915, 7)), camera={"center": [39.5, 38.5], "zoom": 5.4},
            entities=[ent(*OTT, show=True), ent(*SO, role="units at killing sites"), ent("Ottoman Gendarmerie", "Q11955532", role="escorts")])
    st.state("routeeast", active=True, line=chain(EAST1, EAST2))
    st.state("erzincan", active=True)
    st.state("malatya", active=True)
    st.state("kemah", active=True, state="destroyed")
    st.state("firincilar", active=True, state="destroyed")
    st.put("east", start=list(ERZURUM), at=list(MALATYA), move="march", via=EAST1[1:] )
    conj(st)

    st.step("west", "Deportation from the west", "August - September 1915", """After the Armenian population of eastern Anatolia had been removed, in August 1915 Armenians of western Anatolia and European Turkey were targeted. Some areas with very few Armenians, and some cities including Constantinople, were partly spared. Some deportees from the west travelled part of the way by rail, and their convoys fared differently from those of the east, which were almost wholly destroyed: most of the survivors who reached Syria came from farther west. Adrianople, about 2,000 kilometres from the Russian front, was among the places covered by the order of 21 June.""",
            date=when(1915, 8, end=(1915, 9)), camera={"center": [32.0, 39.0], "zoom": 4.6},
            entities=[ent(*OTT, show=True), ent(*CUP, role="Central Committee")])
    st.state("routewest", active=True, line=chain(WEST1))
    st.state("adrianople", active=True)
    st.state("ankara", active=True)
    st.put("west", start=list(ANKARA), at=list(ALEPPO), move="migrate", via=WEST1[1:-1])
    st.hide("east")
    conj(st)

    st.step("aleppo", "Aleppo and the transit camps", "Summer - October 1915", """The first arrivals in mid-1915 were housed in Aleppo. From mid-November convoys were denied entry and sent along the Baghdad Railway or the Euphrates towards Mosul. Sibil, east of Aleppo, was the first transit camp, with one convoy arriving daily and another leaving for Meskene or Deir ez-Zor. By October 1915 about 870,000 deportees had reached Syria and Upper Mesopotamia, where dozens of camps were set up. Most were moved repeatedly between camps, held a few weeks in each. Food and water were withheld, and many died of starvation, exhaustion, dysentery, typhus and pneumonia.""",
            date=when(1915, 10, end=(1915, 11)), camera={"center": [39.0, 36.2], "zoom": 5.6},
            entities=[ent(*OTT, show=True)])
    st.state("aleppo", active=True)
    st.state("meskene", active=True)
    st.state("camps", active=True, state="peak", area=hull(ALEPPO, MESKENE, RAQQA, DEIR, RASAYN, km=45))
    st.state("routedesert", active=True, line=chain(DES1))
    st.put("west", at=list(MESKENE), move="march")
    conj(st)

    st.step("deir", "Ras al-Ayn and Deir ez-Zor", "Late 1915 - 1916", """In late 1915 the camps around Aleppo were liquidated and survivors sent on to Ras al-Ayn; those camps closed in early 1916 and survivors were sent to Deir ez-Zor, which became the end of the line. Some camps were shut because disease threatened to spread to the Ottoman army. Some officials gave food, others took bribes for it, and aid groups were officially barred from feeding the deportees. Fearing that survivors would return home after the war, Talaat ordered a second wave of massacres in February 1916; more than 200,000 Armenians were killed between March and October, often near Deir ez-Zor and in the Khabur valley. By late 1916, contemporaries estimated, only about 200,000 deportees were alive.""",
            date=when(1916, 1, end=(1916, 12)), camera={"center": [40.0, 36.0], "zoom": 5.8},
            entities=[ent(*OTT, show=True)])
    st.state("routedesert", line=chain(DES1, DES2))
    st.state("deir", active=True, state="peak")
    st.state("rasayn", active=True)
    st.put("cilicia", at=[40.05, 35.43], move="march", via=DES2[1:-1])
    st.put("west", at=list(DEIR), move="march", via=[RAQQA])
    conj(st)

    st.step("end-killing", "State-ordered killing ebbs", "January 1917", """Intentional, state-sponsored killing mostly ceased by the end of January 1917, though sporadic massacres and starvation continued. Contemporaries and later historians put the dead at around one million, with figures from 600,000 to 1.5 million; between 800,000 and 1.2 million Armenians were deported. An estimated 100,000 to 200,000, mostly women and children, were forcibly converted to Islam and absorbed into Muslim households. Armenian property was confiscated, and killers were entitled to a third of the victims' movable goods.""",
            date=when(1917, 1), camera={"center": [39.0, 38.0], "zoom": 4.4},
            entities=[ent(*OTT, show=True), ent(*ARM, role="victim group")])
    st.state("camps", state="recovered")
    st.hide("cilicia")
    st.hide("west")
    st.state("regioneast", state="destroyed")

    st.step("liberation", "British advance and the Republic of Armenia", "1917 - 1918", """As the British Army moved north through the Levant in 1917 and 1918, it freed between 100,000 and 150,000 Armenians working for the Ottoman military in harsh conditions, not counting those held by Arab tribes. After the Russian withdrawal, Ottoman forces advanced into eastern Anatolia. The First Republic of Armenia was proclaimed in May 1918, half its population refugees and 60 percent of its territory under Ottoman occupation. At least 200,000 people in the republic, mostly refugees, died of hunger or disease in 1918, in part because of a Turkish blockade of food supplies. From 1918 to 1920 Armenian militants killed thousands of Muslims in revenge. Armenians later reclaimed thousands of kidnapped and Islamized women and children, an effort called the gathering of orphans.""",
            date=when(1918, 5, end=(1918, 10)), camera={"center": [40.5, 38.5], "zoom": 4.6},
            entities=[ent(*OTT, show=True), ent("German Empire", "Q43287", role="Ottoman ally")])
    st.state("yerevan", active=True)
    st.state("armenia", active=True, state="new", area=hull(YEREVAN, (43.6, 41.0), (45.5, 40.0), (44.0, 39.6), km=40))

    st.step("aftermath", "Armistice, trials and Lausanne", "1918 - 1923", """After the Armistice of Mudros in October 1918, Ottoman troops withdrew from parts of Armenia. A postwar Ottoman military tribunal ruled that the mass murder of Armenians had been organised by the CUP's top leaders and sentenced eighteen perpetrators, Talaat, Enver and Djemal among them, to death; only three were executed, as the rest had fled. The nationalist movement that fought the Turkish War of Independence blocked the return of survivors, and thousands who tried were murdered. The Republic of Turkey was declared in 1923, perpetrators were granted immunity, and the Treaty of Lausanne that year set Turkey's borders; prosecution ended.""",
            date=when(1918, 11, end=(1923, 7)), camera={"center": [34.0, 39.0], "zoom": 4.4},
            entities=[ent("Turkish War of Independence", "Q234738", role="war of 1919-1923"), ent("Treaty of Lausanne", "Q193258", role="1923 settlement"),
                      ent("Turkey", "Q43", role="successor republic", show=True)])
    st.state("mudros", active=True)
    st.state("ankara", state="new")

    features = [
        city("istanbul", ISTANBUL, "Constantinople", name="Istanbul", qid="Q406", kind="city"),
        city("adrianople", ADRIANOPLE, "Adrianople", name="Edirne", kind="city"),
        city("van", VAN, "Van", name="Van", kind="city"),
        city("bitlis", BITLIS, "Bitlis", name="Bitlis", kind="city"),
        city("erzurum", ERZURUM, "Erzurum", name="Erzurum", kind="city"),
        city("erzincan", ERZINCAN, "Erzincan", name="Erzincan", kind="city"),
        city("malatya", MALATYA, "Malatya", name="Malatya", kind="city"),
        city("adana", ADANA, "Adana", name="Adana", kind="city"),
        city("konya", KONYA, "Konya", name="Konya", kind="city"),
        city("ankara", ANKARA, "Ankara", name="Ankara", kind="city"),
        city("aleppo", ALEPPO, "Aleppo", name="Aleppo", kind="city"),
        city("meskene", MESKENE, "Meskene", name="Meskene", kind="town"),
        city("rasayn", RASAYN, "Ras al-Ayn", name="Ras al-Ayn", kind="town"),
        city("deir", DEIR, "Deir ez-Zor", name="Deir ez-Zor", kind="city"),
        city("yerevan", YEREVAN, "Yerevan", name="Yerevan", kind="city"),
        city("mudros", MUDROS, "Mudros", name="Moudros", kind="port"),
        site("kemah", KEMAH, "Kemah gorge", "Kemah gorge", None),
        site("firincilar", FIRINCILAR, "Firincilar plain", "Firincilar plain", None),
        march("cilroute", "Cilicia to Konya, and onward (reconstructed)", chain(CIL1), route_kind="road"),
        march("routeeast", "Eastern convoys toward Malatya (reconstructed)", chain(EAST1, EAST2), route_kind="road"),
        march("routewest", "Western convoys by road and rail (reconstructed)", chain(WEST1), route_kind="road"),
        march("routedesert", "Aleppo to the desert camps (reconstructed)", chain(DES1), route_kind="road"),
        region("regioneast", "front", "Van, Bitlis and Erzurum vilayets, deportation ordered 23 May 1915", hull(VAN, BITLIS, ERZURUM, ERZINCAN, km=60), side="ott"),
        region("front", "front", "Caucasus front, winter 1914-15", hull(ERZURUM, VAN, (42.6, 40.3), (43.4, 40.0), km=45), side="ott"),
        region("camps", "affected", "Camp zone, Syria and Upper Mesopotamia", hull(ALEPPO, MESKENE, RAQQA, DEIR, RASAYN, km=45), side="arm"),
        region("armenia", "extent", "First Republic of Armenia, 1918", hull(YEREVAN, (43.6, 41.0), (45.5, 40.0), (44.0, 39.6), km=40), side="arm"),
    ]
    return st.doc(
        schema=3, slug="armenian-genocide", kind="event",
        entity={"name": "Armenian genocide", "wikidata": "Q80034"},
        title="The Armenian genocide: deportations to the Syrian desert, 1915-1917", date_label="1914-1923", year=1914,
        period={"start": {"year": 1914, "month": 12}, "end": {"year": 1923, "month": 7}},
        camera={"center": [38.0, 38.5], "zoom": 4.4},
        intro="""The Armenian genocide was the systematic destruction of the Armenian people and identity in the Ottoman Empire during the First World War. Led by the ruling Committee of Union and Progress, it was carried out mainly through the mass murder of around one million Armenians on death marches from Anatolia to the Syrian desert, and through the forced Islamization of others, mostly women and children. Men were usually separated from the convoys and killed; women and children were driven on without food or water. The survivors were held in camps in Syria and Upper Mesopotamia and moved repeatedly, ending at Deir ez-Zor. This story follows the sequence from the winter of 1914-15 to the postwar settlement, tracing the main convoy routes and camp zones.""",
        outcome="Around one million Armenians were killed or died (estimates range from 600,000 to 1.5 million), and more than two thousand years of Armenian civilization in eastern Anatolia was destroyed.",
        uncertainty="Convoy routes, the camp zone, the region of the order of 23 May 1915 and the positions of the Kemah gorge and the Firincilar plain are approximate reconstructions linking the towns and camps named. The death toll is given by contemporaries and historians as 600,000 to 1.5 million, around one million; deportee counts as 800,000 to 1.2 million; Islamized Armenians as 100,000 to 200,000. Almost all historians outside Turkey, and a growing number of Turkish scholars, recognise the events as genocide; the Turkish government maintains that the deportation was a legitimate action against an existential threat to the empire, with no intention to exterminate the Armenian people, and lobbies against recognition. The Temporary Law of Deportation was promulgated by Talaat on 30 May 1915; it is also referred to as the Tehcir Law of 1 June 1915 to 8 February 1916. Unit positions on a given date are schematic.",
        legend=[{"swatch": "#b91c1c", "label": "Deportation routes (reconstructed)", "style": "line"},
                {"swatch": "#7c2d12", "label": "Camp zone and ordered regions", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Armenian deportees", "style": "dot"}],
        sources=[{"title": "Armenian genocide - Wikipedia", "url": "https://en.wikipedia.org/wiki/Armenian_genocide", "kind": "web"}],
        sides=[{"id": "ott", "name": "Ottoman Empire", "color": "#b91c1c", "polity": {"name": OTT[0], "wikidata": OTT[1]}},
               {"id": "arm", "name": "Armenians", "color": "#1d4ed8"}],
        units=[{"id": "cilicia", "side": "arm", "kind": "group", "label": "Deportees from Cilicia"},
               {"id": "east", "side": "arm", "kind": "group", "label": "Eastern convoys"},
               {"id": "west", "side": "arm", "kind": "group", "label": "Western convoys"}],
        features=features,
    )
