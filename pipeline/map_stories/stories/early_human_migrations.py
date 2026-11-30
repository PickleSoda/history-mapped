"""Out of Africa: the early human migrations, c. 70,000-12,000 years ago — map story builder (schema 3, migration).
Sources: Wikipedia 'Early human migrations' (Coastal migration, Nearby Oceania, Dispersal throughout Eurasia,
Europe, East/Southeast/North Asia, Americas, Early northern Africa dispersal), read through brief and research.
Anchors: Misliya, Apidima, Shangchen and Altai from Wikidata P625; every route and area is a reconstruction
(conjectural) drawn through the named straits, mountains and regions. Nothing crosses the 180th meridian."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

MISLIYA = (34.972, 32.741)
APIDIMA = (22.362, 36.667)
SHANGCHEN = (109.486, 34.219)
ALTAI = (84.68, 51.4)
BAB = (43.4, 12.65)
EAST_AFRICA = (40.0, 10.0)
ANADYR = (177.0, 64.7)

# Southern coastal route (conjectural)
S1 = [EAST_AFRICA, (42.2, 11.6), BAB]
S2 = [BAB, (46.0, 13.5), (52.0, 16.0), (57.5, 20.0), (58.5, 23.5), (56.4, 26.4), (60.0, 25.2)]
S3 = [(60.0, 25.2), (66.5, 24.8), (71.0, 21.0), (73.5, 16.0), (78.0, 15.3)]
S4 = [(78.0, 15.3), (80.1, 14.4), (82.3, 16.9), (85.8, 19.8), (87.0, 21.5), (89.5, 21.9), (91.9, 21.5),
      (92.9, 20.1), (94.5, 17.5), (96.2, 16.6), (97.6, 16.4), (98.2, 14.1), (98.6, 10.0), (98.4, 8.0),
      (100.3, 5.4), (101.0, 3.0)]
S5 = [(101.0, 3.0), (104.5, -1.5), (108.0, -6.5), (110.4, -7.3), (115.8, -8.5)]
S6 = [(115.8, -8.5), (121.0, -9.0), (126.0, -9.8), (131.0, -11.5)]
# Westward and northward branches (conjectural)
W1 = [(60.0, 25.2), (52.0, 31.0), (46.0, 34.0)]     # towards the Zagros
W2 = [(46.0, 34.0), (36.0, 38.0), (28.0, 41.0), (21.0, 44.5), (15.0, 48.0), (10.0, 49.0)]
W3 = [(10.0, 49.0), (3.0, 48.0), (-3.0, 42.0)]
N1 = [(52.0, 33.0), (60.0, 38.0), (68.0, 41.5), ALTAI]
N2 = [ALTAI, (104.0, 53.0), (116.0, 57.0), (130.0, 62.0)]
N3 = [(130.0, 62.0), (150.0, 63.0), (165.0, 64.0), ANADYR]
E1 = [(101.0, 3.0), (101.5, 14.0), (108.0, 22.0), (113.0, 31.0), (116.0, 39.8)]
E2 = [(116.0, 39.8), (121.5, 41.0), (124.5, 40.2), (127.0, 37.5), (128.6, 35.9), (129.0, 35.2),
      (130.4, 33.6), (132.5, 34.4), (135.5, 34.7), (136.0, 35.5)]
ARCT = [(15.0, 48.0), (30.0, 52.0), (45.0, 60.0), (56.0, 66.0)]

AFR = ("Africa", None)


def build() -> dict:
    st = Story()
    OPEN = {"center": [45.0, 22.0], "zoom": 3.0}

    st.step("origin", "A species out of East Africa", "About 70,000 years ago", """Homo sapiens had been spreading across Africa since its emergence some 300,000 years ago, and earlier forays had already reached the Levant: a jaw from Misliya Cave is dated to roughly 185,000 years ago, and Qafzeh may be 120,000 to 100,000 years old. Those early groups appear to have died out or been absorbed. The population that left a lasting mark in the genes of every living non-African is thought to have begun in East Africa, possibly fewer than a thousand people carrying mitochondrial lineage L3. Their departure is dated to about 70,000 to 50,000 years ago, while other research supports a migration out of Africa between about 65,000 and 50,000 years ago.""",
            date=when(-70000, end=(-68000,)), camera=OPEN,
            entities=[ent("early human migrations", "Q858288", role="the whole movement"),
                      ent("Misliya Cave", "Q12409386", role="early Levant fossil, about 185,000 years ago")])
    st.state("misliya", active=True)
    st.put("gsouth", start=list(EAST_AFRICA), at=list(EAST_AFRICA), move="migrate")
    st.put("gearly", start=list(MISLIYA), at=list(MISLIYA), move="migrate")

    st.step("babelmandeb", "Crossing the Red Sea strait", "After about 75,000 years ago", """One reconstruction sends a small band, possibly under a thousand people, across the Bab-el-Mandeb strait to what is now Yemen. The oceans are presumed to have been much lower then, and the strait much shallower or even dry. A recent review also supports a northern route through the Sinai Peninsula and the Levant. The coastal migration that followed is associated with mitochondrial haplogroups M and N, both descended from L3. The earlier exits, such as the one that reached Misliya, had receded by about 80,000 years ago and left no trace in genetic studies of the Y chromosome and mitochondrial DNA.""",
            date=when(-68000, end=(-65000,)), camera={"center": [43.0, 16.0], "zoom": 4.6},
            entities=[ent("Levant", "Q81483", role="alternative northern route")])
    st.state("routesouth", active=True, line=chain(S1) )
    st.state("bab", active=True)
    st.put("gsouth", at=list(BAB), move="migrate", via=S1[1:-1]); conj(st)
    st.hide("gearly")

    st.step("arabia", "Along the shores of Arabia and Persia", "Before about 55,000 years ago", """From Yemen the coastal route is traced east along southern Arabia, past Oman and through the Strait of Hormuz, then onward along the Iranian shore. Stone tools at Jebel Faya in the Emirates and in Oman hint at much earlier presence, but no human bones have been found there, so the attribution to modern humans rests on tool resemblance. The coastal people reached South Asia before 55,000 years ago. Any evidence of coastal occupation during the last Ice Age would now lie under the sea, which has risen by up to a hundred metres since then.""",
            date=when(-63000, end=(-57000,)), camera={"center": [58.0, 22.0], "zoom": 4.0},
            entities=[ent("Arabia", "Q31945", role="coastal corridor", show=True)])
    st.state("routesouth", line=chain(S1, S2))
    st.put("gsouth", at=list(S2[-1]), move="migrate", via=S2[1:-1]); conj(st)

    st.step("southasia", "A long pause in South Asia", "About 60,000 to 50,000 years ago", """The coastal people reached South Asia and seem to have stayed for a time, roughly 60,000 to 50,000 years ago, before spreading further across Eurasia. Stone tools at Jwalapuram in southern India, dated near 75,000 years ago, resemble tools from Jebel Faya and Africa and are taken by some as the work of modern humans from an earlier exit that left no genetic trace; with no fossils found, it is unclear which humans made them. This subcontinental base is where the Eurasian family tree is thought to have branched, though a recent review argues that non-Africans may descend from several sources that mixed, rather than from one founding band.""",
            date=when(-58000, end=(-52000,)), camera={"center": [72.0, 20.0], "zoom": 4.0})
    st.state("routesouth", line=chain(S1, S2, S3))
    st.state("southasiaarea", active=True, state="peak", area=hull((66.5, 24.8), (71.0, 21.0), (78.0, 12.0), (80.5, 8.5), (82.0, 20.0), km=120))
    st.put("gsouth", at=list(S3[-1]), move="migrate", via=S3[1:-1]); conj(st)

    st.step("sunda", "Down the coast to Sunda", "About 65,000 to 50,000 years ago", """Further groups followed the Asian coast around the Bay of Bengal and southeast, towards Sunda: with the sea much lower, most of Maritime Southeast Asia formed this one landmass. The coastal route continued southeast to the straits between Sunda and Sahul. Homo erectus had earlier crossed the Lombok Strait as far as Flores, but never reached Australia. Interbreeding with Denisovans is inferred from DNA shared by Melanesians, Aboriginal Australians and the Mamanwa of the Philippines.""",
            date=when(-56000, end=(-52000,)), camera={"center": [102.0, 4.0], "zoom": 3.4},
            entities=[ent("Southeast Asia", "Q11708", role="Sunda and its coasts"), ent("Java", "Q3757", role="stepping stone")])
    st.state("routesouth", line=chain(S1, S2, S3, S4, S5))
    st.state("sundaarea", active=True, state="peak", area=hull((100.0, 5.0), (104.0, -3.0), (110.0, -7.0), (116.0, 2.0), (109.0, 8.0), km=150))
    st.put("gsouth", at=list(S5[-1]), move="migrate", via=S4[1:] + S5[1:-1]); conj(st)

    st.step("sahul", "Reaching Sahul", "By about 65,000 to 50,000 years ago", """Beyond Wallacea lay Sahul, the joined land of Australia and New Guinea. The gaps along the Weber Line run up to 90 km, so the crossing demanded watercraft, and with it H. sapiens for the first time lived beyond the range of H. erectus. The earliest artifacts are dated to at least 65,000 years ago, and the oldest human remains to about 40,000. One Aboriginal genome points to a single early movement. Tim Flannery argues that people drove the big animals of Australia to extinction between about 46,000 and 15,000 years ago.""",
            date=when(-53000, end=(-48000,)), camera={"center": [124.0, -10.0], "zoom": 3.6},
            entities=[ent("Southeast Asia", "Q11708", role="launch coast", show=False)])
    st.state("routesouth", line=chain(S1, S2, S3, S4, S5, S6))
    st.state("sahularea", active=True, state="peak", area=hull((130.0, -12.0), (134.5, -4.0), (141.0, -2.5), (147.5, -6.0), (150.5, -10.5), (153.0, -27.0), (145.0, -38.0), (115.0, -34.0), (114.0, -22.0), km=60))
    st.put("gsouth", at=list(S6[-1]), move="sail", via=S6[1:-1]); conj(st)

    st.step("zagros", "Inland: Zagros and the steppe", "About 50,000 years ago", """One account has the Cro-Magnons, the first modern humans in Europe, entering Eurasia by the Zagros Mountains, near present-day Iran and eastern Turkey, about 50,000 years ago: one group rapidly settling coastal areas around the Indian Ocean, another going north to the steppes of Central Asia. Mitochondrial haplogroup R and its descendants are tied to the westward spread through Asia and Europe. Neanderthals were present in both the Middle East and Europe, and the newcomers interbred with them to a limited degree.""",
            date=when(-48000, end=(-45000,)), camera={"center": [60.0, 36.0], "zoom": 3.4},
            entities=[ent("Central Asia", "Q27275", role="steppe route")])
    st.state("routewest", active=True, line=chain(W1))
    st.state("routenorth", active=True, line=chain(N1))
    st.hide("gearly")
    st.put("gwest", start=list(S2[-1]), at=list(W1[-1]), move="migrate", via=W1[1:-1]); conj(st)
    st.put("gnorth", start=list(S2[-1]), at=list(N1[-1]), move="migrate", via=[(52.0, 33.0), (60.0, 38.0), (68.0, 41.5)]); conj(st)

    st.step("europe", "Into Europe", "About 47,000 to 43,000 years ago", """Modern human remains dated to 45,000 to 47,000 years ago have been found in Germany, and finds of 43,000 to 45,000 years ago in Italy and Britain, though another estimate holds modern human presence in Europe certain only after 40,000 years ago, possibly as early as 43,000. Apidima Cave in Greece has a skull fragment dated near 210,000 years ago that some attribute to H. sapiens, which cannot be confidently confirmed. Substantial interbreeding with Neanderthals seems to have ceased before 47,000 years ago, before modern humans entered Europe; it is thought to have taken place somewhere in Western Eurasia, possibly the Middle East. The newcomers' arrival from Central Asia and the Middle East is put down to a cultural adaptation to hunting the big game of the sub-glacial steppe. Accounts differ on the pace: one has them rapidly replacing the Neanderthals, another has the Neanderthals slowly displaced over the 15,000 to 20,000 years that Europe may have taken to colonise.""",
            date=when(-45000, end=(-41000,)), camera={"center": [16.0, 46.0], "zoom": 3.6},
            entities=[ent("Apidima Cave", "Q15067212", role="disputed early skull")])
    st.state("apidima", active=True)
    st.state("routewest", line=chain(W1, W2, W3))
    st.state("europearea", active=True, state="peak", area=hull((10.0, 49.0), (3.0, 48.0), (-3.0, 42.0), (15.0, 41.0), (24.0, 43.0), (28.0, 48.0), km=120))
    st.put("gwest", at=list(W3[-1]), move="migrate", via=W2[1:] + W3[1:-1]); conj(st)

    st.step("arctic", "North to Arctic Russia, then ash", "About 40,000 years ago", """Humans, Neanderthal or Cro-Magnon, reached Arctic Russia by about 40,000 years ago. West of the Urals they hunted reindeer especially, in winters averaging minus 20 to minus 30 °C, using tailored fur clothing, bone-fuelled hearths and ice cellars dug in the permafrost. Then came a disaster: a supervolcano eruption in the Phlegraean Fields near Naples, dated to about 38,000 BCE, covered much of eastern Europe in ash. Recent work holds that it wiped out the last Neanderthals and also the first H. sapiens of Europe, and living Europeans descend only from later arrivals. This is one recent interpretation.""",
            date=when(-38000, end=(-36000,)), camera={"center": [36.0, 54.0], "zoom": 2.9})
    st.state("routearctic", active=True, line=chain(ARCT))
    st.state("phlegraean", active=True, state="burning", at=[14.14, 40.83])
    st.put("garctic", start=list(W2[-2]), at=list(ARCT[-1]), move="migrate", via=ARCT[1:-1]); conj(st)

    st.step("eastasia", "East Asia and the north", "About 40,000 to 35,000 years ago", """Tianyuan Man, who lived near Beijing about 40,000 years ago, carried Neanderthal ancestry and is related to modern East Asians and Native Americans. Mitochondrial lineages A, B and G arose about 50,000 years ago, and by about 35,000 years ago their carriers had settled Siberia, Korea and Japan. A 2022 review by Melinda A. Yang places the origin of an East and Southeast Asian lineage, ancestral to modern East Asians, Southeast Asians, Polynesians and Siberians, in mainland Southeast Asia at about 50,000 BC, from where it spread north and south in several waves. The Altai Mountains, home to the Denisovans, sit on the northern path; Denisova Cave there is the only place where Denisovans, Neanderthals and modern humans are all known to have lived. Far older are the possible stone tools at the Shangchen site in China, tentatively dated to as much as 2.12 million years ago and claimed as the earliest evidence of hominins outside Africa.""",
            date=when(-37000, end=(-33000,)), camera={"center": [114.0, 36.0], "zoom": 2.7},
            entities=[ent("Altai region", "Q5955", role="home to Denisovans, northern path"),
                      ent("Shangchen", "Q55501994", role="old tools, China")])
    st.state("shangchen", active=True); st.state("altai", active=True)
    st.state("routeeast", active=True, line=chain(E1, E2))
    st.state("routenorth", line=chain(N1, N2))
    st.put("geast", start=list(S4[-1]), at=list(E2[-1]), move="migrate", via=E1[1:] + E2[1:-1]); conj(st)
    st.put("gnorth", at=list(N2[-1]), move="migrate", via=N2[1:-1]); conj(st)

    st.step("beringia", "Towards the Bering land bridge", "About 20,000 to 15,000 years ago", """Ice sheets peaked about 20,000 years ago and humans retreated south, then spread north again as the cold eased. Paleo-Indians are traced to Central Asian ancestors who crossed the land bridge of Beringia between eastern Siberia and Alaska. The conventional estimate for entry into North America is 15,000 to 20,000 years ago, either along ice-free corridors between the Laurentide and Cordilleran ice sheets or down the Pacific coast, on foot or in boats; the dates and routes are still under research and discussion.""",
            date=when(-18000, end=(-15000,)), camera={"center": [140.0, 62.0], "zoom": 3.0},
            entities=[ent("peopling of the Americas", "Q13925462", role="entry into the Americas"),
                      ent("Paleo-Indians", "Q888099", role="first peoples of the Americas")])
    st.state("routenorth", line=chain(N1, N2, N3))
    st.state("beringiaarea", active=True, state="peak", area=hull((165.0, 64.0), (177.0, 64.7), (177.0, 69.0), (165.0, 69.0), km=60))
    st.put("gnorth", at=list(ANADYR), move="migrate", via=N3[1:-1]); conj(st)

    st.step("world", "By the end of the Ice Age", "By about 12,000 years ago", """By the end of the last Ice Age people had spread across Africa, Eurasia and Sahul, and they occupied both North and South America no later than 14,000 years ago, possibly before 20,000. Later movements followed in the Holocene, taken to begin 12,000 years ago, among them early farmers from the Near East into Europe, the Paleo-Eskimo expansion into Arctic Canada and Greenland, and the Austronesian expansion across the Pacific. The picture rests on bones, stone tools and ancient DNA, and finds such as the Misliya jaw and the disputed Apidima skull have pushed back the dates of the earliest known H. sapiens outside Africa.""",
            date=when(-12000, end=(-10000,)), camera={"center": [95.0, 40.0], "zoom": 2.2},
            entities=[ent("peopling of the Americas", "Q13925462", role="the Americas")])

    features = [
        city("misliya", MISLIYA, "Misliya Cave", name="Misliya Cave", qid="Q12409386", kind="site"),
        city("apidima", APIDIMA, "Apidima Cave", name="Apidima Cave", qid="Q15067212", kind="site"),
        city("shangchen", SHANGCHEN, "Shangchen", name="Shangchen", qid="Q55501994", kind="site"),
        city("altai", ALTAI, "Altai Mountains", name="Altai region", qid="Q5955", kind="site"),
        city("bab", BAB, "Bab-el-Mandeb", name="Bab-el-Mandeb", qid="Q83318", kind="site"),
        city("phlegraean", (14.14, 40.83), "Phlegraean Fields eruption", kind="site"),
        march("routesouth", "Southern coastal route (reconstructed)", sea_chain(S1, S2, S3, S4, S5, S6), route_kind="migration"),
        march("routewest", "Westward route (reconstructed)", chain(W1, W2, W3), route_kind="migration"),
        march("routenorth", "Steppe and Siberian route (reconstructed)", chain(N1, N2, N3), route_kind="migration"),
        march("routeeast", "East Asian route (reconstructed)", chain(E1, E2), route_kind="migration"),
        march("routearctic", "Route to Arctic Russia (reconstructed)", chain(ARCT), route_kind="migration"),
        region("southasiaarea", "spread", "South Asian base", hull((66.5, 24.8), (71.0, 21.0), (78.0, 12.0), (80.5, 8.5), (82.0, 20.0), km=120), side="h"),
        region("sundaarea", "spread", "Sunda", hull((100.0, 5.0), (104.0, -3.0), (110.0, -7.0), (116.0, 2.0), (109.0, 8.0), km=150), side="h"),
        region("sahularea", "spread", "Sahul", hull((130.0, -12.0), (134.5, -4.0), (141.0, -2.5), (147.5, -6.0), (150.5, -10.5), (153.0, -27.0), (145.0, -38.0), (115.0, -34.0), (114.0, -22.0), km=60), side="h"),
        region("europearea", "spread", "Early Europe", hull((10.0, 49.0), (3.0, 48.0), (-3.0, 42.0), (15.0, 41.0), (24.0, 43.0), (28.0, 48.0), km=120), side="h"),
        region("beringiaarea", "extent", "Siberian edge of Beringia", hull((165.0, 64.0), (177.0, 64.7), (177.0, 69.0), (165.0, 69.0), km=60), side="h"),
    ]
    return st.doc(
        schema=3, slug="early-human-migrations", kind="migration",
        entity={"name": "early human migrations", "wikidata": "Q858288"},
        title="Out of Africa: the early human migrations, about 70,000 to 12,000 years ago",
        date_label="c. 70,000–12,000 years ago", year=-70000,
        period={"start": {"year": -70000}, "end": {"year": -10000}},
        camera=OPEN,
        intro="""The recent African origin theory holds that modern humans outside Africa descend mainly from a small population of Homo sapiens that left East Africa about 70,000 to 50,000 years ago, after earlier exits that left no lasting trace. They are thought to have followed the southern coast of Asia, reached Sahul (Australia and New Guinea) by 65,000 to 50,000 years ago, spread across Europe by about 40,000 years ago and settled Siberia, Korea and Japan by about 35,000, and crossed Beringia into the Americas by the end of the last Ice Age. The dates are ranges, built from bones, tools and genetics, and many are disputed. The routes are reconstructions.""",
        outcome="By about 12,000 years ago modern humans lived on every continent but Antarctica, having replaced or absorbed other human groups.",
        uncertainty="Every route and occupied area is a reconstruction through named straits, mountains and regions. The Zagros entry comes from a separate account from the coastal route; branching it off the Persian coast is a reconstruction. Dates are approximate ranges in years before present. Scholars disagree on the Bab-el-Mandeb versus the Sinai route, on earlier exits (Misliya, Apidima, Jwalapuram, Jebel Faya), on a single source for non-Africans versus several that mixed, and on whether the Toba eruption of 74,000 years ago explains why the earlier exits died out; some argue it scarcely affected human population. Modern human remains in Germany are dated to 45,000 to 47,000 years ago, yet presence in Europe is also called certain only after 40,000 years ago, possibly 43,000. The Neanderthals are described both as rapidly replaced and as slowly displaced while Europe was colonised over perhaps 15,000 to 20,000 years. They are said to have disappeared about 40,000 years ago, and recent research holds that the Phlegraean eruption of about 38,000 BCE wiped out the last of them, but Neanderthal evidence at Byzovaya in the Urals is dated to 33,000 years ago. The move into the Americas is placed after the Last Glacial Maximum, about 20,000 years ago, and also during it, with conventional estimates of 15,000 to 20,000 years ago for the arrival in North America; the Paleo-Indians' origin is given both as Central Asia and as the North Asian mammoth steppe.",
        legend=[{"swatch": "#b45309", "label": "Migration route (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Area occupied (reconstructed)", "style": "fill"}],
        sources=[{"title": "Early human migrations — Wikipedia", "url": "https://en.wikipedia.org/wiki/Early_human_migrations", "kind": "web"},
                 {"title": "Peopling of the Americas — Wikipedia", "url": "https://en.wikipedia.org/wiki/Peopling_of_the_Americas", "kind": "web"},
                 {"title": "Bab al-Mandab Strait — Wikipedia", "url": "https://en.wikipedia.org/wiki/Bab_al-Mandab_Strait", "kind": "web"},
                 {"title": "Tianyuan man — Wikipedia", "url": "https://en.wikipedia.org/wiki/Tianyuan_man", "kind": "web"},
                 {"title": "Altai Mountains — Wikipedia", "url": "https://en.wikipedia.org/wiki/Altai_Mountains", "kind": "web"},
                 {"title": "Jwalapuram — Wikipedia", "url": "https://en.wikipedia.org/wiki/Jwalapuram", "kind": "web"},
                 {"title": "Shangchen — Wikipedia", "url": "https://en.wikipedia.org/wiki/Shangchen", "kind": "web"}],
        sides=[{"id": "h", "name": "Homo sapiens", "color": "#b45309"}],
        units=[{"id": "gsouth", "side": "h", "kind": "group", "label": "Southern coastal group"},
               {"id": "gearly", "side": "h", "kind": "group", "label": "Early Levant group"},
               {"id": "gwest", "side": "h", "kind": "group", "label": "Westward group"},
               {"id": "gnorth", "side": "h", "kind": "group", "label": "Steppe and Siberian group"},
               {"id": "geast", "side": "h", "kind": "group", "label": "East Asian group"},
               {"id": "garctic", "side": "h", "kind": "group", "label": "Arctic hunters"}],
        features=features,
    )
