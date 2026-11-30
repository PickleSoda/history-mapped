"""The Mongol conquests, 1206–1279 — map story builder (schema 3, expansion).

A whole-continent expansion story: the land the Mongols held is one region that
grows step by step, armies march on routes that lengthen as they go, and the
cities taken change hands. The Mongol Empire and the states it fought are
linked with `show=True` so the player outlines their own dated borders from
OpenHistoricalMap. The story stops at Yamen in 1279 (Wikidata dates the whole
subject 1206–1337).

Anchors: city and battle points from each place's Wikidata P625 via `research`
(Legnica, Mohi, Kalka, Ain Jalut, Baghdad, Xiangyang, Yamen, Kyiv, Bukhara,
Otrar, Yehuling, Zhongdu, Vladimir, Sit River, Ryazan, the Indus); places
marked "approx" are hand-placed and conjectural. Facts from the Wikipedia
articles "Mongol conquests", "Mongol invasion of the Khwarazmian Empire",
"Mongol campaigns in Central Asia", "Mongol conquest of Western Xia", "Mongol
conquest of the Jin dynasty", "Battle of the Kalka River", "Mongol invasion of
Kievan Rus'", "Mongol invasion of Europe", "Siege of Baghdad", "Hulegu Khan",
"Division of the Mongol Empire" and "Mongol conquest of the Song dynasty",
read through `research`. Routes and regions are reconstructions
(`conjectural`).
"""

from pipeline.map_stories.geo import hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
# Mongolia and the north
KARAKORUM = (102.82379, 47.19753)      # P625
ONON_SOURCE = (108.8, 48.8)            # approx: the 1206 kurultai "at the source of the Onon River"
# Western Xia and north China
YINCHUAN = (106.225, 38.485)           # P625
LINGWU = (106.33209, 38.09369)         # P625
WUWEI = (102.63286, 37.92781)          # P625
KHARA_KHOTO = (101.07, 41.95)          # Khara-Khoto ruins (approx)
WUHAI = (106.8, 39.67)                 # Wulahai (approx; site not fixed in the sources)
LANZHOU = (103.83177, 36.06171)        # P625
XIAN = (108.94222, 34.26111)           # P625
LUOYANG = (112.45, 34.62)              # approx
KAIFENG = (114.345, 34.795)            # P625
CAIZHOU = (114.37, 33.0)               # approx
JINAN = (117.0, 36.65)                 # approx
TAIYUAN = (112.54245, 37.87326)        # P625
DATONG = (113.29139, 40.09361)         # P625
YEHULING = (114.717, 41.1037)          # Battle of Yehuling P625
ZHONGDU = (116.39139, 39.905)          # Sieges of Zhongdu P625
LIAOYANG = (123.1772, 41.26432)        # P625
# Central Asia
ALMALIQ = (80.53306, 44.24)            # P625
BALASAGUN = (75.24842, 42.74759)       # P625
KASHGAR = (75.99, 39.47)               # approx
DZUNGARIAN_GATE = (82.3, 45.2)         # approx
OTRAR = (68.30297, 42.85148)           # P625
BUKHARA = (64.41028, 39.77778)         # Siege of Bukhara P625
SAMARKAND = (66.97583, 39.65472)       # P625
GURGANJ = (59.15307, 42.32613)         # Konye-Urgench P625
MERV = (62.1925, 37.66278)             # P625
NISHAPUR = (58.79583, 36.21333)        # P625
HERAT = (62.20306, 34.34194)           # P625
BALKH = (66.89889, 36.75806)           # P625
GHAZNI = (68.42333, 33.54917)          # P625
INDUS = (72.18, 33.77)                 # Battle of the Indus P625
BADAKHSHAN = (70.57, 37.12)            # approx: where Kuchlug was taken
ISLAND = (53.93, 36.8)                 # approx: the Caspian island where the shah died
# Persia, the Caucasus and the steppe
REY = (51.4, 35.7)                     # approx
QAZVIN = (50.0041, 36.28544)           # P625
ALAMUT = (50.5864, 36.4447)            # P625
HAMADAN = (48.51667, 34.8)             # P625
MARAGHEH = (46.23917, 37.39194)        # P625
TABRIZ = (46.29611, 38.07389)          # P625
MUGAN = (48.0, 39.3)                   # approx
TBILISI = (44.79, 41.72)               # approx
SHAMAKHI = (48.64, 40.63)              # approx
DERBENT = (48.28889, 42.05778)         # P625
KALKA = (37.49569, 47.25079)           # Battle of the Kalka River P625
# Rus' and Europe
BOLGAR = (49.03333, 54.96667)          # Volga Bulgaria P625
RYAZAN = (40.42771, 54.39711)          # Siege of Ryazan P625
KOLOMNA = (38.78333, 55.08333)         # P625
MOSCOW = (37.6175, 55.75056)           # P625
VLADIMIR = (40.40417, 56.12639)        # Siege of Vladimir P625
SIT = (37.85202, 58.06853)             # Battle of the Sit River P625
KOZELSK = (35.77667, 54.03528)         # P625
NOVGOROD = (31.27, 58.52)              # approx
CRIMEA = (34.3, 45.3)                  # approx
PEREYASLAV = (31.45, 50.07)            # approx
CHERNIGOV = (31.29472, 51.49389)       # P625
KIEV = (30.52361, 50.45)               # Siege of Kiev P625
LUBLIN = (22.57, 51.25)                # approx
KRAKOW = (19.93722, 50.06139)          # P625
LEGNICA = (16.22278, 51.14528)         # Battle of Legnica P625
VERETSKY = (22.87, 48.8)               # approx: the Carpathian pass
MOHI = (20.91306, 47.97778)            # Battle of Mohi P625
PEST = (19.07, 47.5)                   # approx
ESZTERGOM = (18.74028, 47.78556)       # P625
CROATIA = (15.97722, 45.81306)         # Zagreb P625; used only as the limit of the raid
# Iraq, Syria
BAGHDAD = (44.335, 33.3475)            # Siege of Baghdad P625
MOSUL = (43.12917, 36.34167)           # P625
RAQQA = (38.97, 35.95)                 # approx
ALEPPO = (37.16328, 36.19813)          # Siege of Aleppo P625
DAMASCUS = (36.29194, 33.51306)        # P625
AIN_JALUT = (35.357, 32.55)            # Battle of Ain Jalut P625
CAIRO = (31.24, 30.04)                 # approx
GAZA = (34.47, 31.52)                  # approx
# South China
XIANGYANG = (112.14028, 32.03056)      # Battle of Xiangyang P625
NANYANG = (112.53, 33.0)               # approx
WUHAN = (114.2975, 30.595)             # P625
JIUJIANG = (116.0, 29.7)               # approx
NANJING = (118.77889, 32.06083)        # P625
CHANGZHOU = (119.96917, 31.81217)      # P625
HANGZHOU = (120.1675, 30.25)           # P625
FUZHOU = (119.29167, 26.07694)         # P625
LANTAU = (113.95, 22.25)               # approx
YAMEN = (113.08, 22.27)                # Battle of Yamen P625
GUANGZHOU = (113.26, 23.13)            # P625
HAIFENG = (115.32, 22.97)              # approx: where Wen Tianxiang was captured
CHANGSHA = (112.94, 28.23)             # approx
CHONGQING = (106.55, 29.56)            # approx


def _line(*segments: list) -> list:
    """Join waypoint segments (each starting where the last ended) into one route line."""
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts)


def _sea(*segments: list) -> list:
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts, sea=True)


def _hull(*pts, km: float = 80) -> list:
    return hull_region(list(pts), km, max_points=32)


# ── routes: waypoints in marching order ─────────────────────────────────────
R_XIA = [KARAKORUM, (104.5, 44.5), (105.8, 41.8), WUHAI, YINCHUAN]
R_JIN = [KARAKORUM, (106.5, 44.5), (110.5, 42.8), YEHULING, ZHONGDU]
R_JEBE_MANCHURIA = [(112.0, 43.5), (117.5, 43.0), (121.0, 42.0), LIAOYANG]
R_JEBE_WEST = [KARAKORUM, (95.0, 47.0), (88.0, 46.3), (84.0, 45.0), ALMALIQ, BALASAGUN]
R_KUCHLUG = [BALASAGUN, (72.8, 40.5), (73.0, 39.0), (71.5, 38.2), BADAKHSHAN]
R_GENGHIS_W = [KARAKORUM, (95.0, 47.0), (88.0, 46.3), DZUNGARIAN_GATE, ALMALIQ, (72.0, 43.9), (67.0, 44.5), (64.4, 42.7), BUKHARA, SAMARKAND]
R_OTRAR = [DZUNGARIAN_GATE, ALMALIQ, (74.5, 43.6), OTRAR]
R_TO_GURGANJ = [OTRAR, SAMARKAND, BUKHARA, (61.9, 41.1), GURGANJ]
R_SHAH = [SAMARKAND, MERV, NISHAPUR, (55.5, 36.3), ISLAND]
R_TOLUI = [BALKH, (64.0, 37.2), MERV, (60.2, 36.9), NISHAPUR, (60.5, 35.2), HERAT]
R_GENGHIS_INDUS = [SAMARKAND, (67.3, 37.3), BALKH, (67.5, 35.2), (69.2, 34.6), INDUS]
R_JALAL = [GURGANJ, (58.9, 39.0), NISHAPUR, HERAT, GHAZNI, INDUS]
R_CASPIAN = [NISHAPUR, (55.5, 36.3), REY, QAZVIN, HAMADAN, MARAGHEH, TABRIZ, MUGAN, TBILISI, SHAMAKHI,
             (48.5, 41.4), DERBENT, (46.7, 43.9), (43.0, 46.2), (40.2, 47.3), KALKA]
R_XIA2 = [KHARA_KHOTO, WUWEI, (104.5, 37.9), LINGWU, YINCHUAN]
R_JIN2 = [YINCHUAN, (106.2, 35.5), XIAN, LUOYANG, KAIFENG, CAIZHOU]
R_RUS = [BOLGAR, (44.5, 54.6), RYAZAN, KOLOMNA, MOSCOW, VLADIMIR, SIT]
R_RUS2 = [SIT, (36.5, 55.8), KOZELSK]
R_SOUTH_RUS = [KOZELSK, (37.0, 50.5), (34.5, 47.8), CRIMEA, (33.5, 48.0), PEREYASLAV, CHERNIGOV, KIEV]
R_HUNGARY = [KIEV, (27.0, 49.5), (24.0, 49.2), VERETSKY, (21.5, 48.3), MOHI, PEST, ESZTERGOM]
R_CROATIA = [ESZTERGOM, (17.2, 46.6), CROATIA]
R_POLAND = [(26.0, 50.6), LUBLIN, KRAKOW, (18.0, 50.8), LEGNICA]
R_HULAGU = [SAMARKAND, MERV, NISHAPUR, (54.4, 36.2), ALAMUT, HAMADAN, BAGHDAD]
R_SYRIA = [TABRIZ, (44.2, 37.2), MOSUL, (41.0, 36.6), (38.7, 36.5), ALEPPO, DAMASCUS]
R_KITBUQA = [DAMASCUS, (35.7, 33.3), (35.4, 33.0), AIN_JALUT]
R_QUTUZ = [CAIRO, (32.3, 30.9), GAZA, (34.9, 32.4), AIN_JALUT]
R_AJU = [KAIFENG, NANYANG, XIANGYANG]
R_BAYAN = [XIANGYANG, WUHAN, JIUJIANG, (118.4, 31.4), NANJING, (119.45, 32.2), CHANGZHOU, (120.6, 31.3), HANGZHOU]
# Out through Hangzhou Bay and round Zhoushan; into the Yamen channel from the Huangmao sea, south of Macau.
R_SONG_FLIGHT = [HANGZHOU, (120.9, 30.38), (121.4, 30.45), (122.1, 30.55), (122.6, 29.8), (121.9, 28.0), (120.9, 26.6), FUZHOU,
                 (119.9, 25.6), (118.5, 24.3), (116.8, 22.9), (114.4, 22.2), LANTAU, (113.75, 22.1), (113.5, 21.98),
                 (113.3, 21.8), (113.12, 21.95), (113.1, 22.12), YAMEN]
R_YUAN_FLEET = [GUANGZHOU, (113.62, 22.8), (113.75, 22.5), (113.75, 22.25), (113.5, 21.98), (113.3, 21.8), (113.12, 21.95),
                (113.1, 22.12), YAMEN]

# ── regions (schematic hulls around places the sources name) ────────────────
STEPPE = _hull((90.0, 48.5), (100.0, 51.5), (112.0, 50.5), (117.0, 47.0), (108.0, 42.3), (96.0, 42.5), km=100)
XIA = _hull(YINCHUAN, WUWEI, KHARA_KHOTO, WUHAI, (108.5, 38.3), km=80)
XIA_FULL = _hull(YINCHUAN, WUWEI, LANZHOU, KHARA_KHOTO, LINGWU, km=80)
JIN_1215 = merge_rings(_hull(ZHONGDU, DATONG, TAIYUAN, (115.0, 38.4), YEHULING, km=100),
                       _hull(YEHULING, (118.0, 41.5), (120.5, 41.8), LIAOYANG, km=60))
TURKESTAN = _hull(ALMALIQ, BALASAGUN, OTRAR, KASHGAR, (87.6, 44.0), (88.0, 47.0), km=100)
KHW_1220 = _hull(OTRAR, SAMARKAND, BUKHARA, km=70)
KHWARAZM = _hull(OTRAR, SAMARKAND, BUKHARA, GURGANJ, MERV, NISHAPUR, HERAT, BALKH, GHAZNI, INDUS, km=70)
BRIDGE = _hull((62.5, 47.5), OTRAR, (66.0, 46.5), km=60)
CHINA_1234 = merge_rings(JIN_1215, XIA_FULL, _hull(KAIFENG, CAIZHOU, XIAN, LANZHOU, TAIYUAN, JINAN, km=80))
VOLGA = _hull(BOLGAR, (60.0, 51.0), (62.5, 47.5), (47.0, 47.5), (52.0, 52.0), km=60)
RUS_WEST = _hull((62.5, 47.5), (60.0, 51.0), (52.0, 52.0), (49.0, 55.5), (41.0, 55.0), (37.0, 53.0), (31.5, 51.5), KIEV,
                 (33.0, 47.4), (38.0, 47.8), (47.0, 47.5), km=40)
RUS_DEVASTATED_1238 = _hull(RYAZAN, VLADIMIR, SIT, KOZELSK, MOSCOW, km=50)
RUS_DEVASTATED_1240 = merge_rings(RUS_DEVASTATED_1238, _hull(CHERNIGOV, KIEV, PEREYASLAV, KOZELSK, km=50))
RAID_1241 = merge_rings(_hull(LUBLIN, KRAKOW, LEGNICA, km=60),
                        _hull(VERETSKY, MOHI, PEST, ESZTERGOM, (17.2, 46.6), CROATIA, km=60))
PERSIA_1258 = _hull(NISHAPUR, ALAMUT, HAMADAN, BAGHDAD, km=70)
PERSIA = _hull(NISHAPUR, ALAMUT, TABRIZ, MARAGHEH, MOSUL, BAGHDAD, HAMADAN, km=70)
SYRIA = _hull(ALEPPO, DAMASCUS, RAQQA, MOSUL, km=50)
HORDE = merge_rings(RUS_WEST, VOLGA)
CHAGATAI = _hull(ALMALIQ, KASHGAR, SAMARKAND, BALKH, BALASAGUN, OTRAR, km=90)
ILKHANATE = merge_rings(PERSIA, _hull(MERV, NISHAPUR, HERAT, (63.0, 35.5), km=70))
YUAN_1260 = merge_rings(STEPPE, XIA, CHINA_1234)
XIANGYANG_FRONT = _hull(XIANGYANG, NANYANG, km=60)
SOUTH_1276 = _hull(XIANGYANG, WUHAN, NANJING, CHANGZHOU, HANGZHOU, km=60)
SOUTH_COAST = _hull(HANGZHOU, FUZHOU, GUANGZHOU, YAMEN, CHANGSHA, CHONGQING, XIANGYANG, km=60)

MONGOL_EMPIRE = ("Mongol Empire", "Q12557")


def polities(*extra: tuple) -> list[dict]:
    """The Mongol Empire plus other states, each drawn from OpenHistoricalMap at the step's date."""
    return [ent(*MONGOL_EMPIRE, show=True)] + [ent(n, q, role=r, show=True) for n, q, r in extra]


CHRONICLE = "genghis-khan-and-the-mongol-conquests-to-1260-c-1162-1260-ce"
CHRONICLE_ENTRIES = {
    "khan": 11, "xia": 19, "jin": 22, "qara-khitai": 29, "otrar-bukhara": 34, "khorasan": 39,
    "caspian": 48, "xia-jin-end": 55, "rus-1237": 73, "kiev": 76, "poland-hungary": 79, "khanates": 102,
}


def build() -> dict:
    st = Story()
    out: set[str] = set()  # units currently hidden or never placed

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    placed: set[str] = set()

    def go(uid: str, path: list, label: str | None = None, kind: str = "march", at=None, **pl) -> None:  # noqa: ANN001
        """Move a unit along `path`; a unit not on the map starts at the path's first point."""
        end = at if at is not None else path[-1]
        kw = {"move": kind, "via": path[1:-1], "at": end, "mlabel": label, **pl}
        if uid not in placed or uid in out:
            kw["start"] = path[0]
        st.put(uid, **kw)
        placed.add(uid)
        out.discard(uid)
        conj()

    def off(*fids: str) -> None:
        """Take places of a finished theatre off the map."""
        for fid in fids:
            st.state(fid, active=False)

    def drop(*uids: str) -> None:
        for uid in uids:
            st.hide(uid)
            out.add(uid)

    def at(uid: str, p, **pl) -> None:  # noqa: ANN001
        st.put(uid, at=p, **pl)
        placed.add(uid)
        out.discard(uid)

    # 1 ── 1206
    st.step("khan", "Temujin becomes Genghis Khan", "1206", """
        In 1206 an assembly of the steppe peoples proclaimed Temujin Genghis Khan. He had already bound the
        Merkits, Tatars, Keraites, Naimans and the other nomad tribes to his own Mongols, and now ruled the
        grasslands of Mongolia. Around them lay three states he would deal with in turn: the Tangut kingdom of
        Western Xia to the south, the Jurchen Jin dynasty in northern China, and in the west the Qara Khitai,
        who had given refuge to the fugitive Naiman prince Kuchlug.""",
            date=when(1206, end=(1208,)), camera={"center": [104.0, 45.0], "zoom": 3.9},
            entities=polities(("Western Xia", "Q7427", "Tangut state to the south"), ("Jin dynasty", "Q5066", "Jurchen rulers of northern China"))
            + [ent("Genghis Khan", "Q720", role="proclaimed 1206"), ent("Karakorum", "Q62677", role="later the Mongol capital, 1235–1260"),
               ent("Qara Khitai", "Q862304", role="Central Asian khanate to the west")])
    st.state("mongol-land", active=True, area=STEPPE)
    st.state("karakorum", active=True, label="Karakorum (later the capital)")
    at("genghis", offset(KARAKORUM, east=-14_000, north=-8_000))
    st.note(ONON_SOURCE, "1206: the tribes proclaim Genghis Khan", "event")

    # 2 ── 1209–1210
    st.step("xia", "The Western Xia submit", "1209–1210", """
        In 1209 Genghis turned on Western Xia. The Jin emperor refused to help the Tanguts, reasoning that it
        suited him to see his enemies fight each other. The Mongols beat a Xia army at Wulahai, took the city
        and followed the Yellow River upstream to the fortress of Kiemen, which guarded the one pass through
        the Helan Mountains to the capital, Yinchuan. After two months of stalemate a feigned retreat drew the
        garrison out to be destroyed, and the road to Yinchuan lay open. Western Xia became a Mongol vassal
        from 1210.""",
            date=when(1209, end=(1210,)), camera={"center": [105.0, 42.0], "zoom": 5.0},
            entities=polities(("Western Xia", "Q7427", "vassal from 1210"), ("Jin dynasty", "Q5066", "refused to help"))
            + [ent("Mongol conquest of Western Xia", "Q14750447", role="1209–10 and 1225–27"), ent("Yinchuan", "Q211243", role="Xia capital")])
    st.state("mongol-land", area=merge_rings(STEPPE, XIA))
    st.state("yinchuan", active=True, state="held", held_by="mongol", label="Yinchuan (Xia capital, vassal from 1210)")
    st.state("r-xia", active=True, line=_line(R_XIA))
    go("genghis", R_XIA, "1209: up the Yellow River", at=offset(YINCHUAN, east=-14_000, north=12_000))
    st.note(offset(YINCHUAN, east=-110_000, north=130_000), "Feigned retreat at Kiemen opens the pass", "clash")

    # 3 ── 1211–1215
    st.step("jin", "The Jin: Yehuling and Zhongdu", "1211–1215", """
        In 1211 the Mongols broke through the Jin frontier at Wushabao and beat the Jin field army at Yehuling,
        near Zhangjiakou, after a Jin envoy who had gone over to them told them where it waited. Jebe rode
        east into Manchuria and took the Eastern Capital at Liaoyang, while Genghis reached the walls of
        Zhongdu, today's Beijing, and the army pillaged Hebei and Shanxi. In 1214 the Jin bought peace with
        tribute and a princess, then moved their court south to Kaifeng. Zhongdu fell in 1215.""",
            date=when(1211, end=(1215, 6, 1)), camera={"center": [117.0, 41.0], "zoom": 5.2},
            entities=polities(("Jin dynasty", "Q5066", "lost the north, 1211–15"))
            + [ent("Mongol conquest of the Jin dynasty", "Q1014253", role="1211–1234"), ent("Battle of Yehuling", "Q1018947", role="Jin field army beaten, 1211"),
               ent("Siege of Zhongdu", "Q954923", role="fell 1215"), ent("Jebe", "Q1346632", role="took the Eastern Capital"),
               ent("Liaoyang", "Q75203", role="Jin Eastern Capital")])
    st.state("mongol-land", area=merge_rings(STEPPE, XIA, JIN_1215))
    st.state("yehuling", active=True, state="contested")
    off("yinchuan")
    st.state("zhongdu", active=True, state="captured", held_by="mongol", label="Zhongdu (fell 1215)")
    st.state("liaoyang", active=True, state="captured", held_by="mongol")
    st.state("r-xia", active=False)
    st.state("r-jin", active=True, line=_line(R_JIN))
    st.state("r-jebe-manchuria", active=True, line=_line(R_JEBE_MANCHURIA))
    drop("genghis")
    go("genghis-jin", R_JIN, "1211–13: three campaigns", at=offset(ZHONGDU, east=-30_000, north=12_000))
    go("jebe", R_JEBE_MANCHURIA, "Jebe to Manchuria", at=offset(LIAOYANG, east=-20_000, north=8_000))
    st.note(offset(ZHONGDU, east=-150_000, north=-130_000), "Jin court moves south to Kaifeng, 1214", "event")

    # 4 ── 1216–1218
    st.step("qara-khitai", "Jebe and the Qara Khitai", "1216–1218", """
        Kuchlug, the Naiman prince, had seized the Qara Khitai throne in 1211 and then attacked Almaliq, a
        Karluk city. The Karluks, who had already submitted to Genghis, appealed to him. In 1216 he sent Jebe
        after Kuchlug, and the Mongols beat the Qara Khitai at Balasagun. Kuchlug fled and was taken in
        Badakhshan in 1218. The campaign left the Mongols on the border of the Khwarazmian
        empire, whose shah had himself helped break the Qara Khitai in 1211.""",
            date=when(1216, end=(1218,)), camera={"center": [86.0, 44.0], "zoom": 4.4},
            entities=polities(("Qara Khitai", "Q862304", "fell 1218"), ("Khwarazmian Empire", "Q63134381", "the new neighbour"))
            + [ent("Jebe", "Q1346632", role="sent in pursuit of Kuchlug, 1216"), ent("Mongol invasion of Central Asia", "Q2330335", role="1209–1236"),
               ent("Balasagun", "Q1764282", role="Qara Khitai defeated here"), ent("Almaliq", "Q2627464", role="Karluk city")])
    st.state("mongol-land", area=merge_rings(STEPPE, XIA, JIN_1215, TURKESTAN))
    st.state("balasagun", active=True, state="captured", held_by="mongol", label="Balasagun (Qara Khitai beaten)")
    off("zhongdu", "liaoyang", "yehuling")
    st.state("almaliq", active=True, state="held", held_by="mongol", label="Almaliq (Karluk, with the Mongols)")
    st.state("r-jin", active=False)
    st.state("r-jebe-manchuria", active=False)
    st.state("r-jebe-west", active=True, line=_line(R_JEBE_WEST))
    st.state("r-kuchlug", active=True, line=_line(R_KUCHLUG))
    drop("genghis-jin", "jebe")
    go("jebe-west", R_JEBE_WEST, "1216: after Kuchlug", at=offset(BALASAGUN, east=-12_000, north=8_000))
    at("kuchlug", offset(BALASAGUN, east=10_000, north=-6_000), state="routed")
    go("kuchlug", R_KUCHLUG, "caught in Badakhshan, 1218", kind="retreat", at=offset(BADAKHSHAN, east=0, north=-6_000), state="captured", by="mongol")
    st.note(offset(BADAKHSHAN, east=-60_000, north=90_000), "Kuchlug taken in Badakhshan, 1218", "capture")

    # 5 ── 1219–1220
    st.step("otrar-bukhara", "Otrar, Bukhara, Samarkand", "1219–March 1220", """
        In 1218 the governor of Otrar seized a Mongol trade caravan and put its men to death as spies, and the
        shah refused to punish him. Genghis answered in 1219. Chagatai and Ögedei besieged Otrar for months
        until a traitor opened a gate. Genghis and Tolui, with about 50,000 men, slipped past the Syr Darya
        fortresses across the Kyzyl Kum and appeared unnoticed before Bukhara, whose gates opened after a failed
        sortie; the citadel held for twelve days, and a fire burned most of the city. In March 1220 the
        garrison of Samarkand, the capital, surrendered on the fifth day of the assault.""",
            date=when(1219, end=(1220, 3)), camera={"center": [71.0, 42.0], "zoom": 4.8},
            entities=polities(("Khwarazmian Empire", "Q63134381", "invaded 1219"))
            + [ent("Mongol invasion of the Khwarazmian Empire", "Q431177", role="1219–1221"), ent("Otrar Catastrophe", "Q111943842", role="the siege of Otrar, 1219–20"),
               ent("Siege of Bukhara", "Q110970851", role="February 1220"), ent("Samarkand", "Q5753", role="capital, taken March 1220"),
               ent("Muhammad II of Khwarazm", "Q520090", role="the shah")])
    st.state("mongol-land", area=merge_rings(STEPPE, XIA, JIN_1215, TURKESTAN, KHW_1220))
    off("balasagun", "almaliq")
    st.state("r-jebe-west", active=False)
    st.state("r-kuchlug", active=False)
    st.state("otrar", active=True, state="captured", held_by="mongol", label="Otrar (fell 1220)")
    st.state("bukhara", active=True, state="burning", held_by="mongol", label="Bukhara (Feb 1220, burned)")
    st.state("samarkand", active=True, state="captured", held_by="mongol", label="Samarkand (March 1220)")
    st.state("r-genghis-west", active=True, line=_line(R_GENGHIS_W))
    st.state("r-otrar", active=True, line=_line(R_OTRAR))
    drop("jebe-west", "kuchlug")
    go("genghis", R_GENGHIS_W, "across the Kyzyl Kum to Bukhara", at=offset(SAMARKAND, east=-14_000, north=-8_000))
    go("chagatai-ogedei", R_OTRAR, "Chagatai and Ögedei before Otrar", at=offset(OTRAR, east=-12_000, north=-8_000), state="engaged")
    at("shah", offset(SAMARKAND, east=16_000, north=10_000))
    st.note(offset(BUKHARA, east=-90_000, north=-80_000), "Genghis crosses 300 miles of desert unseen", "event")

    # 6 ── 1220–1221
    st.step("khorasan", "The shah's death and the sack of Khorasan", "April 1220 – November 1221", """
        Genghis set Subutai and Jebe to hunt the shah, who fled west and died on an island in the Caspian in
        December 1220. Gurganj, in the Amu Darya delta, resisted street by street; Jochi and Chagatai
        quarrelled over the siege, and the city fell in 1221 after Genghis gave Ögedei the command. At the end
        of February 1221 Tolui reached Merv, which he sacked after it surrendered, and on 10 April stormed
        Nishapur, whose people were put to death; Herat surrendered after an assault.
        The shah's son Jalal al-Din beat a Mongol force at Parwan, but Genghis caught him at the Indus in
        November 1221 and he escaped into India.""",
            date=when(1220, 4, end=(1221, 11)), camera={"center": [65.0, 38.0], "zoom": 4.4},
            entities=polities(("Khwarazmian Empire", "Q63134381", "destroyed 1220–21"))
            + [ent("Muhammad II of Khwarazm", "Q520090", role="died on a Caspian island, Dec 1220"), ent("Jalal ad-Din Mingburnu", "Q559416", role="beaten at the Indus"),
               ent("Tolui", "Q7517", role="took Merv, Nishapur, Herat"), ent("Jochi", "Q186581", role="before Gurganj"),
               ent("Köneürgenç", "Q48472", role="Gurganj, taken 1221"), ent("Battle of the Indus", "Q3269760", role="24 November 1221")])
    st.state("mongol-land", area=merge_rings(STEPPE, XIA, JIN_1215, TURKESTAN, KHWARAZM, BRIDGE))
    st.state("r-genghis-west", active=False)
    st.state("r-otrar", active=False)
    for fid, label in (("gurganj", "Gurganj (razed 1221)"), ("merv", "Merv (1221)"), ("nishapur", "Nishapur (10 Apr 1221)"), ("herat", "Herat (1221)")):
        st.state(fid, active=True, state="captured", held_by="mongol", label=label)
    st.state("indus", active=True, state="contested")
    off("otrar", "bukhara")
    st.state("r-tolui", active=True, line=_line(R_TOLUI))
    st.state("r-genghis-indus", active=True, line=_line(R_GENGHIS_INDUS))
    go("chagatai-ogedei", R_TO_GURGANJ, "to Gurganj", at=offset(GURGANJ, east=14_000, north=-10_000), state="engaged")
    go("tolui", R_TOLUI, "Tolui through Khorasan", at=offset(HERAT, east=10_000, north=12_000))
    go("genghis", R_GENGHIS_INDUS, "after Jalal al-Din", at=offset(INDUS, east=-12_000, north=10_000), state="engaged")
    go("shah", R_SHAH, "the shah's flight", kind="retreat", at=offset(ISLAND, east=-12_000, north=-10_000))
    at("jalal", offset(GURGANJ, east=-10_000, north=-12_000))
    go("jalal", R_JALAL, "Jalal al-Din to the Indus", kind="retreat", at=offset(INDUS, east=12_000, north=-8_000), state="routed")
    st.note(offset(ISLAND, east=-170_000, north=150_000), "The shah dies on a Caspian island, Dec 1220", "death")
    st.note(offset(GURGANJ, east=-200_000, north=-80_000), "Gurganj: the hardest siege of the war", "clash")

    # 7 ── 1220–1223
    st.step("caspian", "Subutai and Jebe ride round the Caspian", "May 1220 – 31 May 1223", """
        Told to hunt the shah, Jebe and Subutai led 20,000 men west through Persian Iraq, sacking Rey, Zanjan
        and Qazvin; Hamadan submitted and Tabriz paid them off. They wintered on the Mugan steppe, raided
        Georgia and beat its army at Khunan in late 1221, then went north through the Caucasus. They defeated
        the mountain peoples and the Cumans, and the Cuman khan Köten brought Mstislav the Bold and the Rus'
        princes into the war. On 31 May 1223 a feigned retreat drew them out to the Kalka River, where the
        Mongols crushed them; they then returned east.""",
            date=when(1220, 5, end=(1223, 5, 31)), camera={"center": [47.0, 41.0], "zoom": 4.0},
            entities=polities()
            + [ent("Battle of the Kalka River", "Q570204", role="31 May 1223", show=False), ent("Subutai", "Q162217", role="took one tumen"),
               ent("Jebe", "Q1346632", role="took the other"), ent("Tabriz", "Q80053", role="bought off the Mongols"),
               ent("Hamadan", "Q28587", role="submitted, then sacked"), ent("Derbent", "Q131416", role="refused to surrender; gave guides"),
               ent("Mongol invasion of Europe", "Q852171", role="1223–1242")])
    st.state("tabriz", active=True, state="held", held_by="foes", label="Tabriz (paid tribute)")
    st.state("derbent", active=True)
    off("gurganj", "merv", "nishapur", "herat", "samarkand")
    st.state("kalka", active=True, state="contested")
    st.state("indus", state=None)
    st.state("r-tolui", active=False)
    st.state("r-genghis-indus", active=False)
    st.state("r-caspian", active=True, line=_line(R_CASPIAN))
    drop("chagatai-ogedei", "tolui", "genghis", "shah", "jalal")
    go("subutai", R_CASPIAN, "20,000 men, 1220–23", at=offset(KALKA, east=-12_000, north=6_000), state="engaged")
    at("rus-coalition", offset(KALKA, east=14_000, north=-8_000), state="destroyed")
    st.note(offset(TBILISI, east=-130_000, north=90_000), "Georgian army destroyed at Khunan, late 1221", "clash")

    # 8 ── 1225–1234
    st.step("xia-jin-end", "Genghis dies; Western Xia and the Jin fall", "1225–1234", """
        In 1225 Genghis came back for Western Xia with about 180,000 men, and by 1226 he had taken Khara-Khoto,
        Wuwei and Lingwu, beating the Xia relief army on the frozen Yellow River. He died in August 1227 with
        Yinchuan under siege, and the death was hidden until the Xia emperor surrendered and was killed. His
        son Ögedei, Khan from 1229, and Tolui then turned on the Jin, routed Wanyan Heda's army at Sanfengshan
        in February 1232 and besieged Kaifeng. Allied with the Song, the Mongols took Caizhou in 1234, where the
        last Jin emperor died.""",
            date=when(1225, end=(1234,)), camera={"center": [108.0, 37.0], "zoom": 4.6},
            entities=polities(("Western Xia", "Q7427", "ended 1227"), ("Jin dynasty", "Q5066", "ended 1234"))
            + [ent("Mongol conquest of Western Xia", "Q14750447", role="second invasion 1225–27"), ent("Mongol conquest of the Jin dynasty", "Q1014253", role="fell 1234"),
               ent("Ögedei Khan", "Q7519", role="Khan from 1229"), ent("Genghis Khan", "Q720", role="died August 1227"),
               ent("Kaifeng", "Q208471", role="Jin capital"), ent("Wuwei", "Q249007", role="surrendered 1226"), ent("Lingwu", "Q609421", role="besieged, Nov 1226")])
    st.state("mongol-land", area=merge_rings(STEPPE, XIA, JIN_1215, TURKESTAN, KHWARAZM, BRIDGE, CHINA_1234))
    st.state("yinchuan", state="captured", held_by="mongol", label="Yinchuan (sacked, 1227)")
    st.state("kaifeng", active=True, state="captured", held_by="mongol", label="Kaifeng (fell 1233)")
    st.state("wuwei", active=True, state="captured", held_by="mongol", label="Wuwei (surrendered 1226)")
    st.state("lingwu", active=True, state="contested")
    st.state("caizhou", active=True, state="captured", held_by="mongol", label="Caizhou (1234)")
    st.state("zhongdu", state=None)
    st.state("liaoyang", state=None)
    st.state("derbent", active=False)
    st.state("tabriz", active=False)
    st.state("kalka", active=False)
    st.state("r-caspian", active=False)
    st.state("r-xia2", active=True, line=_line(R_XIA2))
    st.state("r-jin2", active=True, line=_line(R_JIN2))
    drop("subutai", "rus-coalition")
    go("genghis", R_XIA2, "1225–27", at=offset(YINCHUAN, east=-14_000, north=-10_000))
    go("ogedei-tolui", R_JIN2, "1231–34: Shaanxi, Kaifeng, Caizhou", at=offset(CAIZHOU, east=-12_000, north=8_000))
    st.note(offset(YINCHUAN, east=-110_000, north=-130_000), "Genghis dies, August 1227; the cause is unknown", "death")

    # 9 ── 1236–1238
    st.step("rus-1237", "Batu invades the Rus' lands", "November 1236 – spring 1238", """
        Batu Khan and Subutai crossed the Volga in late 1236 and crushed Volga Bulgaria in a month. Prince Yuri
        of Vladimir sent the Mongol envoys away with gifts, and in December 1237 Ryazan fell after three days. The
        Mongols burned Kolomna and Moscow and took Vladimir in February 1238; Yuri fled and was killed with
        his army on the Sit River on 4 March. Batu's columns plundered fourteen northern towns, and tiny
        Kozelsk held out for seven weeks. Novgorod surrendered to spare itself and escaped the fire.""",
            date=when(1236, 11, end=(1238, 5)), camera={"center": [40.5, 56.0], "zoom": 5.0},
            entities=polities()
            + [ent("Mongol invasion of Kievan Rus'", "Q1134220", role="1237–1241"), ent("Batu Khan", "Q175138", role="commander"),
               ent("Subutai", "Q162217", role="planned the campaign"), ent("Siege of Ryazan", "Q1981024", role="fell 21 December 1237"),
               ent("Siege of Vladimir", "Q51108186", role="February 1238"), ent("Battle of the Sit River", "Q183249", role="4 March 1238"),
               ent("Kozelsk", "Q154661", role="held out seven weeks")])
    st.state("mongol-land", area=merge_rings(STEPPE, XIA, JIN_1215, TURKESTAN, KHWARAZM, BRIDGE, CHINA_1234, VOLGA))
    st.state("karakorum", label="Karakorum")
    st.state("rus-devastated", active=True, area=RUS_DEVASTATED_1238)
    st.state("ryazan", active=True, state="captured", held_by="mongol", label="Ryazan (Dec 1237)")
    st.state("vladimir", active=True, state="burning", label="Vladimir (Feb 1238)")
    st.state("sit-river", active=True, state="contested")
    st.state("kozelsk", active=True, state="captured", held_by="mongol")
    off("kaifeng", "wuwei", "lingwu", "caizhou", "yinchuan")
    st.state("moscow", active=True, state="burning")
    st.state("r-xia2", active=False)
    st.state("r-jin2", active=False)
    st.state("r-rus", active=True, line=_line(R_RUS))
    drop("genghis", "ogedei-tolui")
    go("batu", R_RUS, "winter 1237–38", at=offset(SIT, east=-14_000, north=-10_000), state="engaged")
    at("yuri", offset(SIT, east=12_000, north=-8_000), state="destroyed")
    st.note(NOVGOROD, "Novgorod surrenders and is spared", "event")

    # 10 ── 1238–1240
    st.step("kiev", "Chernigov and Kyiv", "mid-1238 – December 1240", """
        After the northern campaign Batu raided Crimea and the Mordvins in mid-1238. In the winter of 1239 his
        troops sacked Chernigov and Pereyaslavl, and Prince Michael of Kyiv fled. In November 1240 the Mongol
        host reached Kyiv, so numerous that the chronicler could hear nothing over the squeaking of its carts
        and the bawling of its camels; the city was stormed in December, though St Sophia survived.
        Galicia-Volhynia was ravaged, but its towns of Kremenets, Danilov and Kholm held. The papal envoy
        Carpini, passing six years later, wrote that scarcely two hundred houses were left, though his account
        of Kyiv has been questioned.""",
            date=when(1238, 6, end=(1240, 12)), camera={"center": [34.0, 49.5], "zoom": 4.8},
            entities=polities()
            + [ent("Siege of Kyiv", "Q815162", role="28 Nov – 6 Dec 1240"), ent("Chernihiv", "Q157053", role="sacked 1239"),
               ent("Kyiv", "Q1899", role="taken December 1240"), ent("Batu Khan", "Q175138", role="commander"),
               ent("Mongol invasion of Kievan Rus'", "Q1134220", role="1237–1241")])
    st.state("mongol-land", area=merge_rings(STEPPE, XIA, JIN_1215, TURKESTAN, KHWARAZM, BRIDGE, CHINA_1234, HORDE))
    st.state("rus-devastated", area=RUS_DEVASTATED_1240)
    st.state("chernigov", active=True, state="captured", held_by="mongol", label="Chernigov (1239)")
    st.state("kiev", active=True, state="captured", held_by="mongol", label="Kyiv (Dec 1240)")
    off("vladimir", "sit-river", "moscow", "ryazan", "kozelsk")
    st.state("r-rus", line=_line(R_RUS, R_RUS2))
    st.state("r-south-rus", active=True, line=_line(R_SOUTH_RUS))
    drop("yuri")
    go("batu", R_RUS2 + R_SOUTH_RUS[1:], "1238: Crimea; 1239–40: Chernigov, Kyiv", at=offset(KIEV, east=-14_000, north=-10_000))
    st.note(offset(KIEV, east=-120_000, north=-110_000), "Kremenets, Danilov, Kholm hold out", "event")

    # 11 ── 1241–1242
    st.step("poland-hungary", "Legnica and Mohi", "March 1241 – mid-1242", """
        In 1241 the Mongols entered Central Europe in three armies. One destroyed Lublin and beat the Poles at
        Legnica on 9 April, where Duke Henry II of Silesia died; a second crossed the Carpathians, and a third
        came down the Danube. They joined to crush the Hungarian army at Mohi on 11 April, and the plains of
        Hungary lay open all summer. Batu took Pest and Esztergom, and in early 1242 the raiders reached
        Dalmatia and Moravia. Great Khan Ögedei had died on 11 December 1241; the army withdrew from late March
        1242 and was gone from Central Europe by mid-year.""",
            date=when(1241, 3, end=(1242, 6)), camera={"center": [20.0, 49.0], "zoom": 5.0},
            entities=polities(("Kingdom of Hungary", "Q171150", "beaten at Mohi"))
            + [ent("Battle of Legnica", "Q159512", role="9 April 1241"), ent("Battle of Mohi", "Q705874", role="11 April 1241"),
               ent("Batu Khan", "Q175138", role="took Pest and Esztergom"), ent("Béla IV of Hungary", "Q152370", role="king; defeated at Mohi"),
               ent("Henry II the Pious", "Q53446", role="killed at Legnica"), ent("Esztergom", "Q171353", role="taken Christmas 1241"),
               ent("Kraków", "Q31487", role="on the route into Silesia")])
    st.state("raid-1241", active=True, area=RAID_1241)
    off("kiev", "chernigov")
    st.state("legnica", active=True, state="contested")
    st.state("mohi", active=True, state="contested")
    st.state("esztergom", active=True, state="captured", held_by="mongol", label="Esztergom (Christmas 1241)")
    st.state("rus-devastated", active=False)
    st.state("r-rus", active=False)
    st.state("r-south-rus", active=False)
    st.state("r-hungary", active=True, line=_line(R_HUNGARY, R_CROATIA))
    st.state("r-poland", active=True, line=_line(R_POLAND))
    drop("batu")
    go("batu", R_HUNGARY, "1241: over the Carpathians", at=offset(ESZTERGOM, east=-10_000, north=-8_000))
    go("baidar", R_POLAND, "Baidar and Kaidu in Poland", at=offset(LEGNICA, east=-12_000, north=-6_000), state="engaged")
    at("henry", offset(LEGNICA, east=12_000, north=6_000), state="destroyed")
    at("bela", offset(MOHI, east=14_000, north=-6_000), state="destroyed")
    st.note(offset(PEST, east=-30_000, north=-100_000), "1242: raids into Dalmatia, then withdrawal", "event")

    # 12 ── 1256–1258
    st.step("baghdad", "Hulagu takes Baghdad", "1256 – February 1258", """
        Möngke Khan sent his brother Hulagu west with a very large army to bring Persia to heel. In 1256 he
        crushed the Nizari Ismaili strongholds, and the caliph's failure to send troops for the campaign, and his
        haughty replies, decided Hulagu to overthrow him. The army set out for Baghdad in November 1257; on 17
        January the defenders' sortie was routed by flooding their camp. The assault began at the end of
        January, Mongol siege engines breached the walls within days, and Baghdad surrendered on 10 February. A
        week of sack followed and the caliph was put to death; how many died is unknown.""",
            date=when(1256, end=(1258, 2, 13)), camera={"center": [54.0, 36.0], "zoom": 3.9},
            entities=polities(("Ilkhanate", "Q178084", "the khanate Hulagu founded"), ("Abbasid Caliphate", "Q12536", "ended 10 Feb 1258"))
            + [ent("Siege of Baghdad", "Q369560", role="29/30 Jan – 10 Feb 1258"), ent("Hulegu Khan", "Q177320", role="commander"),
               ent("Möngke Khan", "Q7521", role="Great Khan, sent him"), ent("Alamut Castle", "Q4706020", role="Nizari Ismaili stronghold")])
    st.state("mongol-land", area=merge_rings(STEPPE, XIA, JIN_1215, TURKESTAN, KHWARAZM, BRIDGE, CHINA_1234, HORDE, PERSIA_1258))
    st.state("raid-1241", active=False)
    off("legnica", "mohi", "esztergom")
    st.state("r-hungary", active=False)
    st.state("r-poland", active=False)
    st.state("alamut", active=True, state="captured", held_by="mongol", label="Alamut (1256)")
    st.state("baghdad", active=True, state="captured", held_by="mongol", label="Baghdad (10 Feb 1258)")
    st.state("r-hulagu", active=True, line=_line(R_HULAGU))
    drop("baidar", "henry", "bela", "batu")
    go("hulagu", R_HULAGU, "1256–57: Alamut, Hamadan, Baghdad", at=offset(BAGHDAD, east=-18_000, north=10_000), state="engaged")
    at("caliph", offset(BAGHDAD, east=10_000, north=-4_000), state="destroyed")
    st.note(offset(BAGHDAD, east=-110_000, north=-140_000), "Mongol sappers and siege engines breach the walls", "clash")

    # 13 ── 1260
    st.step("ain-jalut", "Syria and Ain Jalut", "January – September 1260", """
        In 1260 Hulagu's army, with Armenian and Frankish allies, took Aleppo by siege and Damascus on 1 March,
        and with them the Ayyubid dynasty fell. Hulagu sent envoys to the Mamluk sultan Qutuz in Cairo
        demanding surrender; Qutuz put them to death. With fodder in Syria running short and the succession to
        Möngke to settle, Hulagu withdrew the main force, leaving the general Kitbuqa with about one tumen.
        Qutuz marched out of Cairo, and on 3 September at Ain Jalut in Galilee his Mamluks defeated and killed
        Kitbuqa. Syria passed to the
        Mamluks and the Mongol advance in the west stopped.""",
            date=when(1260, 1, end=(1260, 9, 3)), camera={"center": [41.0, 35.0], "zoom": 4.7},
            entities=polities(("Ilkhanate", "Q178084", "Hulagu's realm"), ("Mamluk Sultanate", "Q282428", "victors at Ain Jalut"))
            + [ent("Battle of Ain Jalut", "Q244356", role="3 September 1260"), ent("Kitbuqa", "Q602993", role="killed at Ain Jalut"),
               ent("Hulegu Khan", "Q177320", role="withdrew the main army"), ent("Aleppo", "Q41183", role="besieged January 1260"),
               ent("Damascus", "Q3766", role="taken 1 March 1260")])
    st.state("syria-1260", active=True, state="contested", area=SYRIA)
    off("baghdad", "alamut")
    st.state("r-hulagu", line=_line(R_HULAGU, R_SYRIA[1:]))
    st.state("aleppo", active=True, state="captured", held_by="mongol", label="Aleppo (Jan 1260)")
    st.state("damascus", active=True, state="captured", held_by="mongol", label="Damascus (1 March 1260)")
    st.state("ain-jalut", active=True, state="contested")
    st.state("r-kitbuqa", active=True, line=_line(R_KITBUQA))
    st.state("r-qutuz", active=True, line=_line(R_QUTUZ))
    drop("caliph", "hulagu")  # the main army withdrew; its road to Damascus stays drawn as r-hulagu
    go("kitbuqa", R_KITBUQA, "left behind with one tumen", at=offset(AIN_JALUT, east=-8_000, north=6_000), state="destroyed")
    go("qutuz", R_QUTUZ, "Cairo to Ain Jalut", at=offset(AIN_JALUT, east=10_000, north=-8_000), state="engaged")
    st.note(offset(DAMASCUS, east=-120_000, north=-130_000), "Hulagu withdraws, leaving Kitbuqa", "event")

    # 14 ── 1260–1264
    st.step("khanates", "One empire becomes four", "1260–1264", """
        Möngke Khan died in 1259 at the siege of Diaoyu in Sichuan with no declared heir. His brothers Kublai
        and Ariq Böke each claimed the title, Kublai in 1260, and the Toluid Civil War followed until 1264;
        wars between the western khans widened the split. The empire broke into four khanates: the Golden
        Horde on the Volga and the Rus' lands, the Chagatai Khanate in Central Asia, the Ilkhanate in Iran and
        Iraq, and Kublai's Yuan dynasty in China, whose emperors still held the title of Great Khan. After
        1260 the four never fought together again.""",
            date=when(1260, end=(1264,)), camera={"center": [72.0, 44.0], "zoom": 2.7},
            entities=polities(("Golden Horde", "Q79965", "khanate on the Volga"), ("Chagatai Khanate", "Q487829", "khanate in Central Asia"),
                              ("Ilkhanate", "Q178084", "khanate in Iran"))
            + [ent("Division of the Mongol Empire", "Q20987562", role="1259–1294"), ent("Toluid Civil War", "Q16871984", role="1260–1264"),
               ent("Kublai Khan", "Q7523", role="Great Khan; founder of the Yuan"), ent("Ariq Böke", "Q470293", role="rival, held Karakorum"),
               ent("Möngke Khan", "Q7521", role="died 1259")])
    st.state("mongol-land", active=False)
    st.state("syria-1260", active=False)
    off("ain-jalut", "aleppo", "damascus")
    st.state("r-hulagu", active=False)
    st.state("r-kitbuqa", active=False)
    st.state("r-qutuz", active=False)
    st.state("khanate-yuan", active=True, area=YUAN_1260)
    st.state("khanate-horde", active=True, area=HORDE)
    st.state("khanate-chagatai", active=True, area=CHAGATAI)
    st.state("khanate-ilkhanate", active=True, area=ILKHANATE)
    drop("hulagu", "kitbuqa", "qutuz")
    st.note(offset(KARAKORUM, east=-240_000, north=130_000), "1260–64: Kublai and Ariq Böke fight for the throne", "event")

    # 15 ── 1268–1273
    st.step("xiangyang", "Xiangyang and the Yuan", "October 1268 – March 1273", """
        Kublai won the civil war in 1264 and founded the Yuan dynasty in 1271, but the Song held the Han River
        at the twin cities of Xiangyang and Fancheng. Xiangyang's walls were six to seven metres thick and a
        pontoon bridge joined the two cities. Aju's army besieged them from October 1268 and crushed every
        relief attempt. Engineers from Mosul built counterweight trebuchets modelled on those used at
        Baghdad, which proved decisive; Fancheng was stormed in 1273, its people put to the sword, and the
        commander Lü Wenhuan surrendered Xiangyang on 14 March 1273.""",
            date=when(1268, 10, end=(1273, 3, 14)), camera={"center": [113.0, 33.0], "zoom": 5.7},
            entities=polities(("Song dynasty", "Q7462", "defended the Han River"))
            + [ent("Yuan dynasty", "Q7313", role="founded 1271"), ent("Battle of Xiangyang", "Q1205096", role="1268–73"),
               ent("Mongol conquest of the Song dynasty", "Q400061", role="1235–1279"), ent("Kublai Khan", "Q7523", role="Great Khan"),
               ent("Fancheng District", "Q1349369", role="twin city across the river")])
    st.state("khanate-horde", active=False)
    st.state("khanate-chagatai", active=False)
    st.state("khanate-ilkhanate", active=False)
    st.state("xiangyang-front", active=True, area=XIANGYANG_FRONT)
    st.state("xiangyang", active=True, state="captured", held_by="mongol", label="Xiangyang (1273)")
    st.state("r-aju", active=True, line=_line(R_AJU))
    go("aju", R_AJU, "from the north", at=offset(XIANGYANG, east=-14_000, north=10_000), state="engaged")
    at("xiangyang-garrison", offset(XIANGYANG, east=8_000, north=-5_000), state="destroyed")
    st.note(offset(XIANGYANG, east=-140_000, north=120_000), "Counterweight trebuchets from Mosul", "event")

    # 16 ── 1274–1276
    st.step("yangtze", "Bayan down the Yangtze to Lin'an", "1274 – February 1276", """
        With Xiangyang taken the Yangtze lay open. Lü Wenhuan, who had commanded many of the river garrisons,
        sailed down it with the Mongols and the forts surrendered one after another. Bayan led the advance;
        Jiankang fell, Changzhou was massacred in 1275, and Jia Sidao, whose offer to submit Bayan refused, was
        killed. In January 1276 the defenders of Changsha chose mass suicide. Bayan and
        Dong Wenbing reached Lin'an in February 1276, and the dowager empresses surrendered the child Emperor
        Gong of Song with the imperial seal.""",
            date=when(1274, end=(1276, 2)), camera={"center": [117.0, 31.0], "zoom": 5.4},
            entities=polities(("Song dynasty", "Q7462", "capital taken 1276"), ("Yuan dynasty", "Q7313", "from 1271"))
            + [ent("Bayan of the Baarin", "Q846112", role="Yuan commander"), ent("Nanjing", "Q16666", role="Jiankang, taken"),
               ent("Changzhou", "Q57970", role="massacred 1275"), ent("Hangzhou", "Q4970", role="Lin'an, the Song capital"),
               ent("Wuhan", "Q11746", role="on the Yangtze route")])
    st.state("mongol-land", active=False)
    st.state("khanate-yuan", area=merge_rings(YUAN_1260, SOUTH_1276))
    st.state("xiangyang-front", active=False)
    st.state("r-aju", active=False)
    for fid, label in (("wuhan", "Wuchang (Wuhan)"), ("nanjing", "Nanjing (Jiankang)"), ("changzhou", "Changzhou (1275)"), ("hangzhou", "Lin'an (Feb 1276)")):
        st.state(fid, active=True, state="captured", held_by="mongol", label=label)
    st.state("r-bayan", active=True, line=_line(R_BAYAN))
    drop("aju", "xiangyang-garrison")
    go("bayan", R_BAYAN, "down the Yangtze", at=offset(HANGZHOU, east=-14_000, north=12_000))
    st.note(offset(HANGZHOU, east=-150_000, north=-130_000), "Lin'an surrenders, February 1276", "capture")

    # 17 ── 1276–1279
    st.step("yamen", "The last Song fleet at Yamen", "1276 – 19 March 1279", """
        After the surrender the loyalists crowned the emperor's brothers: Zhao Shi near Fuzhou, who died on the
        flight south into Guangdong, and then the boy Zhao Bing, enthroned on Lantau Island. The loyalist Wen
        Tianxiang, who had fought on in Guangdong and Jiangxi, was captured in Haifeng County and taken to the
        Yuan capital. On 19 March 1279 the Yuan fleets
        of Li Heng and Zhang Hongfan, aided by fog and the tide, broke the Song fleet, which had roped
        itself into one mass off Yamen; the councilor Lu Xiufu leapt into the sea holding the child emperor.
        The Song dynasty was over and Kublai's conquest of China complete.""",
            date=when(1276, 3, end=(1279, 3, 19)), camera={"center": [116.0, 26.0], "zoom": 4.9},
            entities=polities(("Song dynasty", "Q7462", "ended at Yamen"), ("Yuan dynasty", "Q7313", "from 1271"))
            + [ent("Battle of Yamen", "Q1078359", role="19 March 1279"), ent("Zhao Bing", "Q7503", role="last Song emperor"),
               ent("Zhang Hongfan", "Q697567", role="Yuan admiral"), ent("Fuzhou", "Q68481", role="loyalist court, 1276"),
               ent("Guangzhou", "Q16572", role="taken by Li Heng before Yamen")])
    st.state("khanate-yuan", area=merge_rings(YUAN_1260, SOUTH_1276, SOUTH_COAST))
    st.state("r-bayan", active=False)
    off("wuhan", "nanjing", "changzhou")
    st.state("fuzhou", active=True)
    st.state("yamen", active=True, state="contested")
    st.state("r-song-flight", active=True, line=_sea(R_SONG_FLIGHT))
    st.state("r-yuan-fleet", active=True, line=_sea(R_YUAN_FLEET))
    drop("bayan")
    go("song-fleet", R_SONG_FLIGHT, "1276–78: Fuzhou, Lantau, Yamen", kind="sail", at=offset(YAMEN, east=-8_000, north=6_000), state="destroyed")
    go("yuan-fleet", R_YUAN_FLEET, "Li Heng and Zhang Hongfan", kind="sail", at=offset(YAMEN, east=10_000, north=10_000), state="engaged")
    st.note(HAIFENG, "Wen Tianxiang captured at Haifeng", "capture")

    # ── features ────────────────────────────────────────────────────────────
    def city(fid: str, at, label: str, side: str, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "city", "label": label, "at": list(at), "side": side, "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        return f

    def site(fid: str, at, label: str, name: str, qid: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "site", "label": label, "at": list(at), "entity": ent(name, qid), "active": False, **extra}

    def region(fid: str, kind: str, label: str, side: str, area: list, **extra) -> dict:
        return {"id": fid, "kind": "region", "region_kind": kind, "label": label, "side": side, "area": area,
                "active": False, "conjectural": True, **extra}

    def march(fid: str, label: str, side: str, line: list, kind: str = "campaign", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        city("karakorum", KARAKORUM, "Karakorum", "mongol", "Karakorum", "Q62677"),
        city("yinchuan", YINCHUAN, "Yinchuan", "foes", "Yinchuan", "Q211243"),
        city("zhongdu", ZHONGDU, "Zhongdu", "foes"),
        city("liaoyang", LIAOYANG, "Liaoyang", "foes", "Liaoyang", "Q75203"),
        city("balasagun", BALASAGUN, "Balasagun", "foes", "Balasagun", "Q1764282"),
        city("almaliq", ALMALIQ, "Almaliq", "foes", "Almaliq", "Q2627464"),
        city("otrar", OTRAR, "Otrar", "foes", "Otrar", "Q956911"),
        city("bukhara", BUKHARA, "Bukhara", "foes"),
        city("samarkand", SAMARKAND, "Samarkand", "foes", "Samarkand", "Q5753"),
        city("gurganj", GURGANJ, "Gurganj", "foes", "Köneürgenç", "Q48472"),
        city("merv", MERV, "Merv", "foes", "Merv", "Q193325"),
        city("nishapur", NISHAPUR, "Nishapur", "foes", "Nishapur", "Q131350"),
        city("herat", HERAT, "Herat", "foes", "Herat", "Q45313"),
        city("tabriz", TABRIZ, "Tabriz", "foes", "Tabriz", "Q80053"),
        city("derbent", DERBENT, "Derbent", "foes", "Derbent", "Q131416"),
        city("kaifeng", KAIFENG, "Kaifeng", "foes", "Kaifeng", "Q208471"),
        city("wuwei", WUWEI, "Wuwei", "foes", "Wuwei", "Q249007"),
        city("lingwu", LINGWU, "Lingwu", "foes", "Lingwu", "Q609421"),
        city("caizhou", CAIZHOU, "Caizhou", "foes"),
        city("ryazan", RYAZAN, "Ryazan", "foes"),  # Old Ryazan; the modern city (Q2746) is a different site
        city("moscow", MOSCOW, "Moscow", "foes", "Moscow", "Q649"),
        city("kozelsk", KOZELSK, "Kozelsk", "foes", "Kozelsk", "Q154661"),
        city("chernigov", CHERNIGOV, "Chernigov", "foes", "Chernihiv", "Q157053"),
        city("kiev", KIEV, "Kyiv", "foes", "Kyiv", "Q1899"),
        city("esztergom", ESZTERGOM, "Esztergom", "foes", "Esztergom", "Q171353"),
        city("alamut", ALAMUT, "Alamut", "foes", "Alamut Castle", "Q4706020"),
        city("baghdad", BAGHDAD, "Baghdad", "foes", "Baghdad", "Q1530"),
        city("aleppo", ALEPPO, "Aleppo", "foes", "Aleppo", "Q41183"),
        city("damascus", DAMASCUS, "Damascus", "foes", "Damascus", "Q3766"),
        city("xiangyang", XIANGYANG, "Xiangyang", "foes"),
        city("wuhan", WUHAN, "Wuhan", "foes", "Wuhan", "Q11746"),
        city("nanjing", NANJING, "Nanjing", "foes", "Nanjing", "Q16666"),
        city("changzhou", CHANGZHOU, "Changzhou", "foes", "Changzhou", "Q57970"),
        city("hangzhou", HANGZHOU, "Lin'an", "foes", "Hangzhou", "Q4970"),
        city("fuzhou", FUZHOU, "Fuzhou", "foes", "Fuzhou", "Q68481"),
        site("yehuling", YEHULING, "Yehuling, 1211", "Battle of Yehuling", "Q1018947"),
        site("indus", INDUS, "Indus, 1221", "Battle of the Indus", "Q3269760"),
        site("kalka", KALKA, "Kalka River, 1223", "Battle of the Kalka River", "Q570204"),
        site("vladimir", VLADIMIR, "Vladimir, 1238", "Siege of Vladimir", "Q51108186"),
        site("sit-river", SIT, "Sit River, 1238", "Battle of the Sit River", "Q183249"),
        site("legnica", LEGNICA, "Legnica, 1241", "Battle of Legnica", "Q159512"),
        site("mohi", MOHI, "Mohi, 1241", "Battle of Mohi", "Q705874"),
        site("ain-jalut", AIN_JALUT, "Ain Jalut, 1260", "Battle of Ain Jalut", "Q244356"),
        site("yamen", YAMEN, "Yamen, 1279", "Battle of Yamen", "Q1078359"),
        region("mongol-land", "extent", "Land held by the Mongols (schematic)", "mongol", STEPPE),
        region("rus-devastated", "affected", "Rus' lands ravaged, 1237–40", "mongol", RUS_DEVASTATED_1238),
        region("raid-1241", "affected", "The 1241–42 raids", "mongol", RAID_1241),
        region("syria-1260", "front", "Syria, taken and lost, 1260", "mongol", SYRIA),
        region("xiangyang-front", "front", "The Han River front, 1268–73", "mongol", XIANGYANG_FRONT),
        region("khanate-yuan", "extent", "Yuan dynasty (Great Khan)", "mongol", YUAN_1260),
        region("khanate-horde", "extent", "Golden Horde", "mongol", HORDE),
        region("khanate-chagatai", "extent", "Chagatai Khanate", "mongol", CHAGATAI),
        region("khanate-ilkhanate", "extent", "Ilkhanate", "mongol", ILKHANATE),
        march("r-xia", "Genghis against Western Xia, 1209", "mongol", _line(R_XIA)),
        march("r-jin", "Genghis against the Jin, 1211–15", "mongol", _line(R_JIN)),
        march("r-jebe-manchuria", "Jebe to Liaoyang, 1211–13", "mongol", _line(R_JEBE_MANCHURIA)),
        march("r-jebe-west", "Jebe after Kuchlug, 1216–18", "mongol", _line(R_JEBE_WEST)),
        march("r-kuchlug", "Kuchlug's flight, 1218", "foes", _line(R_KUCHLUG)),
        march("r-genghis-west", "Genghis to Bukhara and Samarkand, 1219–20", "mongol", _line(R_GENGHIS_W)),
        march("r-otrar", "Chagatai and Ögedei to Otrar, 1219", "mongol", _line(R_OTRAR)),
        march("r-tolui", "Tolui in Khorasan, 1221", "mongol", _line(R_TOLUI)),
        march("r-genghis-indus", "Genghis to the Indus, 1221", "mongol", _line(R_GENGHIS_INDUS)),
        march("r-caspian", "Subutai and Jebe round the Caspian, 1220–23", "mongol", _line(R_CASPIAN)),
        march("r-xia2", "Genghis against Western Xia, 1225–27", "mongol", _line(R_XIA2)),
        march("r-jin2", "Ögedei and Tolui against the Jin, 1231–34", "mongol", _line(R_JIN2)),
        march("r-rus", "Batu into the Rus' lands, 1237–38", "mongol", _line(R_RUS)),
        march("r-south-rus", "Batu to Kyiv, 1238–40", "mongol", _line(R_SOUTH_RUS)),
        march("r-hungary", "Batu into Hungary, 1241–42", "mongol", _line(R_HUNGARY)),
        march("r-poland", "Baidar into Poland, 1241", "mongol", _line(R_POLAND)),
        march("r-hulagu", "Hulagu's march, 1256–60", "mongol", _line(R_HULAGU)),
        march("r-kitbuqa", "Kitbuqa to Ain Jalut, 1260", "mongol", _line(R_KITBUQA)),
        march("r-qutuz", "Qutuz to Ain Jalut, 1260", "foes", _line(R_QUTUZ)),
        march("r-aju", "Aju to Xiangyang, 1268", "mongol", _line(R_AJU)),
        march("r-bayan", "Bayan down the Yangtze, 1274–76", "mongol", _line(R_BAYAN)),
        march("r-song-flight", "The Song court's flight, 1276–79", "foes", _sea(R_SONG_FLIGHT), kind="voyage"),
        march("r-yuan-fleet", "The Yuan fleet to Yamen, 1279", "mongol", _sea(R_YUAN_FLEET), kind="voyage"),
    ]

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        schema=3,
        slug="mongol-conquests",
        kind="expansion",
        chronicle={"slug": CHRONICLE},
        entity={"name": "Mongol invasions and conquests", "wikidata": "Q2092093"},
        title="The Mongol Conquests, 1206–1279",
        date_label="1206–1279",
        year=1206,
        period={"start": {"year": 1206}, "end": {"year": 1279}},
        camera={"center": [80.0, 44.0], "zoom": 2.9},
        intro=(
            "In 1206 an assembly of the steppe peoples proclaimed Temujin Genghis Khan, and within three generations his "
            "descendants ruled more of Eurasia than any other state had held in one piece. This story follows that growth from "
            "1206 to 1279: the wars on Western Xia and the Jin in northern China, the destruction of the Khwarazmian empire "
            "in Central Asia, the ride round the Caspian that ended at the Kalka, the invasions of the Rus' lands, Poland and "
            "Hungary, the fall of Baghdad and the check at Ain Jalut, the split of the empire into four khanates, and "
            "Kublai Khan's conquest of Song China. The shaded area is the land the Mongols held or ruled through vassals, "
            "redrawn step by step; the lines are the routes of their armies; the coloured cities are the places they took. "
            "The Mongol wars went on into the 14th century, but the story stops at Yamen in 1279."
        ),
        outcome="The Mongols overran northern China, Central Asia, Iran and the Rus' lands and, by Yamen in 1279, all of Song China; from 1260 the empire broke apart into four khanates under a nominal Great Khan.",
        uncertainty=(
            "Routes and shaded areas are reconstructions drawn between named places, not borders: many towns inside "
            "them held out or rebelled, and the Rus' principalities, Hungary and the Song were never held outright at "
            "the dates shown. The shah's Caspian island and the sites of Wulahai and Parwan are not identified. Army "
            "sizes are disputed: Rashid al-Din and Juzjani gave over 600,000 and 800,000 Mongols for the invasion of "
            "Khwarazm, modern historians from 75,000 (Sverdrup) to at most 200,000 (Stubbs and Rossabi); the army that "
            "invaded the Rus' is put at about 120,000 and at about 60,000. Modern historians think the medieval tolls "
            "for Merv, Nishapur and Gurganj inflated. For Baghdad one account gives a low estimate of about 90,000 dead "
            "and higher ones of 200,000 to a million; later Muslim writers gave 800,000 to two million, and Hulagu's "
            "own claim appears as two million and as 200,000. Dates differ: Zhongdu fell on 31 May or 1 June 1215; "
            "Otrar held five months, or from December 1219 to February 1220; Genghis died in August 1227, or in "
            "December by one account; Wen Tianxiang was taken in 1278 or February 1279; the Xiangyang siege began in "
            "1267 or October 1268, and Rashid al-Din dates the new trebuchets there to 1268, another account to "
            "engineers sent in 1272. Hulagu's main army withdrew in 1260 to Azerbaijan, short of fodder, or towards "
            "Mongolia for the succession. The cause of Genghis Khan's death is unknown. The states are outlined from "
            "OpenHistoricalMap's own borders."
        ),
        legend=[
            {"swatch": "#6d28d9", "label": "Land held by the Mongols (schematic)", "style": "fill"},
            {"swatch": "#6d28d9", "label": "Mongol army route (reconstructed)", "style": "line"},
            {"swatch": "#475569", "label": "Opponents' cities and routes", "style": "dot"},
        ],
        sources=[
            {"title": "Mongol conquests — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mongol_conquests", "kind": "web"},
            {"title": "Mongol invasion of the Khwarazmian Empire — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mongol_invasion_of_the_Khwarazmian_Empire", "kind": "web"},
            {"title": "Mongol conquest of the Jin dynasty — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mongol_conquest_of_the_Jin_dynasty", "kind": "web"},
            {"title": "Battle of the Kalka River — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Kalka_River", "kind": "web"},
            {"title": "Mongol invasion of Kievan Rus' — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mongol_invasion_of_Kievan_Rus%27", "kind": "web"},
            {"title": "Mongol invasion of Europe — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mongol_invasion_of_Europe", "kind": "web"},
            {"title": "Siege of Baghdad (1258) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Baghdad", "kind": "web"},
            {"title": "Mongol conquest of the Song dynasty — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mongol_conquest_of_the_Song_dynasty", "kind": "web"},
            {"title": "Mongol conquest of Western Xia — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mongol_conquest_of_Western_Xia", "kind": "web"},
            {"title": "Hulegu Khan — Wikipedia", "url": "https://en.wikipedia.org/wiki/Hulegu_Khan", "kind": "web"},
            {"title": "Battle of Ain Jalut — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Ain_Jalut", "kind": "web"},
            {"title": "Division of the Mongol Empire — Wikipedia", "url": "https://en.wikipedia.org/wiki/Division_of_the_Mongol_Empire", "kind": "web"},
            {"title": "Battle of Xiangyang — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Xiangyang", "kind": "web"},
            {"title": "Battle of Yamen — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Yamen", "kind": "web"},
        ],
        sides=[
            {"id": "mongol", "name": "The Mongols", "color": "#6d28d9", "polity": {"name": "Mongol Empire", "wikidata": "Q12557"},
             "commanders": [{"name": "Genghis Khan", "wikidata": "Q720", "role": "founder, died 1227"},
                            {"name": "Subutai", "wikidata": "Q162217", "role": "general in Asia and Europe"},
                            {"name": "Batu Khan", "wikidata": "Q175138", "role": "invasion of the Rus' lands and Hungary"},
                            {"name": "Hulegu Khan", "wikidata": "Q177320", "role": "Persia and Iraq"},
                            {"name": "Kublai Khan", "wikidata": "Q7523", "role": "Great Khan; conquered the Song"},
                            {"name": "Bayan of the Baarin", "wikidata": "Q846112", "role": "took the Song capital"}]},
            {"id": "foes", "name": "Their opponents", "color": "#475569",
             "commanders": [{"name": "Muhammad II of Khwarazm", "wikidata": "Q520090", "role": "the shah"},
                            {"name": "Jalal ad-Din Mingburnu", "wikidata": "Q559416", "role": "last Khwarazmian leader"},
                            {"name": "Henry II the Pious", "wikidata": "Q53446", "role": "killed at Legnica"},
                            {"name": "Béla IV of Hungary", "wikidata": "Q152370", "role": "beaten at Mohi"}]},
        ],
        units=[
            {"id": "genghis", "side": "mongol", "kind": "army", "label": "Genghis Khan's army"},
            {"id": "genghis-jin", "side": "mongol", "kind": "army", "label": "Genghis Khan's army, 1211–15"},
            {"id": "jebe", "side": "mongol", "kind": "army", "label": "Jebe's division"},
            {"id": "jebe-west", "side": "mongol", "kind": "army", "label": "Jebe's army, 1216–18"},
            {"id": "chagatai-ogedei", "side": "mongol", "kind": "army", "label": "Chagatai and Ögedei"},
            {"id": "tolui", "side": "mongol", "kind": "army", "label": "Tolui's army"},
            {"id": "subutai", "side": "mongol", "kind": "army", "label": "Subutai and Jebe"},
            {"id": "ogedei-tolui", "side": "mongol", "kind": "army", "label": "Ögedei's and Tolui's armies"},
            {"id": "batu", "side": "mongol", "kind": "army", "label": "Batu's army"},
            {"id": "baidar", "side": "mongol", "kind": "army", "label": "Baidar and Kaidu"},
            {"id": "hulagu", "side": "mongol", "kind": "army", "label": "Hulagu's army"},
            {"id": "kitbuqa", "side": "mongol", "kind": "army", "label": "Kitbuqa's tumen"},
            {"id": "aju", "side": "mongol", "kind": "army", "label": "Aju's army"},
            {"id": "bayan", "side": "mongol", "kind": "army", "label": "Bayan's army and fleet"},
            {"id": "yuan-fleet", "side": "mongol", "kind": "fleet", "label": "Yuan fleet"},
            {"id": "kuchlug", "side": "foes", "kind": "group", "label": "Kuchlug"},
            {"id": "shah", "side": "foes", "kind": "group", "label": "Muhammad II and his court"},
            {"id": "jalal", "side": "foes", "kind": "army", "label": "Jalal al-Din's army"},
            {"id": "rus-coalition", "side": "foes", "kind": "army", "label": "Rus' princes and Cumans"},
            {"id": "yuri", "side": "foes", "kind": "army", "label": "Yuri II's army"},
            {"id": "henry", "side": "foes", "kind": "army", "label": "Henry II's army"},
            {"id": "bela", "side": "foes", "kind": "army", "label": "Béla IV's army"},
            {"id": "caliph", "side": "foes", "kind": "army", "label": "The caliph's army"},
            {"id": "qutuz", "side": "foes", "kind": "army", "label": "Qutuz's Mamluk army"},
            {"id": "xiangyang-garrison", "side": "foes", "kind": "army", "label": "Xiangyang's garrison"},
            {"id": "song-fleet", "side": "foes", "kind": "fleet", "label": "The Song fleet"},
        ],
        features=features,
    )
