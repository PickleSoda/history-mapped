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

LEG1 = [MARSEILLE, (3.0, 42.2), (-0.5, 38.8), (-2.2, 36.4), (-5.6, 35.95), GADES, SAGRES]
LEG2 = [SAGRES, (-9.7, 38.7), (-9.8, 42.9), (-3.5, 46.5), (-5.6, 48.4), USHANT]
LEG3 = [USHANT, (-5.9, 49.9), LANDS_END, (-3.0, 49.9), (0.5, 50.4), (1.6, 51.0), DOVER]
LEG4 = [DOVER, (2.4, 52.6), (1.8, 54.6), (-1.0, 56.8), (-1.5, 58.2), DUNCANSBY]
LEG5 = [DUNCANSBY, (-4.6, 58.9), LEWIS]
LEG6 = [LEWIS, (-4.0, 60.4), (1.0, 62.2), (5.0, 63.3), THULE]
LEG7 = [THULE, (5.0, 60.5), (4.0, 57.5), (5.5, 55.2), HELIGOLAND]
LEG8 = [HELIGOLAND, (8.0, 55.6), (8.1, 57.4), (10.9, 57.9), (11.6, 56.3), (11.2, 54.7), (13.0, 54.9), (16.5, 55.0), VISTULA]
BACK = [VISTULA, (16.5, 55.0), (13.0, 54.9), (11.2, 54.7), (11.6, 56.3), (10.9, 57.9), (8.1, 57.4), (8.0, 55.6), (5.5, 55.2),
        (2.4, 52.6), (1.6, 51.0), (-3.0, 49.9), (-5.9, 49.9), (-3.5, 46.5), (-9.8, 42.9), (-9.7, 38.7), SAGRES, GADES]
LEG9 = [GADES, (-5.6, 35.95), (1.0, 36.8), (6.0, 37.6), (10.0, 37.6), (12.5, 36.9), (15.5, 36.0), (18.5, 37.0),
        (22.5, 36.2), (25.0, 37.5), (25.8, 39.0), (26.2, 40.0), (28.0, 40.7), (29.05, 41.15), (31.0, 43.2),
        (33.0, 44.2), (36.5, 45.3), (38.0, 46.2), DON]

MASSALIA = ("Massalia", "Q2566850")


def build() -> dict:
    st = Story()
    st.step("massalia", "A Greek port on the Gulf of Lion", "about 325 BC", """Pytheas came from Massalia, the Greek colony founded about 600 BC where Marseille stands. The sources do not say when exactly he sailed: the voyage is placed in the 320s BC because Aristotle seems unaware of it while his pupil Dicaearchus already doubted it. Nor do they say where he started. Carthage held the Strait of Gibraltar, yet nothing records a quarrel between Carthage and Massalia in these years, so a plain passage by sea is the simplest reading, and the one followed here.""",
            date=when(-325), camera={"center": [3.0, 42.0], "zoom": 4.6},
            entities=[ent(*MASSALIA, role="home city", show=True), ent("Pytheas", "Q189971", role="navigator and astronomer")])
    st.state("massalia", active=True)
    st.put("ship", start=list(MARSEILLE), at=list(MARSEILLE))

    st.step("gibraltar", "Through the Pillars to the Atlantic", "about 325 BC", """The first stage is known only from what Strabo disliked in it. Pytheas said the tides ended at the sacred promontory, Sagres, and Strabo grumbled about his distances from there to Gades and his placing of Tartessos. Naming these places shows that he passed the strait and sailed up the coast of Portugal. The track along Spain's south-east coast is the ordinary Mediterranean sailing route, inferred and not described.""",
            date=when(-325), camera={"center": [-3.0, 38.5], "zoom": 4.6},
            entities=[ent("Cádiz", "Q15682", role="Gades, passed on the way"), ent(*MASSALIA, show=True)])
    st.state("route", active=True, line=chain(LEG1))
    st.state("gades", active=True)
    st.put("ship", at=list(SAGRES), move="sail", via=LEG1[1:-1])
    conj(st)

    st.step("biscay", "Up the Atlantic coast to Brittany", "about 325 BC", """North of Sagres the account thins out. Later writers place Pytheas on the coast of Celtic Gaul and name his tin country far to the north, but the legs past Finisterre and across the Bay of Biscay to Ushant are the obvious sea road rather than anything quoted. Some nineteenth-century scholars sent him overland to the Garonne or the Loire to avoid Carthaginian ships. The story keeps to the sea, since the sources give no hint of a land crossing.""",
            date=when(-325), camera={"center": [-6.0, 44.0], "zoom": 4.6})
    st.state("route", line=chain(LEG1, LEG2))
    st.state("ushant", active=True)
    st.put("ship", at=list(USHANT), move="sail", via=LEG2[1:-1])
    conj(st)

    st.step("belerion", "Belerion and the tin trade", "about 325 BC", """Pytheas is the first Mediterranean traveller on record to reach Britain. Diodorus, drawing on him through Timaeus, describes the Belerion promontory, usually taken as Cornwall, where the people were friendly to strangers and prepared tin that was carried to a tidal island and shipped on to Gaul. The identification of Belerion with Land's End is the standard one but not certain, and the island on which the tin was traded is only guessed at.""",
            date=when(-325), camera={"center": [-4.0, 49.8], "zoom": 5.4},
            entities=[ent("Cornwall", "Q23148", role="Belerion, the tin country")])
    st.state("route", line=chain(LEG1, LEG2, [USHANT, LANDS_END]))
    st.state("belerion", active=True)
    st.put("ship", at=list(LANDS_END), move="sail", via=[(-5.9, 49.9)])
    conj(st)

    st.step("kantion", "Kantion and the Channel", "about 325 BC", """From Belerion the ship is imagined running east along the south coast to Kantion, the Kent corner of the island. This is one of the three corners that, in the tradition from Pytheas, made Britain a triangle: Kantion, Belerion and Orkas. The Greeks first heard the island's name from him in a Greek rendering of a Celtic word, and he called its people the Pretanoi. How closely he followed the shore, and whether he landed often, the sources do not say.""",
            date=when(-324), camera={"center": [-1.0, 50.8], "zoom": 5.4},
            entities=[ent("Kent", "Q23298", role="Kantion, the south-eastern corner")])
    st.state("route", line=chain(LEG1, LEG2, LEG3))
    st.state("kantion", active=True)
    st.put("ship", at=list(DOVER), move="sail", via=LEG3[3:-1])
    conj(st)

    st.step("orkas", "Up the east coast to Orkas", "about 324 BC", """Strabo says Pytheas claimed to have travelled over all of Britain that could be reached, and gave a perimeter of over 40,000 stadia. Strabo thought that absurd, and Nansen explained it as Timaeus turning days of sailing into stadia at a flat rate. The third corner, Orkas, is generally placed at the north-eastern tip of Scotland near the Orkney Islands. The track up the North Sea coast is a reconstruction, as is any idea that he went round the whole island.""",
            date=when(-324), camera={"center": [-1.0, 55.5], "zoom": 4.6},
            entities=[ent("Orkney Islands", "Q100166", role="near Orkas, the northern corner")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4))
    st.state("orkas", active=True)
    st.put("ship", at=list(DUNCANSBY), move="sail", via=LEG4[1:-1])
    conj(st)

    st.step("berrice", "Berrice, the departure for Thule", "about 324 BC", """Pliny gives the starting point of the crossing to Thule as Berrice, the largest of all the islands, which modern readers often take for Lewis in the Outer Hebrides. If that is right, Pytheas passed the Pentland Firth and followed the north coast of Scotland westwards. Some scholars infer that he never completed a circuit of Britain, and that the stated perimeter was inflated by the return along the German coast. The position of Berrice is one of the less secure points of the whole voyage.""",
            date=when(-323), camera={"center": [-4.0, 58.5], "zoom": 5.4})
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5))
    st.state("berrice", active=True)
    st.put("ship", at=list(LEWIS), move="sail", via=[LEG5[1]])
    conj(st)

    st.step("thule", "Six days north to Thule", "about 323 BC", """Thule was described as an island six days north of Britain, close to a frozen sea. At midsummer the nights there were two or three hours long, and local people showed him where the sun went to rest. Latitudes handed down by Hipparchus and Strabo point to about 65 degrees north, which fits the coast of Norway near Trondheim. Strabo, who never mentioned another visitor, doubted the whole account. Where Pytheas truly landed, and whether Thule was an island or a coast, cannot be settled.""",
            date=when(-323), camera={"center": [2.0, 61.5], "zoom": 4.4},
            entities=[ent("Pytheas", "Q189971", role="first to report the midnight sun")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5, LEG6))
    st.state("thule-site", active=True)
    st.state("thule-area", active=True)
    st.put("ship", at=list(THULE), move="sail", via=LEG6[1:-1])
    conj(st)

    st.step("ice", "The frozen sea", "about 323 BC", """One day beyond Thule, Pliny says, lay the congealed or Cronian Sea. Strabo preserves Pytheas's picture of a place where earth, water and air seemed mixed like a sea-lung, neither walkable nor navigable. Modern readers see slush and pancake ice among fog at the edge of the pack, and it has long opened chapters on ice navigation. Pytheas treated this as the end of the habitable world, so this is where the northward leg stops and he turns south again.""",
            date=when(-322), camera={"center": [6.0, 62.0], "zoom": 4.6})
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5, LEG6))

    st.step("amber", "Heligoland and the amber island", "about 322 BC", """Pliny, citing Pytheas, mentions an estuary of the Ocean called Metuonis, home of the Guiones, and a day's sail from it the island of Abalus, where spring tides cast up amber that the people burned as fuel and sold to the Teutones. Abalus is often identified with Heligoland, though other readings exist and the sources do not fix it. The sea road from Norway to the German Bight is reconstructed, since his return from Thule is not described.""",
            date=when(-322), camera={"center": [6.5, 57.5], "zoom": 5.0},
            entities=[ent("Germania", "Q62646", role="coast of the Guiones and Teutones")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5, LEG6, LEG7))
    st.state("abalus", active=True)
    st.state("amber-area", active=True)
    st.put("ship", at=list(HELIGOLAND), move="sail", via=LEG7[1:-1])
    conj(st)

    st.step("baltic", "Into the Baltic as far as the Vistula", "about 321 BC", """Strabo says Pytheas described the land beyond the Rhine as far as Scythia, which Strabo called false. Since Scythia was taken to begin at the Vistula, the account implies the Germanic Baltic coast, and the periplus form suggests he reached the river mouth. He went on no farther and missed the ancestors of the Balts to the east. Whether he sailed there in person, or heard of it, is open. The route round Jutland is the assumed one.""",
            date=when(-321), camera={"center": [12.5, 56.0], "zoom": 5.0},
            entities=[ent("Scythia", "Q845909", role="the limit of his account", show=False)])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5, LEG6, LEG7, LEG8))
    st.state("vistula", active=True)
    st.put("ship", at=list(VISTULA), move="sail", via=LEG8[1:-1])
    conj(st)

    st.step("return", "Back round Europe to the Don", "about 320 BC", """Polybius says that on his return Pytheas traversed the whole coast of Europe from Gades to the Tanais. Some authors treat that as a second voyage, since he would hardly have passed Massalia without stopping. The story shows one long return: back out of the Baltic, down the Atlantic coast to Gades, then east through the Mediterranean and Black Sea to the Don. Another view takes the Tanais to be a northern river such as the Elbe, so the final leg is the most doubtful in the story.""",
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
        site("belerion", LANDS_END, "Belerion (Land's End)", "Land's End", None, conjectural=True),
        site("kantion", DOVER, "Kantion (Kent)", "Kantion", "Q23298", conjectural=True),
        site("orkas", DUNCANSBY, "Orkas", "Orkas", None, conjectural=True),
        site("berrice", LEWIS, "Berrice", "Berrice", None, conjectural=True),
        site("thule-site", THULE, "Thule (disputed)", "Thule", None, conjectural=True),
        site("abalus", HELIGOLAND, "Abalus (Heligoland?)", "Abalus", None, conjectural=True),
        site("vistula", VISTULA, "Vistula mouth", "Vistula", None, conjectural=True),
        site("tanais", DON, "Tanais (Don?)", "Tanais", None, conjectural=True),
        march("route", "Pytheas's voyage (reconstructed)", sea_chain(LEG1), route_kind="voyage"),
        region("thule-area", "affected", "Candidate coast of Thule", hull((7.0, 62.9), (10.4, 63.5), (9.0, 64.4), km=30), side="g"),
        region("amber-area", "affected", "Amber coast", hull(VISTULA, (19.9, 54.6), km=40), side="g"),
    ]
    return st.doc(
        schema=3, slug="pytheas", kind="exploration",
        entity={"name": "Pytheas", "wikidata": "Q189971"},
        title="Pytheas of Massalia's voyage to Britain, Thule and the Baltic", date_label="about 325-320 BC", year=-325,
        period={"start": {"year": -325}, "end": {"year": -320}},
        camera={"center": [8.0, 50.0], "zoom": 3.4},
        intro="""Around 325 BC a Greek from Massalia, Pytheas, sailed out of the Mediterranean into the northern Ocean. His book On the Ocean is lost; what survives are quotations in Strabo, Pliny, Diodorus, Polybius and Geminus, often by writers who thought him a liar. They credit him with the first Greek account of Britain, with the first report of Thule, the midnight sun and drifting ice, and with a coast where amber was gathered, probably on the Baltic. He also measured latitudes and linked the tides with the Moon. This story follows the voyage as the later authors imply it. Nearly every leg is reconstructed, and the dating rests on the silence of Aristotle and the doubts of his pupil Dicaearchus.""",
        outcome="""Pytheas returned with the first account of the far north, but Strabo and others dismissed it as invention. Later geographers kept his measurements, and Thule stayed on the map for centuries.""",
        uncertainty="""The voyage's date, about 325 BC, is an inference from Aristotle's silence and Dicaearchus's doubts. Every sea leg here is reconstructed, since only a few anchor places are quoted. The circuit of Britain is disputed and may have been partial. Berrice (Lewis?), Thule (the Norwegian coast near Trondheim, though not agreed), Abalus (Heligoland?) and the end of the Baltic leg are conjectural. Whether the Don leg is part of one voyage, a second one, or refers to a northern river is unsettled. Strabo's and Diodorus's distances disagree.""",
        legend=[{"swatch": "#1d4ed8", "label": "Voyage (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Candidate area", "style": "fill"}],
        sources=[{"title": "Pytheas - Wikipedia", "url": "https://en.wikipedia.org/wiki/Pytheas", "kind": "web"}],
        sides=[{"id": "g", "name": "Massalia", "color": "#1d4ed8", "polity": {"name": MASSALIA[0], "wikidata": MASSALIA[1]}}],
        units=[{"id": "ship", "side": "g", "kind": "expedition", "label": "Pytheas's ship"}],
        features=features,
    )
