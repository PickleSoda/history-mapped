"""David Livingstone's African journeys, 1841-1873 - map story builder (schema 3, exploration).
Sources: the Wikipedia article David Livingstone (sections on missions, exploration, the Zambezi expedition,
Nile exploration, Stanley, death), read through `brief` and `research`.
Anchors: towns and lakes from OSM/Wikidata points (places tool); Ujiji, Bagamoyo, Zanzibar, Nyangwe from the brief.
Reconstructed: every route line between named places, the Mabotsa, Shupanga, Zambezi-mouth and Chitambo points,
and the Ruvuma-to-Malawi and Bangweulu-to-Ujiji legs. No leg crosses the 180th meridian (Britain-Africa sea legs are left out)."""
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
SHUPANGA = (35.6, -17.75)          # conjectural
SHIRE_CONF = (35.15, -17.8)        # conjectural
MURCHISON = (35.0, -15.55)         # conjectural
NYASA_S = (35.2, -14.0)            # conjectural
RUVUMA = (40.5, -10.5)             # conjectural river mouth
ZANZIBAR = (39.3, -5.9)
MALAWI = (34.6, -11.9)
MWERU = (28.692, -9.029)
BANGWEULU = (29.785, -11.147)
TANGANYIKA_S = (31.1, -8.7)        # conjectural
UJIJI = (29.683, -4.917)
NYANGWE = (26.183, -4.217)
CHITAMBO = (30.54, -12.90)         # conjectural
BAGAMOYO = (38.9, -6.433)

L1 = [CAPE_TOWN, (21.5, -34.5), ALGOA]
L1B = [ALGOA, (25.0, -31.5), (24.5, -29.0), KURUMAN]
L2 = [KURUMAN, (25.0, -26.5), MABOTSA]
L3 = [MABOTSA, KOLOBENG]
L4 = [KOLOBENG, (24.0, -22.6), NGAMI]
L5 = [NGAMI, (23.2, -19.2), LINYANTI]
L6 = [LINYANTI, (23.3, -15.5), (21.0, -13.0), (18.0, -11.0), (15.5, -9.7), LUANDA]
L6B = [LUANDA, (15.5, -9.7), (18.0, -11.0), (21.0, -13.0), (23.3, -15.5), LINYANTI]
L7 = [LINYANTI, VICFALLS, (28.8, -16.5), (30.4, -15.6), TETE, (35.2, -17.6), QUELIMANE]
L8 = [ZAMBEZI_MOUTH, (35.9, -17.9), SHIRE_CONF, MURCHISON, NYASA_S]
L9 = [ZANZIBAR, RUVUMA, (38.0, -11.5), (36.0, -11.8), MALAWI]
L10 = [MALAWI, (33.0, -10.6), TANGANYIKA_S, MWERU, BANGWEULU]
L11 = [BANGWEULU, (28.0, -8.0), (27.0, -6.0), NYANGWE, (28.2, -4.6), UJIJI]
L12 = [UJIJI, (29.8, -8.0), (30.1, -11.0), CHITAMBO]
L13 = [CHITAMBO, (33.5, -9.5), (36.5, -7.5), BAGAMOYO]
L_ZAM = [SHIRE_CONF, SHUPANGA]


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
        """Leaving Mabotsa in 1845, Livingstone tried Chonuane, abandoned in 1847 because of drought and the nearness of Boer settlers, and then Kolobeng, further on. There in 1849 he converted the Kwena chief Sechele after two years of persuasion, though Sechele lapsed a few months later. The family lived at the edge of the settled country, and Livingstone was already restless for what he called the regions beyond, where he hoped to find new places for mission stations.""",
        date=when(1845, 1, end=(1849, 12)), camera={"center": [25.6, -25.2], "zoom": 6.0},
        entities=P() + [ent("Sechele I", "Q14475748", role="Kwena chief, convert")])
    st.state("r1", line=chain(L1, L1B, L2, L3))
    st.state("kolobengc", active=True)
    st.put("liv", at=list(KOLOBENG), move="march")
    conj(st)

    st.step("ngami", "Across the Kalahari to Lake Ngami", "1849",
        """In 1849 Livingstone and the hunter William Cotton Oswell crossed the Kalahari Desert from Kolobeng and reached Lake Ngami. The Royal Geographical Society later gave him a chronometer watch for the journey to the great lake. On the far side he heard of a large river that might be a highway to the coast, which turned his mind from single mission stations toward routes through the whole interior.""",
        date=when(1849, 1, end=(1849, 12)), camera={"center": [24.0, -22.5], "zoom": 5.4},
        entities=P())
    st.state("r2", active=True, line=chain(L4))
    st.state("ngamic", active=True)
    st.put("liv", at=list(NGAMI), move="explore", via=L4[1:-1])
    conj(st)

    st.step("zambezi", "The Zambezi reached", "August 1851",
        """In August 1851 Livingstone and Oswell reached the upper Zambezi, which he hoped would be the key to the interior. In the following year he sent his family to Britain and travelled north again to Linyanti, the village on the river midway between the two coasts. There Sekeletu, chief of the Kololo, accepted him as a nduna and agreed to a joint search for trade routes to the coast, lending 27 Kololo men as guides and interpreters.""",
        date=when(1851, 8, end=(1852, 12)), camera={"center": [24.0, -19.5], "zoom": 5.6},
        entities=P())
    st.state("r2", line=chain(L4, L5))
    st.state("linyantic", active=True)
    st.put("liv", at=list(LINYANTI), move="explore", via=L5[1:-1])
    conj(st)

    st.step("luanda", "West to Luanda", "1853 to May 1854",
        """With his Kololo companions Livingstone went up the Zambezi and across to the Atlantic, reaching the Portuguese city of Luanda in May 1854 after great hardship and a near-fatal fever. He judged the route too hard for future traders, so he turned back and retraced his way to Linyanti. The sources here give the journey's shape only, so the line drawn through the upper Zambezi and the Angolan plateau is a rough reconstruction.""",
        date=when(1853, 1, end=(1854, 5)), camera={"center": [19.0, -13.5], "zoom": 4.3},
        entities=P())
    st.state("r3", active=True, line=chain(L6))
    st.state("luandac", active=True)
    st.put("liv", at=list(LUANDA), move="explore", via=L6[1:-1])
    conj(st)

    st.step("coast", "Victoria Falls and the Indian Ocean", "1855 to 1856",
        """With 114 Kololo men lent by the same chief, Livingstone turned back from Luanda to Linyanti, then set off east down the Zambezi. On the way he became the first European to see the waterfall the Kololo called Mosi-oa-Tunya, the smoke that thunders, and named it Victoria Falls. He reached Quelimane on the Indian Ocean, having mapped most of the Zambezi, and sailed home to Britain in December 1856. The crossing made him famous, though traders from several directions had already used such routes.""",
        date=when(1855, 1, end=(1856, 12)), camera={"center": [27.0, -16.0], "zoom": 4.6},
        entities=P())
    st.state("r3", line=chain(L6, L6B))
    st.state("r4", active=True, line=chain(L7))
    st.state("vicfallsc", active=True); st.state("tetec", active=True); st.state("quelimanec", active=True)
    st.put("liv", start=list(LUANDA), at=list(QUELIMANE), move="explore", via=L6B[1:] + L7[1:-1])
    conj(st)

    st.step("expedition", "The Zambezi expedition begins", "March to May 1858",
        """Back in Britain Livingstone was a celebrity: Missionary Travels sold widely, he resigned from the London Missionary Society, and the government made him consul and leader of an expedition to the Zambezi. The party sailed on 10 March 1858 and reached the river on 14 May. The Cahora Bassa rapids, which he had never seen, blocked the river to boats, and the prefabricated steamer Ma Robert had to be hauled across shoals. The banks were a war zone between Portuguese troops and Chikunda slave-hunters.""",
        date=when(1858, 3, end=(1858, 5)), camera={"center": [35.0, -16.5], "zoom": 5.2},
        entities=P() + [ent("John Kirk", "Q1700717", role="expedition physician"),
                        ent("Thomas Baines", "Q113518", role="artist, later dismissed")])
    st.hide("liv")
    st.state("zmouthc", active=True)
    st.put("liv2", start=list(ZAMBEZI_MOUTH), at=list(SHIRE_CONF), move="sail", via=L8[1:2])
    conj(st)

    st.step("shire", "The Shire and Lake Nyasa", "1858 to 1861",
        """The specialist officers made little headway from their base at Shupanga, quarrels multiplied and Baines was sent away. Members of the expedition went up the Shire River past the Murchison Cataracts and were the first to reach Lake Nyasa, which they explored in a small gig. In 1861 the Colonial Office sent the survey vessel Pioneer, which carried Bishop Charles MacKenzie's Universities' Mission up the Shire to found a mission. The route and dates of the lake journeys are not given in detail here.""",
        date=when(1858, 6, end=(1861, 12)), camera={"center": [35.0, -15.8], "zoom": 5.6},
        entities=P() + [ent("John Kirk", "Q1700717", role="physician and naturalist")])
    st.state("r5", active=True, line=chain(L8))
    st.state("murchisonc", active=True)
    st.put("liv2", at=list(NYASA_S), move="explore", via=L8[2:-1])
    conj(st)

    st.step("mary", "Mary Livingstone dies", "27 April 1862",
        """The steamer Lady Nyasa, designed for the lake, arrived in sections in 1862 with a mission party that included Mary Livingstone. Bishop MacKenzie had already died of malaria, and on 27 April 1862 Mary too died of the fever at Shupanga. The loss came when Livingstone's standing with his own officers was low: John Kirk wrote that he thought his leader out of his mind and a most unsafe leader after the Ruvuma River trip that followed.""",
        date=when(1862, 4), camera={"center": [35.4, -17.2], "zoom": 6.2},
        entities=P() + [ent("Mary Moffat Livingstone", "Q6718112", role="died of malaria")])
    st.state("shupangac", active=True)
    st.put("liv2", at=list(SHUPANGA), move="sail", via=[(35.0, -16.0), SHIRE_CONF])
    conj(st)

    st.step("recall", "Devastation on the Shire and the recall", "1862 to 1864",
        """Livingstone took the Pioneer up the coast to investigate the Ruvuma River, then returned to Shupanga. In January 1863 he went up the Shire towing Lady Nyasa, past country emptied by Mariano's Chikunda slave-hunts, where corpses fouled the paddle wheels. At the Murchison Cataracts in April they dismantled the steamer to carry it past by road. In 1864 the government ordered the expedition recalled, and the press called it a failure, though Kirk, Meller and Thornton sent home large natural-history collections.""",
        date=when(1862, 5, end=(1864, 12)), camera={"center": [36.0, -16.5], "zoom": 5.2},
        entities=P())
    st.state("r5", line=chain(L8, list(reversed(L8))[:3]))
    st.put("liv2", at=list(ZAMBEZI_MOUTH), move="sail", via=[MURCHISON, SHIRE_CONF, (35.9, -17.9)])
    conj(st)

    st.step("nile", "Zanzibar to Lake Malawi", "January to August 1866",
        """In January 1866 Livingstone came back to Africa, this time landing at Zanzibar to seek the source of the Nile, which he believed lay farther south than Burton, Speke and Baker had thought. His party included freed slaves, Comoros Islanders, twelve sepoys and Chuma and Susi. He set out from the mouth of the Ruvuma; helpers deserted, the Comorians returned to Zanzibar and falsely reported him dead, and he reached Lake Malawi on 6 August with most supplies, including all his medicines, stolen.""",
        date=when(1866, 1, end=(1866, 8)), camera={"center": [37.5, -9.5], "zoom": 5.0},
        entities=P() + [ent("Zanzibar", "Q1774", role="starting point")])
    st.hide("liv2")
    st.state("r6", active=True, line=chain(L9))
    st.state("zanzibarc", active=True)
    st.put("liv3", start=list(ZANZIBAR), at=list(MALAWI), move="explore", via=L9[1:-1])
    conj(st)

    st.step("mweru", "Mweru and Bangweulu", "1867 to 1869",
        """Ill and travelling with slave traders because he had no other company, Livingstone went toward Lake Tanganyika and arrived at Lake Mweru on 8 November 1867. He then went south and became the first European to see Lake Bangweulu. Finding the Lualaba River, he guessed it might be the upper Nile, though he later saw it ran toward the Congo. In 1869 he fell gravely ill in the forest and was saved by Arab traders, who carried him to an outpost.""",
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
        """Henry Morton Stanley, sent by the New York Herald, found Livingstone at Ujiji on 10 November 1871. The famous greeting, Dr Livingstone, I presume, may have been invented: Stanley later tore out the diary pages and Livingstone's own account does not give the words. Livingstone had lost contact with the outside world for six years, and only one of his 44 dispatches reached Zanzibar. Despite Stanley's urging he refused to leave Africa until his work was done.""",
        date=when(1871, 11), camera={"center": [30.0, -5.5], "zoom": 6.4},
        entities=P() + [ent("Henry Morton Stanley", "Q171421", role="journalist who found him")])
    st.state("stanleyc", active=True)
    st.put("stanley", start=list(BAGAMOYO), at=list(UJIJI), move="march", via=[(35.5, -5.9), (32.5, -5.2)])
    conj(st)

    st.step("death", "Back to Bangweulu: the last journey", "1872 to 1 May 1873",
        """Confused and weakened, Livingstone explored the Lualaba without finding a link to the Nile, then returned toward Lake Bangweulu and its swamps to look for rivers flowing north. He died on 1 May 1873 at Chief Chitambo's village at Chipundu, southeast of the lake, of malaria and dysentery. The memorial gives 4 May, the date his attendants carved on the tree, but most sources take 1 May, the date of his last journal entry. Chuma and Susi buried his heart under a tree there.""",
        date=when(1872, 1, end=(1873, 5)), camera={"center": [30.5, -9.5], "zoom": 5.0},
        entities=P())
    st.hide("stanley")
    st.state("r7", line=chain(L11, L12))
    st.state("chitamboc", active=True, state="peak")
    st.put("liv3", at=list(CHITAMBO), move="explore", via=L12[1:-1])
    conj(st)

    st.step("bagamoyo", "The body carried to the coast", "1873",
        """Chuma and Susi led the expedition that carried his body, his last journal and his belongings to the coast, a journey of more than 1,600 km that took 63 days to reach Bagamoyo. On the way they met Verney Lovett Cameron's expedition, which went on to Ujiji and in February 1874 sent Livingstone's papers to England. Seventy-nine followers completed the march, were paid their wages, and the remains went by ship to Britain, to lie in Westminster Abbey.""",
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
        city("zanzibarc", ZANZIBAR, "Zanzibar", name="Zanzibar", qid="Q1774", kind="port"),
        city("mweruc", MWERU, "Lake Mweru", name="Lake Mweru", kind="site"),
        city("bangweuluc", BANGWEULU, "Lake Bangweulu", name="Lake Bangweulu", kind="site"),
        city("nyangwec", NYANGWE, "Nyangwe", name="Nyangwe", kind="town"),
        city("ujijic", UJIJI, "Ujiji", name="Ujiji", qid="Q526169", kind="town"),
        city("stanleyc", UJIJI, "Meeting with Stanley", name="Meeting with Stanley", kind="site"),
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
        intro="""David Livingstone, a Scottish doctor and missionary, reached the Cape in 1841 and spent thirty-two years in southern and central Africa. This story follows him from the Kuruman mission across the Kalahari to Lake Ngami, through the heart of the continent to Luanda and Quelimane, down the Zambezi and Shire on the government expedition, and finally to Lake Malawi, Mweru, Bangweulu, Nyangwe and Ujiji in the search for the Nile. He died near Lake Bangweulu in 1873. His African companions carried his body to the coast. Many of the peoples and traders he met already knew these routes.""",
        outcome="Livingstone filled blank areas of the map and made the slave trade a public cause, but never found the Nile source; his companions carried his body to Bagamoyo.",
        uncertainty="""Every route line is a reconstruction through named places, not a surveyed track. Mabotsa, Shupanga, the Zambezi mouth, the Murchison Cataracts, the Tanganyika waypoint and Chitambo are approximate points. The sources used give no month for Victoria Falls or Quelimane, so the 1855-56 step is dated by year. The dates of the Nyasa lake journeys are not given here. Sources differ on the date of death (1 or 4 May 1873) and on the Stanley greeting. Britain-Africa sea legs are omitted.""",
        legend=[{"swatch": "#b45309", "label": "Livingstone's journeys (reconstructed)", "style": "line"}],
        sources=[{"title": "David Livingstone - Wikipedia", "url": "https://en.wikipedia.org/wiki/David_Livingstone", "kind": "web"}],
        sides=[{"id": "l", "name": "Livingstone's parties", "color": "#b45309"}],
        units=[{"id": "liv", "side": "l", "kind": "expedition", "label": "Livingstone"},
               {"id": "liv2", "side": "l", "kind": "expedition", "label": "Zambezi expedition"},
               {"id": "liv3", "side": "l", "kind": "expedition", "label": "Livingstone and companions"},
               {"id": "stanley", "side": "l", "kind": "expedition", "label": "Stanley"},
               {"id": "remains", "side": "l", "kind": "caravan", "label": "Chuma and Susi with his body"}],
        features=features,
    )
