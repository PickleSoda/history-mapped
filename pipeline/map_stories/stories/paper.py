"""Paper, 105-1500: how papermaking travelled from China to Europe (map story builder, schema 3, diffusion).
Sources: the Wikipedia articles "History of paper" and "Paper", read through `brief` and `research`.
Anchors: city points from Wikidata/OSM (checked with `places`); Battle of Talas from its own P625.
Reconstructed: every route (the sources give dates for places, not roads), the shaded areas, and the
carrier units that stand for the technique moving."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

LUOYANG = (112.448, 34.620)
DUNHUANG = (94.664, 40.141)
TURPAN = (89.180, 42.943)
KUQA = (82.954, 41.714)
TALAS = (72.233, 42.525)
PANJAKENT = (67.615, 39.503)
SAMARKAND = (66.976, 39.655)
MERV = (62.19, 37.66)
BAGHDAD = (44.387, 33.306)
DAMASCUS = (36.310, 33.513)
CAIRO = (31.236, 30.044)
FEZ = (-5.016, 34.035)
CEUTA = (-5.31, 35.89)
XATIVA = (-0.520, 38.988)
TOLEDO = (-4.024, 39.856)
AMALFI = (14.603, 40.634)
FABRIANO = (12.905, 43.336)
TROYES = (4.075, 48.297)
NUREMBERG = (11.077, 49.454)
HERTFORD = (-0.079, 51.796)
SEOUL = (126.98, 37.57)
NARA = (135.80, 34.69)
HANOI = (105.85, 21.03)
GILGIT = (74.31, 35.92)
SRINAGAR = (74.80, 34.08)
DELHI = (77.21, 28.61)
MANSURA = (68.774, 25.883)
KRAKOW = (19.94, 50.06)
VIENNA = (16.37, 48.21)

E1 = [LUOYANG, (116.5, 36.0), (121.0, 37.2)]
E2 = [(121.0, 37.2), (124.5, 37.4), SEOUL, (129.0, 35.2)]
# Korea Strait, Kanmon Strait and the Seto Inland Sea to Naniwa (Osaka), then overland to Nara;
# waypoints: Kanmon, Suo-nada, Iyo-nada, Kurushima, Hiuchi-nada, Bisan Seto, Harima-nada, Akashi (OSM/Wikidata).
E3 = [(129.0, 35.2), (129.7, 34.85), (130.35, 34.15), (130.947, 33.947), (131.515, 33.82), (132.333, 33.667),
      (132.999, 34.121), (133.333, 34.083), (133.825, 34.364), (134.1, 34.38), (134.4, 34.42), (134.48, 34.52),
      (135.022, 34.618), (135.501, 34.694), NARA]
S1 = [LUOYANG, (108.9, 34.3), (104.0, 35.6), (100.0, 38.0), DUNHUANG]
S2 = [DUNHUANG, (88.1, 39.0), (83.0, 38.0), (79.9, 37.1), (75.99, 39.47), GILGIT]
S3 = [DUNHUANG, (93.5, 42.8), TURPAN, KUQA, (78.9, 41.4), (76.0, 41.4), (73.5, 42.4), TALAS, (69.0, 40.5), SAMARKAND]
I1 = [SAMARKAND, MERV, (58.8, 36.2), (51.4, 35.7), (48.5, 34.8), BAGHDAD]
I2 = [BAGHDAD, (38.3, 34.5), DAMASCUS, (34.4, 31.5), (32.5, 30.6), CAIRO]
# Overland along the coast (round the Gulfs of Sidra and Gabes, not across them): Benghazi, Ajdabiya, Ras Lanuf,
# Sirte, Buerat, Misrata, Zliten, Tripoli, Zuwara, Ben Gardane, Medenine, Gabes, Mezzouna, Kairouan, Tunis (OSM;
# coastal towns nudged just inland so the road stays on land).
I3 = [CAIRO, (20.15, 32.05), (20.223, 30.755), (19.6, 30.25), (18.4, 30.3), (16.6, 31.12), (15.75, 31.3),
      (15.0, 32.3), (14.55, 32.4), (13.2, 32.83), (12.6, 32.72), (12.1, 32.87), (11.2, 33.08),
      (10.491, 33.343), (10.05, 33.85), (9.86, 34.551), (10.101, 35.671), (10.15, 36.78), (2.0, 35.5), (-3.0, 34.8), FEZ]
I4 = [FEZ, CEUTA, (-5.45, 36.13), (-3.6, 37.18), XATIVA, TOLEDO]
I4B = [FEZ, CEUTA, (-5.45, 36.13), (-3.6, 37.18), XATIVA]
SEA = [XATIVA, (-0.2, 39.2), (4.0, 38.9), (9.5, 38.0), (12.5, 38.6), (14.3, 40.2), AMALFI]
IT = [AMALFI, (14.25, 40.85), (12.5, 41.9), FABRIANO]
N1 = [FABRIANO, (11.34, 44.49), (9.19, 45.46), (7.69, 45.07), (4.83, 45.76), TROYES]
N2 = [TROYES, (6.18, 48.69), (7.75, 48.58), (9.18, 48.78), NUREMBERG]
SOUTH2 = [GILGIT, (75.0, 35.0), SRINAGAR, (76.5, 31.0), DELHI]
NORTH = [NUREMBERG, (14.42, 50.08), KRAKOW]
ISLES = [TROYES, (2.5, 49.5), (1.85, 50.95), (1.3, 51.13), (0.5, 51.4), HERTFORD]
VIE = [NUREMBERG, (12.1, 49.0), VIENNA]

ABB = ("Abbasid Caliphate", "Q12536")
HAN = ("Han dynasty", "Q7209")
TANG = ("Tang dynasty", "Q9683")
ARAGON = ("Crown of Aragon", "Q204920")


def build() -> dict:
    st = Story()

    st.step("cai-lun", "Cai Lun presents his paper", "105 CE", """The tradition names Cai Lun, a eunuch official at the Han court in Luoyang, as the man who in 105 presented a recipe for paper made from tree bark, hemp waste, rags and old fishing nets. Paper was cheaper than silk and lighter than bamboo strips. Finds at Fangmatan, in Gansu, and at Dunhuang show that paper-like sheets existed far earlier, so Cai Lun looks more like the man who fixed a method and made it routine than a lone inventor. This is where the story starts: one court workshop and a cheap writing surface.""",
            date=when(105), camera={"center": [108.0, 35.0], "zoom": 4.2},
            entities=[ent(*HAN, role="the dynasty of Cai Lun", show=True), ent("Cai Lun", "Q229235", role="court official credited with the recipe"),
                      ent("Dunhuang", "Q319114", role="early paper find")])
    st.state("luoyang", active=True)
    st.state("dunhuang", active=True)
    st.state("r-china", active=True, state="new", area=hull(LUOYANG, DUNHUANG, (121.0, 37.2), (104.0, 30.5), km=80))
    st.put("paper", at=list(LUOYANG))

    st.step("east-asia", "Vietnam, Korea and Japan", "3rd to early 7th century", """Within a few centuries paper spread from China to its neighbours. It reached Vietnam in the 3rd century, Korea in the 4th and Japan in the 5th. Korean paper became famous for its glossy white surface and was sent to China as tribute. The Koreans may have taken paper to Japan as early as the 5th century, but the monk Damjing's journey to Japan in 610 is often given as the official start of papermaking there. The route through Shandong and the Korean peninsula is a reconstruction: only the countries are recorded, not the roads.""",
            date=when(201, end=(610, 12)), camera={"center": [118.0, 33.0], "zoom": 4.2},
            entities=[])
    st.state("r-east", active=True, line=chain(E1, E2, E3))
    st.state("hanoi", active=True)
    st.state("seoul", active=True)
    st.state("nara", active=True)
    st.put("east", start=list(LUOYANG), at=list(NARA), move="spread", via=E1[1:] + E2[1:] + E3[1:-1])
    conj(st)

    st.step("silk-road", "Along the Silk Road to Gilgit", "6th to 7th century", """Westward, paper followed the oases. It was in use at Dunhuang by 150, at Loulan by 200 and at Turpan by 399, and papermaking is recorded at Gilgit in the Karakoram by the 6th century. In India paper use appears in the second half of the 7th, mentioned by Chinese Buddhist pilgrims and some Indian Buddhists. A second road from China through Tibet and Nepal is thought likely around the mid-7th century, when Buddhist monks could travel freely across the Tibetan Empire. Which way paper really went is not settled. The caravan road to Dunhuang and the branch to Gilgit by the southern Taklamakan roads are both reconstructions.""",
            date=when(501, end=(700, 12)), camera={"center": [88.0, 38.0], "zoom": 3.8},
            entities=[ent("Tibetan Empire", "Q2431480", role="empire of the proposed road to India"), ent("Dunhuang", "Q319114", role="oasis on the road west")])
    st.hide("east")
    st.state("r-silk", active=True, line=chain(S1))
    st.state("r-south", active=True, line=chain(S2))
    st.state("gilgit", active=True)
    st.state("turpan", active=True)
    st.put("paper", at=list(DUNHUANG), move="spread", via=S1[1:-1])
    conj(st)
    st.put("south", start=list(DUNHUANG), at=list(GILGIT), move="spread", via=S2[1:-1])
    conj(st)

    st.step("talas", "Samarkand and the Talas story", "751", """In July 751 a Tang army under Gao Xianzhi was beaten near the Talas River by an Abbasid army and Karluk mercenaries. The 11th-century Persian historian al-Thaʽalibi wrote that Chinese prisoners taken there began papermaking at Samarkand. The art historian Jonathan Bloom judges this unlikely to be factual. Du Huan, a captive who came home, listed weavers, painters, goldsmiths and silversmiths among the prisoners but no papermakers. Bloom holds that paper was used in Samarkand decades before the battle, and paper texts in Sogdian, Arabic and Chinese found near Panjakent likely predate the Muslim conquest. Buddhist merchants and monks probably aided the craft in Central Asia, and Bloom calls the prisoner story probably metaphorical.""",
            date=when(751, 7, end=(751, 9)), camera={"center": [70.0, 40.5], "zoom": 5.0},
            entities=[ent("Battle of Talas", "Q492415", role="the traditional hinge of the story"), ent(*TANG, show=True), ent(*ABB, show=True),
                      ent("Samarkand", "Q5753", role="Sogdian city and paper centre"), ent("Panjakent", "Q630805", role="site of early paper texts")])
    st.hide("south")
    st.state("r-silk", line=chain(S1, S3))
    st.state("talas", active=True)
    st.state("samarkand", active=True)
    st.state("panjakent", active=True)
    st.state("r-central", active=True, area=hull(SAMARKAND, PANJAKENT, TALAS, (66.0, 41.0), km=70))
    st.put("paper", at=list(SAMARKAND), move="spread", via=S3[1:-1])
    conj(st)
    st.note(TALAS, "Tang army defeated, 751", "clash")

    st.step("baghdad", "Paper in the Abbasid capital", "793 to 795", """The Abbasid caliphate made paper an instrument of government. Records place papermaking at Baghdad by 793, and scholars identify mills there in 794 and 795, likely worked by people or animals. Ibn Khaldun says parchment was rare and correspondence across Islamic lands had grown so much that the grand vizier al-Fadl ibn Yahya ordered paper made to replace it. Baghdad set aside neighbourhoods for papermaking, and its paper market, the Suq al-Warraqin, had more than a hundred paper and book shops. Chinese paper was mostly made of bast fibres, Islamic paper mostly of rags; Bloom takes this to mean papermakers had been active in Central Asia for quite some time.""",
            date=when(793, end=(795, 12)), camera={"center": [55.0, 36.0], "zoom": 4.2},
            entities=[ent(*ABB, role="patron of the paper industry", show=True), ent("Baghdad", "Q1530", role="capital and paper market")])
    st.state("r-isl1", active=True, line=chain(I1))
    st.state("baghdad", active=True)
    st.state("r-islam", active=True, area=hull(SAMARKAND, MERV, BAGHDAD, (51.4, 35.7), km=90))
    st.put("paper", at=list(BAGHDAD), move="spread", via=I1[1:-1])
    conj(st)

    st.step("egypt", "Damascus, Cairo and the markets", "about 900 to 1035", """By about 900 paper was being made in Egypt, and it was also made in Syria, at Damascus and Aleppo. Cairo was founded in 969 and became the Fatimid capital in 973; in 1035 the Persian traveller Nasir Khusraw saw its shopkeepers wrap vegetables, spices and hardware in paper for customers. Samarkand kept its name for quality, and some Egyptian ministers still ordered their paper from there. By 981 paper had reached Armenian and Georgian monasteries in the Caucasus. From the First Crusade of 1096 wars interrupted papermaking at Damascus, while Egypt went on with thicker paper and Iran became the centre of thinner paper. Cairo's location is approximated by the modern city, not the earlier Fustat.""",
            date=when(900, end=(1035, 12)), camera={"center": [38.0, 33.0], "zoom": 4.6},
            entities=[ent("Fatimid Caliphate", "Q160307", role="caliphate with its capital at Cairo from 973"), ent("Cairo", "Q85", role="city whose markets wrapped goods in paper")])
    st.state("r-isl2", active=True, line=chain(I2))
    st.state("damascus", active=True)
    st.state("cairo", active=True)
    st.state("r-islam", area=hull(SAMARKAND, MERV, BAGHDAD, DAMASCUS, CAIRO, (51.4, 35.7), km=90))
    st.put("paper", at=list(CAIRO), move="spread", via=I2[1:-1])
    conj(st)

    st.step("iberia", "Fez, Xàtiva and Toledo", "1056 to 1150", """The oldest known paper document in Europe, the 11th-century Mozarab Missal of Silos, probably used paper made in the Islamic part of the peninsula, and the first recorded Iberian paper mill stood at Xàtiva in 1056. Papermaking is reported at Toledo as early as 1085 and was firmly established at Xàtiva by 1150. Papermaking reached Europe from the Islamic world. Across the strait, papermaking is recorded at Fez around 1100, later than at Xàtiva. The North African road is a reconstruction joining the dated places.""",
            date=when(1056, end=(1150, 12)), camera={"center": [0.0, 36.0], "zoom": 4.6},
            entities=[])
    st.state("r-isl3", active=True, line=chain(I3))
    st.state("r-isl4", active=True, line=chain(I4))
    st.state("fez", active=True)
    st.state("xativa", active=True)
    st.state("toledo", active=True)
    st.state("r-iberia", active=True, area=hull(XATIVA, TOLEDO, (-3.6, 37.18), (-4.4, 37.5), km=70))
    st.put("paper", at=list(TOLEDO), move="spread", via=I3[1:] + I4[:-1])
    conj(st)

    st.step("india", "Kashmir, Sind and Hindustan", "1089 to 1289", """In the east the road of paper turned south. The oldest Sanskrit paper manuscript, a Shatapatha Brahmana, was found in Kashmir and dated 1089, and Jain scribes in Gujarat used paper from around the 12th century, though palm leaf and birch bark stayed the preferred writing surfaces. Arabic fragments from the ruins of Mansura, destroyed about 1030, confirm paper in Sind. Amir Khusrau of the Delhi Sultanate mentions papermaking in 1289. Bark paper in Bengal, praised by Ma Huan in the 15th century, suggests a second route from China through Tibet and Nepal. The route from Gilgit is a reconstruction of one possible path.""",
            date=when(1089, end=(1289, 12)), camera={"center": [74.0, 31.0], "zoom": 4.6},
            entities=[ent("Amir Khusrau", "Q207817", role="mentions papermaking, 1289"), ent("Delhi Sultanate", "Q229411", role="the sultanate of Amir Khusrau")])
    st.state("r-south", line=chain(S2, SOUTH2))
    st.state("srinagar", active=True)
    st.state("mansura", active=True)
    st.state("delhi", active=True)
    st.hide("paper")
    st.put("south", start=list(GILGIT), at=list(DELHI), move="spread", via=SOUTH2[1:-1])
    conj(st)

    st.step("italy", "The Italian towns", "13th century", """In the 1200s papermaking reached Italy: mills were set up at Amalfi, Fabriano and Treviso, and in other Italian towns by 1340. The craftsmen of Fabriano added stamping hammers driven by waterwheels adapted from fulling mills, sizing with glue boiled from scraps of animal skin, and watermarks made with metal wires on the mould. Their paper could compete with parchment, and as papermaking centres multiplied in late 13th-century Italy the price of paper fell to a sixth of that of parchment. One account says Arab prisoners settled at Borgo Saraceno, in the province of Ferrara, taught the Fabriano artisans. The sea route from Xàtiva is a guess; no route is recorded.""",
            date=when(1201, end=(1340, 12)), camera={"center": [10.0, 41.5], "zoom": 4.8},
            entities=[])
    st.state("r-sea", active=True, line=sea_chain(SEA))
    st.state("r-italy", active=True, line=chain(IT))
    st.state("amalfi", active=True)
    st.state("fabriano", active=True)
    st.state("r-italia", active=True, area=hull(FABRIANO, AMALFI, (12.5, 41.9), (11.34, 44.49), km=60))
    st.put("paper", at=list(FABRIANO), move="spread", via=[(-0.2, 39.2), (4.0, 38.9), (9.5, 38.0), (12.5, 38.6), (14.3, 40.2), AMALFI, (14.25, 40.85), (12.5, 41.9)], start=list(TOLEDO))
    conj(st)

    st.step("xativa-mill", "A water-powered mill at Xàtiva", "1282", """In 1282 Peter III of Aragon issued a decree for a royal mill, a true water-driven molendinum, at the paper centre of Xàtiva. It is the first clear evidence of a water-powered paper mill. The Mudéjar Muslim community of the town's Moorish quarter ran it, but some local Muslim papermakers seem to have resented it: the decree guaranteed their right to go on beating the pulp by hand and exempted them from work in the new mill. Donald Hill found a possible earlier reference to a water-powered paper mill at Samarkand in the 11th-century work of al-Biruni, but judged the passage too brief to be certain.""",
            date=when(1282), camera={"center": [-0.5, 39.0], "zoom": 6.5},
            entities=[ent(*ARAGON, role="king Peter III issued the decree", show=True)])
    st.hide("south")
    st.hide("paper")
    st.state("xativa", active=True, state="new")
    st.note(XATIVA, "Royal paper mill decreed, 1282", "event")

    st.step("north", "Troyes, Holland and Nuremberg", "1340 to 1390", """From the middle of the 1300s papermaking spread north of the Alps. Paper was being made at Troyes by 1348 and in Holland sometime around 1340 to 1350. In 1390 the merchant Ulman Stromer set up a mill at Nuremberg; it was later depicted in the Nuremberg Chronicle. The timing met the woodcut prints, which moved from cloth to paper. The overland route through Lombardy, Lyon and the Rhine is reconstructed from the dated towns; no road is recorded.""",
            date=when(1340, end=(1390, 12)), camera={"center": [8.0, 47.0], "zoom": 4.8},
            entities=[ent("Nuremberg", "Q2090", role="mill of Ulman Stromer, 1390")])
    st.state("r-north", active=True, line=chain(N1, N2))
    st.state("troyes", active=True)
    st.state("nuremberg", active=True)
    st.state("r-europe", active=True, area=hull(TROYES, NUREMBERG, (7.69, 45.07), (9.19, 45.46), km=70))
    st.put("paper", start=list(FABRIANO), at=list(NUREMBERG), move="spread", via=N1[1:] + N2[1:-1])
    conj(st)

    st.step("europe-1500", "Paper across Europe", "1432 to 1500", """By the end of the story paper had become a general European material. There was a paper mill in Switzerland by 1432, and papermaking reached Austria by 1469 and Poland by 1491. John Tate set up the first English mill near Hertford about 1490, though the first commercially successful mill in Britain came only in 1588. Russia, Denmark and Sweden followed after 1500, beyond this story. Rag paper stayed the norm until wood pulp came in 1843. The routes to Krakow and Hertford are only plausible paths, the sites used for Austria and Poland are only plausible places, and the town of the Swiss mill is not named.""",
            date=when(1432, end=(1500, 12)), camera={"center": [10.0, 49.0], "zoom": 4.2},
            entities=[ent("Nuremberg", "Q2090", role="mill of Ulman Stromer, 1390")])
    st.state("r-north", line=chain(N1, N2, NORTH))
    st.state("r-isles", active=True, line=chain(ISLES))
    st.state("krakow", active=True)
    st.state("hertford", active=True)
    st.state("vienna", active=True)
    st.state("r-europe", area=hull(TROYES, NUREMBERG, VIENNA, KRAKOW, (7.69, 45.07), (7.59, 47.56), km=80))
    st.put("north", start=list(NUREMBERG), at=list(KRAKOW), move="spread", via=NORTH[1:-1])
    conj(st)
    st.put("isles", start=list(TROYES), at=list(HERTFORD), move="spread", via=ISLES[1:-1])
    conj(st)

    features = [
        city("luoyang", LUOYANG, "Luoyang", name="Luoyang", qid=None),
        city("dunhuang", DUNHUANG, "Dunhuang", name="Dunhuang", qid="Q319114"),
        city("hanoi", HANOI, "Vietnam (3rd c.)"),
        city("seoul", SEOUL, "Korea (4th c.)"),
        city("nara", NARA, "Japan (5th-7th c.)"),
        city("turpan", TURPAN, "Turpan (399)", name="Turpan", qid=None),
        city("gilgit", GILGIT, "Gilgit (by 6th c.)"),
        site("talas", TALAS, "Talas, 751", "Battle of Talas", "Q492415"),
        city("samarkand", SAMARKAND, "Samarkand", name="Samarkand", qid="Q5753"),
        city("panjakent", PANJAKENT, "Panjakent", name="Panjakent", qid="Q630805"),
        city("baghdad", BAGHDAD, "Baghdad (793)", name="Baghdad", qid="Q1530", kind="market"),
        city("damascus", DAMASCUS, "Damascus", name="Damascus", qid=None),
        city("cairo", CAIRO, "Cairo", name="Cairo", qid="Q85", kind="market"),
        city("fez", FEZ, "Fez (about 1100)", name="Fez", qid=None),
        city("xativa", XATIVA, "Xàtiva (1056, 1282)", name="Xàtiva", qid=None, kind="market"),
        city("toledo", TOLEDO, "Toledo (1085)", name="Toledo", qid=None),
        city("srinagar", SRINAGAR, "Kashmir (1089)"),
        city("mansura", MANSURA, "Mansura (Sind)"),
        city("delhi", DELHI, "Delhi Sultanate (1289)"),
        city("amalfi", AMALFI, "Amalfi", name="Amalfi", qid=None, kind="port"),
        city("fabriano", FABRIANO, "Fabriano", name="Fabriano", qid=None, kind="market"),
        city("troyes", TROYES, "Troyes (1348)", name="Troyes", qid=None),
        city("nuremberg", NUREMBERG, "Nuremberg (1390)", name="Nuremberg", qid="Q2090", kind="market"),
        city("vienna", VIENNA, "Austria (1469)"),
        city("krakow", KRAKOW, "Poland (1491)"),
        city("hertford", HERTFORD, "Hertford (about 1490)"),
        march("r-east", "Paper to Korea and Japan", chain(E1, E2, E3), route_kind="trade"),
        march("r-silk", "Silk Road to Samarkand", chain(S1, S3), route_kind="trade"),
        march("r-south", "Karakoram and India branch", chain(S2, SOUTH2), route_kind="trade"),
        march("r-isl1", "Samarkand to Baghdad", chain(I1), route_kind="trade"),
        march("r-isl2", "Baghdad to Cairo", chain(I2), route_kind="trade"),
        march("r-isl3", "Along North Africa to Fez", chain(I3), route_kind="trade"),
        march("r-isl4", "Into al-Andalus", chain(I4), route_kind="trade"),
        march("r-sea", "Sea route to Italy", sea_chain(SEA), route_kind="trade"),
        march("r-italy", "Amalfi to Fabriano", chain(IT), route_kind="trade"),
        march("r-north", "Italy to Nuremberg and Poland", chain(N1, N2, NORTH), route_kind="trade"),
        march("r-isles", "To England", chain(ISLES), route_kind="trade"),
        region("r-china", "spread", "Han paper heartland", hull(LUOYANG, DUNHUANG, (121.0, 37.2), (104.0, 30.5), km=80), side="p"),
        region("r-central", "spread", "Central Asian paper area", hull(SAMARKAND, PANJAKENT, TALAS, (66.0, 41.0), km=70), side="p"),
        region("r-islam", "spread", "Islamic paper lands", hull(SAMARKAND, MERV, BAGHDAD, DAMASCUS, CAIRO, (51.4, 35.7), km=90), side="p"),
        region("r-iberia", "spread", "Paper in al-Andalus", hull(XATIVA, TOLEDO, (-3.6, 37.18), (-4.4, 37.5), km=70), side="p"),
        region("r-italia", "spread", "Paper in Italy", hull(FABRIANO, AMALFI, (12.5, 41.9), (11.34, 44.49), km=60), side="p"),
        region("r-europe", "spread", "Paper in northern Europe", hull(TROYES, NUREMBERG, (7.69, 45.07), (9.19, 45.46), km=70), side="p"),
    ]
    return st.doc(
        schema=3, slug="paper", kind="diffusion",
        entity={"name": "Paper", "wikidata": "Q11472"},
        title="Paper: from Luoyang to Europe, 105-1500", date_label="105-1500", year=105,
        period={"start": {"year": 105}, "end": {"year": 1500}},
        camera={"center": [60.0, 38.0], "zoom": 2.6},
        intro="""Paper began in China. Archaeology shows paper-like sheets in the 2nd century BCE, but tradition gives the decisive recipe to Cai Lun, a Han court official, in 105 CE. It was cheap, light and easy to carry, and over the next 1,400 years it crossed Asia and the Mediterranean to Europe. It reached Vietnam, Korea and Japan, passed west through the oases to Samarkand, became a tool of the Abbasid state at Baghdad, and went on to Egypt, Syria, the Muslim towns of Spain and Morocco. In the 1200s Italian mills such as Fabriano added water-driven hammers and watermarks, and in the 1300s the craft reached France and Germany. The story follows the dated stages of that spread; the roads between them are only guessed.""",
        outcome="By 1500 paper was made from China to England. In Europe it first coexisted with parchment and eventually replaced it, as it had replaced papyrus in the Islamic world.",
        uncertainty="All routes, and the areas and movements given for the spread of the craft, are reconstructions joining dated places. The Talas tale of Chinese prisoners founding Samarkand paper is disputed: Jonathan Bloom calls it unlikely and holds that paper was used at Samarkand decades before 751; the Panjakent texts and Du Huan's list of captive craftsmen also weigh against it. Dates for Vietnam, Korea, Japan, Gilgit and Fez are rough, and Fez is dated after Xàtiva. The Spain-to-Italy link and the Tibet route to India are unproven. One account dates water-powered pulp mills at Samarkand to the 8th century, but clear evidence of a water-powered paper mill begins only in 1282. Papermaking is dated in Holland to about 1340-1350 but in the Netherlands to 1586. One account also calls Ulman Stromer's Nuremberg mill of 1390 the first paper mill north of the Alps, though paper was being made at Troyes by 1348.",
        legend=[{"swatch": "#b45309", "label": "Route of the technique (reconstructed)", "style": "line"},
                {"swatch": "#d97706", "label": "Area where paper was made (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Place with dated paper evidence", "style": "dot"}],
        sources=[{"title": "History of paper - Wikipedia", "url": "https://en.wikipedia.org/wiki/History_of_paper", "kind": "web"},
                 {"title": "Paper - Wikipedia", "url": "https://en.wikipedia.org/wiki/Paper", "kind": "web"}],
        sides=[{"id": "p", "name": "Papermaking", "color": "#b45309"}],
        units=[{"id": "paper", "side": "p", "kind": "caravan", "label": "Papermaking technique"},
               {"id": "east", "side": "p", "kind": "group", "label": "Paper to Korea and Japan"},
               {"id": "south", "side": "p", "kind": "group", "label": "Paper to India"},
               {"id": "north", "side": "p", "kind": "group", "label": "Paper to Poland"},
               {"id": "isles", "side": "p", "kind": "group", "label": "Paper to England"}],
        features=features,
    )
