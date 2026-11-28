"""Mali Empire, 1235-1610 — map story builder (schema 3, expansion).
Sources: Wikipedia articles Mali Empire, Mansa Musa, Songhai Empire, Battle of Tondibi, read through brief/research.
Anchors: Kangaba, Niani, Kirina, Timbuktu, Gao, Djenne, Oualata, Cairo, Mecca, Medina from P625 or OSM points.
Reconstructed: every route, the extent hulls, Taghaza and Tondibi positions, the hajj road across the Sahara."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

KANGABA = (-8.417, 11.933)
NIANI = (-8.384, 11.380)
KIRINA = (-8.152, 12.306)
TIMBUKTU = (-2.999, 16.773)
GAO = (-0.05, 16.267)
DJENNE = (-4.55, 13.9)
WALATA = (-7.023, 17.298)
TAKRUR = (-14.584, 16.584)
TAGHAZA = (-5.0, 23.6)
CAIRO = (31.236, 30.044)
MECCA = (39.826, 21.4225)
MEDINA = (39.611, 24.471)
TONDIBI = (-0.22, 16.66)
KAABU = (-14.5, 12.2)
BAMBUK = (-11.5, 13.5)
DIAFUNU = (-10.6, 15.0)
WULI = (-13.9, 13.55)

OUT1 = [NIANI, (-6.0, 15.0), WALATA]
OUT2 = [WALATA, (-3.0, 22.0), (7.0, 27.0), (20.0, 29.0), CAIRO]
OUT3 = [CAIRO, (34.0, 28.0), MEDINA, MECCA]
BACK = [MECCA, (35.0, 27.0), CAIRO, (20.0, 28.0), (5.0, 24.0), GAO]

MALI = ("Mali Empire", "Q184536")
SOSSO = ("Sosso", "Q13099593")
SONGHAI = ("Songhai Empire", "Q202687")
TAKRUR_E = ("Takrur", "Q2272880")
JOLOF = ("Jolof Empire", "Q760893")


def build() -> dict:
    st = Story()

    st.step("kirina", "Kirina and the Mande alliance", "c. 1235", """Sundiata Keita, son of the faama of Niani, spent years in exile before leading a combined army of Mema, Wagadou and the Mandinka city-states against the Sosso kingdom of Soumaoro Kante, who had come to power in 1203 and reportedly conquered much of Manden. The Sosso army was beaten at Kirina in about 1235. Sundiata was then declared mansa over the twelve kingdoms of Manden, and the alliance became the Mali Empire. Oral tradition and the Arabic chroniclers disagree on the details; the march from near Kangaba, where his base of Dakajalan may have stood, is reconstructed.""",
            date=when(1235), camera={"center": [-8.4, 12.2], "zoom": 6.2},
            entities=[ent(*MALI, role="the empire founded", show=True), ent(*SOSSO, role="defeated rival", show=True),
                      ent("Sundiata Keita", "Q175772", role="founder"), ent("Battle of Kirina", "Q1319855", role="decisive battle")])
    st.state("core", active=True, area=hull(KANGABA, NIANI, KIRINA, km=60))
    st.state("kangaba", active=True)
    st.state("niani", active=True)
    st.put("sundiata", start=list(KANGABA), at=list(KIRINA), move="march")
    conj(st)

    st.step("sundiata", "Sundiata's generals push the frontiers", "c. 1235-1255", """After Kirina, Sundiata's generals extended the new state outward. The sources name Kaabu in the west, Takrur, Oualata and Audaghost in the north, and the Soninke Wangara goldfields in the south as the limits they reached. Mali's gold wealth, though, came less from ruling the goldfields directly than from tribute and trade with the regions where gold was found. Where exactly the borders ran is not recorded, so the extent drawn here is a rough hull around the named places.""",
            date=when(1235, end=(1255,)), camera={"center": [-9.0, 14.0], "zoom": 5.0},
            entities=[ent(*MALI, show=True), ent(*TAKRUR_E, role="reached by the generals", show=True)])
    st.state("extent1", active=True, area=hull(KAABU, TAKRUR, WALATA, BAMBUK, NIANI, km=70))
    st.state("core", active=False)
    st.state("walata", active=True)
    st.state("takrur", active=True)
    st.hide("sundiata")
    st.put("armyw", start=list(NIANI), at=list(KAABU), move="march", via=[(-11.0, 12.0)])
    conj(st)

    st.step("sakura", "Succession and Sakura's coup", "1255-1285", """Sundiata died about 1255 and the succession is obscure: there was evidently a power struggle involving the great council and the hunter guilds. Some oral traditions agree with Ibn Khaldun that his son Wali, or Yerelinkon, succeeded him, and two more sons and a grandson reigned before 1285. In that year Sakura, a former slave of the royal family who had risen to general, seized the throne. He steadied the realm, added territory and drew more trade from North Africa, and he made the hajj in the reign of the Mamluk sultan al-Nasir Muhammad.""",
            date=when(1255, end=(1285,)), camera={"center": [-6.0, 14.0], "zoom": 4.6},
            entities=[ent(*MALI, show=True), ent("Sakura", "Q3025939", role="general and mansa")])
    st.state("extent1", area=hull(KAABU, TAKRUR, WALATA, BAMBUK, NIANI, DJENNE, km=80))
    st.state("djenne", active=True)
    st.hide("armyw")

    st.step("muhammad", "Muhammad's Atlantic voyages", "c. 1312", """Sakura's death returned the throne to Sundiata's line, and Qu was followed by his son Muhammad. By Musa's own account, Muhammad sent two expeditions into the Atlantic; the first was lost, and he led the second himself, leaving his cousin Kanku Musa in charge. He never returned, and about 1312 Musa was recognised as mansa. Some modern historians suspect Musa deposed him and devised the voyage story to explain his rise. No route is given, so no fleet is drawn; Musa is marked at Niani, one proposed site of the capital.""",
            date=when(1312), camera={"center": [-8.0, 13.0], "zoom": 5.0},
            entities=[ent(*MALI, show=True), ent("Mansa Musa", "Q309333", role="new mansa")])
    st.state("extent1", area=hull(KAABU, TAKRUR, WALATA, BAMBUK, NIANI, DJENNE, km=90))
    st.put("musa", start=list(NIANI), at=list(NIANI), move="march")

    st.step("conquests", "Timbuktu, Gao and Taghaza under Mali", "1324", """Musa's reign is often regarded as the height of Mali's power. He peaceably annexed Timbuktu in 1324, made Sankore into an Islamic university, built mosques and palaces at Timbuktu and Gao, and took the salt mine of Taghaza. Gao lay inside the empire too, but accounts differ on how: one account in Ibn Khaldun credits Musa's general Saghmanja, another dates it to Sakura's reign, and the Tarikh al-Sudan has Gao submit as Musa passed on his way home. Musa's wealth came chiefly from controlling and taxing the trade in salt from the north and gold from Bambuk and Bure in the south. The Taghaza position is approximate.""",
            date=when(1324, end=(1324,)), camera={"center": [-4.0, 16.0], "zoom": 4.8},
            entities=[ent(*MALI, show=True), ent("Mansa Musa", "Q309333", role="mansa")])
    st.state("extent1", active=False)
    st.state("extent2", active=True, area=hull(TAKRUR, TAGHAZA, GAO, DJENNE, NIANI, BAMBUK, KAABU, km=90))
    st.state("timbuktu", active=True, state="captured", by="mali")
    st.state("gao", active=True, state="captured", by="mali")
    st.state("taghaza", active=True, state="captured", by="mali")
    st.put("musa", at=list(TIMBUKTU), move="march", via=[(-6.0, 14.0), (-3.5, 15.0)])
    conj(st)
    st.hide("musa")

    st.step("hajjout", "The caravan crosses the Sahara", "1324", """Musa left for Mecca in 1324 with a vast entourage, leaving his son Muhammad to rule. Arabic chroniclers give wildly different counts of men and gold, such as thousands of slaves each carrying gold bars, and modern historians treat these as rhetoric. The caravan reached the outskirts of Cairo in July 1324, camped three days by the pyramids and entered the city on 19 July. The road from Niani, one proposed capital, by way of Walata and the central Sahara is a reconstruction; on the way out the sources fix only Cairo.""",
            date=when(1324, 7), camera={"center": [10.0, 21.0], "zoom": 3.4},
            entities=[ent(*MALI, show=True), ent("Cairo", "Q85", role="reached 19 July 1324")])
    st.state("route", active=True, line=chain(OUT1, OUT2))
    st.state("cairo", active=True)
    st.put("musa", start=list(NIANI), at=list(CAIRO), move="trade", via=OUT1[1:] + OUT2[1:-1])
    conj(st)

    st.step("hajjback", "Cairo, Mecca and the way home", "1324-1325", """Musa stayed about three months in Cairo, met the Mamluk sultan al-Nasir Muhammad after at first refusing to prostrate himself, and spent so much gold that the dinar fell in value; the effect is said to have lasted years. On 18 October he left with the official pilgrim caravan for Mecca, where a brawl between Malian and Turkic pilgrims ended when Musa persuaded his men to back down. On the way back to Cairo many of his people died of cold, hunger or bandit raids, and he had to borrow money. He brought home scholars, among them the poet Abu Ishaq al-Sahili and Maliki jurists. The Medina leg and the return road are reconstructed.""",
            date=when(1324, 10, end=(1325,)), camera={"center": [20.0, 23.0], "zoom": 3.0},
            entities=[ent(*MALI, show=True), ent("Mecca", "Q5806", role="goal of the pilgrimage")])
    st.state("route", line=chain(OUT1, OUT2, OUT3, BACK))
    st.state("mecca", active=True)
    st.put("musa", at=list(GAO), move="trade", via=OUT3[1:] + BACK[1:-1])
    conj(st)

    st.step("sulayman", "Sulayman and Ibn Battuta", "1352", """Musa's son Maghan I ruled only briefly before his uncle Sulayman took the throne. Sulayman's reign continued the golden age: he made a successful hajj and corresponded with Morocco and Egypt. The traveller Ibn Battuta reached Mali in July 1352 and left an eyewitness account of the court. Al-Umari, who gathered his account in Cairo after Musa's pilgrimage, described a realm eight months' journey across, from its coast at the mouth of the Senegal, with garrisons at Oualata, Timbuktu, Koumbi and Gao. The drawn extent is a hull around the named cities.""",
            date=when(1352, 7), camera={"center": [-6.0, 15.0], "zoom": 4.6},
            entities=[ent(*MALI, show=True), ent("Ibn Battuta", "Q7331", role="visitor")])
    st.state("extent2", area=hull(TAKRUR, TAGHAZA, GAO, DJENNE, NIANI, BAMBUK, KAABU, km=100))
    st.hide("musa")
    st.state("route", active=False)

    st.step("decline1", "Palace coups and lost provinces", "1360-1387", """After Sulayman died in 1360, short and troubled reigns followed, and the kankoro-sigui gained influence behind the throne. In the north of Senegambia the Jolof Empire was founded and grew strong. In the 1370s a war with Tuareg forces from Takedda devastated Gao, which broke free of Mali. Even so, at the death of Mansa Musa II in 1387 Mali was solvent and held everything except Gao and Jolof; one estimate still puts it at some 1,100,000 square kilometres forty years after Musa's reign. Only the loss of Gao is drawn.""",
            date=when(1360, end=(1387,)), camera={"center": [-7.0, 15.0], "zoom": 4.6},
            entities=[ent(*MALI, show=True), ent(*JOLOF, role="new rival in the west", show=True)])
    st.state("extent2", area=hull(TAKRUR, TAGHAZA, TIMBUKTU, DJENNE, NIANI, BAMBUK, KAABU, km=100))
    st.state("gao", state="contested")

    st.step("north", "Tuareg, Mossi and the Songhai", "1433-1477", """The 15th century stripped the northern provinces. In 1433-34 the Tuareg under Akil Ag-Amalwal took Timbuktu, and Oualata fell three years later. Songhai conquered Mema in 1465, then took Timbuktu from the Tuareg in 1468 under Sunni Ali Ber, and in 1473 he starved Djenne into surrender after a seven-year siege. In 1477 the Mossi emperor Naba Nassere raided Macina and conquered it together with the old province of Wagadou. Mali kept the south and west, but the Niger bend and the desert edge had passed to others.""",
            date=when(1433, end=(1477,)), camera={"center": [-4.0, 15.5], "zoom": 4.6},
            entities=[ent(*MALI, show=True), ent(*SONGHAI, role="rising rival", show=True)])
    st.state("extent2", area=hull(BAMBUK, KAABU, NIANI, DIAFUNU, km=110))
    st.state("timbuktu", state="captured", by="rivals")
    st.state("djenne", state="captured", by="rivals")
    st.state("gao", state="captured", by="rivals")
    st.state("walata", state="captured", by="rivals")
    st.put("songhai", start=list(GAO), at=list(TIMBUKTU), move="march")
    conj(st)

    st.step("portugal", "Appeals to Portugal; Songhai bites deeper", "1487-1514", """Mansa Mahmud Keita II tried diplomacy to hold back the tide. Portuguese envoys Pero d'Evora and Goncalo Enes came in 1487, and in 1493 he sent an envoy proposing an alliance against Tenguella, which came to nothing. In 1502 Askia Muhammad I's Songhai forces beat the Mali general Fati Quali Keita and took the province of Diafunu. Under Askia the salt mines of Taghaza also passed to Songhai. In 1514 the Denianke dynasty was founded in Takrur, and the Great Fulo kingdom began warring on Mali's remaining provinces.""",
            date=when(1487, end=(1514,)), camera={"center": [-8.0, 14.0], "zoom": 4.6},
            entities=[ent(*MALI, show=True), ent(*SONGHAI, show=True)])
    st.state("extent2", area=hull(BAMBUK, KAABU, NIANI, km=110))
    st.state("taghaza", state="captured", by="rivals")
    st.put("songhai", at=list(DIAFUNU), move="march", via=[(-6.0, 14.5)])
    conj(st)

    st.step("sack", "The capital sacked, then a recovery", "1544-1576", """In 1544 or 1545 a Songhai force under the kanfari Dawud, later Askia Daoud, sacked the Malian capital, though the Songhai did not hold it. Where that capital stood is disputed; it is drawn at Niani. Mali's fortunes seem to have improved later in the century. About 1550 it attacked Bighu to regain access to gold. Songhai authority over Bendugu and Kala declined by 1571, and Mali may have reasserted some authority there. The breakup of the Wolof Empire let Mali reassert authority over former subjects on the north bank of the Gambia, such as Wuli, by 1576. The comeback was brief.""",
            date=when(1544, end=(1576,)), camera={"center": [-9.0, 13.0], "zoom": 5.0},
            entities=[ent(*MALI, show=True), ent(*SONGHAI, show=True)])
    st.state("extent2", area=hull(BAMBUK, KAABU, NIANI, WULI, km=110))
    st.state("niani", state="burning")
    st.hide("songhai")
    st.put("dawud", start=list(DJENNE), at=list(NIANI), move="march")
    conj(st)

    st.step("end", "Tondibi, Jenne and the end", "1591-c. 1610", """In 1591 the Saadi army under Judar Pasha broke Songhai at Tondibi, with firearms deciding the day. Mahmud IV of Mali tried to exploit the collapse and attack Jenne. He sought allies, among them Bukar, governor of Kala, who secretly went over to the Moroccans. On 26 April 1599, the last day of Ramadan, Moroccan firearms and Bukar's treachery won the field, though Mahmud escaped. He died about 1610. Oral tradition says his three sons fought over Manden's remains, and no single Keita ruled it again, so the empire ended.""",
            date=when(1591, end=(1610,)), camera={"center": [-5.0, 14.0], "zoom": 4.4},
            entities=[ent(*MALI, show=True), ent(*SONGHAI, show=True),
                      ent("Battle of Tondibi", "Q589285", role="Songhai collapse, 1591"),
                      ent("Saadi dynasty", "Q1136188", role="conquerors of Songhai"),
                      ent("Judar Pasha", "Q2474917", role="Moroccan commander")])
    st.state("extent2", area=hull(KANGABA, NIANI, KIRINA, km=70))
    st.state("tondibi", active=True)
    st.hide("dawud")
    st.put("malia", start=list(NIANI), at=list(DJENNE), move="march", via=[(-6.0, 13.0)])
    conj(st)

    features = [
        city("kangaba", KANGABA, "Kangaba", name="Kangaba", qid="Q1031919", kind="city"),
        city("niani", NIANI, "Niani", name="Niani", qid="Q3339489", kind="city"),
        city("walata", WALATA, "Oualata", name="Oualata", qid="Q162281", kind="city"),
        city("takrur", TAKRUR, "Takrur", name="Takrur", qid="Q2272880", kind="city"),
        city("timbuktu", TIMBUKTU, "Timbuktu", name="Timbuktu", qid="Q9427", kind="city"),
        city("gao", GAO, "Gao", name="Gao", qid="Q188904", kind="city"),
        city("djenne", DJENNE, "Djenne", name="Djenne", qid="Q213507", kind="city"),
        city("taghaza", TAGHAZA, "Taghaza salt mine", name="Taghaza", kind="mine"),
        city("cairo", CAIRO, "Cairo", name="Cairo", qid="Q85", kind="city"),
        city("mecca", MECCA, "Mecca", name="Mecca", qid="Q5806", kind="city"),
        site("tondibi", TONDIBI, "Battle of Tondibi, 1591", "Battle of Tondibi", "Q589285"),
        region("core", "extent", "Manden heartland", hull(KANGABA, NIANI, KIRINA, km=60), side="mali"),
        region("extent1", "extent", "Mali under Sundiata and Sakura", hull(KAABU, TAKRUR, WALATA, BAMBUK, NIANI, km=70), side="mali"),
        region("extent2", "extent", "Mali at its height and after", hull(TAKRUR, TAGHAZA, GAO, DJENNE, NIANI, BAMBUK, KAABU, km=90), side="mali"),
        march("route", "Mansa Musa's hajj, 1324-25", chain(OUT1, OUT2), route_kind="pilgrimage"),
    ]
    return st.doc(
        schema=3, slug="mali-empire", kind="expansion",
        entity={"name": "Mali Empire", "wikidata": "Q184536"},
        title="Mali Empire, 1235-1610", date_label="1235-1610", year=1235,
        period={"start": {"year": 1235}, "end": {"year": 1610}},
        camera={"center": [-5.0, 15.0], "zoom": 4.2},
        intro="""The Mali Empire grew from a small Mandinka kingdom on the upper Niger into the largest state of medieval West Africa. It began about 1235, when Sundiata Keita defeated the Sosso king Soumaoro Kante at Kirina and was acclaimed mansa of the Manden kingdoms. Its generals soon reached the goldfields to the south and the desert-edge towns to the north. Under Mansa Musa it reached its territorial peak, taking in Timbuktu and Gao, and his pilgrimage to Mecca in 1324, passing through Cairo, made its wealth known across the Muslim world. From the 1430s Tuareg, Mossi and above all Songhai took the northern provinces, and the empire shrank to its Manden core before ending about 1610.""",
        outcome="Mali lost its north to Tuareg, Mossi and Songhai, its last attack failed at Jenne in 1599, and no Keita ruled all Manden after about 1610.",
        uncertainty="""The sources for early Mali are Arabic chronicles and oral tradition, which conflict on dates and succession. The site of the capital is disputed: Niani, drawn here, is one candidate, and several historians reject it for the 13th to 15th centuries. Every extent hull, the hajj road across the Sahara, the Medina leg and return, and all army marches are reconstructions, not traced routes. Taghaza, Diafunu, Wuli and the Tondibi site are approximate points. The hajj size and gold figures are literary. Gao is lost in the 1370s in one account and taxed by Mali until about the 1430s in another. The Atlantic voyages rest on Musa's own account, and Gao's annexation is credited to Sakura or to Musa. Dates such as 1235 for Kirina, 1312 for Musa's accession, 1325 or 1326 for his return and 1544 or 1545 for the sack are approximate or disputed.""",
        legend=[{"swatch": "#b45309", "label": "Mali's extent (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Mansa Musa's hajj (reconstructed)", "style": "line"}],
        sources=[{"title": "Mali Empire - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mali_Empire", "kind": "web"},
                 {"title": "Mansa Musa - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mansa_Musa", "kind": "web"},
                 {"title": "Songhai Empire - Wikipedia", "url": "https://en.wikipedia.org/wiki/Songhai_Empire", "kind": "web"}],
        sides=[{"id": "mali", "name": "Mali", "color": "#b45309", "polity": {"name": MALI[0], "wikidata": MALI[1]}},
               {"id": "rivals", "name": "Rivals of Mali", "color": "#7f1d1d", "polity": {"name": SONGHAI[0], "wikidata": SONGHAI[1]}}],
        units=[{"id": "sundiata", "side": "mali", "kind": "army", "label": "Sundiata's army"},
               {"id": "armyw", "side": "mali", "kind": "army", "label": "Generals to Kaabu"},
               {"id": "musa", "side": "mali", "kind": "caravan", "label": "Mansa Musa"},
               {"id": "songhai", "side": "rivals", "kind": "army", "label": "Songhai army"},
               {"id": "dawud", "side": "rivals", "kind": "army", "label": "Dawud's force"},
               {"id": "malia", "side": "mali", "kind": "army", "label": "Mahmud IV's army"}],
        features=features,
    )
