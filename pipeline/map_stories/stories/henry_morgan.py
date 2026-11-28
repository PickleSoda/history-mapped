"""Henry Morgan's raids on the Spanish Main, 1655-1674 — map story builder (schema 3, campaign).
Sources: Wikipedia 'Henry Morgan' (career, arrest and knighthood sections), read through brief and research.
Anchors: towns and forts from their P625 (Portobelo, Maracaibo, Camaguey, Port Royal, Chagres/San Lorenzo, Panama Viejo,
Santiago de Cuba, Cartagena, Santa Catalina, Ile-a-Vache from OSM/places).
Reconstructed: every sea route and the Chagres-Panama land route, the Gibraltar shore point, regions around the raided towns.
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
BAR = (-71.55, 11.0)           # lake entrance, approximate (fort not found in places)
GIBRALTAR = (-71.12, 9.2)      # conjectural: SE shore of the lake
STA_CAT = (-81.376, 13.388)
CHAGRES = (-80.002, 9.323)
PANAMA = (-79.485, 9.007)
CAMAGUEY_LANDING = (-77.85, 20.75)  # conjectural south coast landing

ENG = ("Kingdom of England", "Q179876")
SPA = ("Spanish Empire", "Q80702")
JAM = ("Colony of Jamaica", "Q2526023")
MORGAN = ("Henry Morgan", "Q215502")

L_CUBA = [PORT_ROYAL, (-77.3, 19.2), CAMAGUEY_LANDING]
L_PORTO = [CAMAGUEY_LANDING, (-77.8, 19.0), PORT_ROYAL, (-78.3, 14.0), (-79.5, 10.2), PORTOBELO]
L_MARA = [PORTOBELO, (-77.5, 13.0), PORT_ROYAL, (-74.5, 17.5), ILE_VACHE, (-72.5, 13.0), BAR, MARACAIBO, (-71.6, 10.2), GIBRALTAR]
L_OUT = [GIBRALTAR, (-71.6, 10.2), MARACAIBO, BAR, (-72.5, 13.5), PORT_ROYAL]
L_PAN = [PORT_ROYAL, (-79.0, 15.5), STA_CAT, (-80.6, 11.0), CHAGRES]
L_LAND = [CHAGRES, (-79.9, 9.2), (-79.7, 9.1), PANAMA]
L_HOME = [PANAMA, (-79.7, 9.1), CHAGRES, (-78.5, 13.5), PORT_ROYAL]


def build() -> dict:
    st = Story()
    ents = lambda *x: list(x)

    st.step("jamaica", "A new English island", "1655", """England's expedition took Jamaica from Spain in 1655, and the island became a base for raiders against the Spanish colonies. Where the young Morgan came from is unknown: he may have sailed with the Cromwellian army, gone as a servant, or arrived as a private gentleman soon afterwards. The sources do not decide it, so the map only shows the base he would later work from, Port Royal, and the Spanish possessions that lay all around it.""",
            date=when(1655), camera={"center": [-76.0, 17.0], "zoom": 4.6},
            entities=[ent(*JAM, role="English base", show=True), ent(*SPA, role="the raiders' target", show=True),
                      ent("Port Royal", "Q685357", role="privateer haven")])
    st.state("port-royal", active=True)

    st.step("myngs", "Under Myngs", "about 1663", """In the early 1660s Morgan was probably among the privateers of Sir Christopher Myngs, and he may have captained one of the ships that struck Santiago de Cuba and Campeche in 1663. Governor Modyford, who took office in 1664, tried briefly to curb privateering, then let it run, since some 1,500 raiders brought the young colony its revenue. In August 1665 Morgan returned to Port Royal with a rich cargo; in 1666 he married and, on one account, led the local militia.""",
            date=when(1663, end=(1666,)), camera={"center": [-77.0, 18.5], "zoom": 5.0},
            entities=[ent("Christopher Myngs", "Q2036412", role="raid leader"), ent("Thomas Modyford", "Q255874", role="governor of Jamaica"),
                      ent(*JAM, show=True)])
    st.state("santiago", active=True)
    st.state("port-royal", active=True)
    st.put("morgan", start=list(PORT_ROYAL), at=list(SANTIAGO), move="sail", via=[(-76.5, 18.9)])
    conj(st)
    st.note(offset(PORT_ROYAL, east=-380_000, north=-120_000), "Campeche 1663 lies off this frame", "event")

    st.step("principe", "Puerto del Principe", "1668", """With relations between England and Spain worsening, Modyford gave Morgan a letter of marque and the rank of admiral. In January 1668 he gathered 10 ships and 500 men, joined by 2 ships and 200 men from Tortuga. Havana proved too well defended, so he turned on Puerto del Principe, now Camaguey, an inland town some 80 km from the coast. It fell, but the booty disappointed the men, and the French share left him soon afterwards.""",
            date=when(1668, 1, end=(1668, 6)), camera={"center": [-77.5, 19.8], "zoom": 5.2},
            entities=[ent(*MORGAN, role="admiral of the privateers"), ent("Camagüey", "Q115329", role="town sacked"),
                      ent("Tortuga", "Q208345", role="source of reinforcements"), ent(*SPA, show=True)])
    st.state("camaguey", active=True, state="captured", by="eng")
    st.state("tortuga", active=True)
    st.state("route", active=True, line=chain(L_CUBA))
    st.put("morgan", at=list(CAMAGUEY_LANDING), move="sail", via=[PORT_ROYAL, (-77.3, 19.2)])
    conj(st)

    st.step("portobelo", "Portobelo", "July 1668", """Morgan then went for Porto Bello, third-largest and among the best-defended towns of the Spanish Main. On 11 July he anchored short of the port, moved his men into 23 canoes and landed about three miles away, reaching the first castle before dawn. All three castles and the town fell quickly; the privateers lost 18 dead. A month of occupation ended with a ransom of 100,000 pesos, after Panama's acting president failed to retake the town with 800 men.""",
            date=when(1668, 7, end=(1668, 8)), camera={"center": [-78.5, 13.5], "zoom": 4.6},
            entities=[ent(*MORGAN, role="commander"), ent("Portobelo", "Q797147", role="town taken"), ent(*SPA, show=True)])
    st.state("route", line=chain(L_CUBA, L_PORTO))
    st.state("portobelo", active=True, state="captured", by="eng")
    st.state("sack-porto", active=True, area=hull(PORTOBELO, offset(PORTOBELO, east=15_000, north=10_000), km=18))
    st.put("morgan", at=list(PORTOBELO), move="sail", via=[PORT_ROYAL, (-78.3, 14.0), (-79.5, 10.2)])
    conj(st)

    st.step("oxford", "Disaster at Ile-a-Vache", "October 1668 - January 1669", """Back at Port Royal he took on loot worth between 70,000 and 100,000 pounds, more than Jamaica's yearly farm output. In October 1668 he sailed with ten ships and 800 men for Ile-a-Vache, aiming at Cartagena, the richest city of the coast. On 2 January 1669 his captains met aboard the frigate Oxford, which blew up and killed over 200 men. The fleet was now too small for Cartagena, and a French captain proposed Lake Maracaibo instead.""",
            date=when(1668, 10, end=(1669, 1)), camera={"center": [-75.5, 14.0], "zoom": 4.6},
            entities=[ent(*MORGAN, role="admiral"), ent(*ENG, role="Morgan's crown", show=True)])
    st.state("ile-vache", active=True)
    st.state("cartagena", active=True)
    st.put("morgan", at=list(ILE_VACHE), move="sail", via=[PORT_ROYAL, (-74.5, 17.5)])
    conj(st)
    st.note(offset(CARTAGENA, east=-250_000, north=-100_000), "Cartagena target abandoned", "event")

    st.step("maracaibo", "Maracaibo and Gibraltar", "March - April 1669", """Morgan entered the narrow channel into Lake Maracaibo, stormed the undermanned San Carlos de la Barra fort, and found a slow fuse laid to its powder, which he put out. The townspeople of Maracaibo had fled, and he spent three weeks sacking it. He then crossed the lake to Gibraltar, took it from the landward side and stayed five weeks, with torture used on residents to uncover hidden valuables. Then he went back to Maracaibo.""",
            date=when(1669, 3, end=(1669, 4)), camera={"center": [-71.6, 10.4], "zoom": 7.0},
            entities=[ent("Maracaibo", "Q171632", role="city sacked"), ent("Venezuela", "Q717", role="modern country"), ent(*SPA, show=True)])
    st.state("route", line=chain(L_CUBA, L_PORTO, L_MARA))
    st.state("maracaibo", active=True, state="captured", by="eng")
    st.state("gibraltar", active=True, state="captured", by="eng")
    st.state("lake-raid", active=True, area=hull(MARACAIBO, GIBRALTAR, BAR, km=25))
    st.put("morgan", at=list(GIBRALTAR), move="sail", via=[(-72.5, 13.0), BAR, MARACAIBO, (-71.6, 10.2)])
    conj(st)

    st.step("breakout", "Fire ship at the lake mouth", "April - May 1669", """Returning, Morgan learned that a Spanish squadron under Don Alonso del Campo y Espinosa, with 126 guns and the refortified fort, blocked the channel. After a week of talks his men voted to fight. A captured ship was dressed with log dummies and fake gun ports and sent as a fire ship; on 1 May it set the flagship Magdalen alight, one more ship was taken and another sunk. He then bargained his way past the fort by threatening to burn Maracaibo.""",
            date=when(1669, 4, end=(1669, 5)), camera={"center": [-71.6, 10.8], "zoom": 7.4},
            entities=[ent(*MORGAN, role="leader of the breakout"), ent(*SPA, show=True)])
    st.state("route", line=chain(L_CUBA, L_PORTO, L_MARA, L_OUT))
    st.state("armada", active=True, state="contested", area=hull(BAR, offset(BAR, east=8_000, north=-15_000), km=15))
    st.put("morgan", at=[-71.75, 11.25], move="sail", via=[MARACAIBO, BAR])
    conj(st)

    st.step("santa-catalina", "The great fleet", "March - December 1670", """The Treaty of Madrid in 1670 was meant to end Caribbean hostilities, but Spanish privateers had struck English shipping in March and Modyford now commissioned Morgan to take any exploits needed for the island's safety. By December he had over 30 English and French ships, the largest privateer force then seen in the Caribbean. His first stroke was the seizure of Old Providence and Santa Catalina, a stepping stone toward the isthmus.""",
            date=when(1670, 3, end=(1670, 12)), camera={"center": [-79.0, 14.5], "zoom": 5.0},
            entities=[ent(*MORGAN, role="commander"), ent("Treaty of Madrid", "Q2141140", role="peace not yet known in Jamaica"), ent(*SPA, show=True)])
    st.state("route", line=chain(L_PAN[:3]))
    st.state("sta-cat", active=True, state="captured", by="eng")
    st.put("morgan", at=list(STA_CAT), move="sail", via=[(-72.5, 13.5), PORT_ROYAL, (-79.0, 15.5)])
    conj(st)

    st.step("chagres", "Chagres and the river", "January 1671", """From Santa Catalina the fleet reached Chagres, port from which Panama's goods went to Spain. Morgan took the town, occupied Fort San Lorenzo and garrisoned it to guard his retreat. On 9 January he set off up the Chagres River with the rest of his men, partly in canoes and partly on foot through rain forest and swamp. Spanish troops sent to ambush them were beaten off, and after three days of river travel he left the water to cross overland.""",
            date=when(1671, 1, end=(1671, 1)), camera={"center": [-79.9, 9.7], "zoom": 7.2},
            entities=[ent("Chagres and Fort San Lorenzo", "Q1034179", role="fort taken"), ent(*MORGAN, role="commander")])
    st.state("route", line=chain(L_PAN))
    st.state("chagres", active=True, state="captured", by="eng")
    st.hide("morgan")
    st.put("land", start=list(CHAGRES), at=[-79.7, 9.1], move="march", via=[(-79.9, 9.2)])
    conj(st)

    st.step("panama", "The battle for Panama", "27-28 January 1671", """The privateers reached Old Panama on 27 January, camped, and attacked next day against about 1,200 infantry and 400 cavalry, mostly inexperienced. A 300-man party slipped down a ravine toward the Spanish flank; the Spanish line chased what looked like a retreat and met disciplined fire, the cavalry charge was shot down, and a stampede of cattle sent against the privateers turned on the defenders. Between 400 and 500 Spaniards died against 15 privateers. The city's governor then had its gunpowder fired and the wooden town burned.""",
            date=when(1671, 1, end=(1671, 2)), camera={"center": [-79.5, 9.1], "zoom": 8.6},
            entities=[ent("Panamá Viejo", "Q712335", role="city destroyed by fire"), ent(*SPA, show=True), ent(*MORGAN, role="commander")])
    st.state("route", line=chain(L_PAN, L_LAND))
    st.state("panama", active=True, state="destroyed")
    st.state("panama-burn", active=True, state="burning", area=hull(PANAMA, offset(PANAMA, east=2_500, north=2_000), km=4))
    st.put("land", at=list(PANAMA), move="attack")
    conj(st)

    st.step("return", "Home with the plunder", "February - March 1671", """The privateers spent about three weeks in the ruins. The value of the take is disputed, from 140,000 to 400,000 pesos by one historian's range, and spread over so large an army it gave each man little; Exquemelin accused Morgan of keeping the larger part. He reached Port Royal on 12 March to a warm welcome, and in April the Council of Jamaica formally thanked him. News of the peace treaty had by then reached the island.""",
            date=when(1671, 2, end=(1671, 4)), camera={"center": [-78.0, 13.5], "zoom": 4.6},
            entities=[ent(*MORGAN, role="returning victor"), ent(*JAM, show=True)])
    st.state("route", line=chain(L_PAN, L_LAND, L_HOME))
    st.hide("land")
    st.put("morgan", start=list(CHAGRES), at=list(PORT_ROYAL), move="sail", via=[(-78.5, 13.5)])
    conj(st)

    st.step("arrest", "Arrest ordered", "April 1672", """The destruction of Panama so soon after the Treaty of Madrid caused an international crisis, and rumours reached London that Spain might declare war. Governor Modyford was arrested and sent home; Charles II ordered Morgan's arrest too, and he was taken to London in April 1672. He was never charged and seems to have lived freely, giving informal evidence that he had not known of the treaty. This voyage lies outside the map frame, so no leg is drawn.""",
            date=when(1672, 4), camera={"center": [-76.8, 17.9], "zoom": 6.0},
            entities=[ent("Charles II of England", "Q122553", role="king"), ent("Thomas Lynch", "Q2425904", role="new governor"), ent(*ENG, show=True)])
    st.hide("morgan")

    st.step("knight", "Knight and deputy governor", "1674", """By January 1674 the king and his advisers decided to replace Governor Lynch with the Earl of Carbery and to send Morgan as deputy. In November 1674 he was made a Knight Bachelor, the first time his Welsh name Harri was written as Henry. Two months later he sailed for Jamaica with Carbery and with Modyford, released from the Tower and made chief justice. Their ship foundered on Ile-a-Vache, where the privateer's old rendezvous now stranded him.""",
            date=when(1674, 1, end=(1674, 11)), camera={"center": [-75.5, 18.3], "zoom": 5.4},
            entities=[ent("John Vaughan, 3rd Earl of Carbery", "Q6261855", role="new governor"), ent(*JAM, show=True)])
    st.state("ile-vache", active=True)
    st.put("morgan", start=list(ILE_VACHE), at=list(PORT_ROYAL), move="sail", via=[(-74.5, 17.8)])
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
        intro="""Henry Morgan was a Welsh-born privateer who worked from English Jamaica after its capture in 1655. His early career is poorly documented. From 1668 he led a run of attacks on Spanish towns: Puerto del Principe in Cuba, Portobelo, Maracaibo and Gibraltar on Lake Maracaibo, and finally Panama in 1671, reached by a river and jungle march from the Caribbean. Each one went beyond the letter of marque he held, yet in London he was treated as a hero. The Treaty of Madrid, signed while he was at sea in 1670, turned his greatest success into a diplomatic embarrassment, and ended with his arrest, his knighthood and his return to Jamaica as deputy governor.""",
        outcome="Morgan grew wealthy, was knighted in 1674 and sailed back to Jamaica as deputy governor; his Panama raid helped end the Spanish-English privateering era in the region.",
        uncertainty="Morgan's origins and his role before 1668 are unclear; sources differ on 1666 (second to Mansvelt or militia leader). All sea routes, the Chagres-Panama march line, the Gibraltar position, the lake mouth and the regions around the sacked towns are reconstructed; the fort San Carlos de la Barra point is approximate. Exquemelin's atrocity claims at Portobelo are disputed, and the Panama treasure value varies by source. The 1672 voyage to London is not drawn.",
        legend=[{"swatch": "#1d4ed8", "label": "Raiding route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Sacked area", "style": "fill"}],
        sources=[{"title": "Henry Morgan — Wikipedia", "url": "https://en.wikipedia.org/wiki/Henry_Morgan", "kind": "web"}],
        sides=[{"id": "eng", "name": "English privateers", "color": "#1d4ed8", "polity": {"name": ENG[0], "wikidata": ENG[1]}},
               {"id": "spa", "name": "Spain", "color": "#b91c1c", "polity": {"name": SPA[0], "wikidata": SPA[1]}}],
        units=[{"id": "morgan", "side": "eng", "kind": "fleet", "label": "Morgan's fleet"},
               {"id": "land", "side": "eng", "kind": "army", "label": "Privateer column"}],
        features=features,
    )
