"""Zhang Qian's journeys to the Western Regions, 138-113 BC — map story builder (schema 3, exploration).
Sources: Wikipedia "Zhang Qian" (missions, reports, Xiongnu campaign, final years), read through brief/research;
the Shiji passages it quotes; Emperor Wu, Wusun, Yuezhi, Li Guang and War of the Heavenly Horses for dates. Anchors: city points from P625 or OSM (Chang'an Q6501000, Dunhuang, Kashgar, Khotan, Balkh,
Wuwei, Samarkand, Fergana). Reconstructed: every route (the sources name only Lop Nor, the northern and southern
Tarim edges, Dayuan, the Yuezhi on the Oxus and the Wusun), the Xiongnu court, the Youbeiping rendezvous, the regions."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

CHANGAN = (108.858, 34.308)      # Chang'an (Q6501000) P625
WUWEI = (102.635, 37.928)        # Hexi corridor, OSM
DUNHUANG = (94.664, 40.141)      # P625
HAMI = (93.514, 42.817)
LOPNOR = (90.3, 40.4)            # conjectural point on the Lop Nor basin
TURPAN = (89.19, 42.95)
KUQA = (82.96, 41.72)
KASHGAR = (75.99, 39.467)
KHOTAN = (79.921, 37.111)
FERGANA = (71.79, 40.38)
SAMARKAND = (66.976, 39.655)
OXUS = (67.6, 37.5)
BACTRA = (66.898, 36.758)        # Balkh, P625 of Bactria
PAMIR = (73.5, 38.3)
XIONGNU = (106.0, 42.0)          # conjectural: where Zhang Qian was held
YOUBEIPING = (119.0, 41.5)       # conjectural
AMBUSH = (121.0, 43.8)           # conjectural
WUSUN = (78.3, 42.5)             # conjectural: the Wusun court (Chigu) lay in a side valley leading to Issyk Kul, site unknown
HAN = ("Han dynasty", "Q7209")
EMP = ("Emperor Wu of Han", "Q7225")

OUT1 = [CHANGAN, (104.5, 36.0), WUWEI, (104.0, 40.0), XIONGNU]
ESC = [XIONGNU, (100.0, 42.3), HAMI, LOPNOR, KUQA, KASHGAR, FERGANA]   # past Lop Nor, then the northern Tarim edge
TOYZ = [FERGANA, SAMARKAND, OXUS, BACTRA]
BACK = [BACTRA, PAMIR, KASHGAR, KHOTAN, LOPNOR, DUNHUANG]
CAPT2 = [DUNHUANG, (100.0, 41.5), XIONGNU]
HOME = [XIONGNU, (104.0, 39.5), WUWEI, (105.0, 36.0), CHANGAN]
WUS = [CHANGAN, WUWEI, DUNHUANG, HAMI, TURPAN, KUQA, WUSUN]


def build() -> dict:
    st = Story()
    st.step("depart", "An envoy sets out", "138 BC",
        """Emperor Wu wanted allies against the Xiongnu, who held the lands between China and the west. He sent Zhang Qian, a palace gentleman from near Hanzhong, to find the Yuezhi, a people the Xiongnu had driven from the Gansu region. With a party of ninety-nine and a Xiongnu guide, Ganfu, who had been captured in war, he left Chang'an and headed west into lands the Xiongnu controlled.""",
        date=when(-138), camera={"center": [100.0, 39.0], "zoom": 4.4},
        entities=[ent(*HAN, role="sent the embassy", show=True), ent(*EMP, role="commissioned the mission"),
                  ent("Yuezhi", "Q467985", role="intended allies")])
    st.state("route", active=True, line=chain(OUT1))
    st.state("changan", active=True)
    st.state("xiongnuland", active=True)
    st.put("zq", start=list(CHANGAN), at=list(WUWEI), move="explore", via=[OUT1[1]])
    conj(st)
    st.note(offset(CHANGAN, east=-300_000, north=-250_000), "About 100 men with the guide Ganfu", "event")

    st.step("captive", "Thirteen years among the Xiongnu", "138-126 BC",
        """The Xiongnu captured the party before it reached the Yuezhi and enslaved Zhang Qian for thirteen years. Ganfu was captured with him. In that time Zhang Qian married a Xiongnu wife, who bore him a son, and gained the trust of the Xiongnu leader.""",
        date=when(-138, end=(-126,)), camera={"center": [105.0, 41.0], "zoom": 5.2},
        entities=[ent(*HAN, role="envoy's state", show=True)])
    st.put("zq", at=list(XIONGNU), move="march", via=[(104.0, 40.0)])
    conj(st)
    st.state("captivity", active=True)

    st.step("escape", "Escape along the northern Tarim", "about 126 BC",
        """Zhang Qian, Ganfu, his wife and son at last escaped and turned west. They passed Lop Nor and followed the northern edge of the Tarim Basin, moving through small fortified oases in what is now Xinjiang. They then reached Dayuan in the Fergana region, where the king helped them on toward the Yuezhi.""",
        date=when(-126, end=(-125,)), camera={"center": [88.0, 41.5], "zoom": 4.2},
        entities=[ent("Dayuan", "Q1179260", role="Fergana kingdom that sped him on", show=True)])
    st.state("route", line=chain(OUT1, ESC))
    st.state("kashgar", active=True)
    st.state("fergana", active=True)
    st.state("dunhuang", active=True)
    st.put("zq", at=list(FERGANA), move="explore", via=ESC[1:-1])
    conj(st)
    st.note(offset(LOPNOR, east=-300_000, north=150_000), "Past Lop Nor and the northern Tarim", "label")

    st.step("yuezhi", "The Yuezhi on the Oxus", "about 126-125 BC",
        """The Yuezhi had settled north of the Oxus and ruled the Bactrians to their south. Zhang Qian found them living peacefully, too settled to want war with the Xiongnu. He stayed about a year among them and in Bactria, noting cities, trade and customs, and cloth from Sichuan on sale at Bactra. The alliance he was sent for did not come. What he recorded instead, preserved in the Shiji, gives a detailed picture of Central Asia at the time.""",
        date=when(-126, end=(-125,)), camera={"center": [70.0, 38.5], "zoom": 5.2},
        entities=[ent("Yuezhi", "Q467985", role="the people he sought", show=True),
                  ent("Bactria", "Q132646", role="visited as Daxia")])
    st.state("route", line=chain(OUT1, ESC, TOYZ))
    st.state("bactra", active=True)
    st.state("yuezhiland", active=True)
    st.put("zq", at=list(BACTRA), move="explore", via=TOYZ[1:-1])
    conj(st)

    st.step("return", "Home by the southern road", "about 125 BC",
        """Zhang Qian took a different way back, along the southern edge of the Tarim Basin. The Xiongnu captured him again, and again spared his life, because they valued his sense of duty and his composure in the face of death. Two years later the Xiongnu leader died, and in the chaos and infighting that followed Zhang Qian escaped.""",
        date=when(-125), camera={"center": [88.0, 39.0], "zoom": 4.2},
        entities=[ent(*HAN, role="envoy's state", show=True)])
    st.state("route", line=chain(OUT1, ESC, TOYZ, BACK, CAPT2))
    st.state("khotan", active=True)
    st.put("zq", at=list(XIONGNU), move="march", via=BACK[1:] + [CAPT2[1]])
    conj(st)

    st.step("arrive", "Back at Chang'an", "125 BC",
        """Zhang Qian reached the Han capital in 125 BC. Of the party of over a hundred, only he and Ganfu came back. The Shiji records the picture he gave the emperor: rich, settled states in Dayuan, Daxia and Anxi, militarily weak and eager for Han goods. Wu rewarded him with the post of palace counsellor. His news showed that advanced states lay to the west, with which China could profitably develop relations.""",
        date=when(-125), camera={"center": [105.0, 38.0], "zoom": 4.6},
        entities=[ent(*HAN, role="received the report", show=True), ent(*EMP, role="the emperor he informed"),
                  ent("Sima Qian", "Q9372", role="recorded the report in the Shiji")])
    st.state("route", line=chain(OUT1, ESC, TOYZ, BACK, CAPT2, HOME))
    st.put("zq", at=list(CHANGAN), move="march", via=HOME[1:-1])
    conj(st)

    st.step("reports", "What he reported", "125-122 BC",
        """Beyond what he saw, Zhang Qian passed on what he was told of Anxi, the Parthian realm, of Tiaozhi, the Seleucid lands in Mesopotamia, and of Shendu, India, on the Indus. He had noticed Indian products on his journey, and a road to India that the Xiongnu could not block was still to be found. His report said embassies could reach Shendu and Anxi more easily through the south-western kingdoms, and in 122 BC the emperor sent ambassadors to try to bring Yelang and Dian back into submission. Zhang Qian's own mission to open a route to India through Sichuan failed after many attempts.""",
        date=when(-125, end=(-122,)), camera={"center": [78.0, 36.0], "zoom": 3.3},
        entities=[ent("Parthian Empire", "Q1986139", role="Anxi, known by report", show=True),
                  ent("Seleucid Empire", "Q93180", role="Tiaozhi, known by report"),
                  ent("Sichuan", "Q19770", role="proposed route to India"),
                  ent(*EMP, role="sent ambassadors to the south-west, 122 BC")])
    st.note((52.0, 35.5), "Anxi: Parthia, reported", "label")
    st.note((70.0, 28.5), "Shendu: India, reported", "label")   # on the Indus (Sindhu)

    st.step("xiongnu121", "Lost on the Xiongnu front", "121 BC",
        """In 121 BC Zhang Qian, now Marquis of Bowang, took part in the campaign to drive the Xiongnu out of the Hexi corridor. With Li Guang he formed a diversion in the east, to draw the Xiongnu away from Huo Qubing's main advance in the west. Li Guang led 4,000 horse out of Youbeiping, and Zhang Qian a separate supply and reinforcing column meant to join him. Zhang Qian lost his way and missed the rendezvous. Li Guang's vanguard was surrounded by a Xiongnu force about ten times its size and nearly wiped out. The Han military court sentenced Zhang Qian to death; he escaped execution by paying a heavy ransom, which cost him his titles and reduced him to commoner status.""",
        date=when(-121), camera={"center": [119.0, 42.4], "zoom": 5.2},
        entities=[ent(*HAN, role="waging the Hexi campaign", show=True),
                  ent("Li Guang", "Q706443", role="led the 4,000 horse")])
    st.hide("zq")
    st.put("liguang", start=list(YOUBEIPING), at=list(AMBUSH), move="advance", via=[(120.0, 42.6)])
    # conjectural: the column is only said to belong to the eastern diversion; its start and end are not recorded
    st.put("zqcol", start=[116.8, 40.6], at=[118.0, 42.9], move="march", via=[(117.3, 41.8)])
    conj(st)
    st.state("youbeiping", active=True)
    st.note(offset(AMBUSH, east=100_000, north=150_000), "Li Guang surrounded, about 1 to 10", "clash")

    st.step("wusun", "Mission to the Wusun", "119 BC",
        """With the Xiongnu pushed back, the emperor sent Zhang Qian west again, on a third mission from 119 BC, to build ties with the Wusun, a semi-nomadic people who had settled the Ili valley. Under the agreement the Wusun would attack the Xiongnu together with the Han, and were offered a Han princess in marriage and the return of their old homeland in Gansu. Fearing the Xiongnu, the Wusun had second thoughts and suggested sending a delegation to the Han.""",
        date=when(-119, end=(-116,)), camera={"center": [95.0, 39.5], "zoom": 3.8},
        entities=[ent("Wusun", "Q854062", role="people he courted", show=True),
                  ent(*HAN, role="sent the embassy", show=True)])
    st.hide("liguang")
    st.hide("zqcol")
    st.state("route3", active=True, line=chain(WUS))
    st.state("wusunland", active=True)
    st.put("zq3", start=list(CHANGAN), at=list(WUSUN), move="explore", via=WUS[1:-1])
    conj(st)

    st.step("return115", "Return and death", "115-113 BC",
        """Zhang Qian came back in 115 BC. The Shiji says he was made grand messenger, one of the nine highest ministers, and died a year or so later. Accounts of the year differ: his death is given as about 114 BC, while Hulsewé and Loewe, following Shih Chih-mien, put it in 113 BC. His tomb lies near Chenggu, just east of Hanzhong; during repairs there in 1945 a clay mould inscribed Home of the Bowang (Marquis) was found.""",
        date=when(-115, end=(-113,)), camera={"center": [102.0, 38.5], "zoom": 4.0},
        entities=[ent(*HAN, role="home state", show=True), ent("Hanzhong", "Q515573", role="near his tomb")])
    st.put("zq3", at=list(CHANGAN), move="march", via=list(reversed(WUS[1:-1])))
    conj(st)
    st.state("tomb", active=True)

    st.step("legacy", "The road he opened", "after 115 BC",
        """After his reports the Han court sent many embassies a year, some of several hundred people, to the states he had described. Han envoys reached Parthia, and about 100 BC the Parthian ruler's own envoys came back with them to China. Zhang Qian had not found an ally against the Xiongnu, but his missions had opened trade routes across Central Asia, the routes later known as the Silk Road. Dayuan's refusal to give up its horses would bring two Han campaigns against it, in 104 and 102 BC.""",
        date=when(-113), camera={"center": [80.0, 38.5], "zoom": 3.3},
        entities=[ent("Silk Road", "Q36288", role="the network that grew from his road", show=True),
                  ent("Parthian Empire", "Q1986139", role="exchanged envoys", show=True),
                  ent("War of the Heavenly Horses", "Q7968690", role="Han war over Dayuan's horses")])
    st.state("route", line=chain(OUT1, ESC, TOYZ, BACK))
    st.state("silk", active=True)
    st.hide("zq3")
    st.state("hanreach", active=True)

    features = [
        city("changan", CHANGAN, "Chang'an", name="Chang'an", qid="Q6501000", kind="city"),
        city("dunhuang", DUNHUANG, "Dunhuang", name="Dunhuang", qid="Q319114", kind="city"),
        city("kashgar", KASHGAR, "Kashgar", name="Kashgar", kind="city"),
        city("khotan", KHOTAN, "Khotan", name="Khotan", kind="city"),
        city("fergana", FERGANA, "Fergana (Dayuan)", name="Fergana", kind="city"),
        city("bactra", BACTRA, "Bactra (Daxia)", name="Balkh", kind="city"),
        city("youbeiping", YOUBEIPING, "Youbeiping (Li Guang's start)", kind="site", conjectural=True),
        city("tomb", (107.02, 33.15), "Tomb near Chenggu", kind="site"),
        march("route", "Zhang Qian's first mission, 138-125 BC", chain(OUT1, ESC, TOYZ, BACK, CAPT2, HOME), route_kind="campaign"),
        march("route3", "Third mission to the Wusun, 119-115 BC", chain(WUS), route_kind="campaign"),
        march("silk", "Later Silk Road, in outline", chain([CHANGAN, WUWEI, DUNHUANG, HAMI, TURPAN, KUQA, KASHGAR, FERGANA, SAMARKAND, BACTRA]), route_kind="trade"),
        region("xiongnuland", "extent", "Xiongnu lands (approx.)", hull((100.0, 42.0), (112.0, 44.5), (102.0, 46.0), (96.0, 41.5), km=60), side="x"),
        region("captivity", "front", "Place of captivity (unknown)", hull(XIONGNU, (104.0, 41.0), (108.0, 43.0), km=40), side="x"),
        region("yuezhiland", "extent", "Yuezhi on the Oxus", hull(SAMARKAND, BACTRA, (69.5, 38.5), (68.0, 40.5), km=60), side="y"),
        region("wusunland", "extent", "Wusun, Ili valley to Issyk Kul (approx.)", hull(WUSUN, (81.5, 43.9), (84.0, 43.8), (80.0, 42.6), km=60), side="w"),
        region("hanreach", "influence", "Han reach west by 100 BC", hull(CHANGAN, WUWEI, DUNHUANG, KUQA, KASHGAR, FERGANA, km=60), side="h"),
    ]
    return st.doc(
        schema=3, slug="zhang-qian", kind="exploration",
        entity={"name": "Zhang Qian", "wikidata": "Q197276"},
        title="Zhang Qian's journeys to the West, 138-113 BC", date_label="138-113 BC", year=-138,
        period={"start": {"year": -138}, "end": {"year": -113}},
        camera={"center": [92.0, 39.0], "zoom": 3.4},
        intro="""In 138 BC Emperor Wu of Han sent a palace gentleman, Zhang Qian, to seek an alliance with the Yuezhi against the Xiongnu, who blocked China's way west. Zhang Qian was captured, spent thirteen years among the Xiongnu, escaped, crossed the Tarim Basin and reached Dayuan, the Yuezhi and Bactria. He came home in 125 BC; of the hundred-odd men who set out, only he and his guide Ganfu returned. He brought no alliance, but he brought detailed news of Central Asia, and the court sent embassies on his lead. A failed Xiongnu campaign in 121 BC, a mission to the Wusun from 119 BC, and his death in about 114 or 113 BC close the story. His routes are reconstructed from a few named stages.""",
        outcome="He won no alliance, but his reports opened Han diplomacy and trade across Central Asia, the start of the Silk Road.",
        uncertainty="""Every route is conjectural: only Lop Nor, the northern and southern edges of the Tarim Basin, Dayuan, the Yuezhi north of the Oxus and the Wusun are named, so the oasis stops follow the later road. The Xiongnu court, the captivity, the 121 BC column and rendezvous and the Wusun court are placed by inference. Accounts of Zhang Qian give 138 BC for the departure and 125 BC for the return; accounts of Emperor Wu, the Han dynasty and the war with Dayuan give 139 BC for the departure, and Emperor Wu's around 129 BC for the first escape and 126 BC for the return. The Yuezhi are said to have been visited in 126 BC. Thirteen years in Xiongnu hands, a year among the Yuezhi and two more years of captivity on the way back do not fit between 138 and 125 BC, so the dates of the escape, the Yuezhi stay and the second capture are approximate. Zhang Qian's own mission toward India via Sichuan is undated. Accounts of Li Guang put his stand with 4,000 horsemen against more than 40,000 Xiongnu in 120 BC, with over half his men killed before relief came on the third day. The mission to the Wusun is dated 119-115 BC in accounts of Zhang Qian; accounts of the Wusun have him sent to them in 125 BC and as ambassador in 115 BC. Accounts of Parthia have a Han delegation sent to Mithridates II in 121 BC; Parthian envoys came back with Han envoys around 100 BC. His death is given as about 114 BC, and as 113 BC by Hulsewé and Loewe, following Shih Chih-mien.""",
        legend=[{"swatch": "#b91c1c", "label": "Zhang Qian's routes (reconstructed)", "style": "line"},
                {"swatch": "#d97706", "label": "Peoples' lands (approximate)", "style": "fill"}],
        sources=[{"title": "Zhang Qian - Wikipedia", "url": "https://en.wikipedia.org/wiki/Zhang_Qian", "kind": "web"}],
        sides=[{"id": "h", "name": "Han dynasty", "color": "#b91c1c", "polity": {"name": HAN[0], "wikidata": HAN[1]}},
               {"id": "x", "name": "Xiongnu", "color": "#4b5563"},
               {"id": "y", "name": "Yuezhi", "color": "#d97706", "polity": {"name": "Yuezhi", "wikidata": "Q467985"}},
               {"id": "w", "name": "Wusun", "color": "#0f766e", "polity": {"name": "Wusun", "wikidata": "Q854062"}}],
        units=[{"id": "zq", "side": "h", "kind": "expedition", "label": "Zhang Qian and Ganfu"},
               {"id": "zq3", "side": "h", "kind": "expedition", "label": "Third embassy"},
               {"id": "liguang", "side": "h", "kind": "army", "label": "Li Guang, 4,000 horse"},
               {"id": "zqcol", "side": "h", "kind": "army", "label": "Zhang Qian's column"}],
        features=features,
    )
