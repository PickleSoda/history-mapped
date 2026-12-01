"""Coin: from Lydia to Greek cities, Persia, India and China, c. 650-200 BC — map story builder (schema 3, diffusion).
Sources: Wikipedia "Coin" (History sections), plus the Q-id checks of Sardis, Ephesus, Aegina, Athens, Taranto, Syracuse,
Cyme, Rome, Hebi, Anyang, Kabul hoard, Pushkalavati, Bhir Mound, Ai-Khanoum (brief and research).
Anchors: city points from P625. Reconstructed: every route and area, and the Guanzhuang point (a rough site near Zhengzhou).

SUPPORT:
china-henan: Coin > China Henan coin factory (c. 640 - 550 BC); Coin > Tongbei in Bronze Age China
lydia: Coin > Lydian and Ionian electrum coins (c. 600 BC)
ionia-aegina: Coin > Greek Archaic coinage (until about 480 BC); Coin > Lydian and Ionian electrum coins (c. 600 BC)
croesus: Coin > Croesus: Pure gold and silver coins (c. 560-546 BC); Coin > Bullion and unmarked metals (6th century BC)
west-greeks: Coin > Classical Greek antiquity (480 BC~); Coin > Greek Archaic coinage
persia: Coin > Achaemenid coinage (546-330 BC)
indus: Coin > Coinage of Southern Asia under the Achaemenid Empire
classical: Coin > Classical Greek antiquity (480 BC~); Coin > Appearance of dynastic portraiture (5th century BC)
punch-marked: Coin > Indian coins (c. 400 BC - AD 100); Coin > Coinage of Southern Asia under the Achaemenid Empire
china-round: Coin > Chinese round coins (350 BC~)
hellenistic: Coin > Hellenistic period (320 BC - AD 30)
rome: Coin > Roman period (290 BC~)
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

SARDIS = (28.040, 38.488)
EPHESUS = (27.339, 37.941)
CYME = (26.936, 38.759)
AEGINA = (23.49, 37.73)
ATHENS = (23.728, 37.984)
TARANTO = (17.243, 40.471)
SYRACUSE = (15.2875, 37.069)
POPULONIA = (10.491, 42.989)
ROME = (12.483, 41.893)
GUANZHUANG = (113.6, 34.7)      # rough: Guanzhuang lies near Zhengzhou (conjectural)
ANYANG = (114.346, 36.096)
HEBI = (114.289, 35.750)
PERSIS = (52.0, 30.0)           # Persis P625 (Achaemenid homeland)
BALKH = (66.899, 36.758)        # Bactra / Balkh P625 (waypoint)
KABUL = (69.195, 34.515)
PUSHKALAVATI = (71.736, 34.168)
BHIR = (72.821, 33.743)
AIKHANOUM = (69.411, 37.166)

AEGEAN = [EPHESUS, (26.0, 37.5), (24.5, 37.4), AEGINA]
TO_ATHENS = [AEGINA, ATHENS]
TO_ITALY = [AEGINA, (23.2, 36.4), (20.0, 36.8), (18.0, 39.2), (17.4, 40.1), TARANTO]
TO_SICILY = [(23.2, 36.4), (19.5, 36.5), (15.8, 36.6), (15.5, 36.95), SYRACUSE]
PERSIA_WEST = [SARDIS, (35.0, 39.0), (43.0, 36.5), (48.3, 32.2), PERSIS]
PERSIA = PERSIA_WEST + [(57.0, 31.0), (62.0, 34.0), KABUL]
INDUS = [KABUL, PUSHKALAVATI, BHIR]
BACTRIA = [(62.0, 34.0), BALKH, AIKHANOUM]

LYDIA = ("Lydia", "Q620765")
ACH = ("Achaemenid Empire", "Q389688")
ZHOU = ("Zhou dynasty", "Q35216")
QIN = ("Qin dynasty", "Q7183")
GREEK = ("Ancient Greece", "Q11772")
GB = ("Greco-Bactrian Kingdom", "Q488880")


def build() -> dict:
    st = Story()

    st.step("china-henan", "Bronze coins in Henan", "c. 640-550 BC",
        """In China a coin factory at Guanzhuang in Henan made shovel-shaped bronze coins between about 640 and 550 BC. It is the oldest securely dated minting site known. Money here had a long local ancestry: in the late Bronze Age, standardised cast tokens were made as bronze copies of cowrie shells, an earlier Chinese currency, such as those found in a tomb near Anyang. The Henan coins were spade-shaped bronze pieces, a different form from the electrum pieces of western Anatolia of the same generations.""",
        date=when(-640, end=(-550,)), camera={"center": [114.0, 35.5], "zoom": 6.0},
        entities=[ent(*ZHOU, role="state of the age", show=True)])
    st.state("henan-area", active=True, area=hull(GUANZHUANG, ANYANG, HEBI, km=50))
    st.state("guanzhuang", active=True)
    st.state("anyang", active=True)

    st.step("lydia", "Electrum in Lydia and Ionia", "c. 625-600 BC",
        """The earliest coins known in the west were struck in electrum, a natural gold and silver alloy, in the kingdom of Lydia and the Greek cities of Ionia. Their dating rests mainly on the foundation deposit of the Artemis temple at Ephesus, assigned to 625 to 600 BC, which held coins stamped with the name Phanes. Most early pieces bear only an animal. The first Lydian issues may belong to the reign of Gyges and are more certainly those of Alyattes. Even the smallest were worth too much for everyday purchases.""",
        date=when(-625, end=(-600,)), camera={"center": [27.5, 38.3], "zoom": 6.2},
        entities=[ent(*LYDIA, role="home of the first electrum coins", show=True),
                  ent("Ephesus", "Q47611", role="site of the earliest deposit"),
                  ent("Alyattes of Lydia", "Q299551", role="issuer of electrum coins")])
    st.state("lydia-area", active=True, area=hull(SARDIS, EPHESUS, CYME, km=45))
    st.state("sardis", active=True)
    st.state("ephesus", active=True)
    st.state("cyme", active=True)

    st.step("ionia-aegina", "The Greek cities take it up", "c. 600-480 BC",
        """Ionian Greeks minted small silver fractions in the late sixth century BC, probably the first coins used for retail on a large scale. Aristotle and Pollux name Hermodike of Cyme as the first issuer of Greek coinage, one of several rival ancient claims. Aegina is another candidate for the earliest coins, with its turtle coins put at about 700 BC. Athens and Corinth were striking by at least the late sixth century BC. Coins spread rapidly in the sixth and fifth centuries BC.""",
        date=when(-600, end=(-480,)), camera={"center": [25.0, 38.0], "zoom": 6.8},
        entities=[ent(*GREEK, role="cities that adopted coinage", show=True),
                  ent("Ionians", "Q465331", role="minted small silver fractions")])
    st.state("aegean-route", active=True, line=chain(AEGEAN))
    st.state("aegina", active=True)
    st.state("athens", active=True)

    st.step("croesus", "Croesus and the gold coin", "c. 560-546 BC",
        """Croesus, Lydia's last king, is credited with the Croeseid, the first true gold coin of standard purity for general circulation, and with the first bimetallic system of gold and silver, about 550 BC. In Persia coinage was still unknown in the early sixth century BC: trade relied on barter and silver bullion, and bars of silver seem to have served as money in Central Asia from the sixth century BC. Greek writers made Croesus a byword for wealth. His capital, Sardis, was the most prolific mint of the early electrum coins.""",
        date=when(-560, end=(-546,)), camera={"center": [28.0, 38.5], "zoom": 6.4},
        entities=[ent(*LYDIA, role="kingdom of Croesus", show=True),
                  ent("Croesus", "Q184462", role="king who issued gold and silver coins")])
    st.state("lydia-area", area=hull(SARDIS, EPHESUS, CYME, (30.0, 38.0), km=60))

    st.step("west-greeks", "Greek colonies in southern Italy", "c. 550-510 BC",
        """The Greek colonies of southern Italy, Magna Graecia, began to strike coins between about 550 and 510 BC; Paestum, Croton, Sybaris, Caulonia, Metapontum and Taranto were among the first. A different view, from Amisano, puts the start of Etruscan coinage at Populonia in about 560 or 550 BC and credits the Etruscans with bringing the coin to Italy, accepting Herodotus's account of a Lydian origin for the Etruscans. Syracuse in Sicily later became one of the great mints.""",
        date=when(-550, end=(-510,)), camera={"center": [15.0, 39.5], "zoom": 5.2},
        entities=[ent("Taranto", "Q13498", role="early mint"),
                  ent(*GREEK, role="colonial founders", show=True)])
    st.state("italy-route", active=True, line=chain(TO_ITALY))
    st.state("taranto", active=True)
    st.state("populonia", active=True)

    st.step("persia", "Cyrus takes the coin to Persia", "from 546 BC",
        """When Cyrus the Great conquered Lydia and defeated Croesus, he gained a land where coinage had circulated for about fifty years. His own realm did not know coins. He seems at first to have kept striking Lydia's lion-and-bull coinage. Distinctly Achaemenid coins came later, issued from between 520 and 450 BC until 330 BC: the gold daric and the silver siglos, which together formed the bimetallic standard of the Persian empire.""",
        date=when(-546, end=(-330,)), camera={"center": [48.0, 36.0], "zoom": 3.8},
        entities=[ent(*ACH, role="adopter and spreader of coinage", show=True),
                  ent("Cyrus the Great", "Q8423", role="conqueror of Lydia"),
                  ent("Daric", "Q1346045", role="gold coin of the empire")])
    st.state("persia-route", active=True, line=chain(PERSIA_WEST))
    st.state("persis", active=True)

    st.step("indus", "Achaemenid coins reach the Indus", "c. 515-380 BC",
        """Darius I conquered the Indus valley about 515 BC and set up an Achaemenid administration. The Kabul hoard, deposited about 380 BC, held many Achaemenid and Greek coins of the fifth and fourth centuries BC, alongside local silver pieces struck by authorities under Persian rule. Several of these copy western designs: facing bull heads, a stag, or Persian column capitals, with an incuse punch on the back. More Achaemenid coins turned up at Pushkalavati and Bhir Mound.""",
        date=when(-515, end=(-380,)), camera={"center": [66.0, 35.0], "zoom": 4.6},
        entities=[ent(*ACH, role="rulers of the Indus valley", show=True),
                  ent("Kabul hoard", "Q55887438", role="hoard of Achaemenid, Greek and local coins"),
                  ent("Gandhara", "Q213651", role="region of the find sites")])
    st.state("persia-route", line=chain(PERSIA))
    st.state("indus-route", active=True, line=chain(INDUS))
    st.state("gandhara-area", active=True, area=hull(KABUL, PUSHKALAVATI, BHIR, km=45))
    for c in ("kabul", "pushkalavati", "bhir"):
        st.state(c, active=True)

    st.step("classical", "Fine coins and ruler portraits", "c. 480-440 BC",
        """In the classical period Greek cities struck gold and silver of high craft, with a god or hero on one side and the city's emblem on the other, and began to put the city's name on them. Syracuse made the silver decadrachm that many collectors rank as the best coin of antiquity. Lycia in the fifth century BC was the first to show actual rulers. Themistocles, as governor of Magnesia for the Persians about 465 to 459 BC, is a slightly earlier candidate, although some think his coin shows Zeus.""",
        date=when(-480, end=(-440,)), camera={"center": [20.0, 38.0], "zoom": 5.0},
        entities=[ent("Syracuse", "Q13670", role="mint of the decadrachm"),
                  ent("Themistocles", "Q179552", role="governor of Magnesia"),
                  ent(*GREEK, role="mint cities", show=True)])
    st.state("sicily-route", active=True, line=chain(TO_SICILY))
    st.state("syracuse", active=True)

    st.step("punch-marked", "Punch-marked coins in India", "c. 400-300 BC",
        """The karshapana is the earliest punch-marked coin found in India, made from at least the middle of the fourth century BC and possibly as early as 575 BC. Its makers were influenced by coins of Gandhara under the Achaemenids, such as those of the Kabul hoard and the finds at Pushkalavati and Bhir Mound. Numismatist Joe Cribb argues that the idea of coinage and the punch-marking technique came into India from the Achaemenid empire in the fourth century BC; many Indian scholars instead see coinage in the Gangetic plains as an indigenous development.""",
        date=when(-400, end=(-300,)), camera={"center": [72.0, 33.5], "zoom": 5.4},
        entities=[ent("Karshapana", "Q1721142", role="earliest punch-marked coin of India"),
                  ent("Gandhara", "Q213651", role="source of the model coins")])
    st.state("gandhara-area", area=hull(KABUL, PUSHKALAVATI, BHIR, (74.0, 31.0), km=60))

    st.step("china-round", "Round coins in China", "from c. 350 BC",
        """Round coins appeared in China in the fourth century BC and circulated in both the spade-money and the knife-money areas of the Zhou period from about 350 BC. Those of the spade area have a round hole and are given in jin and liang; those of the knife area have a square hole and are given in hua. Finds show that most kinds of knives, spades and rounds circulated together. A hoard near Hebi in northern Henan, found in 1981, held 3,537 Gong spades and 1,180 round coins, among other types. Qin Shi Huang adopted the round coin for all China late in the third century BC.""",
        date=when(-350, end=(-221,)), camera={"center": [112.0, 36.0], "zoom": 5.4},
        entities=[ent(*ZHOU, role="age of spade, knife and round money", show=True),
                  ent(*QIN, role="unifier of the coinage", show=True)])
    st.state("henan-area", area=hull(GUANZHUANG, ANYANG, HEBI, (112.0, 35.0), km=80))
    st.state("hebi", active=True)
    st.state("anyang", active=True)

    st.step("hellenistic", "Greek coins in Bactria", "c. 320-200 BC",
        """After Alexander the Great, Greek-speaking kingdoms spread from Egypt and Syria to Iran, Afghanistan and northwestern India. Greek traders carried Greek coins over this wide area and the new kingdoms soon struck their own, larger, more mass-produced and more often in gold. Some Greco-Bactrian coins, and those of their Indo-Greek successors in India, are counted among the finest of Greek numismatic art, with portraits of individual character. At Ai-Khanoum in Bactria, a city probably founded between 300 and 285 BC on the orders of Seleucus I or his son Antiochus I, a mint was likely opened around 285 BC.""",
        date=when(-320, end=(-200,)), camera={"center": [66.0, 36.0], "zoom": 4.6},
        entities=[ent(*GB, role="Greek kingdom of Bactria", show=True),
                  ent("Ai-Khanoum", "Q857845", role="Greek city in Bactria")])
    st.state("bactria-route", active=True, line=chain(BACTRIA))
    st.state("aikhanoum", active=True)

    st.step("rome", "Coins reach Rome", "c. 290-200 BC",
        """Rome came late to coinage. Its currency drew on central Italy's resources: bronze was plentiful and silver scarce. The Roman Republic began with a few silver coins apparently devised for trade with the Celts of northern Italy and the Greek cities of the south, and with heavy cast bronze pieces for use at home. The first crude, heavy cast bronzes were issued about 289 BC. By then, coins that began as electrum pieces in Anatolia circulated from southern Italy to Bactria, and in China knives, spades and round coins were in use.""",
        date=when(-290, end=(-200,)), camera={"center": [13.0, 41.0], "zoom": 5.4},
        entities=[ent("Rome", "Q220", role="city that began to issue coins")])
    st.state("rome", active=True)

    features = [
        city("sardis", SARDIS, "Sardis", name="Sardis", qid="Q232615", kind="city"),
        city("ephesus", EPHESUS, "Ephesus", name="Ephesus", qid="Q47611", kind="city"),
        city("cyme", CYME, "Cyme", name="Cyme", qid="Q679305", kind="city"),
        city("aegina", AEGINA, "Aegina", name="Aegina", qid="Q191082", kind="port"),
        city("athens", ATHENS, "Athens", name="Athens", qid="Q1524", kind="city"),
        city("taranto", TARANTO, "Taranto", name="Taranto", qid="Q13498", kind="port"),
        city("syracuse", SYRACUSE, "Syracuse", name="Syracuse", qid="Q13670", kind="port"),
        city("populonia", POPULONIA, "Populonia", name="Populonia", qid="Q1231948", kind="port"),
        city("rome", ROME, "Rome", name="Rome", qid="Q220", kind="city"),
        city("anyang", ANYANG, "Anyang", name="Anyang", qid="Q324293", kind="city"),
        city("hebi", HEBI, "Hebi", name="Hebi", qid="Q404301", kind="city"),
        city("persis", PERSIS, "Persis", name="Persis", qid="Q3746183", kind="city"),
        city("kabul", KABUL, "Kabul hoard", name="Kabul hoard", qid="Q55887438", kind="site"),
        city("pushkalavati", PUSHKALAVATI, "Pushkalavati", name="Pushkalavati", qid="Q625407", kind="city"),
        city("bhir", BHIR, "Bhir Mound", name="Bhir Mound", qid="Q854989", kind="city"),
        city("aikhanoum", AIKHANOUM, "Ai-Khanoum", name="Ai-Khanoum", qid="Q857845", kind="city"),
        site("guanzhuang", GUANZHUANG, "Guanzhuang coin factory", "Guanzhuang coin factory", None, conjectural=True),
        march("aegean-route", "Coinage crosses the Aegean", sea_chain(AEGEAN + TO_ATHENS[1:]), route_kind="trade"),
        march("italy-route", "Coinage reaches Magna Graecia", sea_chain(TO_ITALY), route_kind="trade"),
        march("sicily-route", "Coinage reaches Sicily", sea_chain(TO_SICILY), route_kind="trade"),
        march("persia-route", "Coinage from Lydia to the Persian east", chain(PERSIA), route_kind="trade"),
        march("indus-route", "Coinage into the Indus lands", chain(INDUS), route_kind="trade"),
        march("bactria-route", "Greek coins into Bactria", chain(BACTRIA), route_kind="trade"),
        region("henan-area", "spread", "Henan bronze coinage", hull(GUANZHUANG, ANYANG, HEBI, km=50), side="c"),
        region("lydia-area", "extent", "Lydian and Ionian electrum", hull(SARDIS, EPHESUS, CYME, km=45), side="g"),
        region("gandhara-area", "spread", "Coins of Gandhara", hull(KABUL, PUSHKALAVATI, BHIR, km=45), side="p"),
    ]
    return st.doc(
        schema=3, slug="coin", kind="diffusion",
        entity={"name": "Coin", "wikidata": "Q41207"},
        title="Early coinage in Lydia, Greece, Persia, India and China, c. 650-200 BC",
        date_label="c. 650-200 BC", year=-650,
        period={"start": {"year": -650}, "end": {"year": -200}},
        camera={"center": [60.0, 38.0], "zoom": 2.6},
        intro="""Metal coins appeared in the seventh century BC. The earliest in the west are mostly associated with Lydia and the Ionian Greek cities of western Anatolia: electrum pieces struck from a natural gold-silver alloy with an image but, at first, no fixed weight or composition. Coins spread rapidly across the Aegean to Aegina, Athens and the western Greeks, and passed with Cyrus's conquest of Lydia into the Persian empire. In India punch-marked coins were influenced by coins struck in Persian-ruled Gandhara, though whether the idea of coinage itself came from Persia is disputed. In China, where bronze copies of cowrie shells had been cast as tokens since the late Bronze Age, the Guanzhuang factory in Henan made shovel-shaped bronze coins between 640 and 550 BC. Greek coinage then spread east with the Hellenistic kingdoms, and Rome, late to coinage, issued its first coins about 289 BC.""",
        outcome="By 200 BC coins were in use from Italy to Bactria, and in China Qin Shi Huang had adopted the round coin for all China.",
        uncertainty="""Every route and area is reconstructed; the Guanzhuang point is approximate. Claims to the first coin differ: Lydia under Gyges or, more certainly, Alyattes; Hermodike of Cyme, named by Aristotle and Pollux; and Aegina, whose turtle stater is dated to about 700 BC and whose people may have introduced coinage to the western world within 30 or 40 years of its invention in Asia Minor, put at about 630 BC. Dates proposed for the first Lydian coins range from 700 to 550 BC, most commonly the start of Alyattes's reign; the Ephesus deposit (625 to 600 BC) is dated by archaeology. Lydian reigns are dated two ways: Alyattes to about 591 to 560 BC and Croesus to about 560 to 546 BC, or Alyattes to about 635 to 585 BC and Croesus to 585 to 546 BC. Croesus's defeat by Cyrus is put in 546 BC; the battles and the end of the Lydian empire are traditionally fixed to 547 BC, and recent estimates hold that the fall of Sardis cannot be dated and may have come after the fall of Babylon in 539 BC. India's first punch-marked coins are dated from at least the mid-fourth century BC and possibly as early as 575 BC, though their period of origin is also called unknown and their origin indigenous; Joe Cribb argues that coinage reached India from the Achaemenid empire in the fourth century BC, while many Indian scholars see an indigenous development. Amisano's start for Etruscan coinage at Populonia is given as about 560 BC and as about 550 BC. That Chinese coinage arose independently is an inference.""",
        legend=[{"swatch": "#b45309", "label": "Routes of spread (reconstructed)", "style": "line"},
                {"swatch": "#2563eb", "label": "Areas of early coinage (reconstructed)", "style": "fill"}],
        sources=[{"title": "Coin - Wikipedia", "url": "https://en.wikipedia.org/wiki/Coin", "kind": "web"},
                 {"title": "Lydia - Wikipedia", "url": "https://en.wikipedia.org/wiki/Lydia", "kind": "web"},
                 {"title": "Croesus - Wikipedia", "url": "https://en.wikipedia.org/wiki/Croesus", "kind": "web"},
                 {"title": "Alyattes - Wikipedia", "url": "https://en.wikipedia.org/wiki/Alyattes", "kind": "web"},
                 {"title": "Aegina - Wikipedia", "url": "https://en.wikipedia.org/wiki/Aegina", "kind": "web"},
                 {"title": "Karshapana - Wikipedia", "url": "https://en.wikipedia.org/wiki/Karshapana", "kind": "web"},
                 {"title": "Kabul hoard - Wikipedia", "url": "https://en.wikipedia.org/wiki/Kabul_hoard", "kind": "web"},
                 {"title": "Ai-Khanoum - Wikipedia", "url": "https://en.wikipedia.org/wiki/Ai-Khanoum", "kind": "web"}],
        sides=[{"id": "g", "name": "Lydia and the Greeks", "color": "#2563eb", "polity": {"name": LYDIA[0], "wikidata": LYDIA[1]}},
               {"id": "p", "name": "Achaemenid Persia", "color": "#7c3aed", "polity": {"name": ACH[0], "wikidata": ACH[1]}},
               {"id": "c", "name": "Zhou China", "color": "#dc2626", "polity": {"name": ZHOU[0], "wikidata": ZHOU[1]}}],
        units=[],
        features=features,
    )
