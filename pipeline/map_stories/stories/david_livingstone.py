"""David Livingstone's African journeys, 1841-1873 - map story builder (schema 3, exploration).
Sources: the Wikipedia article David Livingstone (sections on missions, exploration, the Zambezi expedition,
Nile exploration, Stanley, death), read through `brief` and `research`; fact-checked against Chuma and Susi
(Zambezi recall order, 1866 route, Tabora, the body caravan), John Kirk (Nyasa 1859), Victoria Falls (16 Nov 1855,
Lozi name), Mary Moffat Livingstone (Shupanga), Sechele I, Lake Malawi, Ujiji, Henry Morton Stanley.
Anchors: towns and lakes from OSM/Wikidata points (places tool); Ujiji, Bagamoyo, Zanzibar City, Tabora,
Simon's Town from DB points; Shupanga (Chupanga) and Chitambo (Livingstone Memorial) from Wikidata P625.
Reconstructed: every route line between named places, the Mabotsa, Zambezi-mouth, Shire-confluence, Murchison and
Lake Malawi landfall points, and the Ruvuma-to-Malawi and Bangweulu-to-Ujiji legs. The Cape-Algoa and Zanzibar-Ruvuma
sea legs keep offshore. No leg crosses the 180th meridian (Britain-Africa sea legs are left out)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, site

CAPE_TOWN = (18.417, -33.929)
ALGOA = (25.65, -33.97)
KURUMAN = (23.435, -27.460)
MABOTSA = (26.05, -25.55)          # near Zeerust; conjectural
KOLOBENG = (25.91, -24.61)
NGAMI = (22.759, -20.485)
LINYANTI = (24.016, -18.072)
LUANDA = (13.244, -8.827)
VICFALLS = (25.848, -17.923)
TETE = (33.587, -16.160)
QUELIMANE = (36.890, -17.878)
ZAMBEZI_MOUTH = (36.4, -18.7)      # conjectural
SHUPANGA = (35.611, -18.039)       # Chupanga, Wikidata P625 (right bank of the Zambezi)
SHIRE_CONF = (35.15, -17.8)        # conjectural
MURCHISON = (35.0, -15.55)         # conjectural
NYASA_S = (35.2, -14.0)            # conjectural
RUVUMA = (40.5, -10.5)             # conjectural river mouth
SIMONS = (18.436, -34.193)         # Simon's Town, DB point (Simon's Bay landing)
ZANZIBAR = (39.2, -6.167)          # Zanzibar City, DB point
MALAWI = (34.85, -12.4)            # conjectural east-shore landfall
MWERU = (28.692, -9.029)
BANGWEULU = (29.785, -11.147)
TANGANYIKA_S = (31.1, -8.7)        # conjectural
UJIJI = (29.683, -4.917)
NYANGWE = (26.183, -4.217)
TABORA = (32.8, -5.017)            # DB point
CHITAMBO = (30.317, -12.3)         # Livingstone Memorial, Wikidata P625
BAGAMOYO = (38.9, -6.433)

L1 = [CAPE_TOWN, SIMONS, (18.6, -34.3), (18.75, -34.5), (20.0, -35.0), (22.5, -34.45), (24.8, -34.4),
      (25.9, -34.0), ALGOA]
L1B = [ALGOA, (25.0, -31.5), (24.5, -29.0), KURUMAN]
L2 = [KURUMAN, (25.0, -26.5), MABOTSA]
L3 = [MABOTSA, KOLOBENG]
L4 = [KOLOBENG, (24.0, -22.6), NGAMI]
L5 = [NGAMI, (23.2, -19.2), LINYANTI]
L6 = [LINYANTI, (23.3, -15.5), (21.0, -13.0), (18.0, -11.0), (15.5, -9.7), LUANDA]
L6B = [LUANDA, (15.5, -9.7), (18.0, -11.0), (21.0, -13.0), (23.3, -15.5), LINYANTI]
L7 = [LINYANTI, VICFALLS, (28.8, -16.5), (30.4, -15.6), TETE, (35.2, -17.6), QUELIMANE]
L8 = [ZAMBEZI_MOUTH, (35.95, -18.3), SHUPANGA, SHIRE_CONF, MURCHISON, NYASA_S]
L9 = [ZANZIBAR, (39.25, -6.45), (39.6, -6.75), (40.05, -7.6), (40.1, -8.3), (40.2, -9.5), RUVUMA,
      (38.0, -11.5), (36.0, -11.8), MALAWI]
# The 1866 caravan passed south of Lake Nyasa (Cape Maclear) in late September, then went west.
L10 = [MALAWI, (35.55, -13.8), (35.25, -14.5), (34.83, -14.03), (33.8, -13.3), (32.6, -10.8),
       TANGANYIKA_S, MWERU, BANGWEULU]
L11 = [BANGWEULU, (28.0, -8.0), (27.0, -6.0), NYANGWE, (28.2, -4.6), UJIJI]
# 1872: Ujiji to Tabora (where he waited after Stanley left), then south round Lake Bangweulu.
L12 = [UJIJI, TABORA, (32.0, -7.0), (31.3, -9.8), (30.9, -11.2), CHITAMBO]
# 1873: the body caravan met Cameron near Tabora on the way to the coast.
L13 = [CHITAMBO, (31.0, -9.5), (32.0, -7.0), TABORA, (35.5, -5.9), BAGAMOYO]


def build() -> dict:
    st = Story()
    P = lambda: [ent("David Livingstone", "Q48373", role="missionary and explorer")]

    st.step("kuruman", "From the Cape to Kuruman", "March to July 1841",
        """Livingstone, a Scottish medical missionary of the London Missionary Society, landed at Simon's Bay on 15 March 1841 after a voyage on which he had studied Dutch and Tswana. He spent a month at Cape Town with the mission director John Philip, then sailed on to Algoa Bay. From 19 May to 31 July he made the long trek by ox-cart to the Kuruman mission, on the edge of the Kalahari, where the Moffats were still away in Britain. He settled into Tswana life and began scouting for a new station further north.""",
        date=when(1841, 3, end=(1841, 7)), camera={"center": [22.0, -30.0], "zoom": 4.6},
        entities=P() + [ent("John Philip", "Q1701417", role="LMS director at the Cape")])
    st.state("r1", active=True, line=chain(L1, L1B))
    st.state("capetown", active=True); st.state("kurumanc", active=True)
    st.put("liv", start=list(CAPE_TOWN), at=list(KURUMAN), move="march", via=L1[1:] + L1B[1:-1])
    conj(st)

    st.step("mabotsa", "Mabotsa and the lion", "1843 to January 1845",
        """In 1843 Livingstone moved with Roger Edwards to found the Mabotsa station near today's Zeerust. In February 1844 he was mauled by a lion while helping villagers defend their sheep; his arm, set crudely, healed but pained him for life. He was nursed at Kuruman by Mary Moffat, daughter of the missionary Robert Moffat, and they married on 9 January 1845. Quarrels with Edwards and the indifference of the local Bakgatla soon ended his time at Mabotsa.""",
        date=when(1843, 6, end=(1845, 1)), camera={"center": [24.8, -26.0], "zoom": 5.6},
        entities=P() + [ent("Robert Moffat", "Q384766", role="father-in-law, Kuruman missionary"),
                        ent("Mary Moffat Livingstone", "Q6718112", role="wife")])
    st.state("r1", line=chain(L1, L1B, L2))
    st.state("mabotsac", active=True)
    st.put("liv", at=list(MABOTSA), move="march")
    conj(st)

    st.step("kolobeng", "Kolobeng and Chief Sechele", "1845 to 1849",
        """Leaving Mabotsa in 1845, Livingstone moved to Chonuane, which he abandoned in 1847 because of drought, the nearness of the Boers and his wish to move on to what he called the regions beyond, and then to Kolobeng. There in 1849 he converted the Kwena chief Sechele after two years of persuasion, though Sechele lapsed a few months later. From Kolobeng he made journeys far to the north, to improve his Tswana and to look for places to set up mission stations.""",
        date=when(1845, 1, end=(1849, 12)), camera={"center": [25.6, -25.2], "zoom": 6.0},
        entities=P() + [ent("Sechele I", "Q14475748", role="Kwena chief, convert")])
    st.state("r1", line=chain(L1, L1B, L2, L3))
    st.state("kolobengc", active=True)
    st.put("liv", at=list(KOLOBENG), move="march")
    conj(st)

    st.step("ngami", "Across the Kalahari to Lake Ngami", "1849",
        """In 1849 Livingstone and the explorer William Cotton Oswell crossed the Kalahari Desert from Kolobeng and reached Lake Ngami. In 1850 the Royal Geographical Society gave him a chronometer watch for the journey to the great lake. He heard of a river that might become a highway to the coast.""",
        date=when(1849, 1, end=(1849, 12)), camera={"center": [24.0, -22.5], "zoom": 5.4},
        entities=P())
    st.state("r2", active=True, line=chain(L4))
    st.state("ngamic", active=True)
    st.put("liv", at=list(NGAMI), move="explore", via=L4[1:-1])
    conj(st)

    st.step("zambezi", "The Zambezi reached", "August 1851 to 1852",
        """In August 1851 Livingstone and Oswell reached the Zambezi, which he hoped would be the key to the interior. In the following year he sent his family to Britain and travelled north again to Linyanti, the village on the river midway between the two coasts. There Sekeletu, chief of the Kololo, accepted him as a nduna and agreed to a joint search for trade routes to the coast, lending 27 Kololo men as guides and interpreters.""",
        date=when(1851, 8, end=(1852, 12)), camera={"center": [24.0, -19.5], "zoom": 5.6},
        entities=P())
    st.state("r2", line=chain(L4, L5))
    st.state("linyantic", active=True)
    st.put("liv", at=list(LINYANTI), move="explore", via=L5[1:-1])
    conj(st)

    st.step("luanda", "West to Luanda", "1853 to May 1854",
        """With his Kololo companions Livingstone set out for the Atlantic coast, reaching the Portuguese city of Luanda in May 1854 after great hardship and a near-fatal fever. He judged the route too hard for future traders, so he turned back and retraced his way to Linyanti.""",
        date=when(1853, 1, end=(1854, 5)), camera={"center": [19.0, -13.5], "zoom": 4.3},
        entities=P())
    st.state("r3", active=True, line=chain(L6))
    st.state("luandac", active=True)
    st.put("liv", at=list(LUANDA), move="explore", via=L6[1:-1])
    conj(st)

    st.step("coast", "Victoria Falls and the Indian Ocean", "1855 to 1856",
        """Back at Linyanti from Luanda, Livingstone set off east down the Zambezi with 114 Kololo men lent by the same chief. On 16 November 1855 he became the first European recorded to see the waterfall known in Lozi as Mosi-oa-Tunya, the smoke that thunders, and named it Victoria Falls after Queen Victoria. He reached Quelimane on the Indian Ocean, having mapped most of the Zambezi, and was back in Britain in December 1856. The crossing made him famous, though traders from several directions had already used such routes.""",
        date=when(1855, 1, end=(1856, 12)), camera={"center": [27.0, -16.0], "zoom": 4.6},
        entities=P())
    st.state("r3", line=chain(L6, L6B))
    st.state("r4", active=True, line=chain(L7))
    st.state("vicfallsc", active=True); st.state("tetec", active=True); st.state("quelimanec", active=True)
    st.put("liv", start=list(LUANDA), at=list(QUELIMANE), move="explore", via=L6B[1:] + L7[1:-1])
    conj(st)

    st.step("expedition", "The Zambezi expedition begins", "March to May 1858",
        """Back in Britain Livingstone was a celebrity: Missionary Travels sold widely, he resigned from the London Missionary Society, and the government made him consul and leader of an expedition to the Zambezi. The party sailed on 10 March 1858 and reached the river on 14 May. The Cahora Bassa rapids, which he had failed to explore on his earlier travels, blocked the river to boats, and the prefabricated steamer Ma Robert had to be hauled across shoals. The banks were a war zone between Portuguese troops and Chikunda slave-hunters.""",
        date=when(1858, 3, end=(1858, 5)), camera={"center": [35.0, -16.5], "zoom": 5.2},
        entities=P() + [ent("John Kirk", "Q1700717", role="expedition physician"),
                        ent("Thomas Baines", "Q113518", role="artist, later dismissed")])
    st.hide("liv")
    st.state("zmouthc", active=True)
    st.put("liv2", start=list(ZAMBEZI_MOUTH), at=list(SHUPANGA), move="sail", via=L8[1:2])
    conj(st)

    st.step("shire", "The Shire and Lake Nyasa", "1858 to 1861",
        """The specialist officers, stuck at Shupanga, made little headway, quarrels multiplied and the artist Thomas Baines was dismissed. In September 1859 Livingstone and John Kirk travelled up the Shire River to Lake Nyasa, which they explored by boat. In 1861 the Colonial Office sent the survey vessel Pioneer, which carried Bishop Charles MacKenzie's Universities' Mission up the Shire to found a mission.""",
        date=when(1858, 6, end=(1861, 12)), camera={"center": [35.0, -15.8], "zoom": 5.6},
        entities=P() + [ent("John Kirk", "Q1700717", role="physician and naturalist")])
    st.state("r5", active=True, line=chain(L8))
    st.state("murchisonc", active=True); st.state("shupangac", active=True)
    st.put("liv2", at=list(NYASA_S), move="explore", via=L8[3:-1])
    conj(st)

    st.step("mary", "Mary Livingstone dies", "27 April 1862",
        """The steamer Lady Nyasa, designed for the lake, arrived in sections in 1862 with a mission party that included Mary Livingstone. Bishop MacKenzie had already died of malaria, and on 27 April 1862 Mary too died of malaria at Shupanga. Livingstone then took the Pioneer up the coast to investigate the Ruvuma River, and that year the physician John Kirk wrote that he could come to no other conclusion than that Livingstone was out of his mind and a most unsafe leader.""",
        date=when(1862, 4), camera={"center": [35.4, -17.2], "zoom": 6.2},
        entities=P() + [ent("Mary Moffat Livingstone", "Q6718112", role="died of malaria")])
    st.state("shupangac", active=True)
    st.put("liv2", at=list(SHUPANGA), move="sail", via=[(35.0, -16.0), SHIRE_CONF])
    conj(st)

    st.step("recall", "Devastation on the Shire and the recall", "1862 to 1864",
        """After the Ruvuma trip the Pioneer returned to Shupanga in December 1862. On 10 January 1863 Livingstone set off up the Shire towing Lady Nyasa, past scenes of devastation where Mariano's Chikunda slave-hunts had caused famine, and they often had to clear corpses from the paddle wheels. At the Murchison Cataracts in April they began dismantling the steamer and building a road to carry its sections past. Government orders ending the expedition arrived on 26 June 1863, and Livingstone brought the ships downriver in 1864. Many newspapers called the expedition a failure, though Kirk, Charles Meller and Richard Thornton gave large botanical, geological and ethnographic collections to British scientific institutions.""",
        date=when(1862, 5, end=(1864, 12)), camera={"center": [36.0, -16.5], "zoom": 5.2},
        entities=P())
    st.state("r5", line=chain(L8, list(reversed(L8))[:3]))
    st.put("liv2", at=list(ZAMBEZI_MOUTH), move="sail", via=[SHIRE_CONF, MURCHISON, SHIRE_CONF, SHUPANGA, (35.95, -18.3)])
    conj(st)

    st.step("nile", "Zanzibar to Lake Malawi", "January to August 1866",
        """In January 1866 Livingstone came back to Africa, this time landing at Zanzibar to seek the source of the Nile, which he believed lay farther south than Burton, Speke and Baker had thought. His party included freed slaves, Comoros Islanders, twelve sepoys and Chuma and Susi. He set out from the mouth of the Ruvuma; helpers deserted, and he reached Lake Malawi on 6 August with most supplies, including all his medicines, stolen. The Comoros Islanders went back to Zanzibar and falsely reported that he had died.""",
        date=when(1866, 1, end=(1866, 8)), camera={"center": [37.5, -9.5], "zoom": 5.0},
        entities=P() + [ent("Zanzibar", "Q2222874", role="starting point")])
    st.hide("liv2")
    st.state("r6", active=True, line=chain(L9))
    st.state("zanzibarc", active=True)
    st.put("liv3", start=list(ZANZIBAR), at=list(MALAWI), move="explore", via=L9[1:-1])
    conj(st)

    st.step("mweru", "Mweru and Bangweulu", "1867 to 1869",
        """In declining health, Livingstone went through swamps toward Lake Tanganyika, then headed west, forced by illness to travel with slave traders, and arrived at Lake Mweru on 8 November 1867. He then went south and became the first European to see Lake Bangweulu. Finding the Lualaba River, he guessed it might be the upper Nile, though he later saw it ran toward the Congo. In 1869 he fell gravely ill in the forest and was saved by Arab traders, who carried him to an outpost.""",
        date=when(1867, 11, end=(1869, 12)), camera={"center": [30.5, -9.5], "zoom": 5.0},
        entities=P())
    st.state("r6", line=chain(L9, L10))
    st.state("mweruc", active=True); st.state("bangweuluc", active=True)
    st.put("liv3", at=list(BANGWEULU), move="explore", via=L10[1:-1])
    conj(st)

    st.step("nyangwe", "Nyangwe and Ujiji", "July to October 1871",
        """On 15 July 1871 Livingstone watched at Nyangwe, on the Lualaba, as about 400 Africans were killed by Arab slavers at the market. The massacre shattered him and ended his push toward the Nile. His diary and the edited journal differ over who started it and what his own followers had done. After the rains he travelled 390 km, violently ill much of the way, back to Ujiji on Lake Tanganyika, arriving on 23 October 1871.""",
        date=when(1871, 7, end=(1871, 10)), camera={"center": [28.0, -4.6], "zoom": 5.8},
        entities=P() + [ent("Ujiji", "Q526169", role="Tanganyika outpost")])
    st.state("r7", active=True, line=chain(L11))
    st.state("nyangwec", active=True); st.state("ujijic", active=True)
    st.put("liv3", at=list(UJIJI), move="explore", via=L11[1:-1])
    conj(st)

    st.step("stanley", "Stanley at Ujiji", "10 November 1871",
        """Henry Morton Stanley, sent by the New York Herald, found Livingstone at Ujiji on 10 November 1871. The famous greeting, Dr Livingstone, I presume, may have been invented: the diary pages for the meeting were torn out, and Livingstone's own account does not give the words. Livingstone had lost contact with the outside world for six years, and only one of his 44 dispatches reached Zanzibar. Despite Stanley's urging he refused to leave Africa until his work was done.""",
        date=when(1871, 11), camera={"center": [30.0, -5.5], "zoom": 6.4},
        entities=P() + [ent("Henry Morton Stanley", "Q171421", role="journalist who found him")])
    st.state("stanleyc", active=True)
    st.put("stanley", start=list(BAGAMOYO), at=list(UJIJI), move="march", via=[(35.5, -5.9), (32.5, -5.2)])
    conj(st)

    st.step("death", "Back to Bangweulu: the last journey", "1872 to 1 May 1873",
        """After exploring the region with Stanley, Livingstone waited at Tabora when Stanley left on 14 March 1872. On 14 August 57 more men arrived, mostly porters engaged by Stanley. Having failed to find a link from the Lualaba to the Nile, he went back to Lake Bangweulu and its swamps to look for rivers flowing north. Confused by illness, he struggled across the marshes and from 22 April was carried. He died on 1 May 1873 at Chief Chitambo's village at Chipundu, southeast of the lake, of malaria and internal bleeding from dysentery. The memorial gives 4 May, the date reported by Chuma and Susi and carved on the tree, but most sources take 1 May, the date of his last journal entry. His followers buried his heart under a tree there.""",
        date=when(1872, 1, end=(1873, 5)), camera={"center": [30.5, -9.5], "zoom": 5.0},
        entities=P())
    st.hide("stanley")
    st.state("r7", line=chain(L11, L12))
    st.state("taborac", active=True); st.state("chitamboc", active=True, state="peak")
    st.put("liv3", at=list(CHITAMBO), move="explore", via=L12[1:-1])
    conj(st)

    st.step("bagamoyo", "The body carried to the coast", "1873",
        """Chuma and Susi led the expedition that carried his body, his last journal and his belongings to the coast, a journey of more than 1,600 km that took 63 days to reach Bagamoyo. On the way, near Tabora, they met Verney Lovett Cameron's expedition, which went on to reach Ujiji in February 1874 and sent Livingstone's papers from there to England. Seventy-nine followers completed the march, were paid their wages, and the remains went by ship to Britain, to lie in Westminster Abbey.""",
        date=when(1873, 5), camera={"center": [34.5, -9.5], "zoom": 4.8},
        entities=P() + [ent("Bagamoyo", "Q799843", role="coastal terminus")])
    st.hide("liv3")
    st.state("r8", active=True, line=chain(L13))
    st.state("bagamoyoc", active=True)
    st.put("remains", start=list(CHITAMBO), at=list(BAGAMOYO), move="march", via=L13[1:-1])
    conj(st)

    features = [
        city("capetown", CAPE_TOWN, "Cape Town", name="Cape Town", kind="port"),
        city("kurumanc", KURUMAN, "Kuruman mission", name="Kuruman", kind="town"),
        city("mabotsac", MABOTSA, "Mabotsa", name="Mabotsa", kind="village"),
        city("kolobengc", KOLOBENG, "Kolobeng", name="Kolobeng", kind="village"),
        city("ngamic", NGAMI, "Lake Ngami", name="Lake Ngami", kind="site"),
        city("linyantic", LINYANTI, "Linyanti", name="Linyanti", kind="village"),
        city("luandac", LUANDA, "Luanda", name="Luanda", kind="port"),
        city("vicfallsc", VICFALLS, "Victoria Falls", name="Victoria Falls", kind="site"),
        city("tetec", TETE, "Tete", name="Tete", kind="town"),
        city("quelimanec", QUELIMANE, "Quelimane", name="Quelimane", kind="port"),
        city("zmouthc", ZAMBEZI_MOUTH, "Zambezi mouth", name="Zambezi mouth", kind="port"),
        city("murchisonc", MURCHISON, "Murchison Cataracts", name="Murchison Cataracts", kind="site"),
        city("shupangac", SHUPANGA, "Shupanga", name="Shupanga", kind="village"),
        city("zanzibarc", ZANZIBAR, "Zanzibar", name="Zanzibar", qid="Q2222874", kind="port"),
        city("mweruc", MWERU, "Lake Mweru", name="Lake Mweru", kind="site"),
        city("bangweuluc", BANGWEULU, "Lake Bangweulu", name="Lake Bangweulu", kind="site"),
        city("nyangwec", NYANGWE, "Nyangwe", name="Nyangwe", kind="town"),
        city("ujijic", UJIJI, "Ujiji", name="Ujiji", qid="Q526169", kind="town"),
        city("stanleyc", UJIJI, "Meeting with Stanley", name="Meeting with Stanley", kind="site"),
        city("taborac", TABORA, "Tabora", name="Tabora", qid="Q643112", kind="town"),
        city("chitamboc", CHITAMBO, "Chitambo, death of Livingstone", name="Chitambo", kind="site"),
        city("bagamoyoc", BAGAMOYO, "Bagamoyo", name="Bagamoyo", qid="Q799843", kind="port"),
        march("r1", "Cape to Kuruman and Mabotsa, 1841-45", chain(L1 + L1B[1:] + L2[1:] + L3[1:]), route_kind="campaign"),
        march("r2", "Kalahari and Zambezi, 1849-52", chain(L4 + L5[1:]), route_kind="campaign"),
        march("r3", "Linyanti to Luanda and back, 1853-55", chain(L6 + L6B[1:]), route_kind="campaign"),
        march("r4", "Linyanti to Quelimane, 1855-56", chain(L7), route_kind="campaign"),
        march("r5", "Zambezi expedition, 1858-64", chain(L8), route_kind="campaign"),
        march("r6", "Search for the Nile, 1866-69", chain(L9 + L10[1:]), route_kind="campaign"),
        march("r7", "Nyangwe, Ujiji and the last journey, 1871-73", chain(L11 + L12[1:]), route_kind="campaign"),
        march("r8", "The body carried to Bagamoyo, 1873", chain(L13), route_kind="campaign"),
    ]
    return st.doc(
        schema=3, slug="david-livingstone", kind="exploration",
        entity={"name": "David Livingstone", "wikidata": "Q48373"},
        title="David Livingstone's African journeys, 1841-1873", date_label="1841-1873", year=1841,
        period={"start": {"year": 1841, "month": 3}, "end": {"year": 1873, "month": 12}},
        camera={"center": [28.0, -13.0], "zoom": 3.6},
        intro="""David Livingstone, a Scottish doctor and missionary, reached the Cape in 1841 and, apart from spells back in Britain, worked and travelled in southern and central Africa for the rest of his life. This story follows him from the Kuruman mission across the Kalahari to Lake Ngami, through the heart of the continent to Luanda and Quelimane, up the Zambezi and Shire on the government expedition, and finally to Lake Malawi, Mweru, Bangweulu, Nyangwe and Ujiji in the search for the Nile. He died near Lake Bangweulu in 1873. His African companions carried his body to the coast. Many of the peoples and traders he met already knew these routes.""",
        outcome="Livingstone filled blank areas of the map and made the slave trade a public cause, but never found the Nile source; his companions carried his body to Bagamoyo.",
        uncertainty="""Every route line is a reconstruction through named places, not a surveyed track. Mabotsa, the Zambezi mouth, the Shire confluence, the Murchison Cataracts, the Lake Malawi landfall and the Tanganyika waypoint are approximate points. Livingstone's conversion of Sechele is dated 1849 in one account, while another dates Sechele's baptism to 1848. The Zambezi expedition's members are called the first to reach Lake Nyasa, but the Portuguese trader Candido José da Costa Cardoso is also named as the first European there, in 1846. In 1866 all his medicines are said to have been stolen before he reached Lake Malawi in August; another account has two hired men taking the quinine on 20 January 1867. One account has the Comoros Islanders report his death at Zanzibar before he reached Lake Malawi; another has the men who brought that report leave him near Cape Maclear after late September and reach Zanzibar at the end of 1866. Livingstone is said to have reached Ujiji on 23 October 1871, or only the day before Stanley; Stanley's arrival is dated 10 November or around the end of October. The greeting Dr Livingstone, I presume was printed in the New York Herald in 1872 and is quoted by the Encyclopædia Britannica and the Oxford Dictionary of National Biography, but Stanley's biographer Tim Jeal argues that Stanley invented it. The date of death is 1 May 1873 by Livingstone's last journal entry, or 4 May as Chuma and Susi reported. Britain-Africa sea legs are omitted.""",
        legend=[{"swatch": "#b45309", "label": "Livingstone's journeys (reconstructed)", "style": "line"}],
        sources=[{"title": "David Livingstone - Wikipedia", "url": "https://en.wikipedia.org/wiki/David_Livingstone", "kind": "web"},
                 {"title": "Chuma and Susi - Wikipedia", "url": "https://en.wikipedia.org/wiki/Chuma_and_Susi", "kind": "web"},
                 {"title": "John Kirk (explorer) - Wikipedia", "url": "https://en.wikipedia.org/wiki/John_Kirk_(explorer)", "kind": "web"},
                 {"title": "Victoria Falls - Wikipedia", "url": "https://en.wikipedia.org/wiki/Victoria_Falls", "kind": "web"},
                 {"title": "Mary Moffat Livingstone - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mary_Moffat_Livingstone", "kind": "web"},
                 {"title": "Sechele I - Wikipedia", "url": "https://en.wikipedia.org/wiki/Sechele_I", "kind": "web"},
                 {"title": "Lake Malawi - Wikipedia", "url": "https://en.wikipedia.org/wiki/Lake_Malawi", "kind": "web"},
                 {"title": "Ujiji - Wikipedia", "url": "https://en.wikipedia.org/wiki/Ujiji", "kind": "web"},
                 {"title": "Henry Morton Stanley - Wikipedia", "url": "https://en.wikipedia.org/wiki/Henry_Morton_Stanley", "kind": "web"}],
        sides=[{"id": "l", "name": "Livingstone's parties", "color": "#b45309"}],
        units=[{"id": "liv", "side": "l", "kind": "expedition", "label": "Livingstone"},
               {"id": "liv2", "side": "l", "kind": "expedition", "label": "Zambezi expedition"},
               {"id": "liv3", "side": "l", "kind": "expedition", "label": "Livingstone and companions"},
               {"id": "stanley", "side": "l", "kind": "expedition", "label": "Stanley"},
               {"id": "remains", "side": "l", "kind": "caravan", "label": "Chuma and Susi with his body"}],
        features=features,
    )
