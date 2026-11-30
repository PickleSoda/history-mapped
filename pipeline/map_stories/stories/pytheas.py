"""Pytheas of Massalia's voyage to Britain, Thule and the Baltic, about 325-320 BC - map story builder (schema 3, exploration).
Sources: the Wikipedia article on Pytheas, read through `brief` and `research` (Strabo, Pliny, Polybius, Diodorus as relayed there).
Anchors: Marseille, Cadiz, Cape St Vincent, Ushant, Land's End, Dover, Duncansby Head, Heligoland from their own points.
Reconstructed (all conjectural): every sea leg, the circuit of Britain, Berrice, Thule, Abalus, the Baltic limit and the return to the Don."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

MARSEILLE = (5.376, 43.297)
GADES = (-6.298, 36.535)
SAGRES = (-8.997, 37.023)
USHANT = (-5.091, 48.459)
LANDS_END = (-5.715, 50.066)
DOVER = (1.313, 51.125)
DUNCANSBY = (-3.025, 58.644)
LEWIS = (-6.7, 58.2)
THULE = (8.6, 63.4)
HELIGOLAND = (7.885, 54.18)
VISTULA = (18.95, 54.36)
DON = (39.2, 47.1)

LEG1 = [MARSEILLE, (4.5, 42.9), (3.5, 42.1), (2.6, 41.2), (1.3, 40.5), (0.4, 39.5), (0.6, 38.6), (-0.3, 37.8), (-1.5, 37.1),
        (-2.2, 36.4), (-5.6, 35.95), (-6.15, 36.15), GADES, SAGRES]
LEG2 = [SAGRES, (-9.7, 38.7), (-9.8, 42.9), (-3.5, 46.5), (-5.6, 48.4), USHANT]
LEG3 = [USHANT, (-5.9, 49.9), LANDS_END, (-3.0, 49.9), (0.5, 50.4), (1.6, 51.0), DOVER]
LEG4 = [DOVER, (2.4, 52.6), (1.8, 54.6), (-1.0, 56.8), (-1.5, 58.2), DUNCANSBY]
LEG5 = [DUNCANSBY, (-4.6, 58.9), LEWIS]
LEG6 = [LEWIS, (-4.0, 60.4), (1.0, 62.2), (5.0, 63.3), (8.2, 63.75), THULE]
LEG7 = [THULE, (8.2, 63.75), (6.0, 63.0), (4.5, 62.0), (4.3, 60.5), (4.0, 57.5), (5.5, 55.2), HELIGOLAND]
LEG8 = [HELIGOLAND, (8.0, 55.6), (8.1, 57.4), (10.9, 57.9), (11.5, 57.3), (11.3, 56.4), (10.85, 55.95), (10.75, 55.75),
        (10.92, 55.45), (10.95, 55.15), (10.93, 54.88), (10.9, 54.7), (11.4, 54.57), (12.2, 54.5), (13.0, 54.9), (14.8, 54.75),
        (16.5, 55.0), (18.3, 55.0), (19.0, 54.7), VISTULA]
BACK = [*reversed(LEG8[1:]), (5.5, 55.2),
        (2.4, 52.6), (1.6, 51.0), (-3.0, 49.9), (-5.9, 49.9), (-5.6, 48.4), (-3.5, 46.5), (-9.8, 42.9), (-9.7, 38.7), SAGRES, GADES]
LEG9 = [GADES, (-6.15, 36.15), (-5.6, 35.95), (1.0, 36.8), (6.0, 37.6), (10.0, 37.6), (12.5, 36.9), (15.5, 36.0), (18.5, 37.0),
        (22.5, 36.2), (23.0, 36.05), (23.5, 36.35), (25.0, 37.5), (25.6, 39.1), (25.9, 39.85), (26.2, 40.0), (26.67, 40.38),
        (27.0, 40.55), (28.0, 40.85), (28.85, 40.9), (28.98, 40.98), (29.05, 41.15), (31.0, 43.2), (33.0, 44.2), (34.5, 44.3),
        (36.0, 44.85), (36.57, 45.1), (36.5, 45.3), (36.6, 45.45), (37.6, 46.8), (38.3, 47.0), DON]

MASSALIA = ("Massalia", "Q2566850")


def build() -> dict:
    st = Story()
    st.step("massalia", "A Greek port on the Gulf of Lion", "about 325 BC", """Pytheas came from Massalia, the Greek colony founded about 600 BC where Marseille stands. The sources do not say when exactly he sailed: the voyage is placed in the 320s BC because Aristotle seems unaware of it while his pupil Dicaearchus already doubted it. Nor do they say where he started. The Carthaginians had closed the Strait of Gibraltar to ships of other nations, and some historians thought he slipped through at night or during a lapse in the blockade. Another view holds that the Massaliotes were then on good terms with Carthage, and no source on the voyage records any conflict between them, so a plain passage by sea is followed here.""",
            date=when(-325), camera={"center": [3.0, 42.0], "zoom": 4.6},
            entities=[ent(*MASSALIA, role="home city", show=True), ent("Pytheas", "Q189971", role="navigator and astronomer")])
    st.state("massalia", active=True)
    st.put("ship", start=list(MARSEILLE), at=list(MARSEILLE))

    st.step("gibraltar", "Through the Pillars to the Atlantic", "about 325 BC", """The first stage is known only through statements of Eratosthenes that Strabo called false because they came from Pytheas. Pytheas apparently said that the tides ended at the sacred promontory, Sagres, and the passage from there to Gades was given as five days' sail; Strabo complained about that distance and about where he placed Tartessos. Mention of these places indicates that he passed the strait and sailed north along the coast of Portugal. The track along Spain's south-east coast is the ordinary Mediterranean sailing route, inferred and not described.""",
            date=when(-325), camera={"center": [-3.0, 38.5], "zoom": 4.6},
            entities=[ent("Cádiz", "Q15682", role="Gades, passed on the way"), ent(*MASSALIA, show=True)])
    st.state("route", active=True, line=chain(LEG1))
    st.state("gades", active=True)
    st.put("ship", at=list(SAGRES), move="sail", via=LEG1[1:-1])
    conj(st)

    st.step("biscay", "Up the Atlantic coast to Brittany", "about 325 BC", """North of Sagres the account thins out. Figures handed down from him by Hipparchus and Strabo place Celtica, where he probably first made land, around the mouth of the Loire, a trading place for British tin. He may have crossed the Bay of Biscay from the coast of Spain or followed the shore. A statement of Eratosthenes that Strabo attributes to him calls the north of Iberia an easier passage to Celtica than the Ocean, so he seems to have known of both ways, without saying which he took. Some historians, mostly of the late nineteenth century, thought he must have gone overland to the mouth of the Loire or the Garonne. The legs past Finisterre and across the Bay of Biscay to Ushant are the obvious sea road rather than anything quoted.""",
            date=when(-325), camera={"center": [-6.0, 44.0], "zoom": 4.6})
    st.state("route", line=chain(LEG1, LEG2))
    st.state("ushant", active=True)
    st.put("ship", at=list(USHANT), move="sail", via=LEG2[1:-1])
    conj(st)

    st.step("belerion", "Belerion and the tin trade", "about 325 BC", """Pytheas is the first Mediterranean traveller on record to reach Britain. Diodorus, whose account of Britain is taken to be Pytheas's by way of Timaeus, names the promontory of Belerion, which can only be Cornwall, since it is one corner of his triangle round the island. The people there were especially hospitable to strangers through their dealings with foreign merchants. They mined and smelted tin, carried it by wagon at low tide to the island of Ictis, and sold it there to merchants who took it on horses, in thirty days, to the Rhône.""",
            date=when(-325), camera={"center": [-4.0, 49.8], "zoom": 5.4},
            entities=[ent("Cornwall", "Q23148", role="Belerion, the tin country")])
    st.state("route", line=chain(LEG1, LEG2, [USHANT, LANDS_END]))
    st.state("belerion", active=True)
    st.put("ship", at=list(LANDS_END), move="sail", via=[(-5.9, 49.9)])
    conj(st)

    st.step("kantion", "Kantion and the Channel", "about 325 BC", """From Belerion the ship is imagined running east along the south coast to Kantion, the Kent corner of the island; Diodorus puts the two promontories four days' sail apart. Kantion, Belerion and Orkas are the three corners that, in Diodorus's account drawn from Pytheas, made Britain a triangle. The first known written form of the name Britain, a Greek rendering of a P-Celtic word, is believed to come from his account, and Strabo says he called the island Prettanike. How closely he followed the shore, and whether he landed often, the sources do not say.""",
            date=when(-325), camera={"center": [-1.0, 50.8], "zoom": 5.4},
            entities=[ent("Kent", "Q23298", role="Kantion, the south-eastern corner")])
    st.state("route", line=chain(LEG1, LEG2, LEG3))
    st.state("kantion", active=True)
    st.put("ship", at=list(DOVER), move="sail", via=LEG3[3:-1])
    conj(st)

    st.step("orkas", "Up the east coast to Orkas", "about 325 BC", """Strabo says Pytheas claimed to have travelled over all of Britain that could be reached, and gave a perimeter of over 40,000 stadia. Strabo thought that absurd, and Nansen explained it as Timaeus turning days of sailing into stadia at a flat rate. The third corner, Orkas, is presumed to be the main island of Orkney, though it is also taken for the northern tip of Britain, and the name Orcas is the source of the name Orkney. The track up the North Sea coast is a reconstruction, as is any idea that he went round the whole island; Strabo's figures for Celtica and Ireland have also been read as taking him from Cornwall up the Irish Sea to Orkney.""",
            date=when(-325), camera={"center": [-1.0, 55.5], "zoom": 4.6},
            entities=[ent("Orkney Islands", "Q100166", role="Orkas, the northern corner, presumed its main island")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4))
    st.state("orkas", active=True)
    st.put("ship", at=list(DUNCANSBY), move="sail", via=LEG4[1:-1])
    conj(st)

    st.step("berrice", "Berrice, the departure for Thule", "about 325 BC", """Pliny gives the starting point of the crossing to Thule as Berrice, "the largest of all" the islands, which may be Lewis in the Outer Hebrides; one manuscript reads Nerigon instead. If Berrice lay in the Outer Hebrides, the crossing would have brought Pytheas to the coast of Møre og Romsdal or Trøndelag in Norway. On that route he probably never sailed right round Britain, but came back along the coast of Germany, which would account for his somewhat larger perimeter.""",
            date=when(-325), camera={"center": [-4.0, 58.5], "zoom": 5.4})
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5))
    st.state("berrice", active=True)
    st.put("ship", at=list(LEWIS), move="sail", via=[LEG5[1]])
    conj(st)

    st.step("thule", "Six days north to Thule", "about 325 BC", """Thule was described as an island six days' sail north of Britain, near the frozen sea. Pliny says it had no nights at midsummer; Geminus quotes Pytheas that in these parts the nights were very short, two hours in some places and three in others, and that the local people showed him where the sun went to rest. A distance Strabo takes from Eratosthenes gives a latitude of 64.8 or 64.9 degrees, that of Trondheim, where Pytheas may have reached land. Strabo doubted the whole account, noting that no other author mentioned Thule. Iceland, Shetland, the Faroes, Norway and Greenland have all been proposed, and its location is still open.""",
            date=when(-325), camera={"center": [2.0, 61.5], "zoom": 4.4},
            entities=[ent("Pytheas", "Q189971", role="first to report the midnight sun")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5, LEG6))
    st.state("thule-site", active=True)
    st.state("thule-area", active=True)
    st.put("ship", at=list(THULE), move="sail", via=LEG6[1:-1])
    conj(st)

    st.step("ice", "The frozen sea", "about 325 BC", """One day beyond Thule, Pliny says, lay the congealed or Cronian Sea. Strabo preserves Pytheas's picture of a place where earth, water and air seemed mixed like a sea-lung, neither walkable nor navigable. This is read as drift ice, the floating circles now called pancake ice, where sea, slush and ice mix in fog at the edge of the pack; Bowditch's American Practical Navigator opens its chapter on ice navigation with Pytheas. The ice would have stopped him going farther north and was for him the limit of the world, so the northward leg ends here and he turns south again.""",
            date=when(-325), camera={"center": [6.0, 62.0], "zoom": 4.6})
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5, LEG6))

    st.step("amber", "Abalus, the amber island", "about 325 BC", """Pliny, citing Pytheas, mentions an estuary of the Ocean called Metuonis, home of the Guiones, and a day's sail from it the island of Abalus, to which currents carried amber in spring. The people burned it as fuel and sold it to the neighbouring Teutones; Timaeus, who believed the story, called the island Basilia. The estuary is most often placed on the Baltic coast, though it has also been argued that Pliny meant the North Sea coast west of Denmark. The sea road south from Norway is reconstructed, since his return from Thule is not described.""",
            date=when(-325), camera={"center": [6.5, 57.5], "zoom": 5.0},
            entities=[ent("Germania", "Q62646", role="coast of the Guiones and Teutones")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5, LEG6, LEG7))
    st.state("abalus", active=True)
    st.state("amber-area", active=True)
    st.put("ship", at=list(HELIGOLAND), move="sail", via=LEG7[1:-1])
    conj(st)

    st.step("baltic", "Into the Baltic as far as the Vistula", "about 325 BC", """Strabo says Pytheas described the land beyond the Rhine as far as Scythia, which Strabo called false. Since geographers of the late Roman Republic and early Roman Empire, such as Ptolemy, began Scythia at the mouth of the Vistula, the account implies the Germanic Baltic coast, and the periplus form suggests he reached the river mouth. He went on no farther and missed the ancestors of the Balts to the east. Whether he went there in person is not certain, though he claimed to have explored the whole north himself. The route round Jutland is the assumed one.""",
            date=when(-325), camera={"center": [12.5, 56.0], "zoom": 5.0},
            entities=[ent("Scythia", "Q845909", role="the limit of his account", show=False)])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5, LEG6, LEG7, LEG8))
    st.state("vistula", active=True)
    st.put("ship", at=list(VISTULA), move="sail", via=LEG8[1:-1])
    conj(st)

    st.step("return", "Back round Europe to the Don", "320s BC", """Polybius says that on his return Pytheas traversed the whole coast of Europe from Gades to the Tanais. Some authors treat that as a second voyage, since he would hardly have passed Massalia without stopping. Taken as one voyage, he turned back at the border of Scythia and went round Europe counter-clockwise: out of the Baltic, down the Atlantic coast to Gades, then east through the Mediterranean to the southern side of Scythia on the Black Sea and the Don. In even more speculative readings he went north again and the Tanais was a northern river such as the Elbe, so the final leg is the most doubtful of all.""",
            date=when(-320), camera={"center": [15.0, 44.0], "zoom": 3.3},
            entities=[ent(*MASSALIA, role="home port, perhaps passed", show=True)])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5, LEG6, LEG7, LEG8, BACK, LEG9))
    st.state("tanais", active=True)
    st.put("ship", at=list(DON), move="sail", via=BACK[1:] + LEG9[1:-1])
    conj(st)

    features = [
        city("massalia", MARSEILLE, "Massalia", name="Marseille", qid="Q23482", kind="port"),
        city("gades", GADES, "Gades", name="Cádiz", qid="Q15682", kind="port"),
        site("ushant", USHANT, "Ushant", "Ushant", None, conjectural=True),
        site("belerion", LANDS_END, "Belerion (Cornwall)", "Land's End", None, conjectural=True),
        site("kantion", DOVER, "Kantion (Kent)", "Kantion", "Q23298", conjectural=True),
        site("orkas", DUNCANSBY, "Orkas (northern tip reading)", "Orkas", None, conjectural=True),
        site("berrice", LEWIS, "Berrice", "Berrice", None, conjectural=True),
        site("thule-site", THULE, "Thule (disputed)", "Thule", None, conjectural=True),
        site("abalus", HELIGOLAND, "Abalus (North Sea reading)", "Abalus", None, conjectural=True),
        site("vistula", VISTULA, "Vistula mouth", "Vistula", None, conjectural=True),
        site("tanais", DON, "Tanais (Don?)", "Tanais", None, conjectural=True),
        march("route", "Pytheas's voyage (reconstructed)", sea_chain(LEG1), route_kind="voyage"),
        region("thule-area", "affected", "Candidate coast of Thule", hull((7.0, 62.9), (10.4, 63.5), (9.0, 64.4), km=30), side="g"),
        region("amber-area", "affected", "Amber coast (Baltic reading)", hull(VISTULA, (19.9, 54.6), km=40), side="g"),
    ]
    return st.doc(
        schema=3, slug="pytheas", kind="exploration",
        entity={"name": "Pytheas", "wikidata": "Q189971"},
        title="Pytheas of Massalia's voyage to Britain, Thule and the Baltic", date_label="about 325-320 BC", year=-325,
        period={"start": {"year": -325}, "end": {"year": -320}},
        camera={"center": [8.0, 50.0], "zoom": 3.4},
        intro="""Around 325 BC a Greek from Massalia, Pytheas, sailed out of the Mediterranean into the northern Ocean. His book On the Ocean is lost; what survives are quotations in Strabo, Pliny, Diodorus, Polybius and Geminus, often by writers who thought him a liar. They credit him with the first Greek account of Britain, with the first report of Thule, the midnight sun and drifting ice, and with a coast where amber was gathered, probably on the Baltic. He also measured latitudes and linked the tides with the Moon. This story follows the voyage as the later authors imply it. Nearly every leg is reconstructed, and the dating rests on the silence of Aristotle and the doubts of his pupil Dicaearchus.""",
        outcome="""Pytheas returned with the first account of the far north, but Strabo and others dismissed it as invention. Later geographers kept his measurements, and Thule stayed on the map for centuries.""",
        uncertainty="""The voyage's date, about 325 BC, is an inference from Aristotle's silence and Dicaearchus's doubts; Tozer put it about 330 BC. Every sea leg here is reconstructed, since only a few anchor places are quoted. The circuit of Britain is disputed and may have been partial, and the east-coast track is a guess: Strabo's figures have also been read as taking him up the Irish Sea. Orkas may be the main island of Orkney or the northern tip of Britain. Berrice (Lewis?), Thule (Norway near Trondheim, or Iceland, Shetland, the Faroes or Greenland), Abalus (off an estuary on the Baltic or the North Sea coast) and the end of the Baltic leg are conjectural. Whether the Don leg is part of one voyage, a second one, or refers to a northern river is unsettled. For the perimeter of Britain Strabo gives more than 40,000 stadia, Diodorus 42,500 and Pliny 4,875 Roman miles.""",
        legend=[{"swatch": "#1d4ed8", "label": "Voyage (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Candidate area", "style": "fill"}],
        sources=[{"title": "Pytheas - Wikipedia", "url": "https://en.wikipedia.org/wiki/Pytheas", "kind": "web"}],
        sides=[{"id": "g", "name": "Massalia", "color": "#1d4ed8", "polity": {"name": MASSALIA[0], "wikidata": MASSALIA[1]}}],
        units=[{"id": "ship", "side": "g", "kind": "expedition", "label": "Pytheas's ship"}],
        features=features,
    )
