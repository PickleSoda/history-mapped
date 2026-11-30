"""The Hanseatic League, 1241–1598 — map story builder (schema 3, trade_route, ambient).

Anchors: town coordinates from `places` (OSM). Sea lanes are drawn with
`route` through named straits and capes (the Sound, the Skagerrak, the Gulf of
Finland, the Neva–Ladoga–Volkhov waterway); they show which towns traded with
which, not the courses ships steered. Facts from the Wikipedia articles
"Hanseatic League" (Foundation, Commercial expansion, Major trade goods,
Zenith, Rise of rival powers, End of the Hansa, Kontors), "Danish–Hanseatic
War (1361–1370)" and "Battle of Helsingborg (1362)", read through `research`.
"""

from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, route, when

LUBECK = (10.6847, 53.8664)
HAMBURG = (10.0013, 53.5502)
COLOGNE = (6.9600, 50.9384)
VISBY = (18.2980, 57.6379)
NOVGOROD = (31.2758, 58.5210)
BRUGES = (3.2268, 51.2086)
BERGEN = (5.3233, 60.3975)
LONDON = (-0.0906, 51.5114)
DANZIG = (18.6540, 54.3483)
RIGA = (24.1052, 56.9494)
REVAL = (24.7450, 59.4370)
STRALSUND = (13.0821, 54.3096)
COPENHAGEN = (12.5701, 55.6867)
HELSINGBORG = (12.7037, 56.0442)
THORN = (18.5966, 53.0145)
LUNEBURG = (10.4079, 53.2487)
LAUENBURG = (10.5514, 53.3790)
AMSTERDAM = (4.8925, 52.3731)
ANTWERP = (4.3997, 51.2211)
SKANOR = (12.8518, 55.4146)

# Sea lanes, waypoints in sailing order (all bidirectional trades).
SOUND = (12.68, 55.95)
SKAGEN = (10.75, 57.85)
# Out of Lübeck Bay past Fehmarn; the Sound west of Ven, through the Helsingør narrows, past Kullen;
# Danzig is reached round the Hel peninsula.
WEST_BALTIC = [(10.9, 53.97), (11.3, 54.2), (11.5, 54.4)]
SOUND_SOUTH = [(12.15, 54.5), (12.75, 54.85), (12.72, 55.35), (12.86, 55.62), (12.75, 55.82), (12.62, 55.88)]
SOUND_NORTH = [(12.655, 56.04), (12.5, 56.14)]
DANZIG_IN = [(18.4, 54.95), (18.95, 54.6)]
NORWAY = [(8.6, 58.1), (7.3, 57.85), (6.5, 57.95), (5.45, 58.55), (5.2, 59.0), (4.95, 59.3), (4.95, 60.0), (5.05, 60.13),
          (5.18, 60.2), (5.18, 60.3), (5.24, 60.36)]
LANES = {
    "lubeck-hamburg": route(LUBECK, (10.3734, 53.8097), HAMBURG),
    "baltic-novgorod": route(LUBECK, *WEST_BALTIC, (13.4, 54.8), (15.3, 54.85), (17.2, 56.6), (17.9, 57.55), VISBY, (18.6, 58.0),
                             (21.6, 58.9), (23.5, 59.55), (27.0, 60.05), (29.9, 59.95), (31.1, 60.25), (32.3, 60.0), (32.3, 59.6),
                             (31.6, 58.9), NOVGOROD, sea=True),
    "prussia-livonia": route(LUBECK, *WEST_BALTIC, (13.4, 54.8), (15.2, 54.85), *DANZIG_IN, DANZIG, (19.5, 54.95), (20.85, 56.45),
                             (20.85, 57.0), (21.25, 57.45), (21.9, 57.72), (22.35, 57.85), (22.95, 57.6), (23.6, 57.25), (24.03, 57.06),
                             RIGA, sea=True),
    "north-sea": route(HAMBURG, (9.4, 53.85), (8.4, 53.95), (6.6, 53.75), (4.6, 53.1), (3.6, 51.75), BRUGES, (2.1, 51.35),
                       (0.9, 51.47), LONDON, sea=True),
    "bergen": route(LUBECK, *WEST_BALTIC, *SOUND_SOUTH, SOUND, *SOUND_NORTH, (11.6, 56.9), SKAGEN, *NORWAY, BERGEN, sea=True),
    "vistula": route(THORN, (18.75, 53.45), (18.82, 53.95), DANZIG),
    "stecknitz": route(LUBECK, (10.69, 53.63), LAUENBURG),
    "dutch-baltic": route(AMSTERDAM, (5.1, 53.35), (7.4, 55.2), (8.3, 57.2), SKAGEN, (11.6, 56.9), *SOUND_NORTH[::-1], SOUND,
                          *SOUND_SOUTH[:0:-1], (13.4, 54.95), (15.2, 54.85), *DANZIG_IN, DANZIG, sea=True),
}


def build() -> dict:
    st = Story()

    def conjectural() -> None:
        st.s["moves"][-1]["conjectural"] = True

    # 1 ── 1241
    st.step("lubeck-hamburg", "Lübeck and Hamburg join hands", "1241", """
        By the early thirteenth century German merchants sailing from Lübeck had joined the Gotlanders of
        Visby in the trade to Novgorod, the great market of the Russian north, where they kept a trading
        yard of their own, the Peterhof. In 1241 Lübeck, with access to the fishing grounds of the Baltic and
        the North Sea, allied with Hamburg, which controlled the salt-trade routes from Lüneburg. Lübeck, the
        nearest point on the Baltic to Hamburg, became a transshipment port for trade between the two seas.""",
        date=when(1241), camera={"center": [20.0, 56.5], "zoom": 4.4},
        entities=[ent("Lübeck", "Q2843", role="leading Baltic port"), ent("Hamburg", "Q1055", role="North Sea port, ally from 1241"),
                  ent("Visby", "Q54757", role="Gotland hub of the earlier trade"), ent("Peterhof", "Q875560", role="German yard in Novgorod")])
    for fid in ("lubeck", "hamburg", "visby", "novgorod", "lubeck-hamburg", "baltic-novgorod"):
        st.state(fid, active=True)
    st.put("cog-east", start=offset(LUBECK, east=40_000, north=40_000), move="trade",
           via=[(11.5, 54.4), (13.4, 54.8), (15.3, 54.85), (17.2, 56.6)],
           at=offset(VISBY, east=-20_000, north=0), mlabel="cloth and salt east, furs and wax west")

    # 2 ── 1266–1282
    st.step("london", "A charter in London", "1266–1282", """
        In the west the merchants of Cologne already held privileges in England. In 1266 King Henry III
        granted the Hansa of Lübeck and Hamburg a charter of their own, and in 1282 the Cologne Hansa and the
        Wendish Hansa joined to form the Hanseatic colony in London, later known as the
        Steelyard, beside London Bridge, though they did not fully merge until the fifteenth century. In
        Flanders the merchants pressed Bruges by moving their market to Aardenburg from 1280 to 1282. In the
        east they blockaded Novgorod in 1268 and again in 1277–1278.""",
        date=when(1266, end=(1282,)), camera={"center": [6.0, 53.5], "zoom": 5.0},
        entities=[ent("Henry III of England", "Q160311", role="granted the 1266 charter"), ent("Steelyard", "Q445923", role="Hanseatic yard in London"),
                  ent("Cologne", "Q365", role="Rhineland Hansa town"), ent("Bruges", "Q12994", role="Flemish market")])
    for fid in ("cologne", "london", "bruges", "north-sea"):
        st.state(fid, active=True)
    st.hide("cog-east")
    st.put("cog-west", start=offset(HAMBURG, east=-60_000, north=40_000), move="trade",
           via=[(8.4, 53.95), (6.6, 53.75), (4.6, 53.1), (3.6, 51.75), (2.6, 51.4), (1.5, 51.45)],
           at=[0.75, 51.49], mlabel="grain, furs and wax west; cloth east")

    # 3 ── 1347–1356
    st.step("kontore", "The Kontore organise", "1347–1356", """
        By the middle of the fourteenth century the four great foreign trading houses, the Kontore at
        Novgorod, Bergen, Bruges and London, were organised corporations with their own treasuries, courts and
        seals. At Bergen the Germans traded grain for dried stockfish, and in Scania some thirty seasonal
        stations, the vitten, produced salted herring. In 1347 the Bruges Kontor divided its members into
        three regional thirds, and in 1356 a Hanseatic meeting, held to prepare the first diet of the towns
        or one of the first, confirmed that statute. The Black Death had swept through Germany and
        Scandinavia between 1348 and 1350; it reached Norway in 1349 and spread to Bergen.""",
        date=when(1347, end=(1356,)), camera={"center": [12.0, 56.5], "zoom": 4.4},
        entities=[ent("Bryggen", "Q153430", role="Hanseatic Kontor in Bergen"), ent("Bruges", "Q12994", role="Kontor; statute of 1347"),
                  ent("Gdańsk", "Q1792", role="Prussian Hansa town"), ent("Riga", "Q1773", role="Livonian Hansa town"),
                  ent("Black Death", "Q42005", role="reached Germany and Scandinavia, 1348–1350")])
    for fid in ("bergen", "bergen-lane", "scania", "danzig", "riga", "reval", "prussia-livonia"):
        st.state(fid, active=True)
    st.hide("cog-west")
    st.put("cog-bergen", start=offset(LUBECK, east=50_000, north=50_000), move="trade",
           via=[*SOUND_SOUTH, SOUND, *SOUND_NORTH, (11.6, 56.9), SKAGEN, *NORWAY[:7]],
           at=[5.05, 60.13], mlabel="grain north, stockfish south")

    # 4 ── 1361–1362
    st.step("visby-falls", "Valdemar IV takes Gotland", "1361–1362", """
        In July 1361 King Valdemar IV of Denmark landed on Gotland and took Visby, opening a war with the
        Hanseatic towns over Gotland, Scania and the Sound. The Wendish and Pomeranian towns broke off trade
        with Denmark and declared war, but on 8 July 1362 the Danish fleet beat theirs off Helsingborg, and the
        Lübeck mayor Johann Wittenborg who had led it was later tried and executed at home. Plans for a second
        expedition came to nothing, and a truce in 1365 favoured Denmark.""",
        date=when(1361, 7, end=(1362, 7)), camera={"center": [15.0, 56.3], "zoom": 5.3},
        entities=[ent("Valdemar IV of Denmark", "Q216630", role="took Visby, 1361"), ent("Kingdom of Denmark", "Q28846511", show=True),
                  ent("Danish–Hanseatic War", "Q317210", role="1361–1370"), ent("Battle of Helsingborg", "Q3503678", role="Danish victory, 8 July 1362"),
                  ent("Johann Wittenborg", "Q102185", role="defeated Hanseatic commander")])
    st.state("visby", state="captured", held_by="denmark", label="Visby (Danish from 1361)")
    st.state("scania", state="contested")
    st.hide("cog-bergen")
    st.put("danish-fleet", at=[12.67, 55.99])
    st.put("hansa-fleet", start=offset(LUBECK, east=50_000, north=50_000), move="sail", via=SOUND_SOUTH[:-1],
           at=[12.66, 55.94], mlabel="Hanseatic fleet", state="routed")
    st.note([12.66, 56.04], "Danish victory, 8 July 1362", "clash")

    # 5 ── 1367–1369
    st.step("confederation", "The Confederation of Cologne", "1367–1369", """
        Angered by the truce and by Valdemar's harassment of Prussian ships in the Sound, the Wendish towns
        around Lübeck, the Prussian towns and towns of Holland and Zeeland bound themselves together at Cologne
        on 19 November 1367. In 1368 their ships sacked Copenhagen and raided the Danish and Norwegian coasts,
        Valdemar left his kingdom, and when Helsingborg fell in September 1369 the Danish council sued for
        peace.""",
        date=when(1367, 11, end=(1369,)), camera={"center": [11.5, 55.0], "zoom": 5.4},
        entities=[ent("Confederation of Cologne", "Q883978", role="alliance of November 1367"), ent("Copenhagen", "Q1748", role="sacked 1368"),
                  ent("Helsingborg", "Q25411", role="taken 1369"), ent("Kingdom of Denmark", "Q28846511", show=True)])
    st.hide("danish-fleet")
    st.put("hansa-fleet", state="ready", move="attack", via=[(12.75, 55.82)], at=offset(COPENHAGEN, east=9_000, north=-3_000))
    st.put("dutch-ships", start=(4.4, 53.4), move="sail", via=[(7.4, 55.2), (8.3, 57.2), SKAGEN, (11.6, 56.9)],
           at=offset(HELSINGBORG, east=-14_000, north=8_000), mlabel="Holland and Zeeland")
    st.state("copenhagen", active=True, state="burning")
    st.state("helsingborg", active=True, state="captured", held_by="hansa")

    # 6 ── 24 May 1370
    st.step("stralsund", "The Peace of Stralsund", "24 May 1370", """
        At Stralsund on 24 May 1370 Denmark made peace on the towns' terms. For fifteen years they held four
        fortresses on the Scanian shore of the Sound, Malmö, Helsingborg, Skanör and Falsterbo, with two-thirds
        of their revenues; German merchants in Scania were freed from tolls, Denmark assured the towns free
        trade in the Baltic, and they gained a say in the election of Danish kings. The treaty marked the height
        of Hanseatic power. Visby's freedom was restored, though Gotland itself stayed Danish.""",
        date=when(1370, 5, 24), camera={"center": [12.5, 55.5], "zoom": 5.4},
        entities=[ent("Treaty of Stralsund", "Q524952", role="signed 24 May 1370"), ent("Stralsund", "Q4065", role="where the peace was made")])
    st.hide("dutch-ships")
    st.put("hansa-fleet", move="sail", via=[(12.70, 55.55), (12.72, 55.35), (13.0, 54.9), (13.12, 54.66)],
           at=offset(STRALSUND, east=12_000, north=22_000))
    st.state("stralsund", active=True)
    st.state("copenhagen", state=None)
    st.state("scania", state="held", held_by="hansa", label="Scanian forts (Hanseatic, 1370–1385)")

    # 7 ── 1398
    st.step("canal-and-pirates", "A canal, pirates and Gotland", "1391–1398", """
        Between 1391 and 1398 Lübeck and Eric IV of Saxe-Lauenburg built the Stecknitz Canal from Lübeck to
        Lauenburg on the Elbe, and in July 1398 the first barges of Lüneburg salt reached Lübeck. The Baltic had
        become unsafe: the Victual Brothers, privateers hired in 1392 to fight for the captive King Albert of
        Sweden against Margaret I of Denmark, seized Visby and preyed on shipping. In 1398 the Teutonic Order,
        backed by the Prussian towns, drove them out of Gotland, and that year Stockholm, governed since 1395 by
        a consortium of seven Hanseatic towns, passed to Margaret.""",
        date=when(1391, end=(1398,)), camera={"center": [14.5, 55.5], "zoom": 4.9},
        entities=[ent("Stecknitz Canal", "Q452461", role="opened 1398"), ent("Victual Brothers", "Q509392", role="privateers"),
                  ent("State of the Teutonic Order", "Q156020", role="took Gotland, 1398", show=True), ent("Lüneburg", "Q3920", role="salt town")])
    st.hide("hansa-fleet")
    st.state("stecknitz", active=True, state="new")
    st.state("luneburg", active=True)
    st.state("visby", state="captured", held_by=None, label="Visby (Teutonic Order, 1398)")
    st.state("scania", state=None, held_by=None, label="Scania herring fair")
    st.state("helsingborg", state=None, held_by=None)

    # 8 ── 1438–1441
    st.step("dutch-rivals", "The Dutch break in", "1438–1441", """
        In the fifteenth century the Dutch and English pressed into Baltic trade. Lübeck took over the Sound
        toll in 1438, and in the Dutch–Hanseatic War of 1438–1441, fought mostly by privateers of the Wendish
        towns, the merchants of Amsterdam won free access to the Baltic. Keeping up the blockade of the grain
        trade ran against the interest of the Prussian towns such as Danzig, which shipped grain and timber
        west, and Dutch freight costs were much lower than the Hansa's.""",
        date=when(1438, end=(1441,)), camera={"center": [11.0, 55.0], "zoom": 4.6},
        entities=[ent("Amsterdam", "Q727", role="won access to the Baltic"), ent("Gdańsk", "Q1792", role="Prussian grain port")])
    st.state("stecknitz", state=None)
    st.state("visby", state=None, label="Visby")
    st.state("amsterdam", active=True)
    st.state("dutch-baltic", active=True, state="new")
    st.put("dutch-ships", state="ready", start=offset(AMSTERDAM, east=20_000, north=60_000), move="trade",
           via=[(5.1, 53.35), (7.4, 55.2), (8.3, 57.2), SKAGEN, (11.6, 56.9), *SOUND_NORTH[::-1], SOUND, *SOUND_SOUTH[:0:-1],
                (13.4, 54.95), (15.2, 54.85), *DANZIG_IN], at=[18.75, 54.48], mlabel="Dutch grain ships")

    # 9 ── 1494
    st.step("novgorod-closed", "Ivan III closes the Peterhof", "1494", """
        In 1494 Ivan III of Moscow, master of Novgorod since 1478, closed the Peterhof and sent its merchants,
        only 49 by then, to Moscow. The fur trade turned toward Leipzig and the Russian business moved to Riga,
        Reval and Pskov; when the yard reopened in 1514, Novgorod was no longer a great market. In the south
        Baltic, grain from Poland now came down the Vistula to Danzig, about 10,000 short tons a year by the
        late fifteenth century.""",
        date=when(1494), camera={"center": [22.5, 56.5], "zoom": 4.6},
        entities=[ent("Ivan III of Russia", "Q171185", role="closed the Kontor"), ent("Peterhof", "Q875560", role="closed 1494"),
                  ent("Toruń", "Q47554", role="Vistula grain town"), ent("Gdańsk", "Q1792", role="grain port")])
    st.hide("dutch-ships")
    st.state("dutch-baltic", state=None)
    st.state("novgorod", state="abandoned", label="Peterhof (closed 1494)")
    st.state("baltic-novgorod", state="disrupted")
    st.state("thorn", active=True)
    st.state("vistula", active=True, value_n=9100, value_label="≈10,000 short tons of grain a year")

    # 10 ── 1520–1598
    st.step("steelyard-closes", "The Kontore close", "1520–1598", """
        As Atlantic trade grew, the western Kontore withered. The Bruges house moved to Antwerp in 1520, as the
        Zwin inlet that served Bruges silted up, and the Antwerp house closed in 1593. In 1597 Elizabeth I
        expelled the Hansa from London and the Steelyard was shut the next year; the London Kontor returned in
        1606 under James I but could not recover. The Bergen Kontor lasted until 1754. Meanwhile Denmark-Norway
        took control of the southern Baltic, Sweden regained control of its own trade, and the German princes
        curbed the independence of the towns.""",
        date=when(1520, end=(1598,)), camera={"center": [6.0, 55.0], "zoom": 4.5},
        entities=[ent("Elizabeth I of England", "Q7207", role="expelled the Hansa, 1597"), ent("Antwerp", "Q12892", role="Kontor 1520–1593"),
                  ent("Steelyard", "Q445923", role="closed 1598"), ent("Bryggen", "Q153430", role="lasted until 1754")])
    st.state("bruges", state="abandoned", label="Bruges (moved to Antwerp, 1520)")
    st.state("antwerp", active=True, state="abandoned", label="Antwerp Kontor (1520–1593)")
    st.state("london", state="abandoned", label="Steelyard (closed 1598)")
    st.state("north-sea", state="disrupted")

    def town(fid: str, kind: str, at, label: str, name: str, qid: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": kind, "label": label, "at": list(at), "entity": ent(name, qid), "side": "hansa", "active": False, **extra}

    features = [
        town("lubeck", "city", LUBECK, "Lübeck", "Lübeck", "Q2843"),
        town("hamburg", "city", HAMBURG, "Hamburg", "Hamburg", "Q1055"),
        town("cologne", "city", COLOGNE, "Cologne", "Cologne", "Q365"),
        town("visby", "market", VISBY, "Visby", "Visby", "Q54757", goods=["furs", "wax"]),
        town("novgorod", "market", NOVGOROD, "Peterhof, Novgorod", "Peterhof", "Q875560", goods=["furs", "wax", "cloth", "salt"]),
        town("bruges", "market", BRUGES, "Bruges Kontor", "Bruges", "Q12994", goods=["cloth"]),
        town("london", "market", LONDON, "Steelyard, London", "Steelyard", "Q445923", goods=["cloth"]),
        town("bergen", "market", BERGEN, "Bryggen, Bergen", "Bryggen", "Q153430", goods=["stockfish", "grain"]),
        town("danzig", "port", DANZIG, "Danzig", "Gdańsk", "Q1792", goods=["grain", "timber"]),
        town("riga", "port", RIGA, "Riga", "Riga", "Q1773", goods=["flax", "wax", "timber"]),
        town("reval", "port", REVAL, "Reval", "Tallinn", "Q1770"),
        town("stralsund", "city", STRALSUND, "Stralsund", "Stralsund", "Q4065"),
        town("thorn", "city", THORN, "Thorn", "Toruń", "Q47554", goods=["grain", "copper", "iron"]),
        town("luneburg", "mine", LUNEBURG, "Lüneburg salt", "Lüneburg", "Q3920", goods=["salt"]),
        {"id": "scania", "kind": "market", "label": "Scania herring fair", "at": list(SKANOR), "goods": ["herring", "salt"], "active": False},
        {"id": "copenhagen", "kind": "city", "label": "Copenhagen", "at": list(COPENHAGEN), "entity": ent("Copenhagen", "Q1748"), "side": "denmark", "active": False},
        {"id": "helsingborg", "kind": "site", "label": "Helsingborg castle", "at": list(HELSINGBORG), "entity": ent("Helsingborg", "Q25411"), "side": "denmark", "active": False},
        {"id": "amsterdam", "kind": "port", "label": "Amsterdam", "at": list(AMSTERDAM), "entity": ent("Amsterdam", "Q727"), "side": "dutch", "active": False},
        {"id": "antwerp", "kind": "market", "label": "Antwerp Kontor", "at": list(ANTWERP), "entity": ent("Antwerp", "Q12892"), "side": "hansa", "active": False},
        {"id": "lubeck-hamburg", "kind": "route", "route_kind": "road", "label": "Lübeck–Hamburg land link", "line": LANES["lubeck-hamburg"],
         "bidirectional": True, "side": "hansa", "active": False},
        {"id": "baltic-novgorod", "kind": "route", "route_kind": "trade", "label": "Lübeck–Visby–Novgorod", "line": LANES["baltic-novgorod"],
         "goods": ["furs", "wax", "cloth", "salt"], "bidirectional": True, "active": False},
        {"id": "prussia-livonia", "kind": "route", "route_kind": "trade", "label": "To Prussia and Livonia", "line": LANES["prussia-livonia"],
         "goods": ["grain", "timber", "flax", "wax"], "bidirectional": True, "active": False},
        {"id": "north-sea", "kind": "route", "route_kind": "trade", "label": "Hamburg–Bruges–London", "line": LANES["north-sea"],
         "goods": ["cloth", "grain", "furs", "wax"], "bidirectional": True, "active": False},
        {"id": "bergen-lane", "kind": "route", "route_kind": "trade", "label": "Through the Sound to Bergen", "line": LANES["bergen"],
         "goods": ["grain", "stockfish"], "bidirectional": True, "active": False},
        {"id": "vistula", "kind": "route", "route_kind": "trade", "label": "Vistula grain", "line": LANES["vistula"], "goods": ["grain"], "active": False},
        {"id": "stecknitz", "kind": "route", "route_kind": "trade", "label": "Stecknitz Canal", "line": LANES["stecknitz"],
         "entity": ent("Stecknitz Canal", "Q452461"), "goods": ["salt"], "active": False},
        {"id": "dutch-baltic", "kind": "route", "route_kind": "trade", "label": "Dutch Baltic trade", "line": LANES["dutch-baltic"],
         "goods": ["grain", "timber"], "bidirectional": True, "side": "dutch", "active": False},
    ]

    return st.doc(
        schema=3,
        slug="hanseatic-league",
        kind="trade_route",
        entity={"name": "Hanseatic League", "wikidata": "Q42908"},
        title="The Hanseatic League, 1241–1598",
        date_label="13th–16th century",
        year=1241,
        period={"start": {"year": 1241}, "end": {"year": 1598}},
        ambient=True,
        camera={"center": [14.0, 56.0], "zoom": 4.2},
        intro=(
            "The Hanseatic League, or Hansa, was a network of German merchant guilds and trading towns that dominated "
            "the sea trade of the Baltic and the North Sea from the thirteenth to the fifteenth century. Led by Lübeck, "
            "it carried furs, wax, grain and timber west and cloth east, dealt in salt, herring and stockfish, and kept privileged trading houses, "
            "the Kontore, at Novgorod, Bergen, Bruges and London. It never had a standing army, a treasury or a permanent "
            "government, yet in 1370 it forced the king of Denmark to terms. This map follows its main lanes from the "
            "alliance of Lübeck and Hamburg to the closing of the London Steelyard."
        ),
        outcome="The Hansa peaked after the Peace of Stralsund in 1370, then lost ground to Dutch shipping and territorial princes; its last diet met in 1669.",
        uncertainty=(
            "The sea lanes pass through named straits and capes to show which towns traded with which, not the courses "
            "ships steered, and goods are listed only where they are recorded. The Hansa had no fixed membership, so the "
            "towns shown are a selection; it is put at nearly 200 settlements at its widest, and its network of alliances "
            "at 70 to 170 cities. Grain volumes are given only for the Vistula, the one route with a recorded figure. The "
            "founding date is a convention: the word Hanse first appears in a document in 1267, and the diets of the towns "
            "began around 1300 or possibly in 1356, and were formalised from 1358 or possibly 1356. The Confederation of Cologne is dated "
            "either 19 November 1367 or 1368, and accounts differ on whether the Wendish towns joined it at the start "
            "or only later."
        ),
        legend=[
            {"swatch": "#b45309", "label": "Hanseatic town, Kontor or lane", "style": "dot"},
            {"swatch": "#b91c1c", "label": "Denmark", "style": "dot"},
            {"swatch": "#ea580c", "label": "Holland and Zeeland", "style": "line"},
        ],
        sources=[
            {"title": "Hanseatic League — Wikipedia", "url": "https://en.wikipedia.org/wiki/Hanseatic_League", "kind": "web"},
            {"title": "Danish–Hanseatic War (1361–1370) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Danish%E2%80%93Hanseatic_War_(1361%E2%80%931370)", "kind": "web"},
            {"title": "Battle of Helsingborg (1362) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Helsingborg_(1362)", "kind": "web"},
            {"title": "Confederation of Cologne — Wikipedia", "url": "https://en.wikipedia.org/wiki/Confederation_of_Cologne", "kind": "web"},
            {"title": "Treaty of Stralsund (1370) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Treaty_of_Stralsund_(1370)", "kind": "web"},
            {"title": "Stecknitz Canal — Wikipedia", "url": "https://en.wikipedia.org/wiki/Stecknitz_Canal", "kind": "web"},
            {"title": "Victual Brothers — Wikipedia", "url": "https://en.wikipedia.org/wiki/Victual_Brothers", "kind": "web"},
            {"title": "Black Death — Wikipedia", "url": "https://en.wikipedia.org/wiki/Black_Death", "kind": "web"},
            {"title": "Ivan III of Russia — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ivan_III_of_Russia", "kind": "web"},
            {"title": "Lübeck — Wikipedia", "url": "https://en.wikipedia.org/wiki/L%C3%BCbeck", "kind": "web"},
            {"title": "Copenhagen — Wikipedia", "url": "https://en.wikipedia.org/wiki/Copenhagen", "kind": "web"},
        ],
        sides=[
            {"id": "hansa", "name": "Hanseatic towns", "color": "#b45309", "polity": {"name": "Hanseatic League", "wikidata": "Q42908"}},
            {"id": "denmark", "name": "Denmark", "color": "#b91c1c", "polity": {"name": "Kingdom of Denmark", "wikidata": "Q28846511"},
             "commanders": [{"name": "Valdemar IV", "wikidata": "Q216630", "role": "King of Denmark"}]},
            {"id": "dutch", "name": "Holland and Zeeland", "color": "#ea580c"},
        ],
        units=[
            {"id": "cog-east", "side": "hansa", "kind": "merchant_ship", "label": "Cogs bound for Visby"},
            {"id": "cog-west", "side": "hansa", "kind": "merchant_ship", "label": "Cogs bound for London"},
            {"id": "cog-bergen", "side": "hansa", "kind": "merchant_ship", "label": "Cogs bound for Bergen"},
            {"id": "hansa-fleet", "side": "hansa", "kind": "fleet", "label": "Hanseatic fleet"},
            {"id": "danish-fleet", "side": "denmark", "kind": "fleet", "label": "Danish fleet"},
            {"id": "dutch-ships", "side": "dutch", "kind": "fleet", "label": "Dutch ships"},
        ],
        features=features,
    )
