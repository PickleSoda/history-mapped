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
MUSA = [HEART, OUALATA, TUAT, GHADAMES, (20.0, 29.8), CAIRO]
BATTUTA = [SIJIL, (-4.3, 27.5), TAGHAZA, OUALATA]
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
        region dates from the 3rd century. Used by Berbers, they made contact across the whole width of the Sahara more regular,
        though regular trade routes only formed later. Before them the Garamantes of the Fezzan, ruling from Germa, controlled the
        eastern routes and took part in the slave trade; the road past Murzuk to the salt of Bilma bears their name. In the early
        Roman Empire Lepcis kept a slave market and the empire taxed the slave trade. Gold, ivory and slaves went north;
        salt, cloth and metal goods went south. The unit shown follows the eastern track, a reconstruction.""",
            date=when(300), camera={"center": [10.0, 24.0], "zoom": 4.3},
            entities=[ent(*GARAM, role="middlemen of the Fezzan", show=True)])
    st.state("e-route", active=True, line=chain(E1))
    for f in ("murzuk", "bilma", "tripoli"):
        st.state(f, active=True)
    st.put("e", start=list(MURZUK), at=list(BILMA), move="trade", via=E1[1:-1])
    conj(st)

    st.step("sijilmasa", "Islam and Sijilmasa", "8th century", """Regular trade began with the Islamic conversion of West Africa in the
        7th and 8th centuries. Sijilmasa, founded on the northern edge of the desert in Morocco in the wake of the Berber revolts
        against the Umayyads, became a main northern terminus. Berber merchants in North African towns met Islam, and by the 8th century Muslims were travelling to the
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
        Mauritania and western Mali. Its dynasty first appears in writing in 830, and the Cordoban scholar al-Bakri described it in the
        11th century. Its rise went together with the growth of the trade: northern economies were short of gold, while West
        African states such as Wangara had plenty of gold but needed salt. Many in Ghana turned to Islam, and the empire's trade is thought to have been favoured by
        it. The caravan now extends to Koumbi Saleh, with Oualata nearby on the Walata road.""",
            date=when(830), camera={"center": [-7.0, 20.0], "zoom": 4.3},
            entities=[ent(*GHANA, role="gold-trading empire", show=True)])
    st.state("w-route", line=chain(W1, W2))
    for f in ("koumbi", "oualata"):
        st.state(f, active=True)
    st.state("ghana-area", active=True, area=hull(KOUMBI, OUALATA, AOUD, km=60))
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
    st.state("aoudaghost", state="captured", by="a")
    st.put("salt", start=list(SIJIL), at=list(TAGHAZA), move="trade", via=T1[1:-1])
    conj(st)

    st.step("kanem", "The eastern road to Lake Chad", "11th century", """In the east the Fezzan road ran from Tripoli through Murzuk
        and the Kawar valley to Bilma, whose rock salt was mined in great quantity, and on to the savanna north of Lake Chad. It was
        the shortest of the central routes; slaves and ivory went north for salt. Kanem, round Lake Chad, is believed to have been
        founded around 700; in the 11th century it became a true empire by expanding to the Kawar oases, and through its control
        of the northern routes it exported ivory, slaves and animal products. One early 20th-century researcher wrote that most
        traffic from the Mediterranean coast in the last 2,000 years had passed along the Tripoli-Murzuk-Lake Chad road, though
        the eastern route was somewhat less efficient and rose to great prominence only in times of turmoil in the west, such as
        the Almohad conquests. The Ghadames road joined Gao to Tripoli further west.""",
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
    st.state("mali-area", active=True, area=hull(BAMBUK, BURE, HEART, km=80))
    st.put("salt", at=list(TIMB), move="trade", via=T2[1:-1])
    conj(st)

    st.step("musa", "Mansa Musa's gold in Cairo", "1324", """Mansa Musa, ninth ruler of Mali, went on the pilgrimage to Mecca in 1324 with
        an enormous train and a vast supply of gold. His wealth rested on taxing the salt trade and on gold from Bambuk and Bure.
        In Cairo his open-handed giving is said to have moved the value of gold in Egypt and drew the attention of the Muslim world.
        He is credited with bringing Gao and Timbuktu into the empire, though accounts differ on when and how Gao was taken. The line over
        the desert, by Oualata, the Touat oases and Ghadames, is a reconstruction.""",
            date=when(1324), camera={"center": [10.0, 22.0], "zoom": 3.6},
            entities=[ent("Mansa Musa", "Q309333", role="ruler of Mali", show=False), ent(*MALI, show=True)])
    st.state("musa-route", active=True, line=chain(MUSA))
    st.state("mali-area", area=hull(BAMBUK, BURE, DJENNE, GAO, TIMB, OUALATA, km=60))
    st.state("tuat", active=True)
    st.state("ghadames", active=True)
    st.put("musa", start=list(HEART), at=list(CAIRO), move="trade", via=MUSA[1:-1])
    conj(st)

    st.step("battuta", "Ibn Battuta and the salt town", "February 1352", """The traveller Ibn Battuta left Sijilmasa with a caravan
        in February 1352 and after 25 days reached the salt mines of Taghaza, where slaves of the Masufa tribe had made the buildings from
        slabs of salt and the town was awash with Malian gold. From the oasis of Tasarahla a Masufa scout went ahead
        to Oualata, and water was carried four days' journey out to meet the caravan, which took two months to cross the 1,600 km
        of desert. He put an average caravan at about 1,000 camels, though some were as large as 12,000, guided by highly paid
        Berbers who knew the desert and could protect it from other nomads. The line south from Taghaza to Oualata is a
        reconstruction.""",
            date=when(1352, 2), camera={"center": [-4.0, 23.0], "zoom": 4.3},
            entities=[ent("Ibn Battuta", "Q7331", role="travelled with a caravan", show=False)])
    st.hide("musa")
    st.state("musa-route", active=False)
    st.state("tuat", active=False)
    st.state("battuta-route", active=True, line=chain(BATTUTA))
    st.put("ib", start=list(SIJIL), at=list(OUALATA), move="trade", via=BATTUTA[1:-1])
    conj(st)
    st.note(offset(TAGHAZA, east=60_000, north=0), "Houses built of salt", "event", conjectural=True)

    st.step("portuguese", "Europeans on the West African coast", "from 1445", """Portuguese forays along the West African coast
        opened up avenues for trade between Europe and West Africa. European trading bases were set up on the coast from 1445, and
        by the early 16th century trade with Europeans was of prime importance to West Africa. North Africa had declined politically and economically, and the desert crossing stayed
        long and treacherous. The coastal note is placed loosely.""",
            date=when(1445), camera={"center": [-8.0, 16.0], "zoom": 4.2})
    st.hide("salt")
    st.hide("ib")
    st.state("battuta-route", active=False)
    st.note(COAST, "European coastal bases from 1445", "event", conjectural=True)

    st.step("songhai", "Songhai, Gao and Agadez", "1464 onwards", """Sonni Ali, who reigned from 1464, made Gao on the middle Niger
        the capital of the Songhai Empire; he took Timbuktu in 1468 and later Djenné, cities where urban trade flourished. Under
        Askia the Great trans-Saharan trade flourished and the salt mines of Taghaza came within the empire. Gold for salt remained
        the backbone of the trade; ivory, ostrich feathers and slaves went north for salt, horses, camels and cloth. The Ghadames
        road ran north from Gao through Ghat and Ghadames to Tripoli; the Tuareg town of Agadez had grown on a more easterly
        route, and the Songhai also made heavy use of the way through Agadez and Bilma to the Fezzan. The caravan unit shown carries goods from Gao to the Mediterranean; the line is a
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
        Judar Pasha from Morocco across the Sahara. Its forces captured and razed the salt mines of Taghaza, and on 13 March
        1591, near Tondibi just north of Gao, it defeated Askia Ishaq II of Songhai. Troops then attacked Timbuktu, Gao and other
        trading centres, destroying property and exiling prominent citizens. This was the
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

    st.step("aftermath", "After Tondibi", "c. 1600", """Trade went on after 1591, much reduced. Historian John Wright estimates an
        average of about 5,000 enslaved people a year over the 1,250 years of the trade, from the 7th to the 20th century, a total
        of between 6 and 7 million, most of them carried after the 16th century. They served mainly as domestic servants and
        concubines in wealthy families, and some in the armies of Egypt and Morocco. Kanem-Bornu took part in the trans-Saharan
        slave trade until the end of the 19th century; slaves from Bornu are first recorded in the Mediterranean in the 16th
        century. The eastern unit shown carries captives north to Tripoli; Wright's figure is an average, not a count.""",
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
        march("battuta-route", "Ibn Battuta's crossing, 1352", chain(BATTUTA), route_kind="trade"),
        march("saadi-route", "Saadi march to Tondibi, 1591", chain(SAADI), route_kind="campaign"),
        region("ghana-area", "extent", "Ghana, core area", hull(KOUMBI, OUALATA, AOUD, km=60), side="w"),
        region("chad-area", "extent", "Kanem-Bornu, Lake Chad area", hull(CHAD, BILMA, (14.5, 15.0), km=70), side="w"),
        region("mali-area", "extent", "Mali (approximate)", hull(BAMBUK, BURE, DJENNE, GAO, TIMB, OUALATA, km=60), side="w"),
        region("songhai-area", "extent", "Songhai (approximate)", hull(GAO, TIMB, DJENNE, AGADEZ, km=70), side="w"),
    ]
    return st.doc(
        schema=3, slug="trans-saharan-trade", kind="trade_route",
        entity={"name": "Trans-Saharan trade", "wikidata": "Q465279"},
        title="Trans-Saharan trade, 300-1600", date_label="300-1600", year=300,
        period={"start": {"year": 300}, "end": {"year": 1600}},
        camera={"center": [3.0, 21.0], "zoom": 3.6},
        intro="""Camel caravans bound the Mediterranean world to the Niger and Lake Chad across the Sahara, with the trade at its peak
            from the 8th century until the early 17th. Gold, ivory, slaves and kola went north; salt, cloth, beads, cowries and metal
            goods went south. Crossing such a desert, as Fernand Braudel points out, is worthwhile only when the expected gain
            outweighs the cost and the danger, and the routes were fixed by a sparse network of oases. This replay begins with the camel of the 3rd century, follows the routes through Sijilmasa, Taghaza, Timbuktu, Gao,
            Agadez and Bilma as Ghana, Mali and Songhai rise, and ends with the Moroccan invasion of 1591. Its caravan lines are
            drawn as plausible reconstructions.""",
        outcome="""Trade continued after 1591, much reduced: Timbuktu, Gao and the other trading centres fell sharply in importance,
            while trade with Europeans on the coast had already become of prime importance to West Africa.""",
        uncertainty="""All caravan lines (Fezzan road, Western road, Taghaza trail, Ghadames road) are reconstructions from named termini and oases,
            as are the Garamantes phase, Mansa Musa's road to Cairo by Oualata, the Touat oases and Ghadames, Ibn Battuta's leg from
            Taghaza to Oualata, and the Moroccan march, including its start at Marrakesh. The battle was fought near Tondibi, just
            north of Gao; the exact spot is not fixed. The battle is dated 13 March 1591, though it is also given
            as 1591-92. The empire areas and the Bure and Bambuk goldfield hulls are loose. Kanem is
            believed to have been founded around 700, though later and earlier dates have been proposed. How Mali came to hold Gao
            is disputed: the Tarikh al-Sudan has Gao and Timbuktu submit to Mansa Musa on his way home from Mecca, Ibn Khaldun
            credits his general Saghmanja, and another account dates the conquest of Gao to Mansa Sakura's reign;
            Mali's conquest of Gao is also put near the end of the 13th century, around 1300. Timbuktu became known across Europe for its wealth under Mali, yet
            when Ibn Battuta passed through in the 1350s it was still a small and relatively unimportant city. Historian John
            Wright's 5,000 slaves a year is an average over the whole trade, not a count, and some historians argue that the
            Roman-era slave trade may have been larger than the medieval one.""",
        legend=[{"swatch": "#b45309", "label": "Caravan road (reconstructed)", "style": "line"},
                {"swatch": "#15803d", "label": "West African realm (approximate)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Caravan", "style": "dot"}],
        sources=[{"title": "Trans-Saharan trade - Wikipedia", "url": "https://en.wikipedia.org/wiki/Trans-Saharan_trade", "kind": "web"},
                 {"title": "Mansa Musa - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mansa_Musa", "kind": "web"},
                 {"title": "Battle of Tondibi - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Tondibi", "kind": "web"},
                 {"title": "Ghana Empire - Wikipedia", "url": "https://en.wikipedia.org/wiki/Ghana_Empire", "kind": "web"},
                 {"title": "Sijilmasa - Wikipedia", "url": "https://en.wikipedia.org/wiki/Sijilmasa", "kind": "web"},
                 {"title": "Kanem–Bornu Empire - Wikipedia", "url": "https://en.wikipedia.org/wiki/Kanem–Bornu_Empire", "kind": "web"},
                 {"title": "Mali Empire - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mali_Empire", "kind": "web"},
                 {"title": "Ibn Battuta - Wikipedia", "url": "https://en.wikipedia.org/wiki/Ibn_Battuta", "kind": "web"},
                 {"title": "Songhai Empire - Wikipedia", "url": "https://en.wikipedia.org/wiki/Songhai_Empire", "kind": "web"}],
        sides=[{"id": "n", "name": "North African and Saharan merchants", "color": "#b45309"},
               {"id": "w", "name": "West African realms", "color": "#15803d"},
               {"id": "a", "name": "Almoravids", "color": "#7c3aed", "polity": {"name": ALMOR[0], "wikidata": ALMOR[1]}},
               {"id": "s", "name": "Saadi Morocco", "color": "#b91c1c", "polity": {"name": SAADIAN[0], "wikidata": SAADIAN[1]}}],
        units=[{"id": "e", "side": "n", "kind": "caravan", "label": "Eastern caravan"},
               {"id": "w", "side": "n", "kind": "caravan", "label": "Western caravan"},
               {"id": "salt", "side": "n", "kind": "caravan", "label": "Salt and gold caravan"},
               {"id": "ib", "side": "n", "kind": "caravan", "label": "Ibn Battuta's caravan"},
               {"id": "g", "side": "w", "kind": "caravan", "label": "Ghadames caravan"},
               {"id": "musa", "side": "w", "kind": "expedition", "label": "Mansa Musa's pilgrimage"},
               {"id": "saadi", "side": "s", "kind": "army", "label": "Saadi expedition"}],
        features=features,
    )
