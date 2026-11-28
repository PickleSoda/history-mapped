"""Trans-Saharan trade, 300-1600 - map story builder (schema 3, trade_route).
Sources: Wikipedia "Trans-Saharan trade", "Mansa Musa", "Ghana Empire", "Battle of Tondibi", read through brief and research.
Anchors: towns and oases from their own P625 (Sijilmasa, Oualata, Aoudaghost, Koumbi Saleh, Timbuktu, Gao, Djenne,
Agadez, Bilma, Ghadames, Taghaza, Tripoli, Marrakesh, Murzuk, Cairo). Reconstructed: every caravan line (the sources name
termini and oases, not tracks), the empire extents, the Bure goldfield area, Mansa Musa's road to Cairo, the Tondibi site and
the Moroccan march. No trans-Pacific leg is involved."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region

SIJIL = (-4.28, 31.28)
TAGHAZA = (-4.2, 23.0)
TIMB = (-2.999, 16.773)
GAO = (-0.05, 16.267)
OUALATA = (-7.0235, 17.298)
AOUD = (-10.41, 17.424)
KOUMBI = (-7.971, 15.756)
DJENNE = (-4.55, 13.9)
AGADEZ = (7.991, 16.972)
BILMA = (12.919, 18.687)
MURZUK = (13.920, 25.914)
GHADAMES = (9.5, 30.133)
GHAT = (10.18, 24.96)
TRIPOLI = (13.178, 32.897)
MARRAKESH = (-7.989, 31.626)
CAIRO = (31.236, 30.044)
CHAD = (14.0, 13.3)          # Lake Chad shore, approximate
BURE = (-9.0, 11.2)          # gold-bearing country, approximate
BAMBUK = (-11.4, 13.4)       # approximate
HEART = (-8.0, 12.8)         # Mali heartland, approximate
TONDIBI = (-0.1, 16.7)       # conjectural: a short way north of Gao
TUAT = (0.3, 27.7)           # Touat oases, approximate
COAST = (-15.5, 12.0)        # West African coast, approximate

W1 = [SIJIL, (-6.5, 27.0), (-9.0, 22.0), AOUD]
W2 = [AOUD, (-9.2, 16.6), KOUMBI]
T1 = [SIJIL, (-4.3, 27.5), TAGHAZA]
T2 = [TAGHAZA, (-3.6, 20.0), TIMB]
E0 = [TRIPOLI, (13.5, 29.0), MURZUK]
E1 = [MURZUK, (14.0, 22.5), BILMA]
E2 = [BILMA, (13.5, 15.5), CHAD]
G1 = [GAO, (3.5, 19.5), GHAT, GHADAMES, (11.0, 31.5), TRIPOLI]
MUSA = [HEART, OUALATA, TUAT, GHADAMES, (20.0, 31.0), CAIRO]
SAADI = [MARRAKESH, (-5.5, 29.5), TAGHAZA, (-2.0, 19.0), TONDIBI]

GHANA = ("Ghana Empire", "Q206789")
MALI = ("Mali Empire", "Q184536")
SONGHAI = ("Songhai Empire", "Q202687")
ALMOR = ("Almoravid dynasty", "Q75613")
KANEM = ("Kanem-Bornu Empire", "Q1139762")
SAADIAN = ("Saadi dynasty", "Q1136188")
GARAM = ("Garamantes", "Q839034")


def build() -> dict:
    st = Story()

    st.step("camel", "Camels and the Garamantes road", "3rd century onwards", """The earliest evidence for domesticated camels in the
        region dates from the 3rd century. Berber users could now cross the whole width of the Sahara, though regular routes only
        formed later. Before them the Garamantes of the Fezzan, ruling from Germa, had long sold slaves and carried goods across the
        Murzuk road to the salt of Bilma, and Roman Tripoli and Lepcis taxed what arrived. Gold, ivory and slaves went north;
        salt, cloth and metal goods went south. The unit shown follows the eastern track, a reconstruction.""",
            date=when(300), camera={"center": [10.0, 24.0], "zoom": 4.3},
            entities=[ent(*GARAM, role="middlemen of the Fezzan", show=True)])
    st.state("e-route", active=True, line=chain(E1))
    for f in ("murzuk", "bilma", "tripoli"):
        st.state(f, active=True)
    st.put("e", start=list(MURZUK), at=list(BILMA), move="trade", via=E1[1:-1])
    conj(st)

    st.step("sijilmasa", "Islam and Sijilmasa", "8th century", """Regular trade began with the Islamic conversion of West Africa in the
        7th and 8th centuries. Sijilmasa, on the northern edge of the desert in Morocco and dated here to 757, became a main
        northern terminus. Berber merchants in North African towns met Islam, and by the 8th century Muslims were travelling to the
        Ghana Empire. A shared faith, shared law and Arabic as a trading language let strangers trust one another and added
        nodes to the network. The western line to Aoudaghost on the southern fringe is drawn as a reconstruction.""",
            date=when(757), camera={"center": [-6.0, 24.0], "zoom": 4.4},
            entities=[ent(*GHANA, role="southern partner", show=True)])
    st.hide("e")
    st.state("w-route", active=True, line=chain(W1))
    for f in ("sijilmasa", "aoudaghost"):
        st.state(f, active=True)
    st.put("w", start=list(SIJIL), at=list(AOUD), move="trade", via=W1[1:-1])
    conj(st)

    st.step("ghana", "Ghana and its gold", "830 onwards", """Ghana, or Wagadu, was a Sahelian empire in what is now south-east
        Mauritania and western Mali. Its dynasty first appears in writing in 830, and the cordoban al-Bakri described it in the 11th
        century. Its rise went together with the growth of the trade: northern economies were short of gold, while Ghana's
        neighbours had it in plenty. Many in Ghana turned to Islam, and the empire's trade is thought to have been favoured by
        it. The caravan now extends to Koumbi Saleh, with Oualata nearby on the Walata road.""",
            date=when(830), camera={"center": [-7.0, 20.0], "zoom": 4.3},
            entities=[ent(*GHANA, role="gold-trading empire", show=True)])
    st.state("w-route", line=chain(W1, W2))
    for f in ("koumbi", "oualata"):
        st.state(f, active=True)
    st.state("ghana-area", active=True, area=hull(KOUMBI, OUALATA, AOUD, DJENNE, km=60))
    st.put("w", at=list(KOUMBI), move="trade", via=W2[1:-1])
    conj(st)

    st.step("almoravids", "Taghaza salt for Sijilmasa dinars", "c. 1050", """Around 1050 Ghana lost Aoudaghost to the Almoravids, and
        new goldmines at Bure shifted the weight of the trade to the south. The salt pits of Taghaza rose to prominence under
        Almoravid hegemony. Slaves dug the slabs; caravans bought them with goods from Sijilmasa and hauled them south at a
        carriage fee of nearly 80 percent of the salt's value. Gold came back as bars, dust and blank coins, and Sijilmasa, at its
        peak in the 11th and 12th centuries, struck it into dinars.""",
            date=when(1050), camera={"center": [-4.0, 24.0], "zoom": 4.3},
            entities=[ent(*ALMOR, role="took Aoudaghost, held Taghaza", show=True), ent(*GHANA, show=True)])
    st.state("t-route", active=True, line=chain(T1))
    st.state("taghaza", active=True)
    st.state("aoudaghost", state="captured", by="n")
    st.put("salt", start=list(SIJIL), at=list(TAGHAZA), move="trade", via=T1[1:-1])
    conj(st)

    st.step("kanem", "The eastern road to Lake Chad", "from c. 1100", """In the east the Fezzan road ran from Tripoli through Murzuk
        and the Kawar valley to Bilma, whose rock salt was mined in great quantity, and on to the savanna north of Lake Chad. It was
        the shortest of the central routes; slaves and ivory went north for salt. The Kanem-Bornu Empire, dated from about 1100,
        grew on it. A researcher quoted by the article held that most traffic from the Mediterranean in two thousand years passed
        along this road. The Ghadames road joined Gao to Tripoli further west.""",
            date=when(1100), camera={"center": [11.0, 21.0], "zoom": 4.2},
            entities=[ent(*KANEM, role="lake Chad power", show=True)])
    st.state("e-route", line=chain(E0, E1, E2))
    st.state("chad-area", active=True, area=hull(CHAD, BILMA, (14.5, 15.0), km=70))
    st.put("e", start=list(BILMA), at=list(CHAD), move="trade", via=E2[1:-1])
    conj(st)

    st.step("mali", "Mali and the Niger bend", "1235 onwards", """Mali, a Muslim kingdom from its foundation, inherited the gold-salt
        trade. The Malinke of the south, benefiting from the Bure goldfields, were its builders, and the old territory of Ghana
        became a vassal. Slaves, kola nuts, cowries and beads moved too. The great cities of the Niger bend, Gao and Djenne among
        them, prospered, and Timbuktu in particular became known across Europe for its wealth. The salt caravan now reaches
        Timbuktu, where salt was exchanged for gold almost weight for weight.""",
            date=when(1235), camera={"center": [-4.0, 17.0], "zoom": 4.4},
            entities=[ent(*MALI, role="gold and salt power", show=True)])
    st.state("t-route", line=chain(T1, T2))
    for f in ("timbuktu", "gao", "djenne"):
        st.state(f, active=True)
    st.state("mali-area", active=True, area=hull(BAMBUK, BURE, DJENNE, GAO, TIMB, OUALATA, km=60))
    st.put("salt", at=list(TIMB), move="trade", via=T2[1:-1])
    conj(st)

    st.step("musa", "Mansa Musa's gold in Cairo", "1324", """Mansa Musa, ninth ruler of Mali, went on the pilgrimage to Mecca in 1324 with
        an enormous train and a vast supply of gold. His wealth rested on taxing the salt trade and on gold from Bambuk and Bure.
        In Cairo his open-handed giving is said to have moved the value of gold in Egypt and drew the attention of the Muslim world.
        By then Mali also held Gao and Timbuktu. Sources name Cairo, not the road, so the line over the desert is a
        reconstruction.""",
            date=when(1324), camera={"center": [10.0, 22.0], "zoom": 3.6},
            entities=[ent("Mansa Musa", "Q309333", role="ruler of Mali", show=False), ent(*MALI, show=True)])
    st.state("musa-route", active=True, line=chain(MUSA))
    st.state("tuat", active=True)
    st.state("ghadames", active=True)
    st.put("musa", start=list(HEART), at=list(CAIRO), move="trade", via=MUSA[1:-1])
    conj(st)

    st.step("battuta", "Ibn Battuta and the salt town", "c. 1352", """The traveller Ibn Battuta, who joined a caravan himself,
        recorded that the buildings of Taghaza were made of salt. He reckoned an average caravan at about 1,000 camels, though some
        were as large as 12,000. Berber guides, well paid, knew the wells and kept off desert raiders. The northbound unit now
        takes gold from Timbuktu back across Taghaza to Sijilmasa. His crossing is placed here near 1352 as the usual
        reconstruction; the article gives no date.""",
            date=when(1352), camera={"center": [-4.0, 23.0], "zoom": 4.3},
            entities=[ent("Ibn Battuta", "Q7331", role="travelled with a caravan", show=False)])
    st.hide("musa")
    st.put("salt", at=list(SIJIL), move="trade", via=[(-3.6, 20.0), TAGHAZA, (-4.3, 27.5)])
    conj(st)
    st.note(offset(TAGHAZA, east=60_000, north=0), "Houses built of salt", "event", conjectural=True)

    st.step("portuguese", "Ships begin to bypass the desert", "from 1445", """From 1445 the Portuguese set up trading bases on the West African
        coast, and by the early 16th century trade with Europeans was of first importance to West Africa. North Africa had declined
        politically and economically, and the desert crossing stayed long and risky. The sea offered a way for gold and slaves
        to go out without crossing the Sahara. The caravans carried on, but their share began to shrink. The coastal note is placed
        loosely.""",
            date=when(1445), camera={"center": [-8.0, 16.0], "zoom": 4.2})
    st.hide("salt")
    st.note(COAST, "European coastal bases from 1445", "event", conjectural=True)

    st.step("songhai", "Songhai, Gao and Agadez", "1464 onwards", """The Songhai Empire, dated from 1464, rose around Gao on the middle
        Niger and took over the commerce of the bend. The Ghadames road ran north from Gao through Ghat and Ghadames to Tripoli,
        while the Tuareg town of Agadez grew on a more easterly line and later served the road to Bilma. Salt, slaves and gold
        still flowed, and Timbuktu stayed rich. The caravan unit shown carries goods from Gao to the Mediterranean; the line is a
        reconstruction.""",
            date=when(1464), camera={"center": [5.0, 22.0], "zoom": 3.9},
            entities=[ent(*SONGHAI, role="Niger-bend empire", show=True)])
    st.state("g-route", active=True, line=chain(G1))
    for f in ("agadez", "ghat"):
        st.state(f, active=True)
    st.state("songhai-area", active=True, area=hull(GAO, TIMB, DJENNE, AGADEZ, km=70))
    st.put("g", start=list(GAO), at=list(TRIPOLI), move="trade", via=G1[1:-1])
    conj(st)

    st.step("tondibi", "Tondibi: Morocco crosses the desert", "March 1591", """The Saadi sultan Ahmad al-Mansur sent an expedition under
        Judar Pasha from Morocco across the Sahara, and it defeated Askia Ishaq II of Songhai at Tondibi in 1591. Troops then
        attacked Timbuktu, Gao and other trading centres, destroying property and exiling prominent citizens. This was the
        major blow to the trade: the cities lost much of their weight and the resulting enmity cut commerce further. The
        battle site and the line of march are conjectural.""",
            date=when(1591, 3), camera={"center": [-3.0, 22.0], "zoom": 4.2},
            entities=[ent(*SAADIAN, role="invaded Songhai", show=True), ent(*SONGHAI, show=True),
                      ent("Battle of Tondibi", "Q589285", role="decisive battle")])
    st.state("saadi-route", active=True, line=chain(SAADI))
    st.state("marrakesh", active=True)
    st.state("tondibi", active=True)
    st.state("timbuktu", state="captured", by="s")
    st.state("gao", state="captured", by="s")
    st.put("saadi", start=list(MARRAKESH), at=list(TONDIBI), move="march", via=SAADI[1:-1])
    conj(st)

    st.step("aftermath", "After Tondibi", "c. 1600", """Trade went on after 1591, much reduced. The slave traffic, estimated at about 5,000
        people a year over 1,250 years by one historian, was mostly carried after the 16th century, and the Fezzan road to
        Chad remained its main line. Slaves served as domestic servants, concubines and soldiers in North Africa. Gold, however,
        no longer streamed through Timbuktu as before. The eastern unit shown carries captives north to Tripoli; this
        average is an estimate, not a count.""",
            date=when(1600), camera={"center": [9.0, 23.0], "zoom": 4.0})
    st.hide("saadi")
    st.put("e", start=list(CHAD), at=list(TRIPOLI), move="trade", via=[BILMA, MURZUK])
    conj(st)

    features = [
        city("sijilmasa", SIJIL, "Sijilmasa", name="Sijilmasa", qid="Q1334331", kind="market"),
        city("aoudaghost", AOUD, "Aoudaghost", name="Aoudaghost", qid="Q616309", kind="market"),
        city("koumbi", KOUMBI, "Koumbi Saleh", name="Koumbi Saleh", qid="Q682728", kind="city"),
        city("oualata", OUALATA, "Oualata", name="Oualata", qid="Q162281", kind="market"),
        city("taghaza", TAGHAZA, "Taghaza", name="Taghaza", qid="Q966431", kind="mine"),
        city("timbuktu", TIMB, "Timbuktu", name="Timbuktu", qid="Q9427", kind="market"),
        city("gao", GAO, "Gao", name="Gao", qid="Q188904", kind="market"),
        city("djenne", DJENNE, "Djenne", name="Djenne", qid="Q213507", kind="market"),
        city("agadez", AGADEZ, "Agadez", name="Agadez", qid="Q320049", kind="market"),
        city("bilma", BILMA, "Bilma", name="Bilma", qid="Q863321", kind="mine"),
        city("murzuk", MURZUK, "Murzuk", name="Murzuk", kind="market"),
        city("ghadames", GHADAMES, "Ghadames", name="Ghadames", qid="Q192237", kind="market"),
        city("ghat", GHAT, "Ghat", name="Ghat", kind="market"),
        city("tuat", TUAT, "Touat oases", name="Touat", kind="market"),
        city("tripoli", TRIPOLI, "Tripoli", name="Tripoli", qid="Q3579", kind="port"),
        city("marrakesh", MARRAKESH, "Marrakesh", name="Marrakesh", qid="Q101625", kind="city"),
        city("tondibi", TONDIBI, "Tondibi (site conjectural)", name="Tondibi", kind="site"),
        march("e-route", "Fezzan road, Tripoli to Lake Chad", chain(E0, E1, E2), route_kind="trade"),
        march("w-route", "Western road, Sijilmasa to Koumbi Saleh", chain(W1, W2), route_kind="trade"),
        march("t-route", "Taghaza trail, Sijilmasa to Timbuktu", chain(T1, T2), route_kind="trade"),
        march("g-route", "Ghadames road, Gao to Tripoli", chain(G1), route_kind="trade"),
        march("musa-route", "Mansa Musa's road to Cairo, 1324", chain(MUSA), route_kind="pilgrimage"),
        march("saadi-route", "Saadi march to Tondibi, 1591", chain(SAADI), route_kind="campaign"),
        region("ghana-area", "extent", "Ghana, core area", hull(KOUMBI, OUALATA, AOUD, DJENNE, km=60), side="w"),
        region("chad-area", "extent", "Kanem-Bornu, Lake Chad area", hull(CHAD, BILMA, (14.5, 15.0), km=70), side="w"),
        region("mali-area", "extent", "Mali, c. 1324", hull(BAMBUK, BURE, DJENNE, GAO, TIMB, OUALATA, km=60), side="w"),
        region("songhai-area", "extent", "Songhai core", hull(GAO, TIMB, DJENNE, AGADEZ, km=70), side="w"),
    ]
    return st.doc(
        schema=3, slug="trans-saharan-trade", kind="trade_route",
        entity={"name": "Trans-Saharan trade", "wikidata": "Q465279"},
        title="Trans-Saharan trade, 300-1600", date_label="300-1600", year=300,
        period={"start": {"year": 300}, "end": {"year": 1600}},
        camera={"center": [3.0, 21.0], "zoom": 3.6},
        intro="""For about thirteen centuries caravans bound the Mediterranean world to the Niger and Lake Chad across the Sahara. Gold,
            ivory, slaves and kola went north; salt, cloth, beads, cowries and metal goods went south. The desert makes such a crossing
            worth while only where the gain outweighs the cost and danger, so the route follows oases, wells and a few salt and gold
            fields. This replay begins with the camel of the 3rd century, follows the routes through Sijilmasa, Taghaza, Timbuktu, Gao,
            Agadez and Bilma as Ghana, Mali and Songhai rise, and ends with the Moroccan invasion of 1591. Its caravan lines are
            drawn as plausible reconstructions.""",
        outcome="""Trade continued after 1591, but Timbuktu and Gao lost much of their weight; coastal shipping drew gold and slaves
            away from the desert roads.""",
        uncertainty="""All caravan lines (Fezzan road, Western road, Taghaza trail, Ghadames road) are reconstructions from named termini and oases,
            as are the Garamantes phase, Mansa Musa's road to Cairo, the Moroccan march and the Tondibi site, which the sources do not
            place. The empire areas and the Bure and Bambuk goldfield hulls are loose. Dates are rounded as sources give them; Ibn
            Battuta's 1352 crossing is not dated in the article. The estimated 5,000 slaves a year is one historian's average, and
            some scholars think the Roman-era scale was larger than the medieval one.""",
        legend=[{"swatch": "#b45309", "label": "Caravan road (reconstructed)", "style": "line"},
                {"swatch": "#15803d", "label": "West African realm (approximate)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Caravan", "style": "dot"}],
        sources=[{"title": "Trans-Saharan trade - Wikipedia", "url": "https://en.wikipedia.org/wiki/Trans-Saharan_trade", "kind": "web"},
                 {"title": "Mansa Musa - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mansa_Musa", "kind": "web"},
                 {"title": "Battle of Tondibi - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Tondibi", "kind": "web"}],
        sides=[{"id": "n", "name": "North African and Saharan merchants", "color": "#b45309"},
               {"id": "w", "name": "West African realms", "color": "#15803d"},
               {"id": "s", "name": "Saadi Morocco", "color": "#b91c1c", "polity": {"name": SAADIAN[0], "wikidata": SAADIAN[1]}}],
        units=[{"id": "e", "side": "n", "kind": "caravan", "label": "Eastern caravan"},
               {"id": "w", "side": "n", "kind": "caravan", "label": "Western caravan"},
               {"id": "salt", "side": "n", "kind": "caravan", "label": "Salt and gold caravan"},
               {"id": "g", "side": "w", "kind": "caravan", "label": "Ghadames caravan"},
               {"id": "musa", "side": "w", "kind": "expedition", "label": "Mansa Musa's pilgrimage"},
               {"id": "saadi", "side": "s", "kind": "army", "label": "Saadi expedition"}],
        features=features,
    )
