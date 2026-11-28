"""Assyria, c. 2025-609 BCE: from Ashur to Egypt, Babylon and Elam, and the fall of 612 (schema 3, expansion).
Sources: Wikipedia articles Assyria (Q41137) and Neo-Assyrian Empire (Q10914393), read through `brief` and `research`.
Anchors: city points from their own P625 (Ashur, Nimrud, Nineveh, Dur-Sharrukin, Harran, Babylon, Memphis, Thebes,
Susa, Carchemish, Kanesh, Erbil, Samaria, Jerusalem, Lachish, Damascus, Qarqar). Places without a Q-id (Arpad, Gaza,
Zagros staging point) use OSM or plain waypoints. Reconstructed: every march, caravan and sea route, the shaded reach
of the empire per stage, and the movements of the Median and Babylonian armies."""
from pipeline.map_stories.geo import merge_rings, offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

ASSUR = (43.2625, 35.45667)       # Q200200 P625
NIMRUD = (43.32889, 36.09806)     # Q237614 P625
NINEVEH = (43.15, 36.36667)       # Q5680 P625
SHARRUKIN = (43.22931, 36.50953)  # Q253208 P625
HARRAN = (39.025, 36.87083)       # Q199547 P625
ARBELA = (44.00944, 36.19111)     # Erbil Q132754 P625
BABYLON = (44.42111, 32.5425)     # Q5684 P625
KANESH = (35.63333, 38.85)        # Q538605 P625
CARCH = (38.015, 36.82972)        # Q283680 P625
ARPAD = (37.09648, 36.47261)      # Tell Rifaat, OSM
QARQAR = (36.33054, 35.74265)     # Q849474 P625
DAMASCUS = (36.29194, 33.51306)   # Q3766 P625
SIDON = (35.37532, 33.56423)      # OSM
SAMARIA = (35.195, 32.27611)      # Q1757438 P625
JERUSALEM = (35.23416, 31.77668)  # Q1218 P625
LACHISH = (34.84917, 31.56528)    # Q1160074 P625
GAZA = (34.47, 31.5)              # plain waypoint on the coastal road
MEMPHIS = (31.25092, 29.84467)    # Q5715 P625
THEBES = (32.61028, 25.72056)     # Q101583 P625
SUSA = (48.25611, 32.18944)       # Q180773 P625
LARNACA = (33.62362, 34.92361)    # OSM, near the Sargon stele findspot
ARRAPHA = (44.39, 35.47)          # Kirkuk, approximate
ZAGROS = (47.0, 34.3)             # conjectural staging point of the Medes
URUK = (45.63848, 31.32318)       # OSM

TRADE = [ASSUR, (42.0, 36.2), (40.0, 37.0), (37.5, 37.9), KANESH]
S_MID = [ASSUR, (44.0, 34.3), BABYLON]
W1 = [NIMRUD, (40.5, 36.4), CARCH, ARPAD, (36.3, 35.0), SIDON]
W2 = [NIMRUD, (40.5, 36.4), CARCH, ARPAD, DAMASCUS, GAZA]
W3 = [NIMRUD, (40.5, 36.4), CARCH, ARPAD, DAMASCUS, SAMARIA]
EG1 = [GAZA, (34.3, 30.7), (33.75, 29.95), (32.6, 30.05), MEMPHIS]  # across central Sinai by Nakhl
EG2 = [MEMPHIS, (30.8, 28.1), (31.2, 27.2), (31.9, 26.2), THEBES]
S_BAB = [NINEVEH, ASSUR, (44.0, 34.3), BABYLON]
S_BAB_K = [NIMRUD, ASSUR, (44.0, 34.3), BABYLON]   # from Nimrud, the capital until 706
S_ELAM = [BABYLON, (45.23, 32.13), (47.0, 32.5), SUSA]
GULF = [NINEVEH, (44.4, 32.5), (45.6, 31.4), (47.6, 30.4), (48.8, 29.8), (49.45, 30.12)]  # to the Elamite shore
NILE = merge_rings(*(hull(a, b, km=25) for a, b in zip(EG2, EG2[1:])))  # a band along the river, not a straight hull
F_BAB = [BABYLON, (44.0, 34.3), ASSUR]
F_MED = [ZAGROS, (45.5, 34.9), ARRAPHA, ASSUR]
F_END = [ASSUR, NIMRUD, NINEVEH]
F_HAR = [NINEVEH, (41.0, 36.6), HARRAN]

A = ("Assyria", "Q41137")
NA = ("Neo-Assyrian Empire", "Q10914393")


def build() -> dict:
    st = Story()

    st.step("ashur", "A city-state on the Tigris", "c. 2025 BCE", """Assur lay on the west bank of the Tigris in
        northern Mesopotamia and had long been ruled from elsewhere, by Kish, by Akkad and finally by the Third Dynasty
        of Ur. When Ur collapsed, about 2025 BCE, the city became independent under Puzur-Ashur I. It was small, with
        fewer than ten thousand people, and no army or other military body is known from this time. Its later empire was not
        yet imaginable, yet the city-state that won its freedom here is the root of the kingdom this story follows for
        the next fourteen centuries, through several changes of dynasty.""",
            date=when(-2025), camera={"center": [41.5, 36.5], "zoom": 5.0},
            entities=[ent(*A, role="the city-state of Assur", show=True),
                      ent("Puzur-Ashur I", "Q2493427", role="first independent king"),
                      ent("Assur", "Q200200", role="the first capital")])
    st.state("assur", active=True)
    st.state("reach", active=True, area=hull(ASSUR, km=35))

    st.step("kanesh", "The merchants of Kanesh", "c. 1974-1808 BCE", """Under Erishum I, about 1974 to 1934 BCE,
        Assur put its foreign trade into private hands and became a merchant city. Donkey drivers and agents carried
        tin and textiles to Assyrian trading colonies in Anatolia and brought silver back, of which colonies Kanesh,
        at the mound of Kultepe, is the best known: some 22,000 clay tablets from it record the business. The route
        drawn here is a plausible line between the two points, not a surveyed road. Assur itself was conquered about
        1808 BCE by Shamshi-Adad I, the Amorite ruler of Ekallatum.""",
            date=when(-1974, end=(-1808,)), camera={"center": [39.5, 37.5], "zoom": 5.0},
            entities=[ent(*A, role="home of the merchants", show=True),
                      ent("Erishum I", "Q720814", role="king who opened trade to private merchants"),
                      ent("Kanesh", "Q538605", role="chief Assyrian colony in Anatolia"),
                      ent("Shamshi-Adad I", "Q254523", role="conqueror of Assur")])
    st.state("trade", active=True, line=chain(TRADE))
    st.state("kanesh", active=True)
    st.put("caravan", start=list(ASSUR), at=list(KANESH), move="trade", via=TRADE[1:-1])
    conj(st)

    st.step("middle", "Independence and the first empire", "c. 1363-1207 BCE", """After a Hittite invasion under Suppiluliuma I
        crippled Mitanni, Assyria shook off its overlord under Ashur-uballit I about 1363 BCE and claimed the rank of a great king beside
        the pharaohs. His successors annexed the rest of Mitanni and pushed outward. Tukulti-Ninurta I, who reigned from
        about 1243 BCE, beat the Hittites at Nihriya about 1237 and held Babylonia as a vassal from about 1225 to 1216
        BCE. He also built Kar-Tukulti-Ninurta as a new capital. His murder about 1207 started a long decline.""",
            date=when(-1363, end=(-1207,)), camera={"center": [43.0, 35.0], "zoom": 5.0},
            entities=[ent("Middle Assyrian Empire", "Q12642600", role="the first territorial empire", show=True),
                      ent("Ashur-uballit I", "Q299468", role="king who won independence"),
                      ent("Tukulti-Ninurta I", "Q299013", role="conqueror of Babylonia")])
    st.hide("caravan")
    st.state("trade", active=False)
    st.state("route-s", active=True, line=chain(S_MID))
    st.state("reach", area=hull(ASSUR, NINEVEH, HARRAN, ARBELA, BABYLON, km=45))
    st.put("mid", start=list(ASSUR), at=list(BABYLON), move="march", via=S_MID[1:-1])
    conj(st)

    st.step("reconquest", "The reconquest to the sea", "883-859 BCE", """After three centuries of retreat, Assyria's
        revived army retook the lands of its past. Ashurnasirpal II, king from 883 BCE, moved the capital to Nimrud
        in 879 and fought Aramean and Neo-Hittite kingdoms west of the Euphrates. In his ninth campaign he marched to
        Lebanon and the Mediterranean, taking tribute from Carchemish and from Phoenician Sidon, Byblos, Tyre and Arwad,
        mostly without annexing them, and his inscriptions say he washed his weapons in the sea. The line of march is
        reconstructed from that outline.""",
            date=when(-883, end=(-859,)), camera={"center": [39.5, 35.5], "zoom": 5.0},
            entities=[ent(*NA, role="the reviving empire", show=True),
                      ent("Ashurnasirpal II", "Q193290", role="king and campaigner"),
                      ent("Nimrud", "Q237614", role="new capital from 879")])
    st.hide("mid")
    st.state("route-s", active=False)
    st.state("nimrud", active=True, state="founded")
    st.state("sidon", active=True)
    st.state("route-w1", active=True, line=chain(W1))
    st.state("reach", area=hull(ASSUR, NIMRUD, HARRAN, CARCH, ARBELA, km=55))
    st.put("army", start=list(NIMRUD), at=list(SIDON), move="march", via=W1[1:-1])
    conj(st)

    st.step("qarqar", "The stalemate at Qarqar", "853 BCE", """Shalmaneser III, Ashurnasirpal's son, pushed on: Ahuni
        of Bit Adini surrendered to him in the winter of 857/856, and in 856 he sacked the Urartian capital Arzashkun.
        In 853 a coalition of western kings led by Hadadezer of Damascus met him at Qarqar. Assyrian inscriptions claim
        a great victory, but no territory followed, so it was more likely indecisive. Assyrian forces later tried
        three times to take Damascus and failed, and the empire's gains in these years proved shaky.""",
            date=when(-853),
            entities=[ent(*NA, role="attacker", show=True),
                      ent("Battle of Qarqar", "Q849474", role="indecisive battle"),
                      ent("Urartu", "Q185068", role="rival in the north")])
    st.hide("army")
    st.state("sidon", active=False)
    st.state("qarqar", active=True, state="contested")
    st.put("shal", start=list(NIMRUD), at=list(QARQAR), move="march", via=[(40.5, 36.4), CARCH, ARPAD])
    conj(st)

    st.step("tiglath-west", "Tiglath-Pileser III takes the Levant", "745-732 BCE", """After an age in which generals ruled and
        the borders stood still, Tiglath-Pileser III came to the throne in 745 and cut back the magnates' power. He turned
        conquest into annexation: Arpad fell in 740 after a three-year siege, the army reached the Egyptian border in
        734, forcing Judah, Moab, Edom and Ammon to pay tribute, and Damascus was captured in 732 BCE. Tens to
        hundreds of thousands of people were resettled across the empire.""",
            date=when(-745, end=(-732,)), camera={"center": [39.0, 34.8], "zoom": 4.6},
            entities=[ent(*NA, role="expanding empire", show=True),
                      ent("Tiglath-Pileser III", "Q210074", role="king and reformer"),
                      ent("Kingdom of Judah", "Q48685", role="tributary", show=True),
                      ent("Damascus", "Q3766", role="captured 732")])
    st.hide("shal")
    st.state("qarqar", active=False)
    st.state("damascus", active=True, state="captured", by="a")
    st.state("route-w1", active=False)
    st.state("route-w2", active=True, line=chain(W2))
    st.state("reach", area=hull(NIMRUD, ARBELA, ASSUR, CARCH, ARPAD, DAMASCUS, JERUSALEM, km=45))
    st.put("army", start=list(NIMRUD), at=list(GAZA), move="march", via=[(40.5, 36.4), CARCH, ARPAD, DAMASCUS])
    conj(st)

    st.step("tiglath-babylon", "King of Babylon", "729 BCE", """When a Chaldean warlord took Babylon in 732, Tiglath-Pileser
        had his pretext. In 729 BCE he captured the city, defeated Nabu-mukin-zeri and took the titles king of
        Babylon and king of Assyria. To win over the Babylonians he twice took part in the New Year (Akitu) rites
        held for Marduk, and he secured his hold with campaigns against the Chaldean strongholds in the south. At
        his death in 727 he had more than doubled the empire's territory.""",
            date=when(-729),
            entities=[ent(*NA, role="ruler of both kingdoms", show=True),
                      ent("Babylon", "Q5684", role="captured 729"),
                      ent("Tiglath-Pileser III", "Q210074", role="king")])
    st.hide("army")
    st.state("damascus", active=True)
    st.state("babylon", active=True, state="captured", by="a")
    st.state("route-s", active=True, line=chain(S_BAB_K))
    st.state("reach", area=hull(NIMRUD, ARBELA, ASSUR, BABYLON, CARCH, ARPAD, DAMASCUS, JERUSALEM, km=45))
    st.put("army", start=list(NIMRUD), at=list(BABYLON), move="march", via=S_BAB_K[1:-1])
    conj(st)

    st.step("sargon-early", "Samaria, Der and Carchemish", "722-717 BCE", """Shalmaneser V probably took Samaria and ended
        the kingdom of Israel, making it a province. Sargon II, who most likely seized the throne in a palace coup
        in 722, then faced revolts. Babylon, backed by Elam, broke away under Marduk-apla-iddina, and in 720 the
        Elamites defeated Sargon at Der, while his generals crushed a western league led by Hamath. In 717 BCE he
        retook Carchemish and its silver, a windfall that may have inspired him to build a new capital.""",
            date=when(-722, end=(-717,)), camera={"center": [41.0, 34.5], "zoom": 4.6},
            entities=[ent(*NA, role="empire under a usurper", show=True),
                      ent("Kingdom of Israel", "Q230407", role="ended as a state", show=True),
                      ent("Elam", "Q128904", role="ally of Babylon", show=True),
                      ent("Samaria", "Q1757438", role="made a province")])
    st.hide("army")
    st.state("babylon", state="contested")
    st.state("samaria", active=True, state="captured", by="a")
    st.state("route-s", active=False)
    st.state("route-w2", active=False)
    st.state("route-w3", active=True, line=chain(W3))
    st.state("reach", area=hull(NIMRUD, ARBELA, ASSUR, CARCH, ARPAD, DAMASCUS, SAMARIA, JERUSALEM, km=45))
    st.put("army", start=list(NIMRUD), at=list(SAMARIA), move="march", via=W3[1:-1])
    conj(st)

    st.step("sargon-late", "Sargon in Babylon, a new capital", "710-705 BCE", """In 710 BCE Sargon marched south and Babylon
        opened its gates; Marduk-apla-iddina fled and later bargained his way to Elam. Sargon lived in Babylon until
        707. In 709 he won against seven kings in Ia', usually read as Cyprus, where a stele was found near Larnaca.
        Dur-Sharrukin was inaugurated as capital in 706, yet in 705 he died in battle in Tabal in Anatolia, and the
        army could not recover his body. His son abandoned the new city.""",
            date=when(-710, end=(-705,)), camera={"center": [40.0, 34.8], "zoom": 4.6},
            entities=[ent(*NA, role="empire at Sargon's height", show=True),
                      ent("Dur-Sharrukin", "Q253208", role="capital 706-705")])
    st.hide("army")
    st.state("babylon", state="captured", by="a")
    st.state("samaria", active=True)
    st.state("sharrukin", active=True, state="founded")
    st.state("larnaca", active=True, state="captured", by="a")
    st.state("route-w3", active=False)
    st.state("route-s", active=True, line=chain(S_BAB_K))
    st.state("reach", area=hull(NIMRUD, ARBELA, ASSUR, BABYLON, CARCH, ARPAD, DAMASCUS, JERUSALEM, km=45))
    st.put("army", start=list(NIMRUD), at=list(BABYLON), move="march", via=S_BAB_K[1:-1])
    conj(st)

    st.step("sennacherib-west", "Sennacherib and Jerusalem", "701 BCE", """Sennacherib moved the capital to Nineveh and, after
        two years of fighting for Babylonia, invaded the Levant in 701 BCE to bring rebels back to tribute. His army
        took Lachish after a siege, a scene later carved on his palace walls, and shut Hezekiah up in Jerusalem.
        Assyrian records claim success, the Hebrew Bible a reverse, and Hezekiah did pay heavy tribute. Most scholars
        think Assyria achieved its aims, and Herodotus's report of a defeat may reflect a second siege.""",
            date=when(-701), camera={"center": [37.5, 34.0], "zoom": 5.0},
            entities=[ent(*NA, role="empire under Sennacherib", show=True),
                      ent("Sennacherib", "Q207140", role="king"),
                      ent("Siege of Lachish", "Q1160074", role="siege"),
                      ent("Kingdom of Judah", "Q48685", role="rebel vassal", show=True),
                      ent("Nineveh", "Q5680", role="capital from 705")])
    st.hide("army")
    st.state("sharrukin", active=True, state="abandoned")
    st.state("lachish", active=True, state="contested")
    st.state("jerusalem", active=True, state="contested")
    st.state("route-s", active=False)
    st.state("route-w3", active=True, line=chain([NINEVEH, *W3[1:-1]], [DAMASCUS, LACHISH]))
    st.put("army", start=list(NINEVEH), at=list(LACHISH), move="march", via=[(40.5, 36.4), CARCH, ARPAD, DAMASCUS])
    conj(st)

    st.step("sennacherib-south", "The war against Elam and Babylon", "694-689 BCE", """To strike at the Chaldean exiles in
        Elam, Sennacherib in 694 BCE had Phoenician and Greek shipwrights build a fleet and sail it across the
        Persian Gulf, sacking Elamite cities. His target had already died, and the raid provoked a counterblow: the
        Elamites seized Sennacherib's son Ashur-nadin-shumi, king in Babylon, who was probably executed. The war
        dragged on until Babylon fell in 689 BCE and was razed to erase Babylonian political identity.""",
            date=when(-694, end=(-689,)), camera={"center": [45.0, 33.5], "zoom": 4.6},
            entities=[ent(*NA, role="empire at war with the south", show=True),
                      ent("Elam", "Q128904", role="enemy across the Gulf", show=True),
                      ent("Babylon", "Q5684", role="destroyed 689")])
    st.hide("army")
    st.state("lachish", active=True)
    st.state("jerusalem", active=True)
    st.state("route-w3", active=False)
    st.state("route-gulf", active=True, line=chain(GULF))
    st.state("babylon", active=True, state="destroyed")
    st.put("fleet", start=list(NINEVEH), at=list(GULF[-1]), move="sail", via=GULF[1:-1])
    st.put("army", start=list(NINEVEH), at=list(BABYLON), move="march", via=S_BAB[1:-1])
    conj(st)

    st.step("esarhaddon-egypt", "Esarhaddon takes Egypt", "671 BCE", """Esarhaddon, who had rebuilt Babylon, was
        the first Assyrian to conquer Egypt. In 671 BCE, helped by Arab tribes, his army took a hard route across
        central Sinai and surprised Pharaoh Taharqa. After three large battles Memphis fell, Taharqa fled to Nubia
        and most local governors stayed in office under Assyrian overseers. This brought the empire to its greatest
        extent. The march is drawn from Gaza by the plausible Sinai route; the exact track is not known.""",
            date=when(-671), camera={"center": [35.0, 31.0], "zoom": 4.4},
            entities=[ent(*NA, role="empire at its largest", show=True),
                      ent("Esarhaddon", "Q193912", role="king"),
                      ent("Twenty-fifth Dynasty", "Q737648", role="Egyptian rulers", show=True),
                      ent("Memphis", "Q5715", role="captured")])
    st.hide("fleet")
    st.hide("army")
    st.state("route-gulf", active=False)
    st.state("babylon", active=True, state="recovered")
    st.state("route-eg1", active=True, line=chain(EG1))
    st.state("memphis", active=True, state="captured", by="a")
    st.state("reach", area=hull(NIMRUD, ARBELA, ASSUR, BABYLON, CARCH, ARPAD, DAMASCUS, GAZA, MEMPHIS, km=45))
    st.put("army", start=list(GAZA), at=list(MEMPHIS), move="march", via=EG1[1:-1])
    conj(st)

    st.step("ashurbanipal-thebes", "Ashurbanipal sacks Thebes", "667-664 BCE", """Esarhaddon died in 669 on the way to
        another Egyptian war. His son Ashurbanipal invaded Egypt in 667 and 664 BCE after uprisings, beating
        Taharqa and his nephew Tantamani and taking Thebes, the southern capital, whose booty was sent back to
        Assyria and paraded through Nineveh. The army chased Tantamani no further than Egypt's frontier. The hold did not
        last: at some point after 656 Egypt slipped away under Psamtik I, founder of the Twenty-sixth Dynasty.""",
            date=when(-667, end=(-664,)), camera={"center": [33.0, 28.0], "zoom": 5.0},
            entities=[ent(*NA, role="empire at its limit", show=True),
                      ent("Ashurbanipal", "Q171191", role="king"),
                      ent("Twenty-fifth Dynasty", "Q737648", role="Egyptian rulers", show=True),
                      ent("Thebes", "Q101583", role="sacked 664")])
    st.state("route-eg2", active=True, line=chain(EG2))
    st.state("thebes", active=True, state="captured", by="a")
    st.state("nile", active=True, area=NILE)
    st.put("army", at=list(THEBES), move="march", via=EG2[1:-1])
    conj(st)

    st.step("elam-babylon", "Elam and the Babylonian rebellion", "653-646 BCE", """Elam had meddled in Babylonia for years. In
        653 BCE Ashurbanipal beat King Teumman at the Ulai river and had his head carried to Nineveh. Then his
        brother Shamash-shum-ukin, king in Babylon, revolted in 652 with Elamite help. After a long siege, Babylon
        fell in 648 and was devastated again. Assyrian armies invaded Elam in 647 and 646 and plundered Susa on the
        way home. Ashurbanipal did not annex Elam but left it unguarded and exposed to its neighbours; Persians
        later moved into the region. The devastation of Babylon fanned anti-Assyrian feeling in the south.""",
            date=when(-653, end=(-646,)), camera={"center": [45.5, 34.0], "zoom": 4.8},
            entities=[ent(*NA, role="empire at war with kin and Elam", show=True),
                      ent("Elam", "Q128904", role="defeated, Susa sacked", show=True),
                      ent("Susa", "Q180773", role="sacked"),
                      ent("Babylon", "Q5684", role="besieged and ruined 648")])
    st.hide("army")
    st.state("route-eg1", active=False)
    st.state("route-eg2", active=False)
    st.state("thebes", active=True)
    st.state("babylon", active=True, state="destroyed")
    st.state("nile", active=False)
    st.state("susa", active=True, state="captured", by="a")
    st.state("route-elam", active=True, line=chain(S_BAB, S_ELAM))
    st.state("reach", area=hull(NIMRUD, ARBELA, ASSUR, CARCH, ARPAD, DAMASCUS, GAZA, BABYLON, km=45))
    st.put("army", start=list(NINEVEH), at=list(SUSA), move="march", via=(S_BAB + S_ELAM)[1:-1])
    conj(st)

    st.step("nabopolassar", "Babylon breaks away", "626 BCE", """Ashurbanipal died in 631. His son Ashur-etil-ilani ruled
        four years and seems to have been idle; the next king, Sin-shar-ishkun, faced a revolt by the chief eunuch
        Sin-shumu-lishir in 627, put down after three months. Babylonia used the confusion: Nabopolassar, probably of an Uruk
        family, took Nippur and Babylon, lost Nippur in October 626 and was still crowned king of Babylon in November
        626 BCE. From then on Babylonia was a battlefield and its cities changed hands again and again.""",
            date=when(-626), camera={"center": [45.0, 33.0], "zoom": 5.0},
            entities=[ent("Neo-Babylonian Empire", "Q624887", role="rising rival", show=True),
                      ent("Nabopolassar", "Q273514", role="founder of Babylonia's new kingdom"),
                      ent(*NA, role="losing the south", show=True)])
    st.hide("army")
    st.state("susa", active=True)
    st.state("route-elam", active=False)
    st.state("babylon", active=True, state="captured", by="f")
    st.state("uruk", active=True)
    st.state("reach", area=hull(NIMRUD, ARBELA, ASSUR, CARCH, ARPAD, DAMASCUS, GAZA, km=45))
    st.put("bab", start=list(URUK), at=list(BABYLON), move="march", via=[(45.0, 31.9)])
    conj(st)

    st.step("heartland-invaded", "The heartland invaded", "616-614 BCE", """Babylonia swallowed the south by 620, and in 616
        Nabopolassar raided the Assyrian heartland, which had not seen an enemy for five hundred years. Pharaoh
        Psamtik sent help, wanting Assyria as a buffer. In May 615 Sin-shar-ishkun beat off a Babylonian assault on
        Assur. Then Cyaxares of the Medes entered, took the Arrapha region in late 615 or 614 and sacked Assur,
        massacring its people. Nabopolassar arrived after the sack and allied with him. The Median line of approach is reconstructed.""",
            date=when(-616, end=(-614,)), camera={"center": [44.5, 34.5], "zoom": 5.0},
            entities=[ent("Neo-Babylonian Empire", "Q624887", role="invader", show=True),
                      ent("Median Empire", "Q20437507", role="invader", show=True),
                      ent("Assur", "Q200200", role="sacked 614"),
                      ent(*NA, role="defending the heartland", show=True)])
    st.state("assur", active=True, state="destroyed")
    st.state("route-bab", active=True, line=chain(F_BAB))
    st.state("route-med", active=True, line=chain(F_MED))
    st.put("bab", at=list(ASSUR), move="march", via=F_BAB[1:-1])
    st.put("med", start=list(ZAGROS), at=list(ASSUR), move="march", via=F_MED[1:-1])
    conj(st)

    st.step("nineveh", "Nineveh falls", "612 BCE", """In 612 BCE the Medes and Babylonians besieged Nineveh and took it, after
        two months by one account and three, from May to August, by another. Sin-shar-ishkun died defending the
        city, which was looted, its temples plundered and its palace burned. The capital Sennacherib had renovated
        was lost, and with it the empire's heart. Why so large and recently victorious a state fell so fast is
        still debated by scholars, who weigh civil strife, rule by fear that bred no loyalty, drought and the
        unending revolt of Babylonia.""",
            date=when(-612), camera={"center": [43.5, 35.8], "zoom": 6.0},
            entities=[ent("Fall of Nineveh", "Q612286", role="decisive siege"),
                      ent("Neo-Babylonian Empire", "Q624887", role="besieger", show=True),
                      ent("Median Empire", "Q20437507", role="besieger", show=True),
                      ent("Nineveh", "Q5680", role="destroyed")])
    st.state("nineveh", active=True, state="destroyed")
    st.state("nimrud", active=True, state="destroyed")
    st.state("route-bab", active=False)
    st.state("route-med", active=False)
    st.state("route-end", active=True, line=chain(F_END))
    st.state("reach", area=hull(HARRAN, CARCH, ARPAD, km=45))
    st.put("bab", at=list(NINEVEH), move="attack", via=[NIMRUD])
    st.put("med", at=list(NINEVEH), move="attack", via=[NIMRUD])
    conj(st)

    st.step("harran", "The last stand at Harran", "610-609 BCE", """An Assyrian general and prince, possibly a son of Sin-shar-ishkun,
        took the army to Harran in the west and ruled as Ashur-uballit II, though without the coronation rite he
        was styled only crown prince. In late 610 or early 609 the Babylonians and Medes took Harran. Three months
        later a joint attempt with Egyptian troops to retake it failed, and Ashur-uballit vanishes from the sources.
        That ended Assyria as a state; its remnants fought on beside Egypt until the Babylonian victory at Carchemish
        in 605 BCE.""",
            date=when(-610, end=(-609,)), camera={"center": [41.0, 36.5], "zoom": 5.2},
            entities=[ent("Ashur-uballit II", "Q316221", role="last king of Assyria"),
                      ent("Harran", "Q199547", role="last seat"),
                      ent("Neo-Babylonian Empire", "Q624887", role="conqueror", show=True),
                      ent("Median Empire", "Q20437507", role="ally", show=True)])
    st.state("harran", active=True, state="captured", by="f")
    st.state("route-end", active=False)
    st.state("route-har", active=True, line=chain(F_HAR))
    st.put("bab", at=list(HARRAN), move="march", via=F_HAR[1:-1])
    st.put("med", at=offset(HARRAN, east=0, north=-30_000), move="march", via=[(41.0, 36.45)])
    st.put("remnant", start=list(NINEVEH), at=list(HARRAN), move="march", via=F_HAR[1:-1])
    conj(st)

    features = [
        city("assur", ASSUR, "Assur", name="Assur", qid="Q200200", kind="city"),
        city("nimrud", NIMRUD, "Nimrud", name="Kalhu", qid="Q237614", kind="city"),
        city("nineveh", NINEVEH, "Nineveh", name="Nineveh", qid="Q5680", kind="city"),
        city("sharrukin", SHARRUKIN, "Dur-Sharrukin", name="Dur-Sharrukin", qid="Q253208", kind="city"),
        city("harran", HARRAN, "Harran", name="Harran", qid="Q199547", kind="city"),
        city("kanesh", KANESH, "Kanesh", name="Kanesh", qid="Q538605", kind="city"),
        city("babylon", BABYLON, "Babylon", name="Babylon", qid="Q5684", kind="city"),
        city("damascus", DAMASCUS, "Damascus", name="Damascus", qid="Q3766", kind="city"),
        city("sidon", SIDON, "Sidon", name="Sidon", kind="port"),
        city("samaria", SAMARIA, "Samaria", name="Samaria", qid="Q1757438", kind="city"),
        city("jerusalem", JERUSALEM, "Jerusalem", name="Jerusalem", qid="Q1218", kind="city"),
        city("memphis", MEMPHIS, "Memphis", name="Memphis", qid="Q5715", kind="city"),
        city("thebes", THEBES, "Thebes", name="Thebes", qid="Q101583", kind="city"),
        city("susa", SUSA, "Susa", name="Susa", qid="Q180773", kind="city"),
        city("uruk", URUK, "Uruk", name="Uruk", kind="city"),
        city("larnaca", LARNACA, "Larnaca stele", name="Larnaca", kind="site"),
        site("qarqar", QARQAR, "Battle of Qarqar, 853 BCE", "Battle of Qarqar", "Q849474"),
        site("lachish", LACHISH, "Siege of Lachish, 701 BCE", "Siege of Lachish", "Q1160074"),
        march("trade", "Old Assyrian trade route (reconstructed)", chain(TRADE), route_kind="trade"),
        march("route-s", "Assyrian march to Babylon (reconstructed)", chain(S_BAB), route_kind="campaign"),
        march("route-w1", "Ashurnasirpal's march to the sea (reconstructed)", chain(W1), route_kind="campaign"),
        march("route-w2", "Tiglath-Pileser's Levant campaigns (reconstructed)", chain(W2), route_kind="campaign"),
        march("route-w3", "Western campaigns (reconstructed)", chain(W3), route_kind="campaign"),
        march("route-gulf", "Fleet to Elam (reconstructed)", chain(GULF), route_kind="voyage"),
        march("route-eg1", "Esarhaddon's march on Memphis (reconstructed)", chain(EG1), route_kind="campaign"),
        march("route-eg2", "Ashurbanipal's march to Thebes (reconstructed)", chain(EG2), route_kind="campaign"),
        march("route-elam", "Campaign against Elam (reconstructed)", chain(S_BAB, S_ELAM), route_kind="campaign"),
        march("route-bab", "Babylonian advance on Assur (reconstructed)", chain(F_BAB), route_kind="campaign"),
        march("route-med", "Median advance (reconstructed)", chain(F_MED), route_kind="campaign"),
        march("route-end", "Allied advance on Nineveh (reconstructed)", chain(F_END), route_kind="campaign"),
        march("route-har", "Advance on Harran (reconstructed)", chain(F_HAR), route_kind="campaign"),
        region("nile", "extent", "Nile valley raided (reconstructed)", NILE, side="a"),
        region("reach", "extent", "Assyrian reach (reconstructed)", hull(ASSUR, km=35), side="a"),
    ]
    return st.doc(
        schema=3, slug="assyria", kind="expansion",
        entity={"name": "Assyria", "wikidata": "Q41137"},
        title="Assyria, from Ashur to Egypt and the fall of Nineveh, c. 2025-609 BCE",
        date_label="c. 2025-609 BCE", year=-2025,
        period={"start": {"year": -2025}, "end": {"year": -609}},
        camera={"center": [40.0, 34.0], "zoom": 4.2},
        intro="""Assyria began as a small city-state around Assur on the Tigris, independent from about 2025 BCE, and became for a time
        the largest empire the world had yet seen. This story follows that rise in stages: the merchant city of the
        Old Assyrian period, the first territorial kingdom of the fourteenth and thirteenth centuries, and the
        Neo-Assyrian conquests from 911 BCE, which reached the Mediterranean, Babylon, Elam and finally Egypt. It ends
        with the Babylonian and Median alliance, the destruction of Nineveh in 612 BCE and the last stand at Harran.
        The shaded area is a hand-drawn reconstruction of Assyrian reach at each stage, not a border.""",
        outcome="""Nineveh fell in 612 BCE and the last Assyrian king vanished after Harran about 609; the people and their culture endured.""",
        uncertainty="""Every route is reconstructed: the Anatolian caravan track, the marches to the Mediterranean, the Levant, Babylon,
        Egypt (the Sinai crossing and the Nile line), the Gulf fleet and the Median approach from the Zagros. The shaded
        reach is conjectural and the early stages are rough. Der and Tabal are not placed, and the Medes' starting
        point in the Zagros is a guess. Sources disagree about Qarqar (claimed victory, probably indecisive),
        Sennacherib's Judean campaign (Assyrian claim of success against the Biblical and Herodotean accounts of a
        reverse) and the length of the siege of Nineveh (two months or three); Samaria is credited to Shalmaneser V
        only as probable, and Ashur-uballit II is called Sin-shar-ishkun's possible son in one account, his brother
        in another.""",
        legend=[{"swatch": "#7c2d12", "label": "Assyrian reach (reconstructed)", "style": "fill"},
                {"swatch": "#b45309", "label": "Assyrian march or route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Babylonian and Median advance (reconstructed)", "style": "line"}],
        sources=[{"title": "Assyria - Wikipedia", "url": "https://en.wikipedia.org/wiki/Assyria", "kind": "web"},
                 {"title": "Neo-Assyrian Empire - Wikipedia", "url": "https://en.wikipedia.org/wiki/Neo-Assyrian_Empire", "kind": "web"},
                 {"title": "Ashurbanipal - Wikipedia", "url": "https://en.wikipedia.org/wiki/Ashurbanipal", "kind": "web"},
                 {"title": "Sennacherib - Wikipedia", "url": "https://en.wikipedia.org/wiki/Sennacherib", "kind": "web"},
                 {"title": "Fall of Nineveh - Wikipedia", "url": "https://en.wikipedia.org/wiki/Fall_of_Nineveh", "kind": "web"}],
        sides=[{"id": "a", "name": "Assyria", "color": "#7c2d12", "polity": {"name": A[0], "wikidata": A[1]}},
               {"id": "f", "name": "Babylon and the Medes", "color": "#1d4ed8",
                "polity": {"name": "Neo-Babylonian Empire", "wikidata": "Q624887"}}],
        units=[{"id": "army", "side": "a", "kind": "army", "label": "Assyrian army"},
               {"id": "mid", "side": "a", "kind": "army", "label": "Middle Assyrian army"},
               {"id": "shal", "side": "a", "kind": "army", "label": "Shalmaneser III's army"},
               {"id": "caravan", "side": "a", "kind": "caravan", "label": "Assyrian merchants' caravan"},
               {"id": "fleet", "side": "a", "kind": "fleet", "label": "Sennacherib's fleet"},
               {"id": "remnant", "side": "a", "kind": "army", "label": "Assyrian remnant army"},
               {"id": "bab", "side": "f", "kind": "army", "label": "Babylonian army"},
               {"id": "med", "side": "f", "kind": "army", "label": "Median army"}],
        features=features,
    )
