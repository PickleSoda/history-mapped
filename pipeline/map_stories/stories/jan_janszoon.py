"""Jan Janszoon (Murat Reis), 1600-1641 — map story builder (schema 3, campaign).
Sources: Wikipedia 'Jan Janszoon' (sections read through `brief` and `research`).
Anchors: Haarlem, Algiers, Tunis, Lanzarote, Lundy, Grindavik, Bessastadir, Baltimore, Valletta, Oualidia, Sale from P625/OSM via `places`.
Reconstructed: every sea route (the sources give no tracks), the Mediterranean raiding area, and the points where
the unit sits at Haarlem, off Lanzarote and off Tunisia in 1635."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

HAARLEM = (4.639, 52.389)
ALGIERS = (3.059, 36.776)
TUNIS = (10.18, 36.80)
SALE = (-6.814, 34.045)
LANZAROTE = (-13.636, 29.040)
VEERE = (3.577, 51.556)
LUNDY = (-4.669, 51.180)
GRINDAVIK = (-22.432, 63.844)
BESSASTADIR = (-21.995, 64.106)
BALTIMORE = (-9.373, 51.483)
VALLETTA = (14.514, 35.899)
OUALIDIA = (-9.034, 32.731)
VESTMANN = (-20.27, 63.43)

# Sea waypoint segments
A_DUTCH_LAN = [(4.3, 52.5), (3.0, 52.0), (1.6, 51.0), (-3.0, 49.8), (-6.0, 48.3), (-10.0, 43.5), (-10.5, 37.5), (-12.0, 31.0), (-13.0, 29.0)]
A_LAN_ALG = [(-13.0, 29.0), (-10.0, 32.5), (-9.5, 34.5), (-8.0, 36.0), (-5.6, 35.95), (-2.0, 36.0), (1.0, 37.0), (3.1, 36.95)]
A_ALG_SALE = [(3.1, 36.95), (1.0, 37.0), (-2.0, 36.0), (-5.6, 35.95), (-7.0, 35.3), (-7.1, 34.1)]
A_SALE_VEERE = [(-7.1, 34.1), (-10.0, 36.0), (-10.0, 43.5), (-6.0, 48.3), (-3.0, 49.8), (0.0, 50.2), (1.6, 51.0), (2.8, 51.6), (3.2, 51.6)]
A_SALE_LUNDY = [(-7.1, 34.1), (-10.0, 36.0), (-10.0, 43.5), (-6.0, 48.3), (-6.5, 50.6), (-5.2, 51.1), (-4.8, 51.23)]
A_LUNDY_ICE = [(-4.8, 51.23), (-6.5, 50.6), (-11.5, 53.5), (-14.0, 57.0), (-18.0, 61.0), (-22.5, 63.65), (-22.5, 63.72)]
A_ICE_BESS = [(-22.5, 63.72), (-22.9, 63.85), (-22.8, 64.0), (-22.3, 64.1)]
A_ICE_SALE = [(-22.3, 64.1), (-23.5, 63.0), (-18.0, 57.0), (-12.0, 48.0), (-10.0, 43.5), (-10.0, 36.0), (-7.1, 34.1)]
A_SALE_ALG = [(-7.1, 34.1), (-7.0, 35.3), (-5.6, 35.95), (-2.0, 36.0), (1.0, 37.0), (3.1, 36.95)]
A_ALG_MED = [(3.1, 36.95), (2.9, 39.0), (8.5, 39.2), (11.5, 37.5), (14.0, 36.5), (19.0, 36.0), (24.5, 34.9)]
A_ALG_BALT = [(3.1, 36.95), (1.0, 37.0), (-2.0, 36.0), (-5.6, 35.95), (-10.0, 36.0), (-10.0, 43.5), (-10.5, 50.8), (-9.5, 51.4)]
A_TUN_MALTA = [(10.8, 37.5), (11.8, 37.2), (12.5, 36.4), (13.8, 35.7), (14.6, 35.95)]
A_MALTA_TUN = [(14.6, 35.95), (13.8, 35.7), (12.5, 36.4), (11.8, 37.2), (10.8, 37.2), (10.5, 36.95)]
A_TUN_OUAL = [(10.5, 36.95), (8.0, 37.4), (3.1, 36.95), (1.0, 37.0), (-2.0, 36.0), (-5.6, 35.95), (-7.0, 35.3), (-7.2, 34.1), (-8.6, 33.6), (-9.2, 32.75)]

P_SALE = ("Republic of Salé", "Q2412900")
P_ALG = ("Regency of Algiers", "Q3045696")
P_NL = ("Dutch Republic", "Q170072")
P_DK = ("Denmark", "Q35")
P_ESP = ("Spanish Empire", "Q80702")
P_HOSP = ("Knights Hospitaller", "Q187549")


def build() -> dict:
    st = Story()

    st.step("privateer", "A Haarlem privateer", "1600", """Jan Janszoon, born in Haarlem around 1570, begins as a Dutch privateer in 1600. The Eighty Years' War is in its fourth decade, and his letters of marque license him to prey on Spanish shipping. He oversteps them. The sources say he found his way to the semi-independent ports of the Barbary coast, where he could attack the ships of any state, flying the Dutch flag against Spain and a Turkish or other flag against everyone else. In these years he also left his Dutch wife and daughters behind. The unit here marks only his home waters; his routes in this period are not recorded.""",
            date=when(1600, end=(1617,)), camera={"center": [2.0, 50.0], "zoom": 4.2},
            entities=[ent(*P_NL, role="issued his letters of marque", show=True), ent(*P_ESP, role="his target", show=True),
                      ent("Jan Janszoon", "Q544509", role="privateer")])
    st.state("haarlem", active=True)
    st.put("jan", start=[4.3, 52.5], at=[4.3, 52.5])

    st.step("lanzarote", "Captured off Lanzarote", "1618", """In 1618 Algerian corsairs capture Janszoon off Lanzarote in the Canary Islands and take him to Algiers as a captive. There he turns Muslim and takes the name Murad. Some historians suspect the conversion was forced, though he afterwards pressed it on other Christian captives with zeal. The voyage south from the Netherlands is drawn as a plausible track along the Atlantic coast, since no record of how he reached the Canaries survives.""",
            date=when(1618), camera={"center": [-5.0, 40.0], "zoom": 3.4},
            entities=[ent(*P_ALG, role="captors", show=True), ent("Canary Islands", "Q5813", role="place of capture")])
    st.state("route", active=True, line=chain(A_DUTCH_LAN))
    st.state("lanzarote", active=True, state="contested")
    st.put("jan", at=[-13.0, 29.0], move="sail", via=A_DUTCH_LAN[1:-1]); conj(st)

    st.step("algiers", "A convert in Algiers", "1618–1619", """In Algiers Murad joins the corsair Sulayman Rais, a fellow Dutchman born De Veenboer who had also turned Muslim, and sails with him and the corsair Simon de Danser. Algiers has by now made peace with several European states, which makes it a poor market for captured ships and cargo. After Sulayman Rais is killed by a cannonball in 1619, Janszoon looks for a better base on the Atlantic coast of Morocco.""",
            date=when(1618, 6, end=(1619,)), camera={"center": [-3.0, 36.0], "zoom": 4.4},
            entities=[ent(*P_ALG, role="his new base", show=True), ent("Algiers", "Q3561", role="city")])
    st.state("route", line=chain(A_DUTCH_LAN, A_LAN_ALG))
    st.state("algiers", active=True)
    st.put("jan", at=[3.1, 36.95], move="sail", via=A_LAN_ALG[1:-1]); conj(st)

    st.step("sale", "President of Salé", "1619–1624", """Janszoon moves to Salé and operates from it as a corsair. In 1619 the Salé rovers declare the port independent of the Sultan, with a government of fourteen pirate leaders, and elect him President; as admiral he is known as Murat Reis. Their fleet numbers about eighteen small ships, since the harbour bar is shallow. After a failed siege the Sultan of Morocco, Zidan, accepts the arrangement and names him ceremonial governor. Piracy and the trade in stolen goods fill the town's coffers.""",
            date=when(1619, end=(1624,)), camera={"center": [-6.0, 34.5], "zoom": 5.0},
            entities=[ent(*P_SALE, role="the republic he led", show=False), ent("Zidan al-Nasir", "Q2031919", role="Sultan of Morocco")])
    st.state("route", line=chain(A_DUTCH_LAN, A_LAN_ALG, A_ALG_SALE))
    st.state("sale", active=True, state="founded")
    st.put("jan", at=[-7.1, 34.1], move="sail", via=A_ALG_SALE[1:-1]); conj(st)

    st.step("veere", "Under the Moroccan flag at Veere", "1622", """In 1622 Janszoon and his crews sail into the English Channel with no clear plan. Short of supplies, they put into Veere in Zeeland under the Moroccan flag and claim diplomatic privileges as Admiral of Morocco. Treaties between the Sultan and the Dutch Republic leave the authorities unable to refuse two ships. They bring his Dutch wife and children to the quay to talk him out of piracy, and the attempt fails completely. The step overlaps the Salé period and is dated to the visit itself.""",
            date=when(1622), camera={"center": [-3.0, 45.0], "zoom": 3.6},
            entities=[ent(*P_NL, role="host and his homeland", show=True), ent("Zeeland", "Q705", role="province of Veere")])
    st.state("route", line=chain(A_DUTCH_LAN, A_LAN_ALG, A_ALG_SALE, A_SALE_VEERE))
    st.state("veere", active=True)
    st.put("jan", at=[3.2, 51.6], move="sail", via=A_SALE_VEERE[1:-1]); conj(st)

    st.step("lundy", "Lundy in the Bristol Channel", "1627–1632", """In 1627 Janszoon seizes Lundy, the island at the mouth of the Bristol Channel, and holds it for five years as a base for raiding. It lies on the shipping lanes between Ireland, Wales and the English west country. By the end of 1627 the political climate in Salé has soured, and he is soon to move his family and operation back to Algiers. The route out from Salé is a reconstruction around Cape Finisterre and Ushant.""",
            date=when(1627, 5, end=(1632,)), camera={"center": [-8.0, 45.0], "zoom": 3.6},
            entities=[ent(*P_SALE, role="home port", show=True), ent("Jan Janszoon", "Q544509", role="corsair admiral")])
    st.state("route", line=chain(A_SALE_LUNDY))
    st.state("lundy", active=True, state="captured", by="corsairs")
    st.state("veere", active=False)
    st.put("jan", at=[-4.8, 51.23], move="sail", via=A_SALE_VEERE[::-1][:-1] + A_SALE_LUNDY[1:-1]); conj(st)

    st.step("iceland", "To Iceland, summer 1627", "June–July 1627", """Guided by a captured Danish crewman, Janszoon's ships reach Iceland in 1627 and raid the fishing village of Grindavík for salted fish and hides, taking twelve Icelanders and three Danes. Flying a false flag, they also capture a passing Danish merchantman. They try to land at Bessastaðir, the Danish governor's seat, but cannon fire and a hastily raised party of lancers drive them off. Two Algiers ships, possibly linked to this raid, strike on 4 July and then Vestmannaeyjar, in the raid Icelanders call Tyrkjaránið.""",
            date=when(1627, 6, end=(1627, 7)), camera={"center": [-18.0, 58.0], "zoom": 3.8},
            entities=[ent(*P_DK, role="ruler of Iceland", show=True), ent("Iceland", "Q189", role="raided island")])
    st.state("route", line=chain(A_LUNDY_ICE, A_ICE_BESS))
    st.state("grindavik", active=True, state="burning")
    st.state("bessastadir", active=True, state="held")
    st.state("vestmann", active=True, state="burning")
    st.put("jan", at=[-22.3, 64.1], move="sail", via=A_LUNDY_ICE[1:] + A_ICE_BESS[:-1]); conj(st)
    st.note((-20.3, 62.7), "Algiers ships raid 4 July", "event")

    st.step("captives", "Captives sold at Salé; move to Algiers", "Late 1627", """Janszoon sails home to Salé with his captives, who are sold into slavery. The Icelanders suffer badly: as many as a hundred die of disease or injury before or soon after reaching Africa, and fewer than fifty are estimated ever to regain freedom. One of the few to return to Iceland, Guðríður Símonardóttir, was sold as a concubine. As Salé's politics sour toward the end of 1627, he moves his family and his whole operation back to Algiers.""",
            date=when(1627, 10, end=(1627, 12)), camera={"center": [-10.0, 40.0], "zoom": 3.0},
            entities=[ent(*P_SALE, role="slave market and former base", show=True), ent(*P_ALG, role="new base", show=True),
                      ent("Guðríður Símonardóttir", "Q2681319", role="captive from Iceland")])
    st.state("route", line=chain(A_ICE_SALE, A_SALE_ALG))
    st.state("lundy", state="held")
    st.state("grindavik", active=False); st.state("vestmann", active=False)
    st.put("jan", at=[3.1, 36.95], move="sail", via=A_ICE_SALE[1:] + A_SALE_ALG[1:-1]); conj(st)

    st.step("mediterranean", "Raiding the Mediterranean", "1627–1635", """From Algiers Murat Reis raids the Balearics, Corsica, Sardinia and the south coast of Sicily, and sells most of his goods at Tunis, where he befriends the Dey. He sails the Ionian Sea and fights the Venetians off Crete and Cyprus with a mixed crew of Dutch, Moriscos, Arabs, Turks and Janissaries. He also helps shape the Franco-Moroccan treaty of 1631 between Louis XIII and Sultan Abd al-Malik II. The sources date none of these raids, so this step covers the whole span and the area is approximate.""",
            date=when(1627, 12, end=(1635,)), camera={"center": [14.0, 37.5], "zoom": 3.8},
            entities=[ent(*P_ALG, role="home port", show=True), ent("Abu Marwan Abd al-Malik II", "Q2474527", role="Sultan party to the 1631 treaty"),
                      ent("Louis XIII of France", "Q737533", role="party to the 1631 treaty")])
    st.state("route", line=chain(A_ALG_MED))
    st.state("medreach", active=True, state="peak")
    st.state("tunis", active=True)
    st.put("jan", at=[24.5, 34.9], move="sail", via=A_ALG_MED[1:-1]); conj(st)

    st.step("baltimore", "The sack of Baltimore", "20 June 1631", """After two lean months at sea, Janszoon asks a captive, the Catholic John Hackett, where a rich raid might be made. Hackett steers him to Baltimore, a small English Protestant settlement in West Cork, away from his own town. On 20 June 1631 the corsairs sack Baltimore, take little property and carry off 108 captives, who are sold into slavery in North Africa. He is said to have freed the Irish and kept only the English. Hackett is later arrested and hanged. Where he sailed from is not stated; Algiers is assumed.""",
            date=when(1631, 6, end=(1631, 6)), camera={"center": [-5.0, 44.0], "zoom": 3.4},
            entities=[ent("Jan Janszoon", "Q544509", role="leader of the raid")])
    st.state("route", line=chain(A_ALG_BALT))
    st.state("medreach", active=False)
    st.state("baltimore", active=True, state="burning")
    st.put("jan", at=[-9.5, 51.4], move="sail", via=A_ALG_MED[::-1][:-1] + A_ALG_BALT[:-1]); conj(st)

    st.step("malta", "Taken by the Knights of Malta", "1635", """In 1635, off the Tunisian coast, Murat Reis is outnumbered and surprised by a sudden attack, and the Knights of Malta take him and many of his men. He is held in the island's notorious dark dungeons, where he is ill-treated and tortured and his health declines. The exact place of the fight is not named beyond the Tunisian coast, so the encounter is shown off Cape Bon, the nearest headland, as a conjecture.""",
            date=when(1635), camera={"center": [12.5, 36.5], "zoom": 5.0},
            entities=[ent(*P_HOSP, role="captors", show=True)])
    st.state("route", line=chain(A_TUN_MALTA))
    st.state("baltimore", active=False)
    st.state("valletta", active=True, state="held")
    st.put("jan", at=[14.6, 35.95], move="sail", via=A_ALG_BALT[::-1][:-1] + [(2.9, 39.0), (8.5, 39.2)] + A_TUN_MALTA[:-1]); conj(st)

    st.step("escape", "Rescue and escape, 1640", "1640", """In 1640 Janszoon barely escapes after a massive corsair attack, planned with care by the Dey of Tunis to free their captured comrades. He is praised on his return to Algeria and the nearby Barbary states. He then returns to Morocco and is appointed governor of the fortress of Oualidia, near Safi, where he lives in the castle. The route home along the north African coast is reconstructed.""",
            date=when(1640), camera={"center": [3.0, 35.5], "zoom": 3.6},
            entities=[ent(*P_ALG, role="welcomed him home", show=True), ent("Tunis", "Q3572", role="where the rescue was planned")])
    st.state("route", line=chain(A_MALTA_TUN, A_TUN_OUAL))
    st.state("valletta", state="held")
    st.put("jan", at=[-9.2, 32.75], move="sail", via=A_MALTA_TUN[1:] + A_TUN_OUAL[1:-1]); conj(st)

    st.step("oualidia", "Governor at Oualidia", "December 1640 – August 1641", """In December 1640 a ship brings a new Dutch consul to Morocco and with him Lysbeth, Janszoon's daughter by his Dutch wife. She finds him seated in state on a carpet with silk cushions and servants around him, but he has become a feeble old man. She stays until August 1641 and then returns to Holland. After that very little is known, and the date of his death is not recorded; the usual estimate of about 1641 rests on that silence.""",
            date=when(1640, 12, end=(1641, 8)), camera={"center": [-9.0, 33.0], "zoom": 6.0},
            entities=[ent(*P_SALE, role="his earlier republic", show=False), ent("Jan Janszoon", "Q544509", role="governor")])
    st.state("oualidia", active=True, state="held")
    st.put("jan", at=[-9.2, 32.75])

    features = [
        city("haarlem", HAARLEM, "Haarlem", name="Haarlem", qid="Q9920", kind="city"),
        city("algiers", ALGIERS, "Algiers", name="Algiers", qid="Q3561", kind="port"),
        city("tunis", TUNIS, "Tunis", name="Tunis", qid="Q3572", kind="port"),
        city("sale", SALE, "Salé", name="Salé", kind="port"),
        city("veere", VEERE, "Veere", name="Veere", kind="port"),
        city("valletta", VALLETTA, "Malta (Valletta)", name="Valletta", kind="port"),
        city("oualidia", OUALIDIA, "Oualidia", name="Oualidia", kind="town"),
        city("bessastadir", BESSASTADIR, "Bessastaðir", name="Bessastaðir", kind="town"),
        city("grindavik", GRINDAVIK, "Grindavík", name="Grindavík", kind="town"),
        city("vestmann", VESTMANN, "Vestmannaeyjar", name="Vestmannaeyjar", kind="town"),
        city("baltimore", BALTIMORE, "Baltimore, West Cork", name="Baltimore", kind="town"),
        site("lanzarote", LANZAROTE, "Lanzarote, captured 1618", "Lanzarote", None),
        site("lundy", LUNDY, "Lundy, held 1627–1632", "Lundy", None),
        march("route", "Janszoon's sea routes (reconstructed)", sea_chain(A_DUTCH_LAN), route_kind="campaign"),
        region("medreach", "spread", "Mediterranean raiding waters", hull((2.9, 39.6), (9.0, 40.9), (14.0, 36.8), (24.8, 35.2), (33.0, 35.0), km=60), side="c"),
    ]
    return st.doc(
        schema=3, slug="jan-janszoon", kind="campaign",
        entity={"name": "Jan Janszoon", "wikidata": "Q544509"},
        title="Jan Janszoon: Dutch corsair from Salé to Iceland and Baltimore, 1600–1641",
        date_label="1600–1641", year=1600,
        period={"start": {"year": 1600}, "end": {"year": 1641, "month": 8}},
        camera={"center": [-5.0, 42.0], "zoom": 3.2},
        intro="Jan Janszoon of Haarlem began as a Dutch privateer against Spain in 1600 and ended as Murat Reis, a Muslim corsair admiral on the Barbary coast, where the Dutch family he had left behind came to find him. Captured by Algerian corsairs off Lanzarote in 1618, he converted, sailed from Algiers and then from Salé, and was elected first President of the Republic of Salé. His career took his ships further than most corsairs ever went: to Veere in Zeeland, to Lundy in the Bristol Channel, to Iceland in 1627 and to Baltimore in West Cork in 1631. The Knights of Malta took him in 1635; he escaped in 1640 and ended as governor of Oualidia. The map follows him step by step; every sea track is a reconstruction between ports the sources name, and the Mediterranean raids are shown as a single area because the sources give no dates for them.",
        outcome="Janszoon vanishes from the record after 1641 as governor of Oualidia; his raids on Iceland and Baltimore remain remembered there as local catastrophes.",
        uncertainty="No source traces his voyages: every sea route is reconstructed from the named ports, as are the Mediterranean raiding waters (the sources name islands but no dates) and the 1635 capture point off Cape Bon. His early Barbary years, 1600–1618, are unrecorded. The Lundy occupation is dated 1627 for five years; the port he left from for Baltimore is assumed. His death date is unknown.",
        legend=[{"swatch": "#b91c1c", "label": "Sea route (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Mediterranean raiding waters (approximate)", "style": "fill"}],
        sources=[{"title": "Jan Janszoon — Wikipedia", "url": "https://en.wikipedia.org/wiki/Jan_Janszoon", "kind": "web"}],
        sides=[{"id": "c", "name": "Janszoon and the corsairs", "color": "#b91c1c", "polity": {"name": P_SALE[0], "wikidata": P_SALE[1]}}],
        units=[{"id": "jan", "side": "c", "kind": "fleet", "label": "Janszoon's ships"}],
        features=features,
    )
