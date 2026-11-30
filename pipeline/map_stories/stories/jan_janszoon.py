"""Jan Janszoon (Murat Reis), 1600-1641 — map story builder (schema 3, campaign).
Sources: Wikipedia 'Jan Janszoon', 'Republic of Salé', 'Lundy', 'Turkish Abductions', 'Guðríður Símonardóttir', 'Sack of Baltimore'.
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
A_SALE_LUNDY = [(-7.1, 34.1), (-10.0, 36.0), (-10.0, 43.5), (-6.0, 48.3), (-6.8, 49.8), (-6.5, 50.6), (-5.2, 51.1), (-4.8, 51.23)]
A_LUNDY_ICE = [(-4.8, 51.23), (-6.5, 50.6), (-9.0, 50.6), (-11.5, 51.3), (-11.5, 53.5), (-14.0, 57.0), (-18.0, 61.0), (-22.5, 63.65), (-22.5, 63.72)]
A_ICE_BESS = [(-22.5, 63.72), (-22.9, 63.85), (-22.8, 64.0), (-22.8, 64.13), (-22.3, 64.1)]
A_ICE_SALE = [(-22.3, 64.1), (-22.8, 64.13), (-22.95, 63.85), (-23.5, 63.0), (-18.0, 57.0), (-12.0, 48.0), (-10.0, 43.5), (-10.0, 36.0), (-7.1, 34.1)]
A_SALE_ALG = [(-7.1, 34.1), (-7.0, 35.3), (-5.6, 35.95), (-2.0, 36.0), (1.0, 37.0), (3.1, 36.95)]
A_ALG_MED = [(3.1, 36.95), (2.9, 39.0), (8.5, 38.5), (11.5, 37.5), (14.0, 36.5), (19.0, 36.0), (24.5, 34.9)]
A_ALG_BALT = [(3.1, 36.95), (1.0, 37.0), (-2.0, 36.0), (-5.6, 35.95), (-10.0, 36.0), (-10.0, 43.5), (-10.5, 50.8), (-9.5, 51.4)]
A_TUN_MALTA = [(10.8, 37.5), (11.8, 37.2), (12.5, 36.4), (13.8, 35.7), (14.6, 35.95)]
A_MALTA_TUN = [(14.6, 35.95), (13.8, 35.7), (12.5, 36.4), (11.8, 37.2), (10.8, 37.2), (10.5, 36.95)]
A_TUN_OUAL = [(10.5, 36.95), (10.5, 37.5), (9.7, 37.75), (8.0, 37.6), (3.1, 36.95), (1.0, 37.0), (-2.0, 36.0), (-5.6, 35.95), (-7.0, 35.3), (-7.2, 34.1), (-8.6, 33.6), (-9.2, 32.75)]

P_SALE = ("Republic of Salé", "Q2412900")
P_ALG = ("Regency of Algiers", "Q3045696")
P_NL = ("Dutch Republic", "Q170072")
P_DK = ("Denmark–Norway", "Q62651")
P_ESP = ("Spanish Empire", "Q80702")
P_HOSP = ("Knights Hospitaller", "Q187549")


def build() -> dict:
    st = Story()

    st.step("privateer", "A Haarlem privateer", "1600", """Jan Janszoon, born in Haarlem around 1570, begins as a Dutch privateer in 1600, sailing from his home port with letters of marque to harass Spanish shipping in the Eighty Years' War. He oversteps them and finds his way to the semi-independent port states of the Barbary coast, where he can attack the ships of any state, flying the Dutch flag against Spain and a Turkish or other flag against everyone else. In these years he also abandons his Dutch wife and daughters.""",
            date=when(1600, end=(1617,)), camera={"center": [2.0, 50.0], "zoom": 4.2},
            entities=[ent(*P_NL, role="issued his letters of marque", show=True), ent(*P_ESP, role="his target", show=True),
                      ent("Jan Janszoon", "Q544509", role="privateer")])
    st.state("haarlem", active=True)
    st.put("jan", start=[4.3, 52.5], at=[4.3, 52.5])

    st.step("lanzarote", "Captured off Lanzarote", "1618", """In 1618 Algerian corsairs capture Janszoon off Lanzarote in the Canary Islands and take him to Algiers as a captive. There he turns Muslim and takes the name Murad. Some historians speculate that the conversion was forced, though he himself later worked hard to convert fellow European Christians to Islam.""",
            date=when(1618), camera={"center": [-5.0, 40.0], "zoom": 3.4},
            entities=[ent(*P_ALG, role="captors", show=True), ent("Lanzarote", "Q182432", role="island where he was captured")])
    st.state("route", active=True, line=chain(A_DUTCH_LAN))
    st.state("lanzarote", active=True, state="contested")
    st.put("jan", at=[-13.0, 29.0], move="sail", via=A_DUTCH_LAN[1:-1]); conj(st)

    st.step("algiers", "A convert in Algiers", "1618–1619", """In Algiers Murad joins the corsair Sulayman Rais, a fellow Dutchman born De Veenboer who had also turned Muslim, and sails with him, accompanied, by one account, by the corsair Simon de Danser. Algiers has by now made peace with several European states, which makes it a poor market for captured ships and cargo. After Sulayman Rais is killed by a cannonball, Janszoon moves to the ancient port of Salé in Morocco.""",
            date=when(1618, 6, end=(1619,)), camera={"center": [-3.0, 36.0], "zoom": 4.4},
            entities=[ent(*P_ALG, role="his new base", show=True), ent("Algiers", "Q3561", role="city")])
    st.state("route", line=chain(A_DUTCH_LAN, A_LAN_ALG))
    st.state("algiers", active=True)
    st.put("jan", at=[3.1, 36.95], move="sail", via=A_LAN_ALG[1:-1]); conj(st)

    st.step("sale", "Murat Reis of Salé", "From 1619", """Janszoon operates from Salé as a corsair. By one account, in 1619 the Salé rovers declare the port an independent republic free of the Sultan, with a government of fourteen pirate leaders, and elect him President; he also serves as their Grand Admiral, known as Murat Reis. Their fleet numbers about eighteen ships, all small because the harbour entrance is very shallow. After a failed siege of the city the Sultan of Morocco, Zidan Abu Maali, acknowledges its semi-autonomy and formally appoints Janszoon his ceremonial governor. Piracy, shipping and the trade in stolen goods remain the town's main sources of income, and Janszoon grows very wealthy.""",
            date=when(1619), camera={"center": [-6.0, 34.5], "zoom": 5.0},
            entities=[ent(*P_SALE, role="the corsair republic at Salé", show=False), ent("Zidan al-Nasir", "Q2031919", role="Sultan of Morocco")])
    st.state("route", line=chain(A_DUTCH_LAN, A_LAN_ALG, A_ALG_SALE))
    st.state("sale", active=True, state="founded")
    st.put("jan", at=[-7.1, 34.1], move="sail", via=A_ALG_SALE[1:-1]); conj(st)

    st.step("veere", "Under the Moroccan flag at Veere", "1622", """In 1622 Janszoon and his crews sail into the English Channel with no clear plan. Short of supplies, they put into Veere in Zeeland under the Moroccan flag and claim diplomatic privileges as Admiral of Morocco. Peace treaties and trade agreements between the Sultan and the Dutch Republic leave the Dutch authorities unable to refuse his two ships. They bring his Dutch wife and children to the port to persuade him to give up piracy, and the attempt fails completely.""",
            date=when(1622), camera={"center": [-3.0, 45.0], "zoom": 3.6},
            entities=[ent(*P_NL, role="host and his homeland", show=True), ent("County of Zeeland", "Q1945565", role="province of Veere")])
    st.state("route", line=chain(A_DUTCH_LAN, A_LAN_ALG, A_ALG_SALE, A_SALE_VEERE))
    st.state("veere", active=True)
    st.put("jan", at=[3.2, 51.6], move="sail", via=A_SALE_VEERE[1:-1]); conj(st)

    st.step("lundy", "Lundy in the Bristol Channel", "From 1627", """In 1627 Janszoon seizes Lundy, an island in the Bristol Channel, and holds it for five years as a base for raiding, flying a Moorish flag over it. Ships bound for Bristol are forced to pass close to the island, which makes it a profitable place from which to prey on them. Europeans captured in raids from Lundy are held there before being sent to Algiers to be sold as slaves.""",
            date=when(1627, 5, end=(1632,)), camera={"center": [-8.0, 45.0], "zoom": 3.6},
            entities=[ent(*P_SALE, role="home port", show=True), ent("Jan Janszoon", "Q544509", role="corsair admiral")])
    st.state("route", line=chain(A_SALE_LUNDY))
    st.state("lundy", active=True, state="captured", by="corsairs")
    st.state("veere", active=False)
    st.put("jan", at=[-4.8, 51.23], move="sail", via=A_SALE_VEERE[::-1][:-1] + A_SALE_LUNDY[1:-1]); conj(st)

    st.step("iceland", "To Iceland, summer 1627", "June–July 1627", """Piloted by a Danish captive, most likely a crewman from a Danish ship taken as a prize, Janszoon's ships from Salé reach Iceland in 1627 and on 20 June raid the fishing village of Grindavík. They take some salted fish and a few hides, and capture, by one count, twelve Icelanders and three Danes; leaving, they trick and capture a passing Danish merchant ship by flying a false flag. They sail on to raid Bessastaðir, the Danish governor's seat, but cannot land; it is said that cannon fire from the local fort and a quickly mustered band of lancers thwart them. Corsair ships from Algiers, possibly connected to his raid, arrive in July, plunder the East Fjords and then raid Vestmannaeyjar for three days. The raids of that summer are known in Iceland as Tyrkjaránið, the Turkish Abductions.""",
            date=when(1627, 6, end=(1627, 7)), camera={"center": [-18.0, 58.0], "zoom": 3.8},
            entities=[ent(*P_DK, role="ruler of Iceland", show=True), ent("Turkish Abductions", "Q2149737", role="the raids of 1627")])
    st.state("route", line=chain(A_LUNDY_ICE, A_ICE_BESS))
    st.state("grindavik", active=True, state="disrupted")
    st.state("bessastadir", active=True, state="held")
    st.state("vestmann", active=True, state="burning")
    st.put("jan", at=[-22.3, 64.1], move="sail", via=A_LUNDY_ICE[1:] + A_ICE_BESS[:-1]); conj(st)
    st.note((-20.3, 62.7), "Algiers ships raid Vestmannaeyjar, July", "event")

    st.step("captives", "Captives sold at Salé; move to Algiers", "Late 1627", """Janszoon sails home to Salé, where his captives are sold at the slave market. The Icelanders carried off that summer fare badly: as many as 100 die of disease or injury before or soon after reaching Africa, and by one estimate fewer than 50 ever regain their freedom. Guðríður Símonardóttir, taken in the raid on Vestmannaeyjar, is sold in Algeria as a slave and concubine; nearly a decade later she is one of the few ransomed by King Christian IV of Denmark, and she returns to Iceland. As the political climate in Salé worsens toward the end of 1627, Janszoon moves his family and his whole operation back to Algiers.""",
            date=when(1627, 10, end=(1627, 12)), camera={"center": [-10.0, 40.0], "zoom": 3.0},
            entities=[ent(*P_SALE, role="slave market and former base", show=True), ent(*P_ALG, role="new base", show=True),
                      ent("Guðríður Símonardóttir", "Q2681319", role="captive taken at Vestmannaeyjar")])
    st.state("route", line=chain(A_ICE_SALE, A_SALE_ALG))
    st.state("lundy", state="held")
    st.state("grindavik", active=False); st.state("vestmann", active=False)
    st.put("jan", at=[3.1, 36.95], move="sail", via=A_ICE_SALE[1:] + A_SALE_ALG[1:-1]); conj(st)

    st.step("mediterranean", "Raiding the Mediterranean", "1627–1635", """Murat Reis raids Mediterranean islands such as the Balearics, Corsica and Sardinia, and the south coast of Sicily, and often sells most of his goods at Tunis, where he befriends the Dey. He sails the Ionian Sea and fights the Venetians near Crete and Cyprus with a corsair crew of Dutch, Moriscos, Arabs, Turks and Janissaries. Knowing several languages, while in Algiers he also contributes to the Franco-Moroccan Treaty of 1631 between Louis XIII and Sultan Abu Marwan Abd al-Malik II.""",
            date=when(1627, 12, end=(1635,)), camera={"center": [14.0, 37.5], "zoom": 3.8},
            entities=[ent(*P_ALG, role="home port", show=True), ent("Abu Marwan Abd al-Malik II", "Q2474527", role="Sultan party to the 1631 treaty"),
                      ent("Louis XIII of France", "Q737533", role="party to the 1631 treaty")])
    st.state("route", line=chain(A_ALG_MED))
    st.state("medreach", active=True, state="peak")
    st.state("tunis", active=True)
    st.put("jan", at=[24.5, 34.9], move="sail", via=A_ALG_MED[1:-1]); conj(st)

    st.step("baltimore", "The sack of Baltimore", "20 June 1631", """After two months at sea with little to show for the voyage, Janszoon asks a captive, the Roman Catholic John Hackett, where a profitable raid could be made. Hackett directs him to Baltimore, a small town in West Cork whose English Puritan settlers are resented by the local Gaels, and away from his own. On 20 June 1631 Janszoon's force of the Regency of Algiers sacks Baltimore, seizing little property but carrying off, by one count, 108 captives, who are sold as slaves in North Africa. Shortly after the sack Hackett is arrested and hanged.""",
            date=when(1631, 6, end=(1631, 6)), camera={"center": [-5.0, 44.0], "zoom": 3.4},
            entities=[ent("Sack of Baltimore", "Q4118844", role="the raid"), ent(*P_ALG, role="home of his force", show=True),
                      ent("Jan Janszoon", "Q544509", role="leader of the raid")])
    st.state("route", line=chain(A_ALG_BALT))
    st.state("medreach", active=False)
    st.state("baltimore", active=True, state="disrupted")
    st.put("jan", at=[-9.5, 51.4], move="sail", via=A_ALG_MED[::-1][:-1] + A_ALG_BALT[:-1]); conj(st)

    st.step("malta", "Taken by the Knights of Malta", "1635", """In 1635, near the Tunisian coast, Murat Reis is outnumbered and surprised by a sudden attack, and the Knights of Malta capture him and many of his men. He is imprisoned in the island's notorious dark dungeons, where he is mistreated and tortured and suffers ill health.""",
            date=when(1635), camera={"center": [12.5, 36.5], "zoom": 5.0},
            entities=[ent(*P_HOSP, role="captors", show=True)])
    st.state("route", line=chain(A_TUN_MALTA))
    st.state("baltimore", active=False)
    st.state("valletta", active=True, state="held")
    st.put("jan", at=[14.6, 35.95], move="sail", via=A_ALG_BALT[::-1] + [(8.0, 37.6), (9.7, 37.75)] + A_TUN_MALTA[:-1]); conj(st)

    st.step("escape", "Rescue and escape, 1640", "1640", """In 1640 Janszoon barely escapes after a massive corsair attack, carefully planned by the Dey of Tunis to rescue their fellow sailors and corsairs. He is praised on his return to Algeria and the nearby Barbary states. He then returns to Morocco and is appointed governor of the great fortress of Oualidia, near Safi, residing at the Castle of Maladia.""",
            date=when(1640), camera={"center": [3.0, 35.5], "zoom": 3.6},
            entities=[ent(*P_ALG, role="welcomed him home", show=True), ent("Tunis", "Q3572", role="seat of the Dey who planned the rescue")])
    st.state("route", line=chain(A_MALTA_TUN, A_TUN_OUAL))
    st.state("valletta", state="held")
    st.put("jan", at=[-9.2, 32.75], move="sail", via=A_MALTA_TUN[1:] + A_TUN_OUAL[1:-1]); conj(st)

    st.step("oualidia", "Governor at Oualidia", "December 1640 – August 1641", """In December 1640 a ship brings a new Dutch consul to Morocco and with him Lysbeth, Janszoon's daughter by his Dutch wife. She finds him seated in state on a carpet with silk cushions and servants around him, but he has become a feeble old man. She stays until August 1641 and then returns to Holland. Little is known of Janszoon after that, and the date of his death is unknown.""",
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
        city("valletta", VALLETTA, "Malta", name="Valletta", kind="port"),
        city("oualidia", OUALIDIA, "Oualidia", name="Oualidia", kind="town"),
        city("bessastadir", BESSASTADIR, "Bessastaðir", name="Bessastaðir", kind="town"),
        city("grindavik", GRINDAVIK, "Grindavík", name="Grindavík", kind="town"),
        city("vestmann", VESTMANN, "Vestmannaeyjar", name="Vestmannaeyjar", kind="town"),
        city("baltimore", BALTIMORE, "Baltimore, West Cork", name="Baltimore", kind="town"),
        site("lanzarote", LANZAROTE, "Lanzarote, captured 1618", "Lanzarote", None),
        site("lundy", LUNDY, "Lundy, held from 1627", "Lundy", None),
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
        intro="Jan Janszoon of Haarlem began as a Dutch privateer against Spain in 1600 and ended as Murat Reis, a Muslim corsair admiral on the Barbary coast, where his Dutch daughter Lysbeth came to visit him in 1640. Captured by Algerian corsairs off Lanzarote in 1618, he converted, sailed from Algiers and then from Salé, and by one account was elected first President of the Republic of Salé. His ships went to Veere in Zeeland, to Lundy in the Bristol Channel, to Iceland in 1627 and to Baltimore in West Cork in 1631. The Knights of Malta took him in 1635; he escaped in 1640 and ended as governor of Oualidia.",
        outcome="Little is known of Janszoon after August 1641, when his daughter left Oualidia, and the date of his death is unknown. In Iceland the 1627 abductions are still viewed as a major event; Baltimore's remaining villagers moved to Skibbereen, and the village was virtually deserted for generations.",
        uncertainty="Janszoon's voyages are not traced in detail: every sea route is reconstructed between named ports, including the 1618 track from Dutch waters to the Canaries, as are the undated Mediterranean raiding waters and the 1635 capture point, placed off Cape Bon because only the Tunisian coast is named. Accounts differ on Salé: one has the rovers declare a republic in 1619 and elect Janszoon its first President; another has the Hornacheros expel the Sherif's governor in April 1627 and the Moriscos proclaim the republic after Janszoon left that year. At Grindavík he took twelve Icelanders and three Danes by one count, between 12 and 15 Icelanders and a similar number of Danish and Dutch sailors by another. The Algiers ships reach Iceland on 4 July in one account; in another they loot the East Fjords from 5 to 13 July and reach Vestmannaeyjar on 16 July. Of the Icelanders taken, fewer than 50 are estimated to have regained their freedom, or 50 by another count. The Baltimore captives number 108, or at least 107 with some reports as high as 237; one account has Janszoon release the Irish, the other counts some local Irish among the captives. Sulayman Rais died in 1619, or on 10 October 1620 near Cartagena; Simon de Danser, said to have sailed with them after 1618, is elsewhere said to have died around 1615. Lundy was held for five years from 1627.",
        legend=[{"swatch": "#b91c1c", "label": "Sea route (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Mediterranean raiding waters (approximate)", "style": "fill"}],
        sources=[{"title": "Jan Janszoon — Wikipedia", "url": "https://en.wikipedia.org/wiki/Jan_Janszoon", "kind": "web"},
                 {"title": "Republic of Salé — Wikipedia", "url": "https://en.wikipedia.org/wiki/Republic_of_Sal%C3%A9", "kind": "web"},
                 {"title": "Lundy — Wikipedia", "url": "https://en.wikipedia.org/wiki/Lundy", "kind": "web"},
                 {"title": "Turkish Abductions — Wikipedia", "url": "https://en.wikipedia.org/wiki/Turkish_Abductions", "kind": "web"},
                 {"title": "Guðríður Símonardóttir — Wikipedia", "url": "https://en.wikipedia.org/wiki/Gu%C3%B0r%C3%AD%C3%B0ur_S%C3%ADmonard%C3%B3ttir", "kind": "web"},
                 {"title": "Sack of Baltimore — Wikipedia", "url": "https://en.wikipedia.org/wiki/Sack_of_Baltimore", "kind": "web"}],
        sides=[{"id": "c", "name": "Janszoon and the corsairs", "color": "#b91c1c", "polity": {"name": P_SALE[0], "wikidata": P_SALE[1]}}],
        units=[{"id": "jan", "side": "c", "kind": "fleet", "label": "Janszoon's ships"}],
        features=features,
    )
