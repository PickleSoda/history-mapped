"""Henry Morgan's raids on the Spanish Main, 1655-1674 — map story builder (schema 3, campaign).
Sources: Wikipedia 'Henry Morgan' (career, arrest and knighthood sections), read through brief and research.
Anchors: towns and forts from their P625 (Portobelo, Maracaibo, Camaguey, Port Royal, Chagres/San Lorenzo, Panama Viejo,
Santiago de Cuba, Cartagena, Santa Catalina, Ile-a-Vache from OSM/places).
Also read: Treaty of Madrid (1670), Christopher Myngs, Maracaibo, San Carlos de la Barra Fortress, Chagres and Fort San Lorenzo, Panama Viejo.
Reconstructed: every sea route and the Chagres-Panama land route, regions around the raided towns.
Left out: the voyage to London (1672) and back (1675), off the Caribbean frame."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

PORT_ROYAL = (-76.841, 17.9375)
CAMAGUEY = (-77.919, 21.379)
SANTIAGO = (-75.829, 20.021)
TORTUGA = (-72.79, 20.04)
PORTOBELO = (-79.655, 9.554)
ILE_VACHE = (-73.608, 18.083)
CARTAGENA = (-75.544, 10.427)
MARACAIBO = (-71.633, 10.633)
BAR = (-71.608, 10.986)        # San Carlos de la Barra Fortress, P625 Q5757550 / OSM
GIBRALTAR = (-71.134, 9.272)   # Gibraltar, Zulia (OSM place=village)
STA_CAT = (-81.376, 13.388)
CHAGRES = (-80.002, 9.323)
PANAMA = (-79.485, 9.007)
CAMAGUEY_LANDING = (-77.85, 20.75)  # conjectural south coast landing

ENG = ("Kingdom of England", "Q179876")
SPA = ("Spanish Empire", "Q80702")
JAM = ("Colony of Jamaica", "Q2526023")
MORGAN = ("Henry Morgan", "Q215502")

# Port Royal lies on Jamaica's south coast: leave round Morant Point (east) or Negril (west), never across the island.
PR_EAST = [(-76.45, 17.7), (-75.95, 17.85)]  # Morant Point -76.184,17.914 (OSM)
PR_WEST = [(-76.85, 17.75), (-77.3, 17.55), (-78.6, 18.1), (-78.3, 19.6), (-78.0, 20.3)]  # Portland Pt -77.175,17.706; S. Negril Pt -78.369,18.269; last: Gulf of Guacanayabo
# Lake Maracaibo is reached round Punta Gallinas / Punta Espada (Guajira) and down the Gulf of Venezuela.
GULF = [(-70.8, 12.5), (-71.0, 11.5), (-71.45, 11.2)]

L_CUBA = [PORT_ROYAL, *PR_WEST, CAMAGUEY_LANDING]
L_PORTO = [CAMAGUEY_LANDING, *PR_WEST[::-1], PORT_ROYAL, (-78.3, 14.0), (-79.5, 10.2), PORTOBELO]
L_MARA = [PORTOBELO, (-77.5, 13.0), PORT_ROYAL, PR_EAST[0], (-74.5, 17.5), ILE_VACHE, *GULF, BAR, MARACAIBO, (-71.6, 10.2), GIBRALTAR]
L_OUT = [GIBRALTAR, (-71.6, 10.2), MARACAIBO, BAR, *GULF[::-1], PORT_ROYAL]
L_PAN = [PORT_ROYAL, (-79.0, 15.5), STA_CAT, (-80.6, 11.0), CHAGRES]
L_LAND = [CHAGRES, (-79.9, 9.2), (-79.7, 9.1), PANAMA]
L_HOME = [PANAMA, (-79.7, 9.1), CHAGRES, (-78.5, 13.5), PORT_ROYAL]


def build() -> dict:
    st = Story()
    ents = lambda *x: list(x)

    st.step("jamaica", "A new English island", "1655", """England's expedition took Jamaica from Spain in 1655, and the island became a base for raiders against the Spanish colonies. How the young Welshman reached the Caribbean is unknown: he may have sailed with the army Cromwell sent against the Spanish West Indies, bound himself as an apprentice in return for his passage, been carried off and sold as a servant in Barbados, or arrived as a private gentleman soon after the capture. Port Royal would later be the base from which he raided the settlements and shipping of the Spanish Main.""",
            date=when(1655), camera={"center": [-76.0, 17.0], "zoom": 4.6},
            entities=[ent(*JAM, role="English base", show=True), ent(*SPA, role="the raiders' target", show=True),
                      ent("Port Royal", "Q685357", role="privateer haven")])
    st.state("port-royal", active=True)

    st.step("myngs", "Under Myngs", "about 1663", """In the early 1660s Morgan was probably among the privateers of Sir Christopher Myngs, and he is likely to have captained one of Myngs's ships in the raids on Santiago de Cuba and Campeche. Governor Modyford, who took office in 1664, tried briefly to curb privateering, then let it run, since some 1,500 privateers based on the island brought the young colony much revenue. In August 1665 Morgan returned to Port Royal with a rich cargo; in 1666 he married and, on one account, led the local militia.""",
            date=when(1663, end=(1666,)), camera={"center": [-77.0, 18.5], "zoom": 5.0},
            entities=[ent("Christopher Myngs", "Q2036412", role="raid leader"), ent("Thomas Modyford", "Q255874", role="governor of Jamaica"),
                      ent(*JAM, show=True)])
    st.state("santiago", active=True)
    st.state("port-royal", active=True)
    st.put("morgan", start=list(PORT_ROYAL), at=list(SANTIAGO), move="sail", via=PR_EAST)
    conj(st)
    st.note(offset(PORT_ROYAL, east=-380_000, north=-120_000), "Campeche, sacked Feb. 1663, lies far to the west in Yucatán", "event")

    st.step("principe", "Puerto del Principe", "1668", """With relations between England and Spain worsening, Modyford gave Morgan a letter of marque and the rank of admiral. In January 1668 he gathered 10 ships and 500 men, joined by 2 ships and 200 men from Tortuga. Havana proved too well defended, so he turned on Puerto del Principe, now Camaguey, an inland town some 80 km from the coast. It fell, but the booty disappointed the men, and the 200 French privateers, unhappy with the division of the treasure and the killing of a countryman, soon left him for Tortuga.""",
            date=when(1668, 1, end=(1668, 6)), camera={"center": [-77.5, 19.8], "zoom": 5.2},
            entities=[ent(*MORGAN, role="admiral of the privateers"), ent("Camagüey", "Q115329", role="town sacked"),
                      ent("Tortuga", "Q208345", role="source of reinforcements"), ent(*SPA, show=True)])
    st.state("camaguey", active=True, state="captured", by="eng")
    st.state("tortuga", active=True)
    st.state("route", active=True, line=chain(L_CUBA))
    st.put("morgan", at=list(CAMAGUEY_LANDING), move="sail", via=[*PR_EAST[::-1], PORT_ROYAL, *PR_WEST])
    conj(st)

    st.step("portobelo", "Portobelo", "July 1668", """Morgan then went for Porto Bello, third-largest and among the best-defended towns of the Spanish Main. On 11 July he anchored short of the port, moved his men into 23 canoes and landed about three miles away, reaching the first castle before dawn. All three castles and the town fell quickly; the privateers lost 18 dead. A month of occupation ended with a ransom of 100,000 pesos, after Panama's acting president failed to retake the town with 800 men.""",
            date=when(1668, 7, end=(1668, 8)), camera={"center": [-78.5, 13.5], "zoom": 4.6},
            entities=[ent(*MORGAN, role="commander"), ent("Portobelo", "Q797147", role="town taken"), ent(*SPA, show=True)])
    st.state("route", line=chain(L_CUBA, L_PORTO))
    st.state("portobelo", active=True, state="captured", by="eng")
    st.state("sack-porto", active=True, area=hull(PORTOBELO, offset(PORTOBELO, east=15_000, north=10_000), km=18))
    st.put("morgan", at=list(PORTOBELO), move="sail", via=[*PR_WEST[::-1], PORT_ROYAL, (-78.3, 14.0), (-79.5, 10.2)])
    conj(st)

    st.step("oxford", "Disaster at Ile-a-Vache", "October 1668 - January 1669", """He came back to Port Royal with between 70,000 and 100,000 pounds in money and valuables, which Zahedieh reports was more than the agricultural output of Jamaica. In October 1668 he sailed with ten ships and 800 men for Ile-a-Vache, aiming at Cartagena, the richest city of the coast. On 2 January 1669 his captains met aboard the frigate Oxford, which blew up and killed over 200 men. The fleet was now too small for Cartagena, and a French captain proposed Lake Maracaibo instead.""",
            date=when(1668, 10, end=(1669, 1)), camera={"center": [-75.5, 14.0], "zoom": 4.6},
            entities=[ent(*MORGAN, role="admiral"), ent(*ENG, role="Morgan's crown", show=True)])
    st.state("ile-vache", active=True)
    st.state("cartagena", active=True)
    st.put("morgan", at=list(ILE_VACHE), move="sail", via=[PORT_ROYAL, PR_EAST[0], (-74.5, 17.5)])
    conj(st)
    st.note(offset(CARTAGENA, east=-250_000, north=-100_000), "Cartagena target abandoned", "event")

    st.step("maracaibo", "Maracaibo and Gibraltar", "March - April 1669", """Morgan entered the narrow channel into Lake Maracaibo, stormed the undermanned San Carlos de la Barra fort, and found a slow fuse laid to its powder, which he put out. The townspeople of Maracaibo had fled, and he spent three weeks sacking it. He then crossed the lake to Gibraltar, took it from the landward side and stayed five weeks, and there is evidence that residents were tortured to reveal hidden money and valuables. Then he went back to Maracaibo.""",
            date=when(1669, 3, end=(1669, 4)), camera={"center": [-71.6, 10.4], "zoom": 7.0},
            entities=[ent("Maracaibo", "Q171632", role="city sacked"), ent(*SPA, show=True)])
    st.state("route", line=chain(L_CUBA, L_PORTO, L_MARA))
    st.state("maracaibo", active=True, state="captured", by="eng")
    st.state("gibraltar", active=True, state="captured", by="eng")
    st.state("lake-raid", active=True, area=hull(MARACAIBO, GIBRALTAR, BAR, km=25))
    st.put("morgan", at=list(GIBRALTAR), move="sail", via=[*GULF, BAR, MARACAIBO, (-71.6, 10.2)])
    conj(st)

    st.step("breakout", "Fire ship at the lake mouth", "April - May 1669", """Returning, Morgan learned that a Spanish squadron under Don Alonso del Campo y Espinosa, with 126 guns and the refortified fort, blocked the channel. After a week of talks his men voted to fight. A ship seized at Gibraltar was dressed with log dummies and fake gun ports and sent as a fire ship; on 1 May the flagship Magdalen was destroyed, another Spanish ship was lost and the Soledad was captured. The fort still barred the way. Morgan's threat to burn Maracaibo won a ransom from its citizens, but Espinosa would not negotiate; so Morgan faked a landing, and while the Spanish prepared for a night assault from the land, his fleet drifted past the fort on the tide, raising sail only once level with it.""",
            date=when(1669, 4, end=(1669, 5)), camera={"center": [-71.6, 10.8], "zoom": 7.4},
            entities=[ent(*MORGAN, role="leader of the breakout"), ent(*SPA, show=True)])
    st.state("route", line=chain(L_CUBA, L_PORTO, L_MARA, L_OUT))
    st.state("armada", active=True, state="contested", area=hull(BAR, offset(BAR, east=8_000, north=-15_000), km=15))
    st.put("morgan", at=list(GULF[2]), move="sail", via=[MARACAIBO, BAR])
    conj(st)

    st.step("santa-catalina", "The great fleet", "March - December 1670", """In 1669 Spain's Queen Regent, Mariana, ordered attacks on English shipping in the Caribbean, and in March 1670 Spanish privateers struck English trading ships. In response Modyford commissioned Morgan "to do and perform all manner of exploits, which may tend to the preservation and quiet of this island". In July 1670 England and Spain agreed the Treaty of Madrid to settle their disputes in America, but the news did not reach the Caribbean in time to stop him. By December he had over 30 English and French ships, which Zahedieh calls the largest privateer army yet gathered in the Caribbean. His first stroke, that month, was the seizure of the connected islands of Old Providence and Santa Catalina.""",
            date=when(1670, 3, end=(1670, 12)), camera={"center": [-79.0, 14.5], "zoom": 5.0},
            entities=[ent(*MORGAN, role="commander"), ent("Treaty of Madrid", "Q2141140", role="peace not yet known in Jamaica"), ent(*SPA, show=True)])
    st.state("route", line=chain(L_PAN[:3]))
    st.state("sta-cat", active=True, state="captured", by="eng")
    st.put("morgan", at=list(STA_CAT), move="sail", via=[*GULF[1::-1], PORT_ROYAL, (-79.0, 15.5)])
    conj(st)

    st.step("chagres", "Chagres and the river", "December 1670 - January 1671", """From Santa Catalina the fleet reached Chagres, port from which Panama's goods went to Spain. Morgan took the town, occupied Fort San Lorenzo and garrisoned it to guard his retreat. On 9 January he set off up the Chagres River with the rest of his men, partly in canoes and partly on foot through rain forest and swamp. The ambushes the governor of Panama sent against them failed, and after three days, with the river hard to navigate, he landed his men to cross the rest of the isthmus overland.""",
            date=when(1670, 12, end=(1671, 1)), camera={"center": [-79.9, 9.7], "zoom": 7.2},
            entities=[ent("Chagres and Fort San Lorenzo", "Q1034179", role="fort taken"), ent(*MORGAN, role="commander")])
    st.state("route", line=chain(L_PAN))
    st.state("chagres", active=True, state="captured", by="eng")
    st.hide("morgan")
    st.put("land", start=list(CHAGRES), at=[-79.7, 9.1], move="march", via=[(-79.9, 9.2)])
    conj(st)

    st.step("panama", "The battle for Panama", "27-28 January 1671", """The privateers reached Old Panama on 27 January, camped, and attacked next day against about 1,200 infantry and 400 cavalry, mostly inexperienced. A 300-man party slipped down a ravine toward the Spanish flank; the Spanish line chased what looked like a retreat and met disciplined fire, the cavalry charge was shot down, and a stampede of cattle sent against the privateers turned on the defenders. The Spanish lost between 400 and 500 men, against 15 privateers killed. The city then burned until the following day: its governor had sworn to burn it if his troops lost, and had placed barrels of gunpowder among its largely wooden buildings.""",
            date=when(1671, 1, end=(1671, 2)), camera={"center": [-79.5, 9.1], "zoom": 8.6},
            entities=[ent("Panamá Viejo", "Q712335", role="city destroyed by fire"), ent(*SPA, show=True), ent(*MORGAN, role="commander")])
    st.state("route", line=chain(L_PAN, L_LAND))
    st.state("panama", active=True, state="destroyed")
    st.state("panama-burn", active=True, state="burning", area=hull(PANAMA, offset(PANAMA, east=2_500, north=2_000), km=4))
    st.put("land", at=list(PANAMA), move="attack")
    conj(st)

    st.step("return", "Home with the plunder", "February - March 1671", """The privateers spent about three weeks in the ruins. The value of the take is disputed: Talty gives figures from 140,000 to 400,000 pesos, and spread over so large an army it gave each man little, which caused discontent; Exquemelin accused Morgan of keeping the larger part. He reached Port Royal on 12 March to a warm welcome, and in April the Council of Jamaica formally thanked him. News of the peace treaty had by then reached the island.""",
            date=when(1671, 2, end=(1671, 4)), camera={"center": [-78.0, 13.5], "zoom": 4.6},
            entities=[ent(*MORGAN, role="returning victor"), ent(*JAM, show=True)])
    st.state("route", line=chain(L_PAN, L_LAND, L_HOME))
    st.hide("land")
    st.put("morgan", start=list(CHAGRES), at=list(PORT_ROYAL), move="sail", via=[(-78.5, 13.5)])
    conj(st)

    st.step("arrest", "Arrest ordered", "April 1672", """The destruction of Panama so soon after the Treaty of Madrid caused what Morgan's biographer H. R. Allen calls "a crisis in international affairs", and rumours reached London that Spain was considering war. Modyford was arrested and sent to England by his replacement, Sir Thomas Lynch; to appease Spain, Charles II ordered Morgan's arrest too, and he was taken to London in April 1672. He was never charged and seems to have lived freely, giving informal evidence that he had not known of the treaty.""",
            date=when(1672, 4), camera={"center": [-76.8, 17.9], "zoom": 6.0},
            entities=[ent("Charles II of England", "Q122553", role="king"), ent("Thomas Lynch", "Q2425904", role="new governor"), ent(*ENG, show=True)])
    st.hide("morgan")

    st.step("knight", "Knight and deputy governor", "1674", """In January 1674 the king and his advisers decided to replace Governor Lynch with the Earl of Carbery and to send Morgan as deputy. In November 1674 he was made a Knight Bachelor, the first time his Welsh name Harri was officially Anglicised as Henry. Two months later he sailed for Jamaica with Carbery and with Modyford, released from the Tower and made chief justice. Their ship foundered on Ile-a-Vache, where the privateer's old rendezvous now stranded him.""",
            date=when(1674, 1, end=(1674, 11)), camera={"center": [-75.5, 18.3], "zoom": 5.4},
            entities=[ent("John Vaughan, 3rd Earl of Carbery", "Q6261855", role="new governor"), ent(*JAM, show=True)])
    st.state("ile-vache", active=True)
    st.put("morgan", start=list(ILE_VACHE), at=list(PORT_ROYAL), move="sail", via=[(-74.5, 17.6), PR_EAST[0]])
    conj(st)

    features = [
        city("port-royal", PORT_ROYAL, "Port Royal", name="Port Royal", qid="Q685357", kind="port"),
        city("santiago", SANTIAGO, "Santiago de Cuba", name="Santiago de Cuba", kind="port"),
        city("camaguey", CAMAGUEY, "Puerto del Principe", name="Camagüey", qid="Q115329", kind="town"),
        city("tortuga", TORTUGA, "Tortuga", name="Tortuga", qid="Q208345", kind="port"),
        city("portobelo", PORTOBELO, "Porto Bello", name="Portobelo", qid="Q797147", kind="port"),
        city("ile-vache", ILE_VACHE, "Ile-a-Vache", name="Ile-a-Vache", kind="site"),
        city("cartagena", CARTAGENA, "Cartagena", name="Cartagena", kind="port"),
        city("maracaibo", MARACAIBO, "Maracaibo", name="Maracaibo", qid="Q171632", kind="city"),
        city("gibraltar", GIBRALTAR, "Gibraltar", name="Gibraltar, Venezuela", kind="town"),
        city("sta-cat", STA_CAT, "Santa Catalina", name="Santa Catalina", kind="port"),
        city("chagres", CHAGRES, "Chagres / San Lorenzo", name="Chagres and Fort San Lorenzo", qid="Q1034179", kind="site"),
        city("panama", PANAMA, "Old Panama", name="Panamá Viejo", qid="Q712335", kind="city"),
        march("route", "Morgan's raids, 1668-71 (reconstructed)", sea_chain(L_CUBA, L_PORTO, L_MARA, L_OUT), route_kind="campaign"),
        region("sack-porto", "affected", "Portobelo sacked", hull(PORTOBELO, offset(PORTOBELO, east=15_000, north=10_000), km=18), side="eng"),
        region("lake-raid", "extent", "Raid on the lake towns", hull(MARACAIBO, GIBRALTAR, BAR, km=25), side="eng"),
        region("armada", "front", "Spanish squadron at the bar", hull(BAR, offset(BAR, east=8_000, north=-15_000), km=15), side="spa"),
        region("panama-burn", "affected", "Panama burning", hull(PANAMA, offset(PANAMA, east=2_500, north=2_000), km=4), side="spa"),
    ]
    return st.doc(
        schema=3, slug="henry-morgan", kind="campaign",
        entity={"name": "Henry Morgan", "wikidata": "Q215502"},
        title="Henry Morgan's raids on the Spanish Main, 1655-1674", date_label="1655-1674", year=1655,
        period={"start": {"year": 1655}, "end": {"year": 1674, "month": 11}},
        camera={"center": [-76.5, 14.5], "zoom": 4.4},
        intro="""Henry Morgan was a Welsh-born privateer who worked from English Jamaica after its capture in 1655. His early career is poorly documented. From 1668 he led a run of attacks on Spanish towns: Puerto del Principe in Cuba, Portobelo, Maracaibo and Gibraltar on Lake Maracaibo, and finally Panama in 1671, reached by a river and jungle march from the Caribbean. His letter of marque allowed attacks on Spanish ships at sea, not on land, and the raids on Portobelo and Maracaibo went beyond his commission; yet in Britain he was widely seen as a national hero. News of the Treaty of Madrid, agreed between England and Spain in July 1670, did not reach the Caribbean in time to stop the attack on Panama; the crisis that followed led to his arrest, but he was later knighted and returned to Jamaica as deputy governor.""",
        outcome="With his prize money and plunder Morgan bought three large sugar plantations in Jamaica. Arrested in 1672 to appease Spain but never charged, he was knighted in November 1674 and returned to Jamaica as lieutenant governor.",
        uncertainty="Morgan's origins and how he reached the Caribbean are unclear. Accounts place his service under Myngs in the late 1650s or the early 1660s, and the Santiago de Cuba raid in 1663 or in 1662 (Campeche fell in February 1663). For 1666, H. R. Allen makes Morgan second-in-command to Edward Mansvelt, while Jan Rogoziński and Stephan Talty have him overseeing the Port Royal militia. Exquemelin's atrocity claims at Portobelo are disputed; there is evidence of torture at Gibraltar, but Stephen Snelders notes that Spanish reports mention none at Portobelo or Gibraltar, while reliable reports place it at Panama. In one account of the 1 May 1669 fight the fire ship set the flagship Magdalen ablaze, the Soledad was taken and a third ship sunk; in another the fire ship burned the San Luis, the Magdalena was destroyed and the Soledad surrendered. Spanish losses at Panama are given as 400 to 500 men; Morgan's report gave 400 casualties, and the attack is also said to have cost thousands of lives. In one account the captain of artillery fired the gunpowder the governor had placed in Panama; in another either Morgan's men or the Captain General started the fire, though the contemporary words of the viceroy and of Morgan point to the inhabitants. Talty puts the Panama takings at 140,000 to 400,000 pesos. All sea routes, the Cuban landing, the Chagres-Panama march line and the regions around the sacked towns are reconstructed.",
        legend=[{"swatch": "#1d4ed8", "label": "Raiding route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Sacked area", "style": "fill"}],
        sources=[{"title": "Henry Morgan — Wikipedia", "url": "https://en.wikipedia.org/wiki/Henry_Morgan", "kind": "web"},
                 {"title": "Treaty of Madrid (1670) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Treaty_of_Madrid_(1670)", "kind": "web"},
                 {"title": "Christopher Myngs — Wikipedia", "url": "https://en.wikipedia.org/wiki/Christopher_Myngs", "kind": "web"},
                 {"title": "Maracaibo — Wikipedia", "url": "https://en.wikipedia.org/wiki/Maracaibo", "kind": "web"},
                 {"title": "Chagres and Fort San Lorenzo — Wikipedia", "url": "https://en.wikipedia.org/wiki/Chagres_and_Fort_San_Lorenzo", "kind": "web"},
                 {"title": "Panamá Viejo — Wikipedia", "url": "https://en.wikipedia.org/wiki/Panamá_Viejo", "kind": "web"}],
        sides=[{"id": "eng", "name": "English privateers", "color": "#1d4ed8", "polity": {"name": ENG[0], "wikidata": ENG[1]}},
               {"id": "spa", "name": "Spain", "color": "#b91c1c", "polity": {"name": SPA[0], "wikidata": SPA[1]}}],
        units=[{"id": "morgan", "side": "eng", "kind": "fleet", "label": "Morgan's fleet"},
               {"id": "land", "side": "eng", "kind": "army", "label": "Privateer column"}],
        features=features,
    )
