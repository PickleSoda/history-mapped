"""Zhang Qian's journeys to the Western Regions, 138-113 BC — map story builder (schema 3, exploration).
Sources: Wikipedia "Zhang Qian" (missions, reports, Xiongnu campaign, final years), read through brief/research;
the Shiji passages it quotes. Anchors: city points from P625 or OSM (Chang'an, Dunhuang, Kashgar, Khotan, Balkh,
Wuwei, Samarkand, Fergana). Reconstructed: every route (the sources name only Lop Nor, the northern and southern
Tarim edges, Dayuan, the Yuezhi on the Oxus and the Wusun), the Xiongnu court, the Youbeiping rendezvous, the regions."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

CHANGAN = (108.942, 34.261)      # Xi'an P625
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
WUSUN = (81.5, 43.7)             # Ili valley, conjectural centre
HAN = ("Han dynasty", "Q7209")
EMP = ("Emperor Wu of Han", "Q7225")

OUT1 = [CHANGAN, (104.5, 36.0), WUWEI, (104.0, 40.0), XIONGNU]
ESC = [XIONGNU, (100.0, 42.3), HAMI, TURPAN, KUQA, KASHGAR, FERGANA]
TOYZ = [FERGANA, SAMARKAND, OXUS, BACTRA]
BACK = [BACTRA, PAMIR, KASHGAR, KHOTAN, LOPNOR, DUNHUANG]
CAPT2 = [DUNHUANG, (100.0, 41.5), XIONGNU]
HOME = [XIONGNU, (104.0, 39.5), WUWEI, (105.0, 36.0), CHANGAN]
WUS = [CHANGAN, WUWEI, DUNHUANG, HAMI, TURPAN, KUQA, WUSUN]


def build() -> dict:
    st = Story()
    st.step("depart", "An envoy sets out", "138 BC",
        """Emperor Wu wanted allies against the Xiongnu, who held the lands between China and the west. He sent Zhang Qian, a palace gentleman from near Hanzhong, to find the Yuezhi, a people the Xiongnu had driven from the Gansu region. With about ninety-nine companions and a Xiongnu guide, Ganfu, who had been captured in war, he left Chang'an and headed up the Hexi corridor, which lay under Xiongnu control.""",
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
        """The Xiongnu seized the party before it reached the Yuezhi and held Zhang Qian for thirteen years. He did not live as a prisoner in the narrow sense: he took a Xiongnu wife, who bore him a son, and gained the trust of the ruler. Ganfu stayed with him. Through all those years he is said to have kept the staff that marked him as the emperor's envoy. The location of his captivity is not known; the map places it on the steppe north of the Hexi corridor.""",
        date=when(-138, end=(-126,)), camera={"center": [105.0, 41.0], "zoom": 5.2},
        entities=[ent(*HAN, role="envoy's state", show=True)])
    st.put("zq", at=list(XIONGNU), move="march", via=[(104.0, 40.0)])
    conj(st)
    st.state("captivity", active=True)

    st.step("escape", "Escape along the northern Tarim", "about 126 BC",
        """Zhang Qian, Ganfu, his wife and son at last slipped away and turned west. The sources have them pass Lop Nor and follow the northern edge of the Tarim Basin, moving from one fortified oasis to the next through what is now Xinjiang. They then reached Dayuan in the Fergana valley, where the king helped them on toward the Yuezhi. The towns on the line here are the standard oases of the later northern Silk Road, not places the sources name.""",
        date=when(-126, end=(-125,)), camera={"center": [88.0, 41.5], "zoom": 4.2},
        entities=[ent("Dayuan", "Q1179260", role="Fergana kingdom that sped him on", show=True)])
    st.state("route", line=chain(OUT1, ESC))
    st.state("kashgar", active=True)
    st.state("fergana", active=True)
    st.state("dunhuang", active=True)
    st.put("zq", at=list(FERGANA), move="explore", via=ESC[1:-1])
    conj(st)
    st.note(offset(HAMI, east=-500_000, north=300_000), "Past Lop Nor and the northern Tarim", "label")

    st.step("yuezhi", "The Yuezhi on the Oxus", "about 126-125 BC",
        """The Yuezhi had settled north of the Oxus and ruled the Bactrians to their south. Zhang Qian found them comfortable on good land and unwilling to fight the Xiongnu again. He stayed about a year among them and in Bactria, noting cities, trade and customs, and cloth from Sichuan on sale at Bactra. The alliance he was sent for did not come. What he saw instead became the first Chinese account of the region.""",
        date=when(-126, end=(-125,)), camera={"center": [70.0, 38.5], "zoom": 5.2},
        entities=[ent("Yuezhi", "Q467985", role="the people he sought", show=True),
                  ent("Bactria", "Q132646", role="visited as Daxia")])
    st.state("route", line=chain(OUT1, ESC, TOYZ))
    st.state("bactra", active=True)
    st.state("yuezhiland", active=True)
    st.put("zq", at=list(BACTRA), move="explore", via=TOYZ[1:-1])
    conj(st)

    st.step("return", "Home by the southern road", "about 125 BC",
        """Zhang Qian chose a different way back, along the southern edge of the Tarim Basin by Khotan and the Lop Nor country, hoping to avoid the Xiongnu. It did not work. They caught him again and kept him, but spared his life. About two years later the Xiongnu ruler died and his court fell into infighting, and Zhang Qian and Ganfu escaped for good, bringing the Xiongnu wife with them.""",
        date=when(-125), camera={"center": [88.0, 39.0], "zoom": 4.2},
        entities=[ent(*HAN, role="envoy's state", show=True)])
    st.state("route", line=chain(OUT1, ESC, TOYZ, BACK, CAPT2))
    st.state("khotan", active=True)
    st.put("zq", at=list(XIONGNU), move="march", via=BACK[1:] + [CAPT2[1]])
    conj(st)

    st.step("arrive", "Back at Chang'an", "125 BC",
        """Zhang Qian reached the Han capital in 125 BC. Of the party of over a hundred, only he and Ganfu came back. The Shiji records the picture he gave the emperor: rich, settled states in Dayuan, Daxia and Anxi, militarily weak and eager for Han goods. Wu rewarded him with the post of palace counsellor. The report turned the Han court from defence against the Xiongnu toward the west.""",
        date=when(-125), camera={"center": [105.0, 38.0], "zoom": 4.6},
        entities=[ent(*HAN, role="received the report", show=True), ent(*EMP, role="the emperor he informed"),
                  ent("Sima Qian", "Q9372", role="recorded the report in the Shiji")])
    st.state("route", line=chain(OUT1, ESC, TOYZ, BACK, CAPT2, HOME))
    st.put("zq", at=list(CHANGAN), move="march", via=HOME[1:-1])
    conj(st)

    st.step("reports", "What he reported", "125-122 BC",
        """Beyond what he saw, Zhang Qian relayed what he heard of Anxi, the Parthian realm, of Tiaozhi on the Mesopotamian side, and of Shendu, India, where he had noticed goods that must have come by some road avoiding Xiongnu land. He thought that road might run through Sichuan. A second mission looked for it but failed after many attempts; the sources do not date it, so the map shows no move for it.""",
        date=when(-125, end=(-122,)), camera={"center": [78.0, 36.0], "zoom": 3.3},
        entities=[ent("Parthian Empire", "Q1986139", role="Anxi, known by report", show=True),
                  ent("Seleucid Empire", "Q93180", role="Tiaozhi, known by report"),
                  ent("Sichuan", "Q19770", role="proposed route to India")])
    st.note((52.0, 35.5), "Anxi: Parthia, reported", "label")
    st.note((77.0, 28.0), "Shendu: India, reported", "label")

    st.step("xiongnu121", "Lost on the Xiongnu front", "121 BC",
        """In 121 BC Zhang Qian, now Marquis of Bowang, joined the campaign to clear the Hexi corridor. He led a column meant to meet Li Guang's 4,000 horse, who marched out of Youbeiping in the east. Zhang Qian lost his way and missed the rendezvous. Li Guang's vanguard was surrounded by a far larger Xiongnu force and nearly wiped out. A Han court sentenced Zhang Qian to death. He paid a heavy ransom and was reduced to commoner status. The exact sites are reconstructed.""",
        date=when(-121), camera={"center": [112.0, 41.0], "zoom": 4.6},
        entities=[ent(*HAN, role="waging the Hexi campaign", show=True)])
    st.hide("zq")
    st.put("liguang", start=list(YOUBEIPING), at=list(AMBUSH), move="advance", via=[(120.0, 42.6)])
    st.put("zqcol", start=list(CHANGAN), at=[112.0, 40.0], move="march", via=[(110.5, 37.5)])
    conj(st)
    st.state("youbeiping", active=True)
    st.note(offset(AMBUSH, east=-200_000, north=250_000), "Li Guang surrounded, about 1 to 10", "clash")

    st.step("wusun", "Mission to the Wusun", "119 BC",
        """With the Xiongnu pushed back, the emperor sent Zhang Qian west again, from 119 BC, to win over the Wusun, a nomad people of the Ili valley. The party was far larger than the first and carried gifts. The route is traced here along the northern Tarim oases and the Tian Shan foothills. The Wusun did not agree to a full alliance, but they sent envoys back, and Zhang Qian's lieutenants went on to other states.""",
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
        """Zhang Qian came back in 115 BC. The Shiji says he was made grand messenger, one of the nine highest ministers, and died a year or so later. Accounts of the year differ, and the modern literature settles on 113 BC. His tomb is near Chenggu, close to Hanzhong, where a clay mould reading Home of the Bowang was found in 1945. Embassies kept to the roads he had sketched.""",
        date=when(-115, end=(-113,)), camera={"center": [102.0, 38.5], "zoom": 4.0},
        entities=[ent(*HAN, role="home state", show=True), ent("Hanzhong", "Q515573", role="near his tomb")])
    st.put("zq3", at=list(CHANGAN), move="march", via=list(reversed(WUS[1:-1])))
    conj(st)
    st.state("tomb", active=True)

    st.step("legacy", "The road he opened", "after 115 BC",
        """After his reports the Han court sent many embassies a year, some of several hundred people, to the states he had described. Han envoys reached Parthia, and about 100 BC the Parthian ruler's own envoys came back with them to China. Zhang Qian had not found an ally against the Xiongnu, but he had opened the first official channel across Central Asia, the route later called the Silk Road. Dayuan's horses would bring a Han war in 104 BC.""",
        date=when(-113), camera={"center": [80.0, 38.5], "zoom": 3.3},
        entities=[ent("Silk Road", "Q36288", role="the network that grew from his road", show=True),
                  ent("Parthian Empire", "Q1986139", role="exchanged envoys", show=True),
                  ent("War of the Heavenly Horses", "Q7968690", role="Han war over Dayuan's horses")])
    st.state("route", line=chain(OUT1, ESC, TOYZ, BACK))
    st.state("silk", active=True)
    st.hide("zq3")
    st.state("hanreach", active=True)

    features = [
        city("changan", CHANGAN, "Chang'an", name="Xi'an", qid="Q5826", kind="city"),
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
        region("wusunland", "extent", "Wusun in the Ili valley", hull(WUSUN, (84.0, 43.8), (79.0, 42.5), km=60), side="w"),
        region("hanreach", "influence", "Han reach west by 100 BC", hull(CHANGAN, WUWEI, DUNHUANG, KUQA, KASHGAR, FERGANA, km=60), side="h"),
    ]
    return st.doc(
        schema=3, slug="zhang-qian", kind="exploration",
        entity={"name": "Zhang Qian", "wikidata": "Q197276"},
        title="Zhang Qian's journeys to the West, 138-113 BC", date_label="138-113 BC", year=-138,
        period={"start": {"year": -138}, "end": {"year": -113}},
        camera={"center": [92.0, 39.0], "zoom": 3.4},
        intro="""In 138 BC Emperor Wu of Han sent a palace gentleman, Zhang Qian, to look for the Yuezhi, a nomad people thought ready to fight the Xiongnu who blocked China's way west. Zhang Qian was captured, spent thirteen years among the Xiongnu, escaped, crossed the Tarim Basin and reached Dayuan, the Yuezhi and Bactria. He came home in 125 BC with only one companion. He brought no alliance, but he brought the first Chinese report on Central Asia, and the court sent embassies on his lead. A failed Xiongnu campaign in 121 BC, a mission to the Wusun from 119 BC, and his death in 113 BC close the story. The routes here are reconstructions from a few named stages.""",
        outcome="No alliance was made, but his reports opened Han diplomacy and trade across Central Asia, the start of the Silk Road.",
        uncertainty="""Every route is conjectural: the sources name only Lop Nor, the northern and southern Tarim edges, Dayuan, the Yuezhi north of the Oxus and the Wusun, so oasis stops are the usual later road. The Xiongnu court, the captivity region, the 121 BC rendezvous and the Wusun centre are placed by inference. The dates of the escape and return are rounded; the second mission toward India via Sichuan is undated in the source and not drawn. Accounts of Zhang Qian's death vary, with 113 BC preferred over about 114.""",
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
