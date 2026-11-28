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
S4 = [(78.0, 15.3), (80.5, 8.5), (85.0, 19.5), (92.0, 17.5), (98.0, 10.0), (101.0, 3.0)]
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
E2 = [(116.0, 39.8), (124.0, 38.5), (128.0, 36.5), (136.0, 35.5)]
ARCT = [(15.0, 48.0), (30.0, 52.0), (45.0, 60.0), (56.0, 66.0)]

AFR = ("Africa", None)


def build() -> dict:
    st = Story()
    OPEN = {"center": [45.0, 22.0], "zoom": 3.0}

    st.step("origin", "A species out of East Africa", "About 70,000 years ago", """Homo sapiens had been spreading across Africa since its emergence some 300,000 years ago, and earlier forays had already reached the Levant: a jaw from Misliya Cave is dated to roughly 185,000 years ago, and Qafzeh may be 120,000 to 100,000 years old. Those early groups appear to have died out or been absorbed. The population that left a lasting mark in the genes of every living non-African is thought to have begun in East Africa, possibly fewer than a thousand people carrying mitochondrial lineage L3. Their departure is dated by genetics and archaeology between 70,000 and 50,000 years ago, and the dates remain argued.""",
            date=when(-70000, end=(-68000,)), camera=OPEN,
            entities=[ent("early human migrations", "Q858288", role="the whole movement"),
                      ent("Misliya Cave", "Q12409386", role="early Levant fossil, about 185,000 years ago")])
    st.state("misliya", active=True)
    st.put("gsouth", start=list(EAST_AFRICA), at=list(EAST_AFRICA), move="migrate")
    st.put("gearly", start=list(MISLIYA), at=list(MISLIYA), move="migrate")

    st.step("babelmandeb", "Crossing the Red Sea strait", "After about 75,000 years ago", """One reconstruction sends a small band, possibly under a thousand people, across the Bab-el-Mandeb strait to what is now Yemen. Sea level was lower and the strait narrower, though still a crossing of open water. A recent review also supports a northern route through the Sinai Peninsula and the Levant, and the two are not exclusive. The southern crossing is the one tied to mitochondrial haplogroups M and N, both descended from L3. The earlier Levantine groups of Misliya are shown fading, since they left no clear genetic legacy.""",
            date=when(-68000, end=(-65000,)), camera={"center": [43.0, 16.0], "zoom": 4.6},
            entities=[ent("Levant", "Q81483", role="alternative northern route")])
    st.state("routesouth", active=True, line=chain(S1) )
    st.state("bab", active=True)
    st.put("gsouth", at=list(BAB), move="migrate", via=S1[1:-1]); conj(st)
    st.hide("gearly")

    st.step("arabia", "Along the shores of Arabia and Persia", "About 65,000 to 55,000 years ago", """From Yemen the coastal route is traced east along southern Arabia, past Oman and through the Strait of Hormuz, then onward along the Iranian shore. Stone tools at Jebel Faya in the Emirates and in Oman hint at much earlier presence, but no human bones have been found there, so the attribution to modern humans rests on tool resemblance. The sources place the arrival in South Asia before 55,000 years ago. The line here is a plausible shoreline walk, since any camps on the ice-age coast now lie under the sea.""",
            date=when(-63000, end=(-57000,)), camera={"center": [58.0, 22.0], "zoom": 4.0},
            entities=[ent("Arabia", "Q31945", role="coastal corridor", show=True)])
    st.state("routesouth", line=chain(S1, S2))
    st.put("gsouth", at=list(S2[-1]), move="migrate", via=S2[1:-1]); conj(st)

    st.step("southasia", "A long pause in South Asia", "About 60,000 to 50,000 years ago", """The coastal people reached South Asia and seem to have stayed for a time, roughly 60,000 to 50,000 years ago, before spreading further across Eurasia. Stone tools at Jwalapuram in southern India, dated near 75,000 years ago, are claimed by some to be the work of modern humans, which would be earlier than the genetic picture suggests; that claim is disputed. This subcontinental base is where the Eurasian family tree is thought to have branched, though a recent review argues that non-Africans may descend from several sources that mixed, rather than from one founding band.""",
            date=when(-58000, end=(-52000,)), camera={"center": [72.0, 20.0], "zoom": 4.0})
    st.state("routesouth", line=chain(S1, S2, S3))
    st.state("southasiaarea", active=True, state="peak", area=hull((66.5, 24.8), (71.0, 21.0), (78.0, 12.0), (80.5, 8.5), (82.0, 20.0), km=120))
    st.put("gsouth", at=list(S3[-1]), move="migrate", via=S3[1:-1]); conj(st)

    st.step("sunda", "Down the coast to Sunda", "About 65,000 to 50,000 years ago", """Further groups followed the Asian coast around the Bay of Bengal and southeast, towards a lowered-sea landmass called Sunda that joined much of today's Maritime Southeast Asia to the mainland. The route ends at the straits beyond Java. Earlier Homo erectus had reached Flores across the Lombok Strait, so island hopping was no novelty in the region, but Australia remained out of reach for them. Interbreeding with Denisovans is inferred from DNA shared by Melanesians, Aboriginal Australians and the Mamanwa of the Philippines.""",
            date=when(-56000, end=(-52000,)), camera={"center": [102.0, 4.0], "zoom": 3.4},
            entities=[ent("Southeast Asia", "Q11708", role="Sunda and its coasts"), ent("Java", "Q3757", role="stepping stone")])
    st.state("routesouth", line=chain(S1, S2, S3, S4, S5))
    st.state("sundaarea", active=True, state="peak", area=hull((100.0, 5.0), (104.0, -3.0), (110.0, -7.0), (116.0, 2.0), (109.0, 8.0), km=150))
    st.put("gsouth", at=list(S5[-1]), move="migrate", via=S4[1:] + S5[1:-1]); conj(st)

    st.step("sahul", "Reaching Sahul", "By about 65,000 to 50,000 years ago", """Beyond Wallacea lay Sahul, the joined land of Australia and New Guinea. The gaps along the Weber Line run up to 90 km, so the crossing demanded watercraft, and with it H. sapiens for the first time lived beyond the range of H. erectus. The earliest artifacts are dated to at least 65,000 years ago, and the oldest human remains to about 40,000. One Aboriginal genome points to a single early movement. The big animals of Australia vanished between about 46,000 and 15,000 years ago, a pattern some, like Tim Flannery, blame on people, while others dispute it.""",
            date=when(-53000, end=(-48000,)), camera={"center": [124.0, -10.0], "zoom": 3.6},
            entities=[ent("Southeast Asia", "Q11708", role="launch coast", show=False)])
    st.state("routesouth", line=chain(S1, S2, S3, S4, S5, S6))
    st.state("sahularea", active=True, state="peak", area=hull((130.0, -12.0), (142.0, -11.0), (153.0, -27.0), (145.0, -38.0), (115.0, -34.0), (114.0, -22.0), km=60))
    st.put("gsouth", at=list(S6[-1]), move="sail", via=S6[1:-1]); conj(st)

    st.step("zagros", "Inland: Zagros and the steppe", "About 50,000 years ago", """From the Persian coast, one account has early Eurasians entering the interior by the Zagros Mountains about 50,000 years ago: one group settling the Indian Ocean coasts, another going north to the steppes of Central Asia. Mitochondrial haplogroup R and its descendants are tied to the westward spread. The sources do not map these paths, and the line shown simply follows valleys and passes that make geographic sense. Meanwhile Neanderthals still held the Middle East and Europe, and the newcomers were meeting them.""",
            date=when(-48000, end=(-45000,)), camera={"center": [60.0, 36.0], "zoom": 3.4},
            entities=[ent("Central Asia", "Q27275", role="steppe route")])
    st.state("routewest", active=True, line=chain(W1))
    st.state("routenorth", active=True, line=chain(N1))
    st.hide("gearly")
    st.put("gwest", start=list(S2[-1]), at=list(W1[-1]), move="migrate", via=W1[1:-1]); conj(st)
    st.put("gnorth", start=list(S2[-1]), at=list(N1[-1]), move="migrate", via=[(52.0, 33.0), (60.0, 38.0), (68.0, 41.5)]); conj(st)

    st.step("europe", "Into Europe", "About 47,000 to 43,000 years ago", """Remains of modern humans from 45,000 to 47,000 years ago turn up in Germany, and finds of 43,000 to 45,000 years ago in Italy and Britain, though the datings are debated. Apidima Cave in Greece has a skull fragment dated near 210,000 years ago that some attribute to H. sapiens, which cannot be confidently confirmed. Interbreeding with Neanderthals happened mostly before 47,000 years ago, in the Middle East. After arrival the newcomers replaced Neanderthal populations fairly quickly, adapting to a steppe of big game.""",
            date=when(-45000, end=(-41000,)), camera={"center": [16.0, 46.0], "zoom": 3.6},
            entities=[ent("Apidima Cave", "Q15067212", role="disputed early skull")])
    st.state("apidima", active=True)
    st.state("routewest", line=chain(W1, W2, W3))
    st.state("europearea", active=True, state="peak", area=hull((10.0, 49.0), (3.0, 48.0), (-3.0, 42.0), (15.0, 41.0), (24.0, 43.0), (28.0, 48.0), km=120))
    st.put("gwest", at=list(W3[-1]), move="migrate", via=W2[1:] + W3[1:-1]); conj(st)

    st.step("arctic", "North to Arctic Russia, then ash", "About 40,000 to 38,000 years ago", """Humans, Neanderthal or Cro-Magnon, reached Arctic Russia by about 40,000 years ago. They hunted reindeer in winters of minus 20 to minus 30 degrees, using tailored fur clothing, bone-fuelled hearths and ice cellars dug in the permafrost. Then came a disaster: a supervolcano eruption in the Phlegraean Fields near Naples, dated to about 38,000 BCE, covered much of eastern Europe in ash. Recent work holds that it wiped out the last Neanderthals and also the first H. sapiens of Europe, and living Europeans descend only from later arrivals. This is one recent interpretation.""",
            date=when(-38000, end=(-36000,)), camera={"center": [32.0, 52.0], "zoom": 3.4})
    st.state("routearctic", active=True, line=chain(ARCT))
    st.state("phlegraean", active=True, state="burning", at=[14.14, 40.83])
    st.put("garctic", start=list(W2[-2]), at=list(ARCT[-1]), move="migrate", via=ARCT[1:-1]); conj(st)

    st.step("eastasia", "East Asia and the north", "About 40,000 to 35,000 years ago", """Tianyuan Man, who lived near Beijing about 40,000 years ago, carried Neanderthal ancestry and is related to modern East Asians and Native Americans. Mitochondrial lineages A, B and G arose about 50,000 years ago, and by about 35,000 years ago their carriers had settled Siberia, Korea and Japan. A 2022 review proposes an East and Southeast Asian lineage that formed in mainland Southeast Asia around 50,000 years ago and spread north and south in several waves. The Altai Mountains, where Denisovans lived, sit on the northern path, while the Shangchen site in China has very old tools of debated authorship.""",
            date=when(-37000, end=(-33000,)), camera={"center": [112.0, 42.0], "zoom": 3.3},
            entities=[ent("Altai region", "Q5955", role="Denisovan homeland, northern path"),
                      ent("Shangchen", "Q55501994", role="old tools, China")])
    st.state("shangchen", active=True); st.state("altai", active=True)
    st.state("routeeast", active=True, line=chain(E1, E2))
    st.state("routenorth", line=chain(N1, N2))
    st.put("geast", start=list(S4[-1]), at=list(E2[-1]), move="migrate", via=E1[1:] + E2[1:-1]); conj(st)
    st.put("gnorth", at=list(N2[-1]), move="migrate", via=N2[1:-1]); conj(st)

    st.step("beringia", "Towards the Bering land bridge", "About 20,000 to 15,000 years ago", """Ice sheets peaked about 20,000 years ago and humans retreated south, then spread north again as the cold eased. Paleo-Indians are traced to Central Asian ancestors who crossed the land bridge of Beringia between eastern Siberia and Alaska. The route here follows the Siberian side only, ending on the Anadyr lowlands at the edge of the map. The conventional estimate for entry into North America is 15,000 to 20,000 years ago, either by an ice-free corridor between the two great ice sheets or by boat along the Pacific coast; the dates and paths are under active research.""",
            date=when(-18000, end=(-15000,)), camera={"center": [140.0, 62.0], "zoom": 3.0},
            entities=[ent("peopling of the Americas", "Q13925462", role="next chapter"),
                      ent("Paleo-Indians", "Q888099", role="ancestors")])
    st.state("routenorth", line=chain(N1, N2, N3))
    st.state("beringiaarea", active=True, state="peak", area=hull((165.0, 64.0), (177.0, 64.7), (177.0, 69.0), (165.0, 69.0), km=60))
    st.put("gnorth", at=list(ANADYR), move="migrate", via=N3[1:-1]); conj(st)

    st.step("world", "The Siberian edge of the known world", "By about 12,000 years ago", """By the end of the last Ice Age people had spread across Africa, Eurasia and Sahul, and the sources hold that their descendants were living throughout the Americas by about 12,000 years ago. The map ends where the Siberian record ends. Later movements, such as Austronesian seafarers into the Pacific and farming spreads, belong to other stories. The picture painted here depends on rare bones, stone tools and ancient DNA, and each new find, from Apidima to Shangchen, has pushed or questioned the dates.""",
            date=when(-15000, end=(-12000,)), camera={"center": [95.0, 40.0], "zoom": 2.2},
            entities=[ent("peopling of the Americas", "Q13925462", role="continues here")])

    features = [
        city("misliya", MISLIYA, "Misliya Cave", name="Misliya Cave", qid="Q12409386", kind="site"),
        city("apidima", APIDIMA, "Apidima Cave", name="Apidima Cave", qid="Q15067212", kind="site"),
        city("shangchen", SHANGCHEN, "Shangchen", name="Shangchen", qid="Q55501994", kind="site"),
        city("altai", ALTAI, "Altai Mountains", name="Altai region", qid="Q5955", kind="site"),
        city("bab", BAB, "Bab-el-Mandeb", kind="site"),
        city("phlegraean", (14.14, 40.83), "Phlegraean Fields eruption", kind="site"),
        march("routesouth", "Southern coastal route (reconstructed)", sea_chain(S1, S2, S3, S4, S5, S6), route_kind="migration"),
        march("routewest", "Westward route (reconstructed)", chain(W1, W2, W3), route_kind="migration"),
        march("routenorth", "Steppe and Siberian route (reconstructed)", chain(N1, N2, N3), route_kind="migration"),
        march("routeeast", "East Asian route (reconstructed)", chain(E1, E2), route_kind="migration"),
        march("routearctic", "Route to Arctic Russia (reconstructed)", chain(ARCT), route_kind="migration"),
        region("southasiaarea", "spread", "South Asian base", hull((66.5, 24.8), (71.0, 21.0), (78.0, 12.0), (80.5, 8.5), (82.0, 20.0), km=120), side="h"),
        region("sundaarea", "spread", "Sunda", hull((100.0, 5.0), (104.0, -3.0), (110.0, -7.0), (116.0, 2.0), (109.0, 8.0), km=150), side="h"),
        region("sahularea", "spread", "Sahul", hull((130.0, -12.0), (142.0, -11.0), (153.0, -27.0), (145.0, -38.0), (115.0, -34.0), (114.0, -22.0), km=60), side="h"),
        region("europearea", "spread", "Early Europe", hull((10.0, 49.0), (3.0, 48.0), (-3.0, 42.0), (15.0, 41.0), (24.0, 43.0), (28.0, 48.0), km=120), side="h"),
        region("beringiaarea", "extent", "Siberian edge of Beringia", hull((165.0, 64.0), (177.0, 64.7), (177.0, 69.0), (165.0, 69.0), km=60), side="h"),
    ]
    return st.doc(
        schema=3, slug="early-human-migrations", kind="migration",
        entity={"name": "early human migrations", "wikidata": "Q858288"},
        title="Out of Africa: the early human migrations, about 70,000 to 12,000 years ago",
        date_label="c. 70,000–12,000 years ago", year=-70000,
        period={"start": {"year": -70000}, "end": {"year": -12000}},
        camera=OPEN,
        intro="""The best-supported account holds that every living non-African descends mainly from a small population of Homo sapiens that left East Africa between about 70,000 and 50,000 years ago, after earlier exits that left no lasting trace. They are thought to have followed the southern coast of Asia, reached Sahul (Australia and New Guinea) by 65,000 to 50,000 years ago, entered Europe and northern Asia by about 45,000 to 40,000 years ago, and approached Beringia before the end of the last Ice Age. The sources' dates are ranges, built from bones, tools and genetics, and many are disputed. Every route here is a reconstruction.""",
        outcome="By about 12,000 years ago modern humans lived on every continent but Antarctica, having replaced or absorbed other human groups.",
        uncertainty="All routes (southern coastal route, westward, steppe and Siberian, East Asian, Arctic Russia) and all shaded areas are conjectural, drawn through named straits, mountains and regions. Dates are ranges from Wikipedia, converted as 1950 minus years ago and rounded. Scholars disagree on the Bab-el-Mandeb versus the Sinai route, on earlier exits (Misliya, Apidima, Jwalapuram), on a single source versus several, and on the effect of the 38,000 BCE eruption. The map stops at 177 degrees east, so the Americas are only described.",
        legend=[{"swatch": "#b45309", "label": "Migration route (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Area occupied (reconstructed)", "style": "fill"}],
        sources=[{"title": "Early human migrations — Wikipedia", "url": "https://en.wikipedia.org/wiki/Early_human_migrations", "kind": "web"}],
        sides=[{"id": "h", "name": "Homo sapiens", "color": "#b45309"}],
        units=[{"id": "gsouth", "side": "h", "kind": "group", "label": "Southern coastal group"},
               {"id": "gearly", "side": "h", "kind": "group", "label": "Early Levant group"},
               {"id": "gwest", "side": "h", "kind": "group", "label": "Westward group"},
               {"id": "gnorth", "side": "h", "kind": "group", "label": "Steppe and Siberian group"},
               {"id": "geast", "side": "h", "kind": "group", "label": "East Asian group"},
               {"id": "garctic", "side": "h", "kind": "group", "label": "Arctic hunters"}],
        features=features,
    )
