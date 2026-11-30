"""Cabral's India fleet, 1500-1501 - map story builder (schema 3, exploration).
Sources: Wikipedia, Pedro Alvares Cabral (sections on the departure, the southern Africa leg, Calicut, the return), via `brief`/`research`.
Anchors: Lisbon, Calicut, Cochin, Kannur, Sofala, Kilwa, Malindi, Mozambique Island, Porto Seguro, Anjediva and Monte Pascoal
from OSM/Wikidata points; reconstructed: every sea route (waypoints follow the volta do mar and monsoon crossings), the storm
position, and the offshore anchorages. The Pacific is not involved, so nothing nears the 180th meridian."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain, site

LISBON = (-9.137, 38.708)
GRAN_CANARIA = (-15.0, 27.9)  # at sea, east of the island: the fleet passed it
CAPE_VERDE = (-23.635, 15.12)
CV_SEA = (-23.3, 14.85)  # anchorage off Santiago; the islands marker stays on land
PASCOAL = (-38.9, -16.9)
PSEGURO = (-38.98, -16.45)
PSEGURO_T = (-39.064, -16.443)
PASCOAL_T = (-39.408, -16.896)
CAPE = (18.474, -34.357)
SOFALA = (34.738, -20.156)
MOZ = (40.732, -15.038)
KILWA = (39.514, -8.975)
MALINDI = (40.117, -3.217)
ANJEDIVA = (74.112, 14.757)
CALICUT = (75.780, 11.246)
COCHIN = (76.244, 9.968)
KANNUR = (75.374, 11.876)
DAKAR = (-17.45, 14.68)

L1 = [LISBON, (-11.5, 34.0), GRAN_CANARIA, (-19.0, 21.0), (-22.0, 15.6), CV_SEA]
L2 = [CV_SEA, (-26.0, 5.0), (-31.0, -5.0), (-36.0, -12.0), PASCOAL]
L3 = [PASCOAL, PSEGURO]
L4 = [PSEGURO, (-33.0, -18.0), (-24.0, -26.0), (-10.0, -33.0)]
L5 = [(-10.0, -33.0), (8.0, -36.5), (20.0, -35.8), (26.0, -35.0), (31.0, -32.0), (35.5, -26.0),
      (36.2, -24.0), (35.8, -21.0)]
L6 = [(35.8, -21.0), (38.0, -18.0), (40.6, -16.9), (41.2, -14.5), (41.5, -10.0), (40.2, -9.0)]
L7 = [(40.2, -9.0), (41.0, -6.0), (40.4, -3.2)]
L8 = [(40.4, -3.2), (50.0, 3.0), (62.0, 9.0), (72.0, 13.5), (73.9, 14.7)]
L9 = [(73.9, 14.7), (74.2, 12.8), (75.6, 11.3)]
L10 = [(75.6, 11.3), (76.0, 10.0)]
L11 = [(76.0, 10.0), (75.4, 11.4), (75.25, 11.88)]
L12 = [(75.25, 11.88), (66.0, 5.0), (55.0, -3.0), (45.0, -10.0), (41.2, -15.0)]
L13 = [(41.2, -15.0), (38.0, -22.0), (35.5, -27.0), (31.0, -32.0), (26.0, -35.0), (20.0, -35.8)]
L14 = [(20.0, -35.8), (8.0, -33.0), (-4.0, -16.0), (-8.0, 0.0), (-18.0, 12.0), (-17.7, 14.6)]
L15 = [(-17.7, 14.6), (-19.0, 22.0), (-14.0, 33.0), (-9.8, 38.5)]
POR = ("Kingdom of Portugal", "Q45670")
KING = ("Manuel I of Portugal", "Q191231")
CAB = ("Pedro Álvares Cabral", "Q174432")


def build() -> dict:
    st = Story()
    st.step("departure", "From the Tagus to the Atlantic", "March 1500",
        """On 9 March 1500, a day after a public Mass and send-off before the king and court, thirteen ships and about 1,500 men, 700 of them soldiers, left Lisbon under the 32-year-old Cabral. Why he was named captain-major, on 15 February, is poorly known: the royal decree cites only his merits and services, and far more experienced navigators, among them Bartolomeu Dias, Diogo Dias and Nicolau Coelho, were attached to aid him in naval matters. The aim was Calicut, to open spice trade that bypassed the Arab, Turkish and Italian middlemen.""",
        date=when(1500, 3, end=(1500, 3)), camera={"center": [-14.0, 30.0], "zoom": 4.2},
        entities=[ent(*POR, role="sent the fleet", show=True), ent(*CAB, role="captain-major"),
                  ent(*KING, role="king who named him")])
    st.state("route", active=True, line=chain(L1[:3]))
    st.state("lisbon", active=True)
    st.put("fleet", start=list(LISBON), at=list(GRAN_CANARIA), move="sail", via=L1[1:2])
    conj(st)

    st.step("cape-verde", "Cape Verde and a lost ship", "22-23 March 1500",
        """The fleet passed Gran Canaria on 14 March and reached the Portuguese-held Cape Verde islands on 22 March. The next day a ship commanded by Vasco de Ataide, with 150 men aboard, vanished without a trace. This was the first of the fleet's losses, and nothing is known of its fate.""",
        date=when(1500, 3, end=(1500, 3)), entities=[ent(*POR, show=True)])
    st.state("route", line=chain(L1))
    st.state("capeverde", active=True)
    st.put("fleet", at=list(CV_SEA), move="sail", via=L1[3:5])
    conj(st)
    st.note((-26.0, 18.0), "Ataide's ship lost, 150 men", "death")

    st.step("landfall", "Land to the west", "April 1500",
        """The fleet crossed the equator on 9 April and sailed westward as far as possible from Africa, using the navigational technique known as the volta do mar. Seaweed on 21 April hinted at land, and on the afternoon of 22 April, in Easter week, ships anchored below a hill Cabral named Monte Pascoal on today's Brazilian coast. Next day Nicolau Coelho went ashore and traded gifts with the people there. Whether the landfall was meant, or a lucky drift, is still argued.""",
        date=when(1500, 4, end=(1500, 4)), camera={"center": [-30.0, -3.0], "zoom": 3.6},
        entities=[ent(*POR, show=True), ent("Nicolau Coelho", "Q1702303", role="went ashore first")])
    st.state("route", line=chain(L1, L2))
    st.state("pascoal", active=True)
    st.put("fleet", at=list(PASCOAL), move="sail", via=L2[1:-1])
    conj(st)

    st.step("porto-seguro", "Mass and cross at Porto Seguro", "24 April - 2 May 1500",
        """Cabral moved 65 kilometres north to a natural harbour he called Porto Seguro. The people he met were Tupiniquim hunter-gatherers and part-time farmers. A Christian Mass was said inland on 26 April, and after a cross some seven metres long was raised on 1 May the land was named Ilha de Vera Cruz. Cabral judged it to lie east of the Tordesillas line and so inside Portugal's share. The next day a supply ship sailed for Portugal with the news, under Gaspar de Lemos or Andre Goncalves, as the sources disagree.""",
        date=when(1500, 4, end=(1500, 5)), camera={"center": [-25.0, 10.0], "zoom": 2.6},
        entities=[ent(*POR, show=True), ent("Treaty of Tordesillas", "Q180897", role="set the demarcation line")])
    st.state("route", line=chain(L1, L2, L3))
    st.state("porto", active=True)
    st.state("pascoal", active=True)
    st.put("fleet", at=list(PSEGURO), move="sail")
    st.put("supply", start=list(PSEGURO), at=list(LISBON), move="sail",
           via=[(-30.0, -5.0), (-26.0, 8.0), (-19.0, 22.0), (-11.5, 34.0)])
    conj(st)

    st.step("storm", "The South Atlantic storm", "May 1500",
        """About 5 May the fleet left South America and turned east for Africa, convinced it had found a whole continent rather than an island. On 23 or 24 May a storm struck and four ships went down, three naus and a caravel commanded by Bartolomeu Dias, the first European to reach the Cape of Good Hope, in 1488. About 380 men died. The place is unknown, with guesses from off the Cape to within sight of Brazil. Diogo Dias's ship was blown off alone, while six regrouped.""",
        date=when(1500, 5, end=(1500, 5)), camera={"center": [-12.0, -26.0], "zoom": 3.4},
        entities=[ent(*POR, show=True), ent("Bartolomeu Dias", "Q130377", role="lost with his caravel")])
    st.hide("supply")
    st.state("route", line=chain(L1, L2, L3, L4))
    st.put("fleet", at=[-10.0, -33.0], move="sail", via=L4[1:-1])
    conj(st)
    st.note((-22.0, -28.0), "Four ships and about 380 men lost", "death")

    st.step("sofala-kilwa", "Round the Cape to Sofala and Kilwa", "mid 1500",
        """The six regrouped ships formed two groups of three, and Cabral's group sailed east past the Cape of Good Hope. Sighting land, it turned north and landed somewhere in the Primeiras and Segundas islands, north of Sofala, and the main fleet spent ten days near Sofala on repairs. It then sailed north to Kilwa Kisiwani, where Cabral tried without success to negotiate a treaty with its king. When the fleet reached Kilwa is uncertain.""",
        date=when(1500, 6, end=(1500, 7)), camera={"center": [32.0, -22.0], "zoom": 3.8},
        entities=[ent(*POR, show=True), ent("Sofala", "Q1361151", role="goal of the Africa leg")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6))
    st.state("sofala", active=True)
    st.state("kilwa", active=True)
    st.put("fleet", at=[40.2, -9.0], move="sail", via=L5[1:] + L6[1:-1])
    conj(st)

    st.step("malindi", "Friendship at Malindi", "August 1500",
        """The fleet reached Malindi on 2 August. Cabral established friendly relations with its king, and they exchanged gifts. In April 1498 Vasco da Gama, met with hostility at Mombasa, had found a friendlier port at Malindi, whose leaders were in conflict with Mombasa's, and had hired a Gujarati pilot there who knew the monsoon winds. Cabral too recruited pilots at Malindi for the last leg to India, and the fleet set sail.""",
        date=when(1500, 8, end=(1500, 8)), camera={"center": [45.0, -2.0], "zoom": 4.4},
        entities=[ent(*POR, show=True), ent("Vasco da Gama", "Q7328", role="opened the route in 1498")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7))
    st.state("malindi", active=True)
    st.put("fleet", at=[40.4, -3.2], move="sail", via=L7[1:-1])
    conj(st)

    st.step("calicut", "Calicut and the Zamorin", "September 1500",
        """After beaching and caulking the ships at the island of Anjediva, the fleet reached Calicut on 13 September 1500. Cabral negotiated with the Zamorin and won permission for a factory and warehouse, and at the Zamorin's request his men took part in military missions. King Manuel's letter, rendered by the ruler's Arab interpreters, sought to exclude Arab traders. The Arab merchants, believing they were about to lose both their trade and their livelihoods, tried to sway the Zamorin against the Portuguese.""",
        date=when(1500, 9, end=(1500, 9)), camera={"center": [70.0, 11.0], "zoom": 4.6},
        entities=[ent(*POR, show=True), ent("Kozhikode", "Q28729", role="the destination")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9))
    st.state("anjediva", active=True)
    st.state("calicut", active=True)
    st.put("fleet", at=[75.6, 11.3], move="sail", via=L8[1:] + L9[1:-1])
    conj(st)

    st.step("massacre", "The factory attack and the reprisal", "December 1500",
        """On 16 or 17 December the Portuguese factory was assaulted by some 300 Arabs and Indians, by other accounts several thousand. More than fifty Portuguese died despite a stand by crossbowmen, and the survivors fled to the ships, some swimming. Cabral waited a day for an apology and got none. He then seized ten Arab merchant ships in the harbour, killing around 600 crew and burning the vessels once the cargo was taken, and bombarded Calicut for a full day.""",
        date=when(1500, 12, end=(1500, 12)), camera={"center": [76.0, 11.0], "zoom": 7.0},
        entities=[ent(*POR, show=True), ent("Kozhikode", "Q28729", role="attacked by the fleet")])
    st.state("calicut", active=True, state="contested")
    st.note((75.8, 11.25), "Factory attacked, 50+ dead", "death")
    st.note((75.5, 11.1), "Ten Arab ships seized and burned", "clash")

    st.step("cochin", "Cochin and Kannur", "24 December 1500 - 16 January 1501",
        """Manuel had told Cabral of a second port to the south. The fleet reached Cochin on 24 December. Nominally a vassal of Calicut and eager to be free of it, Cochin's ruler made an alliance and allowed a factory. The Portuguese were willing to exploit such Indian disunity, a tactic that eventually ensured their hegemony over the region. Rulers of other Indian cities also allied with Cabral. The ships took on spices, called at Kannur for more trade, and set out for home on 16 January 1501.""",
        date=when(1500, 12, end=(1501, 1)), camera={"center": [75.5, 10.8], "zoom": 6.4},
        entities=[ent(*POR, show=True), ent("Kingdom of Cochin", "Q150056", role="allied", show=True),
                  ent("Kannur", "Q4789666", role="last port in India")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11))
    st.state("cochin", active=True)
    st.state("kannur", active=True)
    st.put("fleet", at=[75.25, 11.88], move="sail", via=L10 + L11[1:-1])
    conj(st)

    st.step("mozambique", "Across to Mozambique", "early 1501",
        """The loaded ships crossed back to the African coast. One ran onto a sandbar and began to founder; with no room in the other ships, her cargo was lost and Cabral had her set on fire. At Mozambique Island the fleet readied for the Cape passage. A caravel went to Sofala, Nicolau Coelho's fast caravel sailed ahead to carry the news to the king, and Pedro de Ataide's ship was parted from the rest after leaving Mozambique. Cabral's remaining ships were bound for the Cape.""",
        date=when(1501, 2, end=(1501, 4)), camera={"center": [52.0, -2.0], "zoom": 3.4},
        entities=[ent(*POR, show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12))
    st.state("moz", active=True)
    st.put("fleet", at=[41.2, -15.0], move="sail", via=L12[1:-1])
    conj(st)

    st.step("cape-return", "The Cape and Beseguiche", "22 May - 2 June 1501",
        """With only two ships left, the fleet rounded the Cape of Good Hope on 22 May 1501 and reached Beseguiche, now Dakar, on 2 June. There it found Coelho's caravel and Diogo Dias's nau, missing for more than a year and carrying only seven sick men. A smaller Portuguese fleet was also at anchor, sent after word of the land in the west. Amerigo Vespucci, who sailed with it, told Cabral the new coast was a continent, not an island.""",
        date=when(1501, 5, end=(1501, 6)), camera={"center": [0.0, -8.0], "zoom": 2.9},
        entities=[ent(*POR, show=True), ent("Nicolau Coelho", "Q1702303", role="sent ahead with news of the voyage")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12, L13, L14))
    st.state("beseguiche", active=True)
    st.put("fleet", at=[-17.7, 14.6], move="sail", via=L13[1:] + L14[1:-1])
    conj(st)

    st.step("home", "Home to Lisbon", "June - July 1501",
        """Coelho's caravel reached Portugal on 23 June 1501. Cabral waited at Beseguiche for the missing Ataide ship and the Sofala caravel, both of which came in, then reached Portugal on 21 July with others following over the next days. Of thirteen ships, six were lost, two returned empty and five carried full cargoes. Those cargoes brought up to 800 percent profit, paying for the whole fleet and the losses and leaving a surplus, despite the cost in men.""",
        date=when(1501, 6, end=(1501, 7)), camera={"center": [-14.0, 30.0], "zoom": 3.9},
        entities=[ent(*POR, show=True), ent(*KING, role="received the cargoes"), ent(*CAB, role="returned")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12, L13, L14, L15))
    st.put("fleet", at=list(LISBON), move="sail", via=L15[1:-1])
    conj(st)

    features = [
        city("lisbon", LISBON, "Lisbon", name="Lisbon", kind="port"),
        city("capeverde", CAPE_VERDE, "Cape Verde islands", name="Cape Verde", kind="port"),
        city("pascoal", PASCOAL_T, "Monte Pascoal", kind="site"),
        city("porto", PSEGURO_T, "Porto Seguro", name="Porto Seguro", kind="port"),
        city("sofala", SOFALA, "Sofala", name="Sofala", qid="Q1361151", kind="port"),
        city("kilwa", KILWA, "Kilwa Kisiwani", name="Kilwa Kisiwani", kind="port"),
        city("malindi", MALINDI, "Malindi", name="Malindi", kind="port"),
        city("moz", MOZ, "Mozambique Island", name="Mozambique Island", kind="port"),
        city("anjediva", ANJEDIVA, "Anjediva", name="Anjediva", kind="port"),
        city("calicut", CALICUT, "Calicut", name="Kozhikode", qid="Q28729", kind="port"),
        city("cochin", COCHIN, "Cochin", name="Cochin", kind="port"),
        city("kannur", KANNUR, "Kannur", name="Kannur", qid="Q4789666", kind="port"),
        city("beseguiche", DAKAR, "Beseguiche (Dakar)", name="Dakar", kind="port"),
        march("route", "Cabral's voyage, 1500-1501",
              sea_chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12, L13, L14, L15), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="pedro-alvares-cabral", kind="exploration",
        entity={"name": "Pedro Álvares Cabral", "wikidata": "Q174432"},
        title="Cabral's fleet to Brazil and India, 1500-1501", date_label="1500-1501", year=1500,
        period={"start": {"year": 1500, "month": 3}, "end": {"year": 1501, "month": 7}},
        camera={"center": [10.0, 0.0], "zoom": 1.9},
        intro="""In March 1500 a fleet of thirteen ships left Lisbon for Calicut, to bring back spices and open trade in India that bypassed the Arab, Turkish and Italian merchants who then held the spice trade. Commanded by the 32-year-old nobleman Pedro Alvares Cabral, it sailed so far into the western Atlantic that it made landfall in Brazil in April, claimed it for Portugal, then lost four ships in a South Atlantic storm. The survivors rounded the Cape, stopped near Sofala and at Kilwa and Malindi, and reached India in September. Violence at Calicut in December drove Cabral to Cochin, where he found a better partner and loaded spices for the voyage home, reaching Portugal in July 1501 with only five ships full.""",
        outcome="""Brazil entered Portuguese claims, the fleet returned five ships full of spices with a profit that exceeded all costs, and Cochin's ruler became Portugal's ally and let it open a factory.""",
        uncertainty="""Every sea route is a reconstruction through the named capes and landfalls. The site of the May 1500 storm is unknown, ranging from near the Cape to within sight of Brazil. The arrival at Kilwa Kisiwani is dated 26 May, which cannot follow a storm on 23 or 24 May, the passage round the Cape and ten days of repairs near Sofala; that leg is dated loosely, between the storm and the arrival at Malindi on 2 August. Whether Brazil was reached by design is disputed. The supply ship's captain is given as Gaspar de Lemos or Andre Goncalves, and the Calicut attackers as 300 or several thousand. Anchorages are placed offshore of the town points.""",
        legend=[{"swatch": "#1d4ed8", "label": "Cabral's route (reconstructed)", "style": "line"}],
        sources=[{"title": "Pedro Álvares Cabral - Wikipedia", "url": "https://en.wikipedia.org/wiki/Pedro_%C3%81lvares_Cabral", "kind": "web"}],
        sides=[{"id": "p", "name": "Portugal", "color": "#1d4ed8", "polity": {"name": POR[0], "wikidata": POR[1]}}],
        units=[{"id": "fleet", "side": "p", "kind": "fleet", "label": "Cabral's fleet, 13 ships"},
               {"id": "supply", "side": "p", "kind": "ship", "label": "Supply ship with news"}],
        features=features,
    )
