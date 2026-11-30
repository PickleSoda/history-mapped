"""1948 Arab-Israeli War, 15 May 1948 - 10 March 1949 (and the armistices to 20 July 1949) - map story builder (schema 3, war).
Sources: the Wikipedia article "1948 Arab-Israeli War" (sections on the phases, fronts, truces, Operations Dani, Yoav, Hiram, Horev, Uvda,
the 1949 Armistice Agreements, casualties and historiography), the articles "Battles of Latrun (1948)" and "Operation Hiram" (its
29-31 October dating), read through `brief` and `research`.
Anchors: town points from OpenStreetMap/Wikidata through `places`; Latrun, Isdud, Gesher, Ijzim, Nitzana, Abu Ageila and the
area anchors from Wikidata P625 via `research` (a few marked approx).
Reconstructed (conjectural): all army positions and routes, Iraqi and Arab Liberation Army positions, the shaded areas of territorial
control (unions of hulls per phase, each containing the last) and the waypoints in the southern Negev."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# ── places (lon, lat) ──
TEL_AVIV = (34.78, 32.08)        # P625 (brief)
HAIFA = (34.99917, 32.81917)     # P625 (brief)
JERUSALEM = (35.23416, 31.77668) # P625 (brief)
JERUSALEM_W = (35.21, 31.78)     # western edge, approx
SHEIKH_JARRAH = (35.235, 31.80)  # approx
LATRUN = (34.98075, 31.83844)    # P625 Battles of Latrun
BEERSHEBA = (34.79252, 31.24574) # places
GAZA = (34.45814, 31.51287)      # places
RAFAH = (34.23634, 31.28771)     # places
ASHKELON = (34.56504, 31.66532)  # places (Majdal, Egyptian HQ from 24 May)
ISDUD = (34.6578, 31.7572)       # P625 Isdud (the 1948 village, not modern Ashdod)
YAD_MORDECHAI = (34.559, 31.58868)  # places
NEGBA = (34.68275, 31.66233)     # places
FALUJA = (34.74928, 31.62537)    # places (ruins)
HEBRON_HILLS = (35.09, 31.53)    # approx, Hebron
LYDDA = (34.88849, 31.9489)      # places
RAMLA = (34.86235, 31.928)       # places
NAZARETH = (35.30485, 32.70663)  # places
DEGANIA = (35.57486, 32.70848)   # places
SAMAKH = (35.58333, 32.7)        # places
SAFED = (35.50245, 32.96464)     # places
EILAT = (34.94979, 29.55693)     # places (Umm Rashrash area)
RAMALLAH = (35.19242, 31.8978)   # places
JERICHO = (35.45982, 31.85605)   # places
JENIN = (35.29761, 32.46206)     # places
SAKHNIN = (35.30, 32.86)         # approx
LITANI = (35.45, 33.30)          # approx, ~8 km inside Lebanon
NITZANA = (34.42257, 30.88598)   # P625 Nitzana, Israel
ABU_AGEILA = (34.11773, 30.84314)  # P625 Abu Ageila (Sinai crossroads)
NEGEV_MID = (34.88, 30.55)       # approx waypoint, conjectural
GESHER = (35.5521, 32.6213)      # P625 Gesher (Iraqi attack, 15-17 May)
MISHMAR_HAYARDEN = (35.5989, 33.005)  # P625 (taken by Syria 10 June)
IJZIM = (34.98806, 32.64472)     # P625 Ijzim (Little Triangle)
# anchor points for the shaded areas (P625 unless marked approx)
ROSH_HANIKRA = (35.11361, 33.08611)
ACRE = (35.08389, 32.92611)
NETANYA = (34.85667, 32.32861)
HADERA = (34.91667, 32.45)
HADERA_E = (35.00, 32.45)        # approx, inland edge east of Hadera
KFAR_SABA_W = (34.93, 32.20)     # approx, west of Qalqilya
PETAH_TIKVA = (34.88333, 32.08333)
REHOVOT = (34.80778, 31.89139)
COAST_YAVNE = (34.70, 31.90)     # approx, coast west of Rehovot
YAGUR = (35.07, 32.73)           # approx
AFULA = (35.28972, 32.60778)
BEIT_SHEAN = (35.49889, 32.49611)
TIBERIAS = (35.52472, 32.78972)
METULA = (35.57667, 33.27889)
MALKIYYA = (35.50806, 33.10528)
LUBYA = (35.42935, 32.77589)
KAFR_SABT = (35.44079, 32.74358)
KHULDA = (34.90389, 31.81944)
BAYT_JIZ = (34.95417, 31.81278)
GEZER = (34.92139, 31.87528)
JER_W_EDGE = (35.19, 31.79)      # approx, western Jerusalem
KIRYAT_ANAVIM = (35.12, 31.80)   # approx, corridor
RUHAMA = (34.70564, 31.49668)    # Negev settlement bloc
NIRIM = (34.39583, 31.335)
EREZ = (34.54484, 31.5582)       # Gaza Strip, northern edge
KEREM_SHALOM = (34.2846, 31.2277)  # Gaza Strip, southern corner
BAYT_JIBRIN = (34.89827, 31.60531)
HEBRON_EDGE = (35.00, 31.38)     # approx, south-west of the Hebron Hills
ARAVA_N = (35.12, 30.60)         # approx
NEGEV_E = (35.05, 31.05)         # approx

# ── route segments ──
EGY_A = [(34.0, 31.15), RAFAH, GAZA, ASHKELON]
EGY_B = [ASHKELON, (34.62, 31.74), ISDUD]
EGY_RETREAT = [(34.70, 31.64), ASHKELON, GAZA]
EGY_HEBRON = [RAFAH, (34.5, 31.2), BEERSHEBA, (34.95, 31.4), HEBRON_HILLS]
LEG_A = [RAMALLAH, SHEIKH_JARRAH]
ISR_YOAV = [NEGBA, (34.75, 31.45), BEERSHEBA]
ISR_HOREV = [BEERSHEBA, NITZANA, ABU_AGEILA, (34.30, 31.12), RAFAH]
ISR_UVDA = [BEERSHEBA, NEGEV_MID, EILAT]
ISR_HIRAM = [NAZARETH, SAFED, (35.48, 33.12), LITANI]

ISRAEL = ("Israel", "Q801")
EGYPT = ("Kingdom of Egypt", "Q124943")
JORDAN = ("Jordan", "Q810")
IRAQ = ("Kingdom of Iraq", "Q149805")
SYRIA = ("First Syrian Republic", "Q26234937")
LEAGUE = ("Arab League", "Q7172")


# Israeli-held area by phase, each containing the one before (article: on 15 May a coastal strip
# from Rosh Hanikra to Rehovot with appendages to West Jerusalem and the Negev bloc near Negba, and a
# strip in the Galilee Panhandle, Jordan Valley and Beit She'an Valley, linked by the Jezreel Valley).
def _isr_may():
    return merge_rings(
        hull(ROSH_HANIKRA, ACRE, HAIFA, YAGUR, km=4),
        hull(HAIFA, NETANYA, km=2.5),                       # coastal road past the Arab enclave
        hull(NETANYA, HADERA, HADERA_E, KFAR_SABA_W, PETAH_TIKVA, REHOVOT, COAST_YAVNE, TEL_AVIV, km=3),
        hull(YAGUR, AFULA, BEIT_SHEAN, km=4),               # Jezreel Valley
        hull(BEIT_SHEAN, DEGANIA, TIBERIAS, SAFED, METULA, MISHMAR_HAYARDEN, km=3),
        hull(REHOVOT, KHULDA, BAYT_JIZ, km=2.5), hull(BAYT_JIZ, KIRYAT_ANAVIM, JER_W_EDGE, km=2.5),
        hull(REHOVOT, NEGBA, km=2.5), hull(NEGBA, RUHAMA, NIRIM, km=3),
    )


def _isr_july():   # + Operation Dani, Dekel, Lubya, the Little Triangle
    return merge_rings(_isr_may(),
                       hull(PETAH_TIKVA, LYDDA, RAMLA, GEZER, KHULDA, REHOVOT, km=3),
                       hull(ACRE, YAGUR, AFULA, NAZARETH, km=3),
                       hull(NAZARETH, LUBYA, KAFR_SABT, TIBERIAS, km=2.5),
                       hull(HAIFA, IJZIM, HADERA, km=3))


def _isr_oct():    # + Operation Yoav (Beersheba, Faluja pocket left out) and Operation Hiram
    return merge_rings(_isr_july(),
                       hull(NEGBA, RUHAMA, BEERSHEBA, km=3),
                       hull(ROSH_HANIKRA, MALKIYYA, SAFED, TIBERIAS, NAZARETH, ACRE, km=3))


def _isr_jan():    # + Operation Horev: the Western Negev
    return merge_rings(_isr_oct(), hull(NIRIM, KEREM_SHALOM, NITZANA, BEERSHEBA, km=3))


def _isr_1949():   # + the armistices: the southern coast, Faluja
    return merge_rings(_isr_jan(),
                       hull(REHOVOT, COAST_YAVNE, ISDUD, ASHKELON, EREZ, RUHAMA, NEGBA, FALUJA, BAYT_JIBRIN, km=3),
                       hull(RUHAMA, BEERSHEBA, HEBRON_EDGE, BAYT_JIBRIN, km=3))


def _isr_uvda():   # + Operation Uvda: the southern Negev to Umm Rashrash
    return merge_rings(_isr_1949(), hull(NITZANA, BEERSHEBA, NEGEV_E, ARAVA_N, EILAT, km=3))


def _egy_may():    # the coast road to Isdud, the Majdal-Faluja-Bayt Jibrin road, Beersheba-Hebron
    # (the Rafah-Beersheba road is left as a route: closing that loop would shade over the Negev bloc)
    return merge_rings(
        hull(RAFAH, GAZA, ASHKELON, ISDUD, km=4),
        hull(ASHKELON, FALUJA, BAYT_JIBRIN, HEBRON_HILLS, km=1.5),
        hull(BEERSHEBA, (34.95, 31.4), HEBRON_HILLS, km=3),
    )


def build() -> dict:
    st = Story()

    # 1 ──
    st.step("declaration", "Two strips and a declaration", "April – 14 May 1948",
            """The civil war in Mandatory Palestine had run since the UN partition vote of 29 November 1947. Through Plan Dalet, from 1 April to 14 May, Zionist forces conducted eight of their thirteen full-scale military operations outside the area the partition plan allotted to a Jewish state. On 14 May Zionist leaders declared the State of Israel a few hours before the British Mandate ended at midnight. Israel then held two connected strips: the coastal plain with arms toward Jerusalem and the Negev settlements, and the Galilee Panhandle and Jordan Valley, linked through the Jezreel Valley. Arab forces held the rest, including a small enclave south of Haifa.""",
            date=when(1948, 4, end=(1948, 5, 14)),
            entities=[ent("Mandatory Palestine", "Q193714", role="mandate ending at midnight, 14 May", show=True),
                      ent("1947–1948 Civil War in Mandatory Palestine", "Q2379101", role="preceding civil war"),
                      ent(*ISRAEL, role="declared 14 May 1948", show=True),
                      ent("Haganah", "Q252054", role="main Jewish armed force"),
                      ent("Palmach", "Q385509", role="Haganah strike force"),
                      ent("Irgun", "Q207913", role="armed group, to autumn 1948"),
                      ent("David Ben-Gurion", "Q37610", role="head of the provisional government")])
    st.state("r-isr", active=True, area=_isr_may())
    st.state("tel-aviv", active=True)
    st.state("haifa", active=True)
    st.state("jerusalem", active=True)
    st.put("isr-center", at=list(TEL_AVIV))
    st.put("isr-jer", at=list(JERUSALEM_W))
    st.put("isr-south", at=list(NEGBA))
    st.put("isr-north", at=list(DEGANIA))

    # 2 ──
    st.step("invasion", "The armies cross the frontier", "15 May 1948",
            """On the morning of 15 May the regular armies of Egypt, Transjordan and Syria entered the former Mandate, and an Iraqi brigade group crossed the Jordan and attacked kibbutz Gesher. Lebanon called off its planned invasion at the last minute but backed the Arab Liberation Army. At Damascus on 11-13 May King Abdullah had rejected the plan to meet at Nazareth and push on to Haifa; he proposed that the Arab Legion enter Ramallah and Nablus and link with the Egyptians at Hebron. The Arab armies had the initiative and far greater firepower. Manpower is disputed; Israeli military historian Martin van Creveld judges the sides fairly evenly matched at the start, with the ratio shifting in Israel's favour as the war went on.""",
            date=when(1948, 5, 15),
            entities=[ent(*EGYPT, role="invaded from the south", show=True),
                      ent(*JORDAN, role="Arab Legion entered the east", show=True),
                      ent(*SYRIA, role="invaded from the northeast", show=True),
                      ent(*IRAQ, role="crossed the Jordan at Gesher, then held northern Samaria", show=True),
                      ent(*LEAGUE, role="coalition"),
                      ent("Arab Legion", "Q44202", role="Transjordan's army")],
            camera={"center": [35.1, 31.9], "zoom": 6.4})
    st.put("egy-main", at=[34.24, 31.29])
    st.put("egy-hebron", at=[34.24, 31.29])
    st.put("legion", at=list(RAMALLAH))
    st.put("syria", at=[35.75, 32.68])
    st.put("iraq", at=list(GESHER))
    st.note([34.15, 31.15], "Egyptian column enters", "event")

    # 3 ──
    st.step("negev-kibbutzim", "Egypt in the Negev and on the coast", "15 – 24 May 1948",
            """The Egyptian force, with Muslim Brotherhood volunteers, split. The main body went north along the coast, a mixed force took Beersheba on 19 May and advanced to the Hebron Hills, later fighting beside the Arab Legion at kibbutz Ramat Rachel, south of Jerusalem. The Egyptians besieged kibbutzim on their flanks: Nirim and Kfar Darom held on 15 May, and at Yad Mordechai, from 19 May, about 100 defenders with light weapons delayed a column of some 2,500 Egyptians with armor, artillery and aircraft for five days. After a final attack on 23 May the defenders withdrew in the night, and on 24 May the Egyptians shelled the empty kibbutz and occupied it. That day the Egyptians also reached Majdal and made it their headquarters. The delay bought the Israelis time to deploy the heavy weapons now arriving.""",
            date=when(1948, 5, 15, end=(1948, 5, 24)),
            entities=[ent(*EGYPT, show=True),
                      ent("Negev", "Q162843", role="desert theatre")],
            camera={"center": [34.7, 31.45], "zoom": 8.0})
    st.state("route-egy", active=True, line=chain(EGY_A))
    st.state("route-hebron", active=True, line=chain(EGY_HEBRON))
    st.state("beersheba", active=True, state="captured", by="egy")
    st.state("yad-mordechai", active=True, state="captured", by="egy")
    st.state("gaza", active=True)
    st.state("r-egy", active=True, area=_egy_may())
    st.put("egy-main", start=[34.24, 31.29], at=list(ASHKELON), move="advance", via=[GAZA])
    conj(st)
    st.put("egy-hebron", start=[34.24, 31.29], at=list(HEBRON_HILLS), move="advance", via=[BEERSHEBA])
    conj(st)

    # 4 ──
    st.step("jordan-valley", "Syrians at the Sea of Galilee", "15 – 20 May 1948",
            """In the north the Syrian 2nd Brigade attacked kibbutz Ein Gev on the eastern shore of the Sea of Galilee as a diversion, and the 1st Brigade advanced along the lake's southern end into the lower Jordan Valley. Two assaults on Samakh were repelled, but a third, on 18 May, took it; the members of Sha'ar HaGolan and Masada fled, and local Arabs looted the abandoned kibbutzim. By 19 May Israeli morale had plummeted, and Yigael Yadin ordered no voluntary abandonment of positions. On 20 May the Syrians attacked Degania Alef and Degania Bet after an artillery barrage. Local militia reinforced by Carmeli Brigade men, with 20 mm guns, mortars, a Davidka and PIATs, held, and the Syrian armor withdrew with losses.""",
            date=when(1948, 5, 15, end=(1948, 5, 20)),
            entities=[ent(*SYRIA, show=True)],
            camera={"center": [35.55, 32.75], "zoom": 9.0})
    st.state("route-syria", active=True, line=chain([(35.75, 32.68), SAMAKH, DEGANIA]))
    st.state("samakh", active=True, state="captured", by="syr")
    st.state("degania", active=True, state="held")
    st.put("syria", start=[35.75, 32.68], at=[35.575, 32.715], move="attack", via=[SAMAKH])
    conj(st)

    # 5 ──
    st.step("jerusalem", "Fighting for Jerusalem", "16 – 28 May 1948",
            """The heaviest fighting came in Jerusalem and on the road to Tel Aviv, between the Arab Legion and Israeli forces. A day before the declaration the Haganah and Irgun had taken British posts in the Old City, then many other parts of the city. On 16 May Arab irregulars attacked the Jewish Quarter; on 17-18 May a Haganah assault was stopped at the Jaffa Gate, while the Harel Brigade took Mount Zion and a Palmach unit briefly held the Zion Gate. Ordered in by King Abdullah, the Legion came from Ramallah on 19 May, defeated the Irgun at Sheikh Jarrah and was repulsed at Mandelbaum Gate, Mount Scopus and the Notre Dame monastery. On 28 May the Jewish Quarter surrendered and its inhabitants were expelled.""",
            date=when(1948, 5, 16, end=(1948, 5, 28)),
            entities=[ent("Jerusalem", "Q1218", role="contested city"),
                      ent("Arab Legion", "Q44202", role="entered the city 19 May", show=False),
                      ent("Haganah", "Q252054", role="defended the Jewish Quarter")],
            camera={"center": [35.15, 31.85], "zoom": 9.6})
    st.state("route-legion", active=True, line=chain(LEG_A))
    st.put("legion", start=list(RAMALLAH), at=list(SHEIKH_JARRAH), move="attack")
    st.note([35.235, 31.775], "Jewish Quarter surrenders, 28 May", "event")

    # 6 ──
    st.step("isdud", "The Egyptian drive halted at Isdud", "28 May – 3 June 1948",
            """The Egyptians renewed their northward advance on 28 May and stopped at a destroyed bridge north of Isdud. Had they pushed on toward Tel Aviv, only two and a half companies of the Givati Brigade were in place to block them; the Givati Brigade reported the advance, but no fighters were sent to confront the Egyptians. From 29 May to 3 June Operation Pleshet checked the drive. The new Israeli air force bombed and strafed Isdud and the counterattack by Givati, supported by Napoleonchik guns and mortars, was repulsed. The Egyptian command nonetheless feared being cut off, and an Egyptian supply column was ambushed. On 2 June 140 defenders drove back a battalion at Negba. The Egyptian line then settled in place.""",
            date=when(1948, 5, 28, end=(1948, 6, 3)),
            entities=[ent(*EGYPT, show=True)],
            camera={"center": [34.65, 31.7], "zoom": 9.4})
    st.state("route-egy", line=chain(EGY_A, EGY_B))
    st.state("negba", active=True, state="held")
    st.put("egy-main", at=list(ISDUD), move="advance", via=[(34.62, 31.74)])
    conj(st)

    # 7 ──
    st.step("first-truce", "The first truce", "11 June – 8 July 1948",
            """A UN truce declared on 29 May took effect on 11 June and lasted 28 days. Neither side kept to its spirit: both used it to improve their positions. The Israelis increased manpower from roughly 30,000-35,000 to almost 65,000 through mobilization and immigration, and brought in rifles, machine guns and ammunition from Czechoslovakia plus artillery and half-tracks bought in the United States and Western Europe. Yitzhak Rabin later said that without the Czechoslovak arms it was doubtful the war could have been fought. Benny Morris writes that the army meeting the Arab states in July was radically different from, and far stronger than, the one they met in May. In the north the Syrians had left Samakh on 21 May but took Mishmar HaYarden on 10 June.""",
            date=when(1948, 6, 11, end=(1948, 7, 8)),
            entities=[ent("Israel Defense Forces", "Q58967", role="formed 26 May 1948"),
                      ent("Benny Morris", "Q374803", role="historian quoted")],
            camera={"center": [34.9, 31.8], "zoom": 6.6})
    st.state("tel-aviv", active=True)
    st.state("samakh", state="captured", by="isr")
    st.put("syria", at=list(MISHMAR_HAYARDEN))
    st.put("iraq", at=list(JENIN))

    # 8 ──
    st.step("ten-days-south", "The Ten Days: the southern front", "8 – 18 July 1948",
            """Fighting resumed on 8 July. The Egyptians struck first to widen the strip along the Majdal-Faluja-Bayt Jibrin road that kept Israeli settlements in the Negev cut off; they took a crossroads southwest of Negba, and Israel evacuated Kfar Darom. The Israelis answered with Operation An-Far, taking Ibdis and Tell es-Safi but not the police fort at Iraq Suwaydan. On 12 July the Egyptians attacked Negba with three infantry battalions, armor and artillery and were repulsed, with an estimated 200-300 Egyptian casualties; Israel lost 5 killed. Operation Death to the Invader, 16-18 July, failed to link the Negev settlements to the rest of Israel.""",
            date=when(1948, 7, 8, end=(1948, 7, 18)),
            entities=[ent(*EGYPT, show=True)],
            camera={"center": [34.65, 31.55], "zoom": 9.0})
    st.state("faluja", active=True)
    st.put("egy-main", at=[34.70, 31.64], move="attack")
    conj(st)
    st.put("isr-south", at=[34.70, 31.69], move="attack")
    conj(st)

    # 9 ──
    st.step("galilee-july", "Operation Dekel and Operation Brosh", "9 – 18 July 1948",
            """In the Galilee the IDF launched Operation Dekel against the Arab Liberation Army and local irregulars. It overran most of the Lower Galilee against weak resistance; Druze communities were taken without a fight, and Nazareth fell on 16 July with minimal resistance. A thrust east to Sakhnin met a counterattack and the IDF withdrew. In the east the ALA's repeated attacks on Ilaniya, 11-16 July, were repulsed with heavy losses. Operation Brosh, meant to dislodge Syrian forces from the Eastern Galilee and the Benot Yaakov Bridge, gained ground but did not remove them; Israel lost 95 killed, and the Syrians stayed until the 1949 armistice.""",
            date=when(1948, 7, 9, end=(1948, 7, 18)),
            entities=[ent("Galilee", "Q83241", role="northern theatre"),
                      ent("Arab Liberation Army", "Q623911", role="opposed Operation Dekel")],
            camera={"center": [35.4, 32.8], "zoom": 8.4})
    st.state("nazareth", active=True, state="captured", by="isr")
    st.put("ala", at=list(SAKHNIN))
    st.put("isr-north", start=list(DEGANIA), at=list(NAZARETH), move="attack")
    conj(st)

    # 10 ──
    st.step("dani", "Operation Dani: Lydda and Ramle", "10 – 18 July 1948",
            """Operation Dani was meant to take the remaining Arab-held stretches of the Tel Aviv-Jerusalem road and the hills from Latrun to Ramallah. The IDF committed three brigades, extra battalions and about 30 guns. Lydda fell on 11 July, and Ramla the next day after its notables surrendered. After an Arab Legion armored-car unit entered Lydda on 12 July and a firefight with locals joining in, Ben-Gurion authorized the expulsion of the civilians, some 50,000-70,000 people of Lydda and Ramle, who were violently expelled. Hundreds of Palestinians were killed in multiple mass killing events in Lydda, and many of the evictees died on the long walk under the hot July sun. Attacks on Latrun on 15-16 and 18 July failed.""",
            date=when(1948, 7, 10, end=(1948, 7, 18)),
            entities=[ent("Battles of Latrun (1948)", "Q2096397", role="fort not taken", show=False),
                      ent("1948 Palestinian exodus", "Q13220089", role="expulsion and flight"),
                      ent("Arab Legion", "Q44202", role="defended Latrun")],
            camera={"center": [35.0, 31.9], "zoom": 9.4})
    st.state("lydda", active=True, state="captured", by="isr")
    st.state("ramla", active=True, state="captured", by="isr")
    st.state("latrun", active=True, state="held")
    st.put("isr-center", start=list(TEL_AVIV), at=list(LYDDA), move="attack", via=[(34.88, 32.0)])
    conj(st)
    st.put("legion", at=list(LATRUN))   # the Legion had held Latrun since 18 May

    # 11 ──
    st.step("second-truce", "Second truce, the Little Triangle and Bernadotte", "18 July – 15 October 1948",
            """The second truce took effect at 19:00 on 18 July. Fighting did not stop. On 24 July Israel launched Operation Shoter against the Little Triangle, a pocket south of Haifa whose villagers had been firing on traffic on the Tel Aviv-Haifa road. After two assaults failed, an infantry and armor attack with shelling broke the defenders; most inhabitants fled, hundreds were forcibly expelled in the following days, and at least a hundred militiamen and civilians were killed. On 16 September Count Folke Bernadotte proposed a new partition; the next day Lehi assassinated him in Jerusalem. On 22 September Israel extended its jurisdiction to all areas taken since the war began.""",
            date=when(1948, 7, 18, end=(1948, 10, 15)),
            entities=[ent("Folke Bernadotte", "Q212163", role="UN mediator, killed 17 September 1948"),
                      ent("1948 Palestinian exodus", "Q13220089", role="refugees from the Little Triangle")],
            camera={"center": [35.0, 32.2], "zoom": 7.6})
    st.state("r-isr", area=_isr_july())
    st.put("isr-center", at=list(IJZIM), move="attack")
    conj(st)

    # 12 ──
    st.step("yoav", "Operation Yoav: the Egyptians driven from the northern Negev", "15 – 22 October 1948",
            """On 15 October Israel launched Operation Yoav, led by Yigal Allon with three infantry brigades and one armored brigade, to split the Egyptian forces along the coast from the Beersheba-Hebron-Jerusalem road and take the whole Negev. A British diplomatic campaign to have the whole Negev handed to Egypt and Jordan made Ben-Gurion anxious to control it as soon as possible. The Egyptian line, lacking depth, broke. Beersheba fell on 21 October, with 120 Egyptian prisoners, and Israeli naval craft shelled Majdal and Gaza. On 22 October naval commandos sank the Egyptian flagship Emir Farouk. At Faluja an encircled Egyptian force held out until the 1949 armistice. Operation Ha-Har opened in the Jerusalem corridor on 19 October.""",
            date=when(1948, 10, 15, end=(1948, 10, 22)),
            entities=[ent("Operation Yoav", "Q2890420", role="Israeli offensive in the northern Negev"),
                      ent("Negev", "Q162843", role="theatre"),
                      ent(*EGYPT, show=True)],
            camera={"center": [34.7, 31.45], "zoom": 8.2})
    st.state("route-isr-south", active=True, line=chain(ISR_YOAV))
    st.state("r-isr", area=merge_rings(_isr_july(), hull(NEGBA, RUHAMA, BEERSHEBA, km=3)))
    st.state("beersheba", state="captured", by="isr")
    st.state("faluja", active=True, state="contested")
    st.state("r-egy", active=False)
    st.put("isr-south", start=[34.70, 31.69], at=list(BEERSHEBA), move="attack", via=ISR_YOAV[1:-1])
    st.put("egy-main", start=[34.70, 31.64], at=list(GAZA), move="retreat", via=[ASHKELON])
    conj(st)
    st.hide("egy-hebron")

    # 13 ──
    st.step("hiram", "Operation Hiram: the Upper Galilee", "24 – 31 October 1948",
            """After the third truce began on 22 October, the Arab Liberation Army attacked Manara and took Sheikh Abed, cutting off Manara and Misgav Am. The IDF then launched Operation Hiram under Moshe Carmel, with four infantry brigades; it lasted 60 hours, dated from 24 October in one account and to 29-31 October in another. It took the Upper Galilee, drove the ALA back to Lebanon, destroyed a Syrian battalion and advanced about 8 km into Lebanon to the Litani. Arab losses were estimated at 400 dead and 550 prisoners; some prisoners were reportedly executed by Israeli forces. An estimated 50,000 Palestinians fled or were expelled into Lebanon. In the Lebanese village of Hula two Israeli officers killed 35-58 prisoners; both were later tried.""",
            date=when(1948, 10, 24, end=(1948, 10, 31)),
            entities=[ent("Operation Hiram", "Q2915580", role="Israeli offensive in the Galilee"),
                      ent("Galilee", "Q83241", role="theatre"),
                      ent("1948 Palestinian exodus", "Q13220089", role="refugees into Lebanon")],
            camera={"center": [35.4, 33.0], "zoom": 8.4})
    st.state("route-north", active=True, line=chain(ISR_HIRAM))
    st.state("safed", active=True)
    st.state("r-isr", area=_isr_oct())
    st.put("isr-north", start=list(NAZARETH), at=list(LITANI), move="attack", via=ISR_HIRAM[1:-1])
    conj(st)
    st.put("ala", start=list(SAKHNIN), at=[35.30, 33.40], move="retreat", via=[(35.30, 33.10)])
    conj(st)

    # 14 ──
    st.step("horev", "Operation Horev and the Sinai raid", "22 December 1948 – 7 January 1949",
            """On 22 December the IDF launched Operation Horev to drive the remaining Egyptian forces from the Negev. In five days it secured the Western Negev. Israeli forces raided toward Nitzana and entered the Sinai on 28 December, taking Umm Katef and Abu Ageila and advancing toward Al Arish. They pulled out on 2 January 1949 under joint British-American pressure and a British threat of military action. Fighting at Rafah then surrounded the Egyptian troops in Gaza, and on 7 January the Egyptians agreed to talk about a ceasefire. Earlier, Israeli forces retook the ruins of Yad Mordechai on 5 November, Operation Shmone took the Tegart fort at Iraq Suwaydan on 9 November, and Operation Assaf, 5-7 December, fought for the Western Negev and repulsed an Egyptian counterattack.""",
            date=when(1948, 12, 22, end=(1949, 1, 7)),
            entities=[ent("Operation Horev", "Q2777473", role="Israeli offensive against Egypt"),
                      ent(*EGYPT, show=True)],
            camera={"center": [34.55, 31.1], "zoom": 8.0})
    st.state("route-isr-south", line=chain(ISR_YOAV, ISR_HOREV))
    st.state("r-isr", area=_isr_jan())
    st.state("rafah", active=True)
    st.state("yad-mordechai", active=True, state="captured", by="isr")
    st.put("isr-south", start=list(BEERSHEBA), at=list(RAFAH), move="attack", via=ISR_HOREV[1:-1])
    conj(st)

    # 15 ──
    st.step("armistices", "The armistice agreements", "24 February – 20 July 1949",
            """Israel signed separate armistices with Egypt on 24 February, Lebanon on 23 March, Transjordan on 3 April and Syria on 20 July 1949. The lines became known as the Green Line. Israel then controlled about 78 percent of former Mandatory Palestine, some 21,000 square km, about a third more than the partition plan gave the Jewish state; Egypt held the Gaza Strip and Transjordan the West Bank with East Jerusalem. Faluja was peacefully transferred to Israel. Just before the Transjordan agreement Yigal Allon proposed conquering the West Bank to the Jordan; Ben-Gurion refused, fearing Western reaction. A UN Truce Supervision Organization was set up to monitor the lines.""",
            date=when(1949, 2, 24, end=(1949, 7, 20)),
            entities=[ent(*ISRAEL, show=True), ent(*EGYPT, show=True), ent(*JORDAN, show=True), ent(*SYRIA, show=True)],
            camera={"center": [35.1, 31.8], "zoom": 6.6})
    st.state("r-isr", area=_isr_1949())
    st.state("faluja", state="captured", by="isr")
    st.state("gaza", active=True)
    st.put("isr-south", at=list(BEERSHEBA))   # the IDF pulled out of Gaza after 7 January

    # 16 ──
    st.step("uvda", "Operation Uvda reaches the Red Sea", "5 – 10 March 1949",
            """On 5 March Operation Uvda began, after nearly a month of reconnaissance, to secure the Southern Negev. The Golani, Negev and Alexandroni brigades took part with naval support. The IDF met no significant resistance, because the area was already assigned to the Jewish state in the UN partition plan; the aim was to establish Israeli sovereignty rather than to conquer. On 10 March Israeli forces reached the southern tip of Palestine at Umm Rashrash on the Red Sea, where Eilat was later built, and took it without a battle. At 16:00 soldiers raised a hand-made flag, the Ink Flag, claiming Umm Rashrash for Israel; its raising is considered the end of the war.""",
            date=when(1949, 3, 5, end=(1949, 3, 10)),
            entities=[ent("Negev", "Q162843", role="southern Negev secured"),
                      ent(*ISRAEL, show=True)],
            camera={"center": [34.9, 30.4], "zoom": 7.0})
    st.state("route-uvda", active=True, line=chain(ISR_UVDA))
    st.state("r-isr", area=_isr_uvda())
    st.state("eilat", active=True, state="captured", by="isr")
    st.put("isr-south", start=list(BEERSHEBA), at=list(EILAT), move="advance", via=ISR_UVDA[1:-1])
    conj(st)

    features = [
        city("tel-aviv", TEL_AVIV, "Tel Aviv", name="Tel Aviv", qid="Q33935", kind="city"),
        city("haifa", HAIFA, "Haifa", name="Haifa", qid="Q41621", kind="port"),
        city("jerusalem", JERUSALEM, "Jerusalem", name="Jerusalem", qid="Q1218", kind="city"),
        city("beersheba", BEERSHEBA, "Beersheba", kind="town"),
        city("gaza", GAZA, "Gaza", kind="city"),
        city("rafah", RAFAH, "Rafah", kind="town"),
        city("lydda", LYDDA, "Lydda", kind="town"),
        city("ramla", RAMLA, "Ramla", kind="town"),
        city("nazareth", NAZARETH, "Nazareth", kind="town"),
        city("safed", SAFED, "Safed", kind="town"),
        city("eilat", EILAT, "Umm Rashrash (Eilat)", kind="port"),
        city("yad-mordechai", YAD_MORDECHAI, "Yad Mordechai", kind="village"),
        city("negba", NEGBA, "Negba", kind="village"),
        city("degania", DEGANIA, "Degania Alef", kind="village"),
        city("samakh", SAMAKH, "Samakh", kind="village"),
        city("faluja", FALUJA, "Faluja pocket", kind="village"),
        site("latrun", LATRUN, "Latrun", "Battles of Latrun (1948)", "Q2096397"),
        region("r-isr", "extent", "Israeli-held territory (reconstructed)", _isr_may(), side="isr"),
        region("r-egy", "extent", "Egyptian-held area, late May 1948 (reconstructed)", _egy_may(), side="egy"),
        march("route-egy", "Egyptian main column, May 1948", chain(EGY_A, EGY_B), side="egy"),
        march("route-hebron", "Egyptian column to the Hebron Hills", chain(EGY_HEBRON), side="egy"),
        march("route-syria", "Syrian advance at the Sea of Galilee", chain([(35.75, 32.68), SAMAKH, DEGANIA]), side="syr"),
        march("route-legion", "Arab Legion into Jerusalem", chain(LEG_A), side="jor"),
        march("route-isr-south", "Israeli southern offensives, 1948-49", chain(ISR_YOAV, ISR_HOREV), side="isr"),
        march("route-uvda", "Operation Uvda, March 1949", chain(ISR_UVDA), side="isr"),
        march("route-north", "Operation Hiram", chain(ISR_HIRAM), side="isr"),
    ]
    return st.doc(
        schema=3, slug="1948-arabisraeli-war", kind="war",
        entity={"name": "1948 Arab–Israeli War", "wikidata": "Q49092"},
        title="1948 Arab–Israeli War, 1948–1949",
        date_label="April 1948 – July 1949", year=1948,
        period={"start": {"year": 1948, "month": 4}, "end": {"year": 1949, "month": 7}},
        camera={"center": [35.0, 31.6], "zoom": 6.3},
        intro="""The 1948 Arab-Israeli War, from 15 May 1948 to 10 March 1949, was the second and final stage of the 1948 Palestine war. The civil war in Mandatory Palestine, which began after the UN partition vote of 29 November 1947, became a war between states when Israel declared independence on 14 May 1948, the British Mandate ended at midnight, and Egyptian, Transjordanian and Syrian armies, with Iraqi forces, entered the territory the next morning. Fighting came in three phases, separated by UN truces on 11 June and 18 July. Israel expanded its forces, took the Lower and Upper Galilee and the Negev, and signed armistices with Egypt, Lebanon, Transjordan and Syria in 1949. Hundreds of thousands of Palestinian Arabs fled or were expelled. This replay follows the main fronts.""",
        outcome="Israel signed 1949 armistices with Egypt, Lebanon, Transjordan and Syria and held about 78 percent of Mandatory Palestine; around 750,000 Palestinian Arabs fled or were expelled during the civil war and this war.",
        uncertainty="""All army positions, routes and shaded areas are approximate reconstructions: the Egyptian, Arab Legion, Syrian, Iraqi and ALA positions and moves, the Sinai waypoints, the southern Negev route and the Israeli- and Egyptian-held areas, which are rough hulls. Figures are contested: Israel lost 6,373 dead, about 4,000 of them soldiers; Palestinian historian Aref al-Aref counted 3,700 dead in the Arab armies, one estimate puts all Arab dead at 7,000 including 3,000 Palestinians, and Henry Laurens gives 13,000 Palestinian dead. About 750,000 Palestinian Arabs fled or were expelled over the civil war and this war; the UN Conciliation Commission estimated 711,000 refugees in 1951. Opening strengths are an unattributed tally, 29,677 for Israel at first and about 13,000 for the Arab armies; Israeli military historian Martin van Creveld judges the sides fairly evenly matched in manpower at the start. Operation Hiram is dated from 24 October in one account and to 29-31 October in another. Historians dispute Plan Dalet's intent (Walid Khalidi and Ilan Pappé see a plan of conquest and expulsion, Benny Morris sees no such intent), the causes of the exodus, the military balance and the Arab states' aims; the New Historians challenged the older Zionist narrative on the military balance, the origins of the refugee problem and Arab war aims, and Walid Khalidi has worked to disprove the official Israeli account that the exodus was voluntary.""",
        legend=[{"swatch": "#1d4ed8", "label": "Israeli-held area (reconstructed)", "style": "fill"},
                {"swatch": "#b45309", "label": "Egyptian-held area (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Israeli advance", "style": "line"},
                {"swatch": "#b45309", "label": "Arab army advance", "style": "line"}],
        sources=[{"title": "1948 Arab–Israeli War — Wikipedia", "url": "https://en.wikipedia.org/wiki/1948_Arab–Israeli_War", "kind": "web"},
                 {"title": "Battles of Latrun (1948) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battles_of_Latrun_(1948)", "kind": "web"},
                 {"title": "Operation Hiram — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Hiram", "kind": "web"}],
        sides=[{"id": "isr", "name": "Israel", "color": "#1d4ed8", "polity": {"name": ISRAEL[0], "wikidata": ISRAEL[1]}},
               {"id": "egy", "name": "Egypt", "color": "#b45309", "polity": {"name": EGYPT[0], "wikidata": EGYPT[1]}},
               {"id": "jor", "name": "Transjordan", "color": "#15803d", "polity": {"name": JORDAN[0], "wikidata": JORDAN[1]}},
               {"id": "syr", "name": "Syria", "color": "#b91c1c", "polity": {"name": SYRIA[0], "wikidata": SYRIA[1]}},
               {"id": "irq", "name": "Iraq", "color": "#6d28d9", "polity": {"name": IRAQ[0], "wikidata": IRAQ[1]}},
               {"id": "ala", "name": "Arab Liberation Army", "color": "#0e7490"}],
        units=[{"id": "isr-center", "side": "isr", "kind": "army", "label": "Israeli central forces"},
               {"id": "isr-jer", "side": "isr", "kind": "army", "label": "Israeli forces in Jerusalem"},
               {"id": "isr-south", "side": "isr", "kind": "army", "label": "Israeli southern forces"},
               {"id": "isr-north", "side": "isr", "kind": "army", "label": "Israeli northern forces"},
               {"id": "egy-main", "side": "egy", "kind": "army", "label": "Egyptian main force"},
               {"id": "egy-hebron", "side": "egy", "kind": "army", "label": "Egyptian force to Hebron"},
               {"id": "legion", "side": "jor", "kind": "army", "label": "Arab Legion"},
               {"id": "syria", "side": "syr", "kind": "army", "label": "Syrian brigades"},
               {"id": "iraq", "side": "irq", "kind": "army", "label": "Iraqi force"},
               {"id": "ala", "side": "ala", "kind": "army", "label": "Arab Liberation Army"}],
        features=features,
    )
