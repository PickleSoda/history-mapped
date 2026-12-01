"""Seljuk Empire, 1037-1092 — map story builder (schema 3, expansion).

Sources: the Wikipedia articles Seljuk Empire, Battle of Manzikert and Sultanate of Rum, read through `brief` and `research`.
Anchors: city points from OSM via `places` or Wikidata P625 (Merv, Nishapur, Isfahan, Ray, Hamadan, Manzikert, Dandanaqan);
Kapetron is placed conjecturally. Reconstructed: every march line, the Seljuk unit moves, and the extent regions.

SUPPORT:
merv-nishapur: Seljuk Empire > Founder of the dynasty; Seljuk Empire > Tughril and Chaghri
dandanaqan: Seljuk Empire > Tughril and Chaghri; Seljuk Empire > lead; Battle of Dandanaqan > Battle
recognition: Seljuk Empire > Tughril and Chaghri; Tughril > lead; Al-Qa'im > lead; Buyid dynasty > lead; Seljuk Empire > Religion
kapetron: Seljuk Empire > Tughril and Chaghri; Battle of Kapetron > lead; Battle of Kapetron > Battle; Battle of Kapetron > Aftermath
baghdad: Seljuk Empire > Tughril and Chaghri; Seljuk Empire > Control over the Abbasids in Iraq (1055–1135)
ani: Battle of Manzikert > Background; Seljuk Empire > Alp Arslan; Alp Arslan > Caucasus and Anatolia Expedition (1064)
approach: Battle of Manzikert > Background; Battle of Manzikert > Prelude
manzikert: Battle of Manzikert > Battle; Battle of Manzikert > Prelude; Battle of Manzikert > lead
aftermath: Battle of Manzikert > Aftermath; Battle of Manzikert > Captivity of Romanos Diogenes; Seljuk Empire > Alp Arslan
rum: Sultanate of Rum > lead; Sultanate of Rum > Establishment; Seljuk Empire > Alp Arslan; Seljuk Empire > Malik Shah I
malik-shah: Seljuk Empire > Malik Shah I; Seljuk Empire > Capital cities; Seljuk Empire > Religion; Tughril > lead
end-1092: Seljuk Empire > Malik Shah I; Seljuk Empire > Ahmad Sanjar; Seljuk Empire > Division of empire; Nizam al-Mulk > Death; Malik-Shah I > Death and aftermath
"""

from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

NISA = (58.344, 37.946)
MERV = (62.1925, 37.6628)
NISHAPUR = (58.796, 36.213)
DANDANAQAN = (61.345, 37.392)
RAY = (51.434, 35.598)
ISFAHAN = (51.675, 32.653)
HAMADAN = (48.517, 34.8)
BAGHDAD = (44.387, 33.306)
TABRIZ = (46.298, 38.074)
ANI = (43.574, 40.506)
GANJA = (46.360, 40.680)
ERZURUM = (41.273, 39.906)
SIVAS = (37.040, 39.747)
MANZIKERT = (42.54, 39.15)
KAYSERI = (35.487, 38.722)
KONYA = (32.492, 37.873)
NICAEA = (29.722, 40.430)
ALEPPO = (37.164, 36.199)
DAMASCUS = (36.310, 33.513)
KAPETRON = (41.676, 39.980)  # Wikidata P625; site disputed

SEL = ("Seljuk Empire", "Q3708094")
GHAZ = ("Ghaznavid Empire", "Q249578")
ABB = ("Abbasid Caliphate", "Q12536")
BYZ = ("Byzantine Empire", "Q12544")
GEO = ("Kingdom of Georgia", "Q154667")
RUM = ("Sultanate of Rum", "Q975405")

L1 = [NISA, (60.0, 37.3), MERV]
L2 = [MERV, (60.5, 36.8), NISHAPUR]
L3 = [NISHAPUR, (60.1, 37.0), DANDANAQAN]
L4 = [NISHAPUR, (55.0, 36.2), RAY, (49.8, 34.8), HAMADAN, (46.5, 34.0), BAGHDAD]
L5 = [NISHAPUR, RAY, (47.5, 37.5), TABRIZ, (45.0, 39.5), ANI]
L6 = [ANI, (42.9, 40.0), MANZIKERT]
LB = [SIVAS, (39.2, 39.8), ERZURUM, (41.9, 39.5), MANZIKERT]


def build() -> dict:
    st = Story()

    st.step("merv-nishapur", "Merv and Nishapur taken", "1037–1038",
            """Seljuk's Oghuz clan had converted to Islam in 985 on the banks of the Syr Darya, near Jend. Led by Musa and his nephews Tughril and Chaghri, Turkmen groups moved south through Transoxiana in the decades after about 1020. Around 1034 they were beaten by the Oghuz Yabghu Ali Tegin and fled; in 1035 the killing of the Ghaznavid governor Harun, who had sheltered them, sent them south across the Karakum. They turned from Merv to Nisa, then pushed into Khorasan, and in 1037–1038 Tughril and Chaghri captured Merv and Nishapur from the Ghaznavids.""",
            date=when(1037, end=(1038,)), camera={"center": [59.5, 37.3], "zoom": 5.2},
            entities=[ent(*SEL, role="the new power", show=True), ent(*GHAZ, role="lost Merv and Nishapur", show=True),
                      ent("Tughril I", "Q144565", role="leader"), ent("Chaghri Beg", "Q870223", role="co-leader"),
                      ent("Merv", "Q193325", role="captured"), ent("Nishapur", "Q131350", role="captured")])
    st.state("route1", active=True, line=chain(L1, L2))
    st.state("khorasan", active=True, area=hull(MERV, NISHAPUR, NISA, km=60))
    st.state("merv", active=True, state="captured", by="s")
    st.state("nishapur", active=True, state="captured", by="s")
    st.put("seljuks", start=list(NISA), at=list(NISHAPUR), move="march", via=[(60.0, 37.3), MERV, (60.5, 36.8)])
    conj(st)

    st.step("dandanaqan", "Dandanaqan, 1040", "May 1040",
            """The Seljuks repeatedly raided and traded territory with the Ghaznavid sultan Masud I across Khorasan and Balkh. In 1040, at the Battle of Dandanaqan near Merv, they decisively defeated him, and he abandoned most of his western territories. The victors then employed Khorasanians and set up a Persian bureaucracy to administer their new polity, with Tughril as nominal overlord and his brother Chaghri co-ruling.""",
            date=when(1040, 5), camera={"center": [60.5, 37.0], "zoom": 5.8},
            entities=[ent(*SEL, show=True), ent(*GHAZ, role="defeated", show=True),
                      ent("Battle of Dandanaqan", "Q26493", role="decisive victory")])
    st.state("route2", active=True, line=chain(L3))
    st.state("dandanaqan", active=True)
    st.put("seljuks", at=list(DANDANAQAN), move="march", via=[(60.1, 37.0)])
    conj(st)

    st.step("recognition", "A caliph's diploma", "1046",
            """After Dandanaqan, Tughril and the Seljuk leadership wrote to the Abbasid caliph al-Qaim asking for an official decree of authority, and by 1046 the caliph had sent Tughril a diploma recognising Seljuk rule over Khorasan. Al-Qaim's reign saw the end of the dominance of the Shia Buyid amirs over the caliphate; the Seljuks were pious Sunnis.""",
            date=when(1046), camera={"center": [52.0, 35.5], "zoom": 4.2},
            entities=[ent(*SEL, show=True), ent(*ABB, role="recognised Seljuk rule", show=True),
                      ent("Al-Qa'im", "Q293626", role="caliph"), ent("Buyid dynasty", "Q273874", role="rulers of Iraq")])
    st.state("baghdad", active=True)
    st.state("nishapur", state="held")
    st.state("merv", state="held")
    st.put("seljuks", at=list(NISHAPUR), move="march", via=[(60.1, 37.0)])

    st.step("kapetron", "Raids on Byzantine Iberia", "1048",
            """In 1048–1049 the Seljuks, commanded by Ibrahim Yinal, Tughril's uterine brother, made their first incursion into the Byzantine frontier region of Iberia. In September 1048 they met a combined Byzantine and Georgian army, the Georgians under Liparit IV of Kldekari, at the Battle of Kapetron; Ibn al-Athir put the allied army at 50,000 and Aristakes Lastivertsi at 60,000, figures modern historians consider clearly exaggerated. In a night battle the allies repelled the Turks, but Ibrahim captured Liparit and returned to Ray with enormous plunder. In 1051–1052 the Byzantine magnate Eustathios Boilas described the devastated land as foul and unmanageable, inhabited by snakes and scorpions, and the Arab chronicler Ibn al-Athir wrote that Ibrahim brought back 100,000 captives and 10,000 camel loads of loot.""",
            date=when(1048, 9), camera={"center": [44.0, 39.5], "zoom": 5.0},
            entities=[ent(*SEL, show=True), ent(*BYZ, role="defended the frontier", show=True),
                      ent("Duchy of Kldekari", "Q2920715", role="Georgian ally under Liparit IV"),
                      ent("Battle of Kapetron", "Q2628015", role="inconclusive battle")])
    st.state("kapetron", active=True)
    st.hide("seljuks")

    st.step("baghdad", "Tughril enters Baghdad", "1055",
            """In 1055 Tughril entered Baghdad and ended the influence of the Buyid dynasty, acting under a commission from the Abbasid caliph. During the occupation the library built by Sabur ibn Ardashir was burned. Tughril became the first Seljuk ruler to style himself sultan and protector of the caliphate, and in 1058 the caliph granted him the title King of East and West. From then on the Abbasids were puppets of the Seljuks, who held Iraq until 1135.""",
            date=when(1055), camera={"center": [49.0, 35.2], "zoom": 4.6},
            entities=[ent(*SEL, show=True), ent(*ABB, role="protected, and controlled", show=True),
                      ent("Tughril I", "Q144565", role="first sultan"), ent("Al-Qa'im", "Q293626", role="caliph"),
                      ent("Buyid dynasty", "Q273874", role="expelled")])
    st.state("route3", active=True, line=chain(L4))
    st.state("west", active=True, area=hull(HAMADAN, RAY, ISFAHAN, BAGHDAD, km=45))
    st.state("baghdad", state="captured", by="s")
    st.put("seljuks", start=list(NISHAPUR), at=list(BAGHDAD), move="march", via=[(55.0, 36.2), RAY, (49.8, 34.8), HAMADAN, (46.5, 34.0)])
    conj(st)

    st.step("ani", "Alp Arslan takes Ani", "1064",
            """Alp Arslan, son of Chaghri Beg, expanded Tughril's holdings by adding Armenia and Georgia in 1064. A large Seljuk army attacked the Byzantine theme of Iberia and took Ani after a siege of 25 days; the Byzantines had earlier disbanded the so-called Iberian Army, which Skylitzes put at 50,000 men, and had made a truce with the Seljuks that ran until 1064. Earlier in the same campaign Alp Arslan had entered Georgia, and King Bagrat IV sought a treaty that made the Kingdom of Georgia a Seljuk vassal.""",
            date=when(1064), camera={"center": [45.0, 39.7], "zoom": 5.0},
            entities=[ent(*SEL, show=True), ent(*BYZ, role="lost Ani", show=True), ent(*GEO, role="made a Seljuk vassal", show=True),
                      ent("Alp Arslan", "Q200193", role="sultan")])
    st.state("route4", active=True, line=chain(L5))
    st.state("ani", active=True, state="captured", by="s")
    st.state("armenia", active=True, area=hull(ANI, GANJA, TABRIZ, MANZIKERT, km=45))
    st.hide("seljuks")
    st.put("alp", start=list(NISHAPUR), at=list(ANI), move="march", via=[RAY, (47.5, 37.5), TABRIZ, (45.0, 39.5)])
    conj(st)

    st.step("approach", "Romanos marches east", "June 1071",
            """After Alp Arslan failed to capture Edessa he besieged Aleppo, and the emperor Romanos IV Diogenes saw a chance to recover the fortresses in Armenia. His large and diverse army rested at Sebasteia and reached Theodosiopolis in June 1071. It included regular tagmata, Armenian and Georgian contingents, Norman and Turkic mercenaries and some of the Varangian Guard. Romanos split his force, sending Tarchaniotes toward Khliat while he went on to Manzikert; the sultan was already near and his scouts knew where the emperor was.""",
            date=when(1071, 6), camera={"center": [40.5, 38.7], "zoom": 5.4},
            entities=[ent(*BYZ, role="advancing", show=True), ent(*SEL, show=True),
                      ent("Romanos IV Diogenes", "Q41834", role="emperor"), ent("Alp Arslan", "Q200193", role="sultan")])
    st.state("route5", active=True, line=chain(LB))
    st.put("romanos", start=list(SIVAS), at=list(MANZIKERT), move="march", via=[(39.2, 39.8), ERZURUM, (41.9, 39.5)])
    conj(st)
    st.put("alp", start=list(ALEPPO), at=[42.6, 39.05], move="march", via=[(39.5, 37.2), (41.0, 38.1)])
    conj(st)

    st.step("manzikert", "Manzikert, 26 August 1071", "26 August 1071",
            """Romanos took Manzikert on 23 August and was harassed by Seljuk horse archers. On 26 August the Byzantine army advanced on the Seljuks, who disengaged and shot into its wings. As the emperor ordered a withdrawal at nightfall, the rearguard under Andronikos Doukas marched back to camp instead of covering it, and the Seljuks attacked the confused army. The right wing was routed, Bryennios's left wing soon followed, and the remnants of the centre and the Varangians were encircled. Romanos was wounded and captured, the only Byzantine emperor ever made prisoner by a Muslim commander.""",
            date=when(1071, 8, end=(1071, 8)), camera={"center": [42.5, 39.2], "zoom": 7.0},
            entities=[ent("Battle of Manzikert", "Q200032", role="decisive Seljuk victory"), ent(*BYZ, role="defeated", show=True),
                      ent(*SEL, show=True), ent("Alp Arslan", "Q200193", role="victor"),
                      ent("Romanos IV Diogenes", "Q41834", role="captured")])
    st.state("manzikert", active=True)
    st.put("romanos", at=[42.5, 39.2], move="rout")
    st.put("romanos", state="routed")

    st.step("aftermath", "Turkmens pour into Anatolia", "1071–1075",
            """Romanos was released after about a week on agreed terms, then deposed and blinded in the civil war that followed. Modern scholars hold that Manzikert was by no means the massacre earlier historians presumed, and that it did not directly change the balance of power; the Byzantine civil war that followed did. Alp Arslan authorised Turkmen generals to carve out principalities in Anatolia as his atabegs, and within two years they held land as far as the Aegean: the Saltukids, Mengujekids, Artuqids, Danishmendis, the Rum Seljuks in the west and Tzachas at Smyrna. By 1080 about 78,000 square kilometres had been gained.""",
            date=when(1071, 9, end=(1075,)), camera={"center": [36.5, 39.0], "zoom": 4.9},
            entities=[ent(*SEL, show=True), ent(*BYZ, role="losing Anatolia", show=True),
                      ent("Alp Arslan", "Q200193", role="authorised the principalities")])
    st.state("anatolia", active=True, area=hull(MANZIKERT, KAYSERI, KONYA, NICAEA, km=40))
    st.hide("romanos")
    st.hide("alp")
    st.put("turkmens", start=list(MANZIKERT), at=list(KONYA), move="migrate", via=[(40.0, 39.5), SIVAS, KAYSERI])
    conj(st)

    st.step("malik-shah", "Malik-Shah's golden age", "1072–1087",
            """Under Alp Arslan's son Malik-Shah I and his Persian vizier Nizam al-Mulk, the empire expanded until it bordered China in the east and the Byzantines in the west. Malik-Shah ruled from Isfahan, which had replaced Ray as the capital. Nizam al-Mulk set up the iqta military system and the Nizamiyya of Baghdad, and some contemporary chroniclers called the period the Nizam's state. In 1087 the Abbasid caliph gave Malik-Shah the title Sultan of the East and West. Even so, the Turkmen warlords in Anatolia largely kept their independence.""",
            date=when(1072, end=(1087,)), camera={"center": [48.0, 35.0], "zoom": 4.3},
            entities=[ent(*SEL, show=True), ent(*ABB, role="conferred the title", show=True),
                      ent("Malik-Shah I", "Q311482", role="sultan"), ent("Nizam al-Mulk", "Q298427", role="vizier"),
                      ent("Isfahan", "Q42053", role="capital"), ent("Ray", "Q636188", role="earlier capital")])
    st.state("isfahan", active=True, state="held")
    st.state("west", area=hull(HAMADAN, RAY, ISFAHAN, BAGHDAD, ALEPPO, DAMASCUS, km=50))

    st.step("rum", "The Sultanate of Rum breaks away", "1077",
            """In 1073 the Seljuk amirs of Ganja, Dvin and Dmanisi invaded Georgia and were beaten by George II, who took Kars, before Amir Ahmad defeated the Georgians at Kvelistsikhe. In the west, Suleiman ibn Qutalmish had begun carving out a state in Anatolia, and in 1077 the Sultanate of Rum seceded from the Seljuk Empire under Suleiman, with its capital first at Nicaea and later at Iconium. Malik-Shah recognised it as a vassal state only in 1084. In 1086 Suleiman died at the Battle of Ain Salm against Malik-Shah's brother Tutush, either in the fighting or by suicide.""",
            date=when(1077), camera={"center": [34.0, 39.0], "zoom": 4.6},
            entities=[ent(*SEL, show=True), ent(*RUM, role="seceded"), ent(*GEO, role="resisted", show=True),
                      ent("Suleiman ibn Qutalmish", "Q730338", role="founder of Rum")])
    st.state("nicaea", active=True, state="held")
    st.state("anatolia", state="contested")
    st.put("turkmens", at=list(NICAEA), move="march", via=[KONYA, (31.0, 39.0)])
    conj(st)

    st.step("end-1092", "1092: the vizier and the sultan die", "1092",
            """Nizam al-Mulk was killed in October 1092, and Malik-Shah died in November. The Order of the Assassins under Hasan-i Sabbah had become a force in his reign and, according to many sources, the victims included Nizam al-Mulk. On Malik-Shah's death the empire split as his brother Tutush and his four sons quarrelled over its division; Ahmad Sanjar later ruled most of Iran from Merv. In the long run the Great Seljuks held Iraq until 1135 and lost Khorasan after Sanjar's capture by Turkmens in 1153.""",
            date=when(1092, 10, end=(1092, 11)), camera={"center": [50.0, 35.0], "zoom": 4.2},
            entities=[ent(*SEL, show=True), ent("Malik-Shah I", "Q311482", role="died"), ent("Nizam al-Mulk", "Q298427", role="killed"),
                      ent("Ahmad Sanjar", "Q337506", role="later sultan")])
    st.state("isfahan", state="held")

    features = [
        city("merv", MERV, "Merv", name="Merv", qid="Q193325", kind="city"),
        city("nishapur", NISHAPUR, "Nishapur", name="Nishapur", qid="Q131350", kind="city"),
        city("baghdad", BAGHDAD, "Baghdad", name="Baghdad", kind="city"),
        city("ani", ANI, "Ani", name="Ani", kind="city"),
        city("isfahan", ISFAHAN, "Isfahan", name="Isfahan", qid="Q42053", kind="city"),
        city("nicaea", NICAEA, "Nicaea", name="Nicaea", kind="city"),
        site("dandanaqan", DANDANAQAN, "Dandanaqan, 1040", "Battle of Dandanaqan", "Q26493"),
        site("kapetron", KAPETRON, "Kapetron, 1048", "Battle of Kapetron", "Q2628015"),
        site("manzikert", MANZIKERT, "Manzikert, 1071", "Battle of Manzikert", "Q200032"),
        march("route1", "Seljuk advance, 1037–38", chain(L1), route_kind="campaign", side="s", conjectural=True),
        march("route2", "To Dandanaqan, 1040", chain(L3), route_kind="campaign", side="s", conjectural=True),
        march("route3", "Tughril to Baghdad, 1055", chain(L4), route_kind="campaign", side="s", conjectural=True),
        march("route4", "Alp Arslan to Ani, 1064", chain(L5), route_kind="campaign", side="s", conjectural=True),
        march("route5", "Romanos's march, 1071", chain(LB), route_kind="campaign", side="b", conjectural=True),
        region("khorasan", "extent", "Khorasan held, c. 1040", hull(MERV, NISHAPUR, NISA, km=60), side="s", conjectural=True),
        region("west", "extent", "Western lands, from 1055", hull(HAMADAN, RAY, ISFAHAN, BAGHDAD, km=45), side="s", conjectural=True),
        region("armenia", "extent", "Armenia, 1064", hull(ANI, GANJA, TABRIZ, MANZIKERT, km=45), side="s", conjectural=True),
        region("anatolia", "extent", "Turkmen Anatolia, to c. 1075", hull(MANZIKERT, KAYSERI, KONYA, NICAEA, km=40), side="s", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="seljuk-empire", kind="expansion",
        entity={"name": "Seljuk Empire", "wikidata": "Q3708094"},
        title="The Seljuk Empire's rise, 1037–1092", date_label="1037–1092", year=1037,
        period={"start": {"year": 1037}, "end": {"year": 1092, "month": 11}},
        camera={"center": [48.0, 37.0], "zoom": 3.6},
        intro="""The Seljuks were a Qiniq clan of Oghuz Turks, led by Tughril and Chaghri, who moved from the steppe borders of Transoxiana into Khorasan in the early eleventh century. Within about two decades they took Merv and Nishapur, beat the Ghaznavids at Dandanaqan in 1040, and in 1055 entered Baghdad as protectors of the Abbasid caliph. Under Alp Arslan they went on to Armenia, and in 1071 the defeat of the Byzantine army at Manzikert opened Anatolia to Turkmen settlement. The story follows that rise to 1092, the death of Malik-Shah, when the empire stretched from Anatolia and the Levant to Central Asia.""",
        outcome="By Malik-Shah's death in 1092 the Seljuks ruled Iran and Iraq and bordered Byzantium, and Turkmen principalities held much of Anatolia.",
        uncertainty="""All marching lines, unit positions and extent regions are reconstructed; none traces a documented route. Kapetron is dated 10 September 1048 in some accounts and 18 September in others, the Saturday on which, according to Skylitzes, Liparit refused to fight; Ibrahim's invasion is usually dated to 1048, though some date it to 1049. Ibn al-Athir's 100,000 captives and 10,000 camel loads of loot are an obvious exaggeration made for propaganda. The fate of Tarchaniotes's detachment before Manzikert is unknown: Islamic sources say Alp Arslan smashed it, Byzantine sources make no mention of such an encounter, and Attaleiates suggests Tarchaniotes fled. Accounts differ on whether the Armenians on the Byzantine side were the first to flee or stood firm. Romanos's army is put at around 40,000, while Matthew of Edessa and Muslim sources give more than 200,000, and later sources greatly exaggerated the troops and casualties; Seljuk strength is put at 35,000–50,000. The Sultanate of Rum is dated to its secession in 1077, but another account has Suleiman gaining Nicaea between 1075 and 1081 and setting up his sultanate about two years later, nominally still a Byzantine vassal; Malik-Shah recognised it as a vassal state in 1084. Accounts differ on who moved the capital from Ray to Isfahan: Malik-Shah in one, Tughril, after he captured Isfahan, in another. The dates of Seljuk entry into Iran are approximate, and the Anatolian principalities' extents by 1075 are schematic.""",
        legend=[{"swatch": "#b45309", "label": "Seljuk march (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Seljuk-held land (reconstructed)", "style": "fill"},
                {"swatch": "#7c3aed", "label": "Byzantine march", "style": "line"}],
        sources=[{"title": "Seljuk Empire — Wikipedia", "url": "https://en.wikipedia.org/wiki/Seljuk_Empire", "kind": "web"},
                 {"title": "Battle of Manzikert — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Manzikert", "kind": "web"},
                 {"title": "Sultanate of Rum — Wikipedia", "url": "https://en.wikipedia.org/wiki/Sultanate_of_Rum", "kind": "web"},
                 {"title": "Battle of Dandanaqan — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Dandanaqan", "kind": "web"},
                 {"title": "Battle of Kapetron — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Kapetron", "kind": "web"},
                 {"title": "Alp Arslan — Wikipedia", "url": "https://en.wikipedia.org/wiki/Alp_Arslan", "kind": "web"},
                 {"title": "Tughril — Wikipedia", "url": "https://en.wikipedia.org/wiki/Tughril", "kind": "web"}],
        sides=[{"id": "s", "name": "Seljuks", "color": "#b45309", "polity": {"name": SEL[0], "wikidata": SEL[1]}},
               {"id": "b", "name": "Byzantine Empire", "color": "#7c3aed", "polity": {"name": BYZ[0], "wikidata": BYZ[1]}}],
        units=[{"id": "seljuks", "side": "s", "kind": "group", "label": "Tughril's Seljuks"},
               {"id": "alp", "side": "s", "kind": "army", "label": "Alp Arslan's army"},
               {"id": "romanos", "side": "b", "kind": "army", "label": "Romanos's army"},
               {"id": "turkmens", "side": "s", "kind": "group", "label": "Turkmen bands"}],
        features=features,
    )
