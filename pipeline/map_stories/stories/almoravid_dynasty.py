"""The Almoravid dynasty, 1035-1147 — map story builder (schema 3, expansion).
Sources: the Wikipedia article "Almoravid dynasty", read through `brief` and `research`.
Anchors: cities from their P625 (brief) or from `places` (OSM); Zallaqa/Sagrajas from its battle point.
Reconstructed: every march route, the Saharan homeland, the sites of Awdaghust, the ribat of Waggag, Tagant,
battle sites of Cutanda, Fraga and Ourique, and the extent areas (hulls round named towns).

SUPPORT:
origins: Almoravid dynasty > Origins; Almoravid dynasty > lead
sijilmasa-awdaghust: Almoravid dynasty > Early conquests
aghmat-barghawata: Almoravid dynasty > Early conquests
marrakesh-division: Almoravid dynasty > Founding of Marrakesh and internal division
maghreb-conquests: Almoravid dynasty > Further conquests in the Maghreb
ghana-south: Almoravid dynasty > Southern Almoravids and the Ghana Empire
ceuta: Almoravid dynasty > Further conquests in the Maghreb; Almoravid dynasty > Expansion into al-Andalus
zallaqa: Almoravid dynasty > Expansion into al-Andalus
andalus-taken: Almoravid dynasty > Expansion into al-Andalus
valencia: Almoravid dynasty > Campaigns against Valencia
ali-ibn-yusuf: Almoravid dynasty > Early reign of Ali ibn Yusuf
reverses: Almoravid dynasty > Decline
almohads: Almoravid dynasty > Decline
fall: Almoravid dynasty > Decline
"""
from pipeline.map_stories.geo import merge_rings, offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# places (lon, lat)
AZUGUI = (-13.1, 20.57)        # places (OSM village, Adrar)
AWDAGHUST = (-10.5, 17.9)      # conjectural: Tegdaoust, approximate
SIJILMASA = (-4.232, 31.263)   # places
TAROUDANT = (-8.878, 30.471)   # places
AGHMAT = (-7.801, 31.423)      # P625 (brief)
MARRAKESH = (-7.981, 31.629)   # P625 (brief)
FEZ = (-5.003, 34.043)         # P625 (brief)
OUJDA = (-1.929, 34.678)       # places
TLEMCEN = (-1.317, 34.882)     # places
ALGIERS = (3.059, 36.776)      # P625 (brief)
CEUTA = (-5.3, 35.887)         # P625 (brief)
ALGECIRAS = (-5.454, 36.128)   # P625 (brief)
SEVILLE = (-5.995, 37.389)     # P625 (brief)
BADAJOZ = (-6.970, 38.878)     # places
SAGRAJAS = (-6.901, 38.923)    # P625 of the battle (brief)
GRANADA = (-3.600, 37.174)     # places
CORDOBA = (-4.776, 37.885)     # places
ALMERIA = (-2.464, 36.842)     # P625 (brief)
MURCIA = (-1.131, 37.992)      # places
VALENCIA = (-0.376, 39.470)    # places
ZARAGOZA = (-0.881, 41.652)    # places
TOLEDO = (-4.024, 39.856)      # places
UCLES = (-2.862, 39.980)       # places
CUTANDA = (-1.184, 40.935)     # places (hamlet)
FRAGA = (0.350, 41.522)        # places (town)
OURIQUE = (-8.224, 37.651)     # places
LISBON = (-9.139, 38.722)      # P625
KOUMBI = (-7.969, 15.766)      # places (Koumbi Saleh)
TINMAL = (-8.228, 30.985)      # places (approximate)
ORAN = (-0.633, 35.697)        # P625 (brief)
KAIROUAN = (10.10, 35.68)      # approximate
WAGGAG = (-9.0, 29.9)          # conjectural: ribat in the Sous valley
TAGANT = (-10.5, 18.0)         # conjectural: Tagant region
MAJORCA = (2.9, 39.6)          # places

SIDE_ALM = "alm"
POL = ("Almoravid dynasty", "Q75613")

L_NORTH = [AZUGUI, (-11.5, 24.0), (-8.0, 28.5), (-6.0, 30.5), SIJILMASA]
L_AWD = [SIJILMASA, (-6.0, 28.5), (-9.0, 24.0), (-10.2, 20.0), AWDAGHUST]
L_SOUS = [SIJILMASA, (-6.5, 30.2), TAROUDANT]
L_AGH = [TAROUDANT, (-8.4, 31.0), AGHMAT]
L_FEZ = [AGHMAT, MARRAKESH, (-6.5, 33.0), (-5.55, 33.89), FEZ]
L_EAST = [FEZ, (-4.0, 34.2), OUJDA, TLEMCEN, (0.5, 35.5), (2.0, 36.3), ALGIERS]
L_CEUTA = [TLEMCEN, (-3.0, 34.8), FEZ, (-5.4, 35.2), CEUTA]
L_SOUTH = [AZUGUI, (-11.0, 18.3), (-9.5, 17.0), KOUMBI]
L_STRAIT = [CEUTA, (-5.35, 35.98), ALGECIRAS]
L_SEV = [ALGECIRAS, (-5.7, 36.7), SEVILLE, (-6.3, 38.1), SAGRAJAS]
L_GRAN = [ALGECIRAS, (-4.5, 36.8), GRANADA, (-4.0, 37.6), CORDOBA, (-5.4, 37.6), SEVILLE, (-3.5, 37.0), ALMERIA, (-2.0, 37.5), MURCIA]
L_VAL = [MURCIA, (-1.0, 38.6), (-0.6, 39.0), VALENCIA]


def build() -> dict:
    st = Story()

    st.step("origins", "Reformers of the Sanhaja", "c. 1035–1050",
            """The Almoravids grew out of Saharan Sanhaja tribes, above all the Lamtuna, who lived between the Senegal River and the Draa. Their union had broken up, and the trans-Saharan trade passed to others. About 1035 the Lamtuna chief Tarsina tried to rebuild it but ruled under three years. About 1040 Yahya ibn Ibrahim of the Gudala went on pilgrimage, met the Maliki jurist Abu Imran al-Fasi at Kairouan, and returned with a teacher from a ribat in the Sous valley, Abdallah ibn Yasin. The Gudala drove the rigorist preacher out; the Lamtuna chief Yahya ibn Umar took him in.""",
            date=when(1035, end=(1050, 12)), camera={"center": [-5.0, 25.0], "zoom": 4.0},
            entities=[ent(*POL, role="the movement that formed", show=True),
                      ent("Yahya ibn Ibrahim", "Q2368541", role="Gudala chief who brought the preacher"),
                      ent("Abu Imran al-Fasi", "Q3818646", role="jurist of Kairouan"),
                      ent("Yahya ibn Umar", "Q11955467", role="Lamtuna chief who sheltered Ibn Yasin"),
                      ent("Lamtuna", "Q1269600", role="founding tribe")])
    st.state("homeland", active=True)
    st.state("awdaghust", active=True)
    st.state("azugui", active=True)
    st.state("kairouan", active=True)
    st.state("waggag", active=True)
    st.put("group", start=list(AZUGUI), at=list(AZUGUI))

    st.step("sijilmasa-awdaghust", "Sijilmasa and Awdaghust", "1054–1055",
            """In the early 1050s Ibn Yasin and the brothers Yahya and Abu Bakr ibn Umar led the Lamtuna out as the al-Murabitin. Their first targets were the two gates of the desert trade, Sijilmasa in the north and Awdaghust in the south. Both fell in 1054 or 1055. At Sijilmasa the Maghrawa leader Mas'ud ibn Wannudin was killed; the chroniclers give a camel-borne army of 30,000, which may be exaggerated. They then took Awdaghust, which they pillaged. Soon after, Sijilmasa rebelled and the Maghrawa killed its Lamtuna garrison; Yahya ibn Umar stayed in the Adrar and died fighting the Gudala.""",
            date=when(1054, end=(1055, 12)), camera={"center": [-8.0, 24.0], "zoom": 4.2},
            entities=[ent(*POL, show=True),
                      ent("Abu Bakr ibn Umar", "Q334882", role="co-leader of the movement")])
    st.hide("group")
    st.state("route", active=True, line=chain(L_NORTH, L_AWD))
    st.state("sijilmasa", active=True, state="captured", by=SIDE_ALM)
    st.state("awdaghust", state="captured", by=SIDE_ALM)
    st.put("army", start=list(AZUGUI), at=list(AWDAGHUST), move="march", via=L_NORTH[1:] + L_AWD[1:-1])
    conj(st)

    st.step("aghmat-barghawata", "The Sous, Aghmat and the Barghawata", "1056–1060",
            """With Abu Bakr in command, the Almoravids retook Sijilmasa and by 1056 held Taroudant and the Sous valley, imposing Maliki law as they went. Abu Bakr named his cousin Yusuf ibn Tashfin to command the Sijilmasa garrison. In 1058 they crossed the High Atlas and took Aghmat, a rich market town, which became their capital. Beyond it lay the Barghawata of the Atlantic plains, who resisted fiercely. Ibn Yasin was killed fighting them at Kurifala in 1058 or 1059; by 1060 Abu Bakr had subdued them and forced them to adopt orthodox Islam, then reached as far as Meknes.""",
            date=when(1056, end=(1060, 12)), camera={"center": [-6.5, 31.5], "zoom": 5.4},
            entities=[ent(*POL, show=True),
                      ent("Yusuf ibn Tashfin", "Q369981", role="garrison commander at Sijilmasa"),
                      ent("Barghawata", "Q808139", role="Atlantic-plains confederation conquered")])
    st.state("route", line=chain(L_NORTH, L_AWD, [AWDAGHUST, SIJILMASA], L_SOUS, L_AGH))
    st.state("taroudant", active=True, state="captured", by=SIDE_ALM)
    st.state("aghmat", active=True, state="captured", by=SIDE_ALM)
    st.put("army", at=list(AGHMAT), move="march", via=[(-9.0, 24.0), (-6.0, 28.5), SIJILMASA, TAROUDANT, (-8.4, 31.0)])
    conj(st)

    st.step("marrakesh-division", "Marrakesh and a divided empire", "c. 1070",
            """Abu Bakr ibn Umar founded Marrakesh as the new capital. The sources date this from 1062 to 1078; Ibn Idhari gives 1070, the year more commonly used by modern historians. Called south to put down a revolt by the Gudala and their allies, Abu Bakr left Yusuf ibn Tashfin as his deputy, and Yusuf also married his divorced wife Zaynab. When Abu Bakr came back north, Yusuf would not give up the command. Abu Bakr accepted this and went south again. The empire thereafter had a northern half under Yusuf and a southern half under Abu Bakr, who stayed its nominal head until 1087.""",
            date=when(1070), camera={"center": [-7.0, 27.0], "zoom": 4.6},
            entities=[ent(*POL, show=True),
                      ent("Abu Bakr ibn Umar", "Q334882", role="founder of Marrakesh, head in the south"),
                      ent("Yusuf ibn Tashfin", "Q369981", role="ruler in the north")])
    st.state("marrakesh", active=True, state="founded")
    st.put("army", at=list(MARRAKESH), move="march")

    st.step("maghreb-conquests", "Fez, Tlemcen and Algiers", "1070–1082",
            """From Marrakesh Yusuf ibn Tashfin spent years taking forts around Fez and northern Morocco. Fez fell definitively on a date that sources give as 1069, 18 March 1070 (Ronald Messier), or 1074–75. In 1079 a 20,000-strong army sent east defeated the Zenata Banu Ya'la near the Moulaya valley. Yusuf himself returned in 1081, captured Oujda, then took Tlemcen and by 1082 Algiers, the easternmost point the Almoravids held. Clashes with the Hammadids to the east went on until a peace treaty in 1104. In these years the western Maghreb was divided into provinces for the first time.""",
            date=when(1070, end=(1082, 12)), camera={"center": [-2.5, 34.0], "zoom": 5.0},
            entities=[ent(*POL, show=True),
                      ent("Yusuf ibn Tashfin", "Q369981", role="conqueror of the northern Maghreb"),
                      ent("Hammadids", "Q588672", role="eastern neighbours, peace in 1104", show=True)])
    st.state("route", line=chain(L_NORTH, L_AWD, [AWDAGHUST, SIJILMASA], L_SOUS, L_AGH, L_FEZ, L_EAST))
    st.state("fez", active=True, state="captured", by=SIDE_ALM)
    st.state("tlemcen", active=True, state="captured", by=SIDE_ALM)
    st.state("algiers", active=True, state="captured", by=SIDE_ALM)
    st.state("ext-maghreb", active=True, area=hull(SIJILMASA, AGHMAT, TAROUDANT, FEZ, TLEMCEN, ALGIERS, km=30))
    st.put("army", at=list(ALGIERS), move="march", via=L_FEZ[1:] + L_EAST[1:-1])
    conj(st)

    st.step("ghana-south", "The southern wing and Ghana", "c. 1076–1087",
            """In the south Abu Bakr ibn Umar reportedly made Azuggi his base. Arab tradition has the Almoravids conquering the Ghana Empire about 1076–77. This is strongly contested. David Conrad, Humphrey Fisher and Pekka Masonen call the conquest folklore from misread Arabic sources, and Timothy Insoll finds no sign of conquest in the archaeology. Dierke Lange sees gradual religious and political influence, and Sheryl Burkhalter stresses a high degree of political control over the gold trade. Ibn Shihab al-Zuhri says the Almoravids ended Ibadi Islam at Tadmekka in 1084. Abu Bakr died in Tagant in November 1087 of a battle wound.""",
            date=when(1076, end=(1087, 11)), camera={"center": [-9.0, 18.0], "zoom": 4.8},
            entities=[ent(*POL, show=True),
                      ent("Abu Bakr ibn Umar", "Q334882", role="head of the southern wing"),
                      ent("Ghana Empire", "Q206789", role="its fate is debated", show=True)])
    st.hide("army")
    st.state("kumbi", active=True)
    st.state("route-s", active=True, line=chain(L_SOUTH))
    st.put("south", start=list(AZUGUI), at=list(KOUMBI), move="march", via=L_SOUTH[1:-1])
    conj(st)

    st.step("ceuta", "Ceuta: the gate to Spain", "1083–1084",
            """Before crossing to Iberia, Yusuf ibn Tashfin wanted Ceuta, the last big city on the African shore of the strait still holding out. Its Zenata governor was Diya al-Dawla Yahya. In return for promising his help, Yusuf demanded that al-Mu'tamid of Seville assist the siege. Al-Mu'tamid sent a fleet to blockade the city by sea while Yusuf's son Tamim led the siege on land. The city surrendered in June or July 1083, or in August 1084, as the sources differ. Yusuf now had a base opposite Algeciras.""",
            date=when(1083, end=(1084, 8)), camera={"center": [-5.3, 36.0], "zoom": 7.0},
            entities=[ent(*POL, show=True),
                      ent("Ceuta", "Q5823", role="surrendered"),
                      ent("Taifa of Seville", "Q276951", role="sent a blockading fleet")])
    st.hide("south")
    st.state("ceuta", active=True, state="captured", by=SIDE_ALM)
    st.put("army", start=list(ALGIERS), at=list(CEUTA), move="march", via=[(2.0, 36.3), (0.5, 35.5), TLEMCEN, (-3.0, 34.8), FEZ, (-5.4, 35.2)])
    conj(st)

    st.step("zallaqa", "Zallaqa, 23 October 1086", "July–October 1086",
            """Alfonso VI of Castile and León had taken Toledo in May 1085 and was besieging Zaragoza. The Taifa kings of Seville, Badajoz and Granada called in Yusuf ibn Tashfin, who demanded Algeciras as his base. An advance party of 500 held it from July 1086 and the rest of his army, about 12,000, followed. Joined by the Taifa forces at Seville, he met Alfonso VI north of Badajoz at Zallaqa, called Sagrajas by the Christians, on 23 October. Alfonso was beaten and retreated north in disorder. Yusuf did not pursue and went back to Africa.""",
            date=when(1086, 7, end=(1086, 10)), camera={"center": [-6.0, 37.6], "zoom": 6.4},
            entities=[ent(*POL, show=True),
                      ent("Battle of Sagrajas", "Q392538", role="the battle"),
                      ent("Yusuf ibn Tashfin", "Q369981", role="commander"),
                      ent("Alfonso VI of León and Castile", "Q235080", role="defeated king"),
                      ent("Kingdom of León", "Q175276", role="Christian kingdom", show=True),
                      ent("Kingdom of Castile", "Q179293", role="Christian kingdom", show=True)])
    st.state("algeciras", active=True, state="captured", by=SIDE_ALM)
    st.state("sagrajas", active=True)
    st.put("army", start=list(ALGECIRAS), at=list(SAGRAJAS), move="march", via=L_SEV[1:-1])
    st.put("castile", start=list(ZARAGOZA), at=list(SAGRAJAS), move="march", via=[(-2.5, 41.0), TOLEDO, (-5.5, 39.3)])
    conj(st)

    st.step("andalus-taken", "The Taifas absorbed", "1088–1092",
            """After Zallaqa Alfonso VI forced the Taifa kings to pay him tribute again. In 1088 Yusuf ibn Tashfin landed again and besieged the fortress of Aledo, but rivalries among the Taifa kings undermined the siege; with Alfonso VI bringing an army to relieve the garrison, he lifted it in November and went home. In 1090 he came back to take direct control. Granada surrendered in September 1090 and its ruler was exiled to Aghmat. Yusuf left his nephew Sir ibn Abu Bakr in charge. In 1091 the Almoravids took Cordoba, beat a Castilian force under Alvar Fanez, and received Seville's surrender in September; al-Mu'tamid was sent to Aghmat. Almeria fell in late 1091 and Murcia fell soon after.""",
            date=when(1088, 5, end=(1092, 1)), camera={"center": [-4.0, 37.5], "zoom": 6.2},
            entities=[ent(*POL, show=True),
                      ent("al-Andalus", "Q123559", role="the Taifa kingdoms taken"),
                      ent("Taifa of Seville", "Q276951", role="surrendered 1091")])
    st.state("granada", active=True, state="captured", by=SIDE_ALM)
    st.state("cordoba", active=True, state="captured", by=SIDE_ALM)
    st.state("seville", active=True, state="captured", by=SIDE_ALM)
    st.state("almeria", active=True, state="captured", by=SIDE_ALM)
    st.state("murcia", active=True, state="captured", by=SIDE_ALM)
    st.state("ext-andalus", active=True, area=hull(SEVILLE, CORDOBA, GRANADA, ALMERIA, MURCIA, km=30))
    st.put("army", start=list(ALGECIRAS), at=list(MURCIA), move="march", via=L_GRAN[1:-1])
    st.hide("castile")
    conj(st)

    st.step("valencia", "Valencia and El Cid", "1092–1102",
            """In October 1092 the qadi Ibn Jahhaf rose in Valencia against al-Qadir, who was backed by the Castilian garrison of Rodrigo Diaz, El Cid. Almoravid help came from Murcia, but El Cid besieged the city. An Almoravid relief army approached in September 1093 and retreated without a fight. El Cid re-entered Valencia on 15 June 1094; when an Almoravid army besieged it from October, he broke the siege with a two-sided attack on its camp: the first major Almoravid defeat in Iberia. In 1097 Yusuf's army routed Alfonso VI at Consuegra. El Cid died on 10 July 1099, and his wife Jimena was evacuated in April–May 1102 as the Almoravids occupied the city.""",
            date=when(1092, 10, end=(1102, 5)), camera={"center": [-1.5, 38.8], "zoom": 6.6},
            entities=[ent(*POL, show=True),
                      ent("El Cid", "Q43958", role="ruler of Valencia 1094–1099"),
                      ent("Battle of Consuegra", "Q2888347", role="1097 Almoravid victory"),
                      ent("Valencia", "Q8818", role="taken 1102")])
    st.state("valencia", active=True, state="captured", by=SIDE_ALM)
    st.put("army", at=list(VALENCIA), move="march", via=L_VAL[1:-1])
    conj(st)

    st.step("ali-ibn-yusuf", "Ali ibn Yusuf's first decade", "1106–1115",
            """Ali ibn Yusuf succeeded in 1106 and was born in Ceuta, unlike his Saharan forebears. In May 1108 his brother Tamim took Ucles and beat a Castilian relief force; Alfonso VI's heir Sancho was killed. In 1109 Ali ibn Yusuf led a campaign against Toledo in person, but the city resisted and he withdrew without taking it. In 1110 Zaragoza, the last independent Taifa, fell to Muhammad ibn al-Hajj. In 1111 Sir ibn Abu Bakr occupied Lisbon and Santarem and held the Tagus. Muhammad ibn al-Hajj's raid into Catalonia in 1114 ended in an ambush where he and Ibn Aisha died. In 1115 the Almoravids took the Balearic Islands.""",
            date=when(1106, end=(1115, 12)), camera={"center": [-3.0, 39.5], "zoom": 5.6},
            entities=[ent(*POL, show=True),
                      ent("Ali ibn Yusuf", "Q552458", role="amir 1106–1143"),
                      ent("Battle of Uclés", "Q2459925", role="1108 victory")])
    st.state("zaragoza", active=True, state="captured", by=SIDE_ALM)
    st.state("lisbon", active=True, state="captured", by=SIDE_ALM)
    st.state("ucles", active=True)
    st.state("ext-andalus", area=merge_rings(hull(LISBON, BADAJOZ, SEVILLE, ALMERIA, MURCIA, VALENCIA, km=30),
                                             hull(VALENCIA, ZARAGOZA, km=30)))
    st.put("army", at=list(ZARAGOZA), move="march", via=[(-1.8, 39.7), UCLES, (-2.0, 40.7)])
    conj(st)

    st.step("reverses", "Zaragoza lost, Fraga won", "1118–1139",
            """From 1117 the tide turned. Alfonso I of Aragon took Zaragoza on 18 December 1118, and an Almoravid relief force was beaten at Cutanda in 1120. A rising in Cordoba in 1121 brought Ali ibn Yusuf over for the last time. In 1125 Alfonso rode down the east coast to Granada. Marrakesh was walled in 1126. Tashfin ibn Ali was sent to Iberia in 1129; in 1134 Yahya ibn Ali ibn Ghaniya beat the Aragonese at Fraga, where Alfonso was wounded and soon died. Afonso Henriques of Portugal beat the Almoravids at Ourique in 1139. Taxation and military overstretch eroded support.""",
            date=when(1118, end=(1139, 12)), camera={"center": [-3.5, 39.5], "zoom": 5.4},
            entities=[ent(*POL, show=True),
                      ent("Battle of Cutanda", "Q2630913", role="1120 defeat"),
                      ent("Battle of Fraga", "Q1369629", role="1134 victory"),
                      ent("Battle of Ourique", "Q1328537", role="1139 defeat"),
                      ent("Kingdom of Aragon", "Q199442", role="took Zaragoza 1118", show=True),
                      ent("Kingdom of Portugal", "Q45670", role="Afonso I won his crown", show=True)])
    st.state("zaragoza", state="captured", by="chr")
    st.state("cutanda", active=True)
    st.state("fraga", active=True)
    st.state("ourique", active=True)
    st.state("ext-andalus", area=hull(LISBON, BADAJOZ, SEVILLE, CORDOBA, GRANADA, ALMERIA, MURCIA, VALENCIA, km=30))
    st.put("army", start=[-1.22, 40.45], at=list(CUTANDA), move="march")
    st.put("castile", at=list(ZARAGOZA))
    conj(st)

    st.step("almohads", "The Almohad challenge", "1120s–1145",
            """The greatest threat came from the Maghreb. Ibn Tumart founded the Almohad movement in the 1120s, and after his death about 1130 Abd al-Mu'min led it from Tinmal in the High Atlas, south of Marrakesh. Little by little it rolled back Almoravid territory. The struggle drained men and money; in 1138 Tashfin ibn Ali was recalled from Iberia, which weakened the Andalusi front. Ali ibn Yusuf died in 1143. Tashfin ibn Ali lost ground quickly and in 1145 was killed in a fall from a precipice while fleeing a defeat near Oran. In 1144 the Muridun under Ibn Qasi rose in south-west Iberia.""",
            date=when(1120, end=(1145, 12)), camera={"center": [-4.0, 33.0], "zoom": 5.2},
            entities=[ent(*POL, show=True),
                      ent("Ibn Tumart", "Q455925", role="founder of the Almohads"),
                      ent("Abd al-Mu'min", "Q307312", role="Almohad leader"),
                      ent("Almohad Caliphate", "Q199688", role="rising power", show=True),
                      ent("Tashfin ibn Ali", "Q180992", role="amir 1143–1145")])
    st.state("tinmal", active=True)
    st.hide("army")
    st.put("army", start=list(MARRAKESH), at=list(ORAN), move="retreat", via=[(-6.5, 33.0), FEZ, (-3.0, 34.5), TLEMCEN])
    st.put("ado", start=list(TINMAL), at=list(TINMAL))
    conj(st)

    st.step("fall", "Marrakesh falls", "1147–1155",
            """Tashfin ibn Ali's successors Ibrahim ibn Tashfin and Ishaq ibn Ali reigned briefly. The Almohad conquest of Marrakesh in 1147 ended the dynasty, though fragments kept fighting. Yahya al-Sahrawiyya resisted Almohad rule in the Maghreb for eight years and surrendered in 1155. In that year the remaining Almoravids withdrew to the Balearic Islands and later Ifriqiya under the Banu Ghaniya, who later helped undermine the Almohads in the east. Lisbon fell to the Portuguese in 1147. In the south, Sheryl Burkhalter suggests, the Saharan Almoravids survived the defeat in the Maghreb and ruled the Sahara until the end of the 12th century; some local oral histories describe a southern dynasty lasting 200 years after Abu Bakr's death.""",
            date=when(1147, end=(1147, 12)), camera={"center": [-5.0, 32.0], "zoom": 4.6},
            entities=[ent(*POL, show=True),
                      ent("Almohad Caliphate", "Q199688", role="took Marrakesh 1147", show=True),
                      ent("Ishaq ibn Ali", "Q971532", role="last Almoravid amir"),
                      ent("Banu Ghaniya", "Q2895891", role="kept up resistance")])
    st.state("marrakesh", state="captured", by="ado")
    st.state("lisbon", state="captured", by="chr")
    st.state("ext-maghreb", active=False)
    st.state("ext-andalus", area=hull(BADAJOZ, SEVILLE, CORDOBA, GRANADA, ALMERIA, MURCIA, VALENCIA, km=30))
    st.hide("army")
    st.put("ado", at=list(MARRAKESH), move="march")

    features = [
        region("homeland", "extent", "Lamtuna and Sanhaja country, c. 1040",
               hull(AZUGUI, AWDAGHUST, (-8.5, 22.0), (-8.0, 29.0), km=50), side=SIDE_ALM, conjectural=True),
        region("ext-maghreb", "extent", "Almoravid Maghreb, 1082", hull(SIJILMASA, AGHMAT, FEZ, TLEMCEN, km=30), side=SIDE_ALM, conjectural=True),
        region("ext-andalus", "extent", "Almoravid al-Andalus", hull(SEVILLE, GRANADA, ALMERIA, km=30), side=SIDE_ALM, conjectural=True),
        city("awdaghust", AWDAGHUST, "Awdaghust", name="Awdaghust", kind="city"),
        city("azugui", AZUGUI, "Azuggi", name="Azougui", qid="Q639003", kind="city"),
        city("kairouan", KAIROUAN, "Kairouan", name="Kairouan", kind="city"),
        site("waggag", WAGGAG, "Ribat of Waggag (Sous)", "Ribat of Waggag", None, conjectural=True),
        city("sijilmasa", SIJILMASA, "Sijilmasa", name="Sijilmasa", qid="Q1334331", kind="city"),
        city("taroudant", TAROUDANT, "Taroudant", name="Taroudant", qid="Q762727", kind="city"),
        city("aghmat", AGHMAT, "Aghmat", name="Aghmat", qid="Q2826842", kind="city"),
        city("marrakesh", MARRAKESH, "Marrakesh", name="Marrakesh", qid="Q101625", kind="city"),
        city("fez", FEZ, "Fez", name="Fez", qid="Q80985", kind="city"),
        city("tlemcen", TLEMCEN, "Tlemcen", name="Tlemcen", qid="Q185134", kind="city"),
        city("algiers", ALGIERS, "Algiers", name="Algiers", qid="Q3561", kind="city"),
        city("kumbi", KOUMBI, "Koumbi Saleh", name="Koumbi Saleh", qid="Q682728", kind="city"),
        city("ceuta", CEUTA, "Ceuta", name="Ceuta", qid="Q5823", kind="port"),
        city("algeciras", ALGECIRAS, "Algeciras", name="Algeciras", qid="Q484552", kind="port"),
        city("seville", SEVILLE, "Seville", name="Seville", qid="Q8717", kind="city"),
        site("sagrajas", SAGRAJAS, "Zallaqa (Sagrajas), 1086", "Battle of Sagrajas", "Q392538"),
        city("granada", GRANADA, "Granada", name="Granada", qid="Q8810", kind="city"),
        city("cordoba", CORDOBA, "Cordoba", name="Cordoba", kind="city"),
        city("almeria", ALMERIA, "Almeria", name="Almeria", qid="Q10400", kind="port"),
        city("murcia", MURCIA, "Murcia", name="Murcia", kind="city"),
        city("valencia", VALENCIA, "Valencia", name="Valencia", qid="Q8818", kind="city"),
        city("zaragoza", ZARAGOZA, "Zaragoza", name="Zaragoza", qid="Q31926034", kind="city"),
        city("lisbon", LISBON, "Lisbon", name="Lisbon", qid="Q597", kind="port"),
        site("ucles", UCLES, "Ucles, 1108", "Battle of Uclés", "Q2459925"),
        site("cutanda", CUTANDA, "Cutanda, 1120", "Battle of Cutanda", "Q2630913", conjectural=True),
        site("fraga", FRAGA, "Fraga, 1134", "Battle of Fraga", "Q1369629", conjectural=True),
        site("ourique", OURIQUE, "Ourique, 1139", "Battle of Ourique", "Q1328537", conjectural=True),
        site("tinmal", TINMAL, "Tinmal", "Tinmal", None),
        march("route", "Almoravid advance, 1050s", chain(L_NORTH, L_AWD, L_SOUS, L_AGH, L_FEZ, L_EAST), route_kind="campaign", conjectural=True),
        march("route-s", "Southern wing towards Ghana (disputed)", chain(L_SOUTH), route_kind="campaign", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="almoravid-dynasty", kind="expansion",
        entity={"name": "Almoravid dynasty", "wikidata": "Q75613"},
        title="The Almoravids: from the Sahara to Morocco, Ghana and Spain, 1035–1147",
        date_label="1035–1147", year=1035,
        period={"start": {"year": 1035}, "end": {"year": 1147}},
        camera={"center": [-4.0, 28.0], "zoom": 3.8},
        intro="""The Almoravids were Berber Muslims of the western Sahara, bound together by a reforming preacher, Abdallah ibn Yasin, who sought to impose strict Maliki Sunni Islam. From the Adrar of Mauritania they swept north in the 1050s, took the trade towns of Sijilmasa and Awdaghust, crossed the High Atlas, and about 1070 founded Marrakesh. Shortly after, the empire split into a northern branch under Yusuf ibn Tashfin and a southern one under Abu Bakr ibn Umar, who died in 1087. Under Yusuf they took Fez, Tlemcen, Algiers and Ceuta, then crossed the strait to beat Alfonso VI at Zallaqa in 1086 and absorbed the Taifa kingdoms of al-Andalus. Defeats in Iberia and the rise of the Almohads in the Atlas ended it in 1147.""",
        outcome="""The Almoravids built the first empire to span the western Maghreb and al-Andalus. The Almohads took Marrakesh in 1147 and replaced them there.""",
        uncertainty="""Routes, the Saharan homeland and the extent areas are reconstructions drawn round named towns. The site of Awdaghust, the ribat of Waggag and the battlefields of Cutanda, Fraga and Ourique are approximate; the exact site of the Battle of Ourique, fought near the town, is uncertain and debated. Koumbi Saleh is the most common identification of the capital of the Ghana Empire, but it is increasingly disputed. The date of the foundation of Marrakesh ranges from 1062 to 1078, with 1070 more commonly used; Abu Bakr's return to the Sahara is dated 1060 or 1071; Fez is dated 1069, 1070 or 1074–75; Ceuta fell in 1083 or 1084. Sijilmasa and Awdaghust fell in 1054 or 1055; Yahya ibn Umar was killed in 1055, 1056 or 1057; Ibn Yasin died in 1058 or 1059. Whether the Almoravids conquered the Ghana Empire is disputed by historians. The 30,000 camel army may be exaggerated. Alfonso VI's heir Sancho is said to have died in the Battle of Uclés, or to have been murdered by villagers as he fled.""",
        legend=[{"swatch": "#b45309", "label": "Almoravid extent (reconstructed)", "style": "fill"},
                {"swatch": "#b45309", "label": "Advance route (reconstructed)", "style": "line"},
                {"swatch": "#7f1d1d", "label": "Christian kingdoms", "style": "dot"},
                {"swatch": "#15803d", "label": "Almohads", "style": "dot"}],
        sources=[{"title": "Almoravid dynasty — Wikipedia", "url": "https://en.wikipedia.org/wiki/Almoravid_dynasty", "kind": "web"}],
        sides=[{"id": SIDE_ALM, "name": "Almoravids", "color": "#b45309", "polity": {"name": POL[0], "wikidata": POL[1]}},
               {"id": "chr", "name": "Christian kingdoms", "color": "#7f1d1d"},
               {"id": "ado", "name": "Almohads", "color": "#15803d", "polity": {"name": "Almohad Caliphate", "wikidata": "Q199688"}}],
        units=[{"id": "group", "side": SIDE_ALM, "kind": "group", "label": "Lamtuna and Gudala"},
               {"id": "army", "side": SIDE_ALM, "kind": "army", "label": "Almoravid army"},
               {"id": "south", "side": SIDE_ALM, "kind": "army", "label": "Southern wing"},
               {"id": "castile", "side": "chr", "kind": "army", "label": "Christian army"},
               {"id": "ado", "side": "ado", "kind": "army", "label": "Almohads"}],
        features=features,
    )
