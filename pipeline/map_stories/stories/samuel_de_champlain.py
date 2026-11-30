"""Samuel de Champlain, 1603-1635 — map story builder (schema 3, exploration).
Sources: the Wikipedia article on Samuel de Champlain, read through `brief` and `research`.
Anchors: towns and islands from their OSM/Wikidata points (Honfleur, Tadoussac, Quebec, Saint Croix Island, the Port-Royal habitation site,
Chatham, Ticonderoga, Allumettes Island, Cobden, Trois-Rivieres, Gaspe, Cap Tourmente, London).
Reconstructed: every Atlantic crossing (the departure ports are not all named), the canoe routes on the Richelieu, Ottawa,
French River and Trent country, the 1615 march round the east end of Lake Ontario, the site of Cahiague and of the 1615 assault, and the 'explored reach' hulls."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

HONFLEUR = (0.234, 49.420)
TADOUSSAC = (-69.717, 48.143)
QUEBEC = (-71.224, 46.816)
STCROIX = (-67.134, 45.128)
PORTROYAL = (-65.609, 44.711)  # the 1605-13 habitation, north bank of the Annapolis Basin (Port-Royal National Historic Site, Q3125393)
CHATHAM = (-69.960, 41.682)
TICONDEROGA = (-73.423, 43.849)
ALLUMETTES = (-77.036, 45.861)
COBDEN = (-76.879, 45.628)
TROIS = (-72.543, 46.343)
GASPE = (-64.484, 48.832)
TOURMENTE = (-70.755, 47.098)
LONDON = (-0.128, 51.507)
LACHINE = (-73.594, 45.422)
OTTAWA = (-75.695, 45.425)
NIPISSING = (-79.650, 46.243)
CAHIAGUE = (-79.35, 44.60)   # conjectural: a Wendat town near Lake Simcoe
ONEIDA_FORT = (-75.80, 43.00)  # conjectural: traditional Nichols Pond site

OUT_OF_SEINE = [HONFLEUR, (-0.6, 49.55), (-1.2, 49.82), (-2.1, 49.9), (-3.5, 49.7), (-14.0, 48.5)]  # north of the Cotentin
CHANNEL = OUT_OF_SEINE + [(-35.0, 47.5)]
# south of Cape Race, the Burin peninsula and St-Pierre, then through the Cabot Strait and north of the Gaspe peninsula
TO_GULF = [(-52.0, 46.3), (-53.1, 46.35), (-55.7, 46.5), (-56.6, 46.45), (-59.4, 47.3), (-63.0, 48.5), (-64.0, 49.15), (-65.5, 49.42)]
SEG_1603 = CHANNEL + TO_GULF + [(-67.8, 49.2), TADOUSSAC]
SEG_ACADIA = OUT_OF_SEINE + [(-35.0, 46.5), (-55.0, 44.3), (-62.0, 43.0), (-65.8, 43.2), (-66.7, 44.2), (-66.6, 45.0), STCROIX]
BASIN = [(-65.68, 44.69), (-65.759, 44.677)]  # the Annapolis Basin out through Digby Gut (Q5275575 P625)
SEG_PR = [STCROIX, (-66.4, 44.9), (-66.0, 44.75)] + list(reversed(BASIN)) + [PORTROYAL]
SEG_COAST = [PORTROYAL] + BASIN + [(-66.0, 44.6), (-66.45, 44.3), (-67.5, 43.8), (-68.8, 42.8), (-69.6, 42.0), (-69.85, 41.68)]
SEG_QUEBEC = CHANNEL + TO_GULF + [(-67.8, 49.2), TADOUSSAC, (-70.3, 47.6), QUEBEC]
# the St Lawrence from Quebec past Trois-Rivieres, Lake Saint-Pierre and Sorel to the Lachine Rapids
UPRIVER = [QUEBEC, (-71.5, 46.71), (-72.0, 46.62), (-72.25, 46.46), (-72.54, 46.33), (-72.85, 46.2), (-73.12, 46.05),
           (-73.27, 45.86), (-73.47, 45.66), (-73.55, 45.5), LACHINE]
OTT_LOWER = [(-74.0, 45.47), (-74.5, 45.57), (-74.95, 45.63), (-75.3, 45.58), OTTAWA]  # Lake of Two Mountains to Ottawa
OTT_UPPER = [(-76.0, 45.4), (-76.35, 45.47), (-76.68, 45.6)]  # Lac Deschenes and Chats Lake
TO_HURON = [(-77.5, 46.1), (-78.7, 46.31), NIPISSING, (-80.2, 46.15), (-80.85, 45.95), (-80.3, 45.4), (-79.8, 44.9)]
SEG_RICH = UPRIVER[:7] + [(-73.15, 45.8), (-73.22, 45.55), (-73.28, 45.42), (-73.3, 45.2), (-73.35, 44.4), TICONDEROGA]
SEG_OTT = UPRIVER + OTT_LOWER + OTT_UPPER + [COBDEN, ALLUMETTES]
SEG_HURON = UPRIVER + OTT_LOWER + OTT_UPPER + [(-76.95, 45.75), ALLUMETTES] + TO_HURON + [CAHIAGUE]
# 1615: by canoe through Peterborough and down the Trent to the Bay of Quinte, the canoes hidden at its eastern end;
# then on foot round the head of Lake Ontario and along the Oneida River (cached P625 -76.28, 43.20) to the village (conjectural)
WAR_CANOE = [CAHIAGUE, (-78.9, 44.5), (-78.317, 44.30), (-78.1, 44.2), (-77.8, 44.3), (-77.58, 44.11), (-77.38, 44.14), (-77.05, 44.17),
             (-77.05, 44.06), (-76.85, 44.12)]
WAR_LAND = [(-76.48, 44.24), (-76.33, 44.13), (-76.0, 43.9), (-76.05, 43.55), (-76.28, 43.20), (-76.13, 43.23), (-75.98, 43.13), ONEIDA_FORT]
SEG_WAR = WAR_CANOE + WAR_LAND
SEG_BACK = (list(reversed(SEG_WAR)) + list(reversed(TO_HURON)) + [ALLUMETTES, (-76.95, 45.75)]
            + list(reversed(OTT_UPPER)) + list(reversed(OTT_LOWER)) + list(reversed(UPRIVER)))
# the 1629 passage to England: round Gaspe and Newfoundland, up the Channel, through the Strait of Dover and up the Thames
SEG_EXILE = ([QUEBEC, (-70.3, 47.6), TADOUSSAC, (-67.8, 49.2)] + list(reversed(TO_GULF)) + [(-35.0, 47.5), (-14.0, 48.5), (-3.5, 49.85),
             (-1.5, 50.4), (0.9, 50.72), (1.55, 51.05), (1.65, 51.4), (0.9, 51.5), (0.4, 51.46), LONDON])
SEG_RETURN = SEG_QUEBEC  # the 1633 departure port is not recorded; Honfleur stands in, as for the other crossings

FR = ("Kingdom of France", "Q70972")
NF = ("New France", "Q170604")
ACADIA = ("Acadia", "Q2822228")


def build() -> dict:
    st = Story()
    A2 = SEG_ACADIA + SEG_PR[1:] + SEG_COAST[1:]

    st.step("tadoussac-1603", "First look at the St Lawrence", "1603", """In 1603 Champlain, a geographer at Henry IV's court, joined a fur-trading voyage led by the navigator François Gravé Du Pont. The Bonne-Renommée reached Tadoussac, where the Saguenay meets the St Lawrence. Champlain wanted to see what Jacques Cartier had seen sixty years earlier, and perhaps to go farther. At Tadoussac he met the Montagnais chief Begourat and some Algonquin friends, and good relations were struck. He drew a map of the river, reached France again on 20 September and published an account of the trip.""",
            date=when(1603, 3, end=(1603, 9)), camera={"center": [-38.0, 47.5], "zoom": 2.7},
            entities=[ent(*FR, role="sponsoring crown", show=True), ent("François Gravé Du Pont", "Q3084772", role="expedition leader")])
    st.state("r1603", active=True, line=chain(SEG_1603))
    st.state("honfleur", active=True)
    st.state("tadoussac", active=True)
    st.put("champ", start=list(HONFLEUR), at=list(TADOUSSAC), move="sail", via=SEG_1603[1:-1])
    conj(st)

    st.step("acadia", "Acadia and the New England coast", "1604 to 1607", """In 1604 Champlain sailed with Pierre Dugua de Mons, who held the fur monopoly and wanted a winter base. After exploring the Bay of Fundy he chose Saint Croix Island, but the winter was harsh and the settlement moved across the bay to Port Royal. Until 1607 Champlain used it as his base while he explored the Atlantic coast. In 1605 and 1606 he went as far south as Cape Cod, looking for a site for a permanent colony; skirmishes with the Nauset ended his plan to settle near present Chatham, which he named Mallebar. The monopoly was withdrawn in July 1607 and Port Royal was abandoned.""",
            date=when(1604, 5, end=(1607, 9)), camera={"center": [-62.0, 45.0], "zoom": 3.4},
            entities=[ent(*ACADIA, role="region explored", show=True), ent("Port-Royal", "Q3398298", role="winter base")])
    st.state("r1603", active=False)
    st.state("r1604", active=True, line=chain(A2))
    st.state("stcroix", active=True, state="founded")
    st.state("portroyal", active=True, state="founded")
    st.state("chatham", active=True)
    st.state("reach", active=True, area=hull(STCROIX, PORTROYAL, CHATHAM, (-66.0, 43.6), km=40))
    st.hide("champ")
    st.put("champ", start=list(HONFLEUR), at=[-69.85, 41.68], move="sail", via=A2[1:-1])
    conj(st)

    st.step("quebec-1608", "Founding Quebec", "June to July 1608", """In spring 1608 Dugua fitted out ships at his own expense, among them the Don-de-Dieu under Champlain and the Lévrier under Du Pont, and sent them from Honfleur with workmen to found a colony and fur-trading centre on the St Lawrence. The men reached Tadoussac in June, left the ships because of the Saguenay's current and went upriver in small boats. Champlain arrived at the point of Quebec on 3 July, found no better site and had the nut trees felled to build lodgings. Soon after, a plot by Jean du Val to kill him and hand the place to Basques or Spaniards was exposed; Du Val was hanged and three others were sent back to France.""",
            date=when(1608, 6, end=(1608, 7)), camera={"center": [-40.0, 47.5], "zoom": 2.7},
            entities=[ent("Quebec City", "Q2145", role="founded"), ent(*NF, role="colony begun", show=True), ent("François Gravé Du Pont", "Q3084772", role="captain of the Lévrier")])
    st.state("r1604", active=False)
    st.state("r1608", active=True, line=chain(SEG_QUEBEC))
    st.state("quebec", active=True, state="founded")
    st.state("reach", area=hull(STCROIX, PORTROYAL, CHATHAM, TADOUSSAC, QUEBEC, km=40))
    st.hide("champ")
    st.put("champ", start=list(HONFLEUR), at=list(QUEBEC), move="sail", via=SEG_QUEBEC[1:-1])
    conj(st)

    st.step("lake-champlain", "Lake Champlain and the first fight", "Summer 1609", """In summer 1609 Champlain allied with the Wendat, Algonquin, Montagnais and Etchemin, who wanted help against the Haudenosaunee to the south. He set out with nine French soldiers and 300 native allies up the Richelieu River and became the first European to map Lake Champlain. Many men turned back before any enemy was met, leaving Champlain with two Frenchmen and 60 natives. On 29 July, near Ticonderoga or Crown Point, they met a Haudenosaunee party. In the fight the next day two hundred and fifty Haudenosaunee advanced on them; by Champlain's own account he killed two of their three chiefs with a single arquebus shot, one of his men killed the third, and the Haudenosaunee fled.""",
            date=when(1609, 6, end=(1609, 7)), camera={"center": [-73.0, 45.2], "zoom": 5.4},
            entities=[ent("Algonquin", "Q135863", role="ally"), ent("Wendat", "Q138544527", role="ally"), ent(*NF, role="base colony", show=True)])
    st.state("r1608", active=False)
    st.state("r1609", active=True, line=chain(SEG_RICH))
    st.state("ticonderoga", active=True, state="contested")
    st.put("champ", at=list(TICONDEROGA), move="explore", via=SEG_RICH[1:-1])
    conj(st)

    st.step("ottawa-1613", "Up the Ottawa River", "May to August 1613", """Back in New France on 29 March 1613, Champlain had his new royal commission proclaimed, then left on 27 May to reach the Huron country and look for the northern sea he had heard of, probably Hudson Bay. He went up the Ottawa River and gave the first description of the area. Near Cobden he is thought to have lost a brass astrolabe dated 1603, found by a farm boy in 1867, though modern scholars doubt it was his. In June he met Tessouat, the Algonquin chief of Allumettes Island, and offered to build a fort if they moved to the Lachine Rapids. By 26 August he was in Saint-Malo.""",
            date=when(1613, 3, end=(1613, 8)), camera={"center": [-74.5, 46.0], "zoom": 5.0},
            entities=[ent("Algonquin", "Q135863", role="hosts on the Ottawa River"), ent(*NF, role="base colony", show=True)])
    st.state("r1609", active=False)
    st.state("r1613", active=True, line=chain(SEG_OTT))
    st.state("allumettes", active=True)
    st.state("cobden", active=True)
    st.state("reach", area=hull(STCROIX, PORTROYAL, CHATHAM, TADOUSSAC, QUEBEC, ALLUMETTES, TICONDEROGA, km=40))
    st.hide("champ")
    st.put("champ", start=list(QUEBEC), at=list(ALLUMETTES), move="explore", via=SEG_OTT[1:-1])
    conj(st)

    st.step("huron-1615", "To the Wendat country", "Summer 1615", """Champlain returned in spring 1615 with four Recollect friars, then went again up the Ottawa River with native guides, reached Lake Nipissing and followed the French River to Lake Huron. In the Wendat country he met again his interpreter Étienne Brûlé, who after four years of separate exploration reported on Lake Huron's north shore and the rapids at Sault Ste Marie, parts of which Champlain recorded. In 1615 he was also led through the Peterborough area by a Wendat group. By 1 September he was at Cahiagué, a Wendat village near Lake Simcoe, where a third campaign against the Haudenosaunee was being gathered.""",
            date=when(1615, 5, end=(1615, 9)), camera={"center": [-77.5, 45.4], "zoom": 5.0},
            entities=[ent("Étienne Brûlé", "Q289416", role="interpreter"), ent("Wendat", "Q138544527", role="hosts and allies"), ent(*NF, role="base colony", show=True)])
    st.state("r1613", active=False)
    st.state("r1615", active=True, line=chain(SEG_HURON))
    st.state("nipissing", active=True)
    st.state("cahiague", active=True)
    st.put("champ", start=list(ALLUMETTES), at=list(CAHIAGUE), move="explore", via=TO_HURON)
    conj(st)

    st.step("oneida-1615", "The failed assault on the Haudenosaunee", "September to October 1615", """From Cahiagué the Wendat and their northern allies, with Champlain, set out against the Haudenosaunee. At Cahiagué Champlain had learned that the Susquehannock were interested in joining; the Wendat sent a dozen warriors with Brûlé to them, and though they won the Susquehannock over, they reached the meeting place two days after the Wendat had left for home. The war party passed Lake Ontario at its eastern tip, hid its canoes on reaching the Bay of Quinte and went on by land, following the Oneida River to the target village, which it reached on 10 October. Pressed by their native allies to attack too soon, the assault failed. Champlain took arrow wounds in the leg and knee, and on 16 October the allies fled. The village's exact site is still debated.""",
            date=when(1615, 9, end=(1615, 10)), camera={"center": [-77.0, 43.8], "zoom": 6.0},
            entities=[ent("Susquehannock", "Q1279673", role="would-be allies"), ent("Étienne Brûlé", "Q289416", role="envoy"), ent("Wendat", "Q138544527", role="main force")])
    st.state("r1615", line=chain(SEG_HURON, SEG_WAR[1:]))
    st.state("oneida", active=True, state="contested")
    st.put("champ", at=list(ONEIDA_FORT), move="march", via=SEG_WAR[1:-1])
    conj(st)

    st.step("winter-1616", "Winter with the Wendat", "Winter 1615 to July 1616", """The Wendat insisted that Champlain stay the winter with them. On the great deer hunt he was separated from the party and spent three days lost, living on game and sleeping under trees, until he met a band of native people by chance. The rest of the winter he spent learning the country, manners and customs of his hosts. On 22 May 1616 he left the Wendat country and went back to Quebec, from where he sailed for France on 2 July. His maps of the Great Lakes region were the first accurate ones.""",
            date=when(1615, 11, end=(1616, 7)), camera={"center": [-77.5, 45.3], "zoom": 4.6},
            entities=[ent("Wendat", "Q138544527", role="hosts"), ent(*NF, role="home colony", show=True)])
    st.state("r1615", active=False)
    st.state("r1616", active=True, line=chain(SEG_BACK))
    st.state("reach", area=hull(STCROIX, PORTROYAL, CHATHAM, TADOUSSAC, QUEBEC, ALLUMETTES, TICONDEROGA, CAHIAGUE, ONEIDA_FORT, (-80.6, 45.4), km=45))
    st.put("champ", at=list(QUEBEC), move="march", via=SEG_BACK[1:-1])
    conj(st)

    st.step("fort-saint-louis", "Governing from Cape Diamond", "1620 to 1627", """After he came back to New France in 1620, Champlain spent the rest of his life on administration rather than exploring. That winter he built Fort Saint-Louis on top of Cape Diamond. The fur monopoly passed to the Caen brothers' company and the two rival companies were merged under them. He worked on relations with the native peoples, negotiated a peace with the Haudenosaunee and, on 6 May 1624, laid the first stone of the fortifications of Quebec. He crossed to France in August 1624, was urged to keep looking for a passage to China, and by 5 July was back at Quebec.""",
            date=when(1620, 5, end=(1627, 12)), camera={"center": [-71.2, 46.8], "zoom": 7.5},
            entities=[ent("Quebec City", "Q2145", role="fortified"), ent(*NF, role="colony", show=True), ent(*FR, role="crown")])
    st.state("r1616", active=False)
    st.state("fort", active=True, state="founded")

    st.step("kirke-1628", "Bluffing David Kirke", "July 1628", """In 1627 Richelieu replaced the Caens' company with the Hundred Associates, of whom Champlain was one, and its first fleet sailed in April 1628. Champlain wintered at Quebec with low supplies. War had broken out between France and England, and Charles I had issued letters of marque authorizing the capture of French shipping and France's colonies in North America. In early July English merchants sacked Cap Tourmente. On 10 July David Kirke summoned Champlain to surrender; Champlain, with only 50 pounds of gunpowder, bluffed him into believing the defences stronger. Kirke withdrew and captured the French supply fleet, cutting off the year's supplies.""",
            date=when(1628, 4, end=(1628, 8)), camera={"center": [-70.6, 47.0], "zoom": 7.5},
            entities=[ent("Cardinal Richelieu", "Q26702", role="founded the Hundred Associates"), ent(*NF, role="colony summoned to surrender", show=True)])
    st.state("tourmente", active=True, state="burning")
    st.put("kirke", start=[-70.30, 47.55], at=[-70.75, 47.05], move="advance")

    st.step("surrender-1629", "Surrender of Quebec", "1629", """By spring 1629 supplies were dangerously low and Champlain sent people to Gaspé and into native communities to save rations. On 19 July Kirke, who had intercepted Champlain's plea for help, appeared before Quebec, and Champlain surrendered the colony on the 20th. A peace treaty had in fact been signed in April, three months earlier. Many colonists were taken to England and then France by Kirke; Champlain stayed in London to work for the colony's return. Under that April treaty, Quebec and the other prizes Kirke took after it were to be given back.""",
            date=when(1629, 4, end=(1629, 10)), camera={"center": [-35.0, 49.0], "zoom": 2.8},
            entities=[ent(*FR, role="surrendering power", show=True), ent("Louis XIII", "Q737533", role="king of France")])
    st.state("tourmente", active=False)
    st.state("gaspe", active=True)
    st.state("quebec", state="captured", by="e")
    st.state("london", active=True)
    st.state("r1629", active=True, line=chain(SEG_EXILE))
    st.put("kirke", at=list(QUEBEC), move="advance", via=[(-70.72, 46.98), (-70.9, 46.87), (-71.1, 46.81)])  # south of the Ile d'Orleans
    st.put("champ", at=list(LONDON), move="sail", via=SEG_EXILE[1:-1])
    conj(st)

    st.step("treaty-1632", "Quebec restored", "1632 to May 1633", """Quebec was formally returned to France by the Treaty of Saint-Germain-en-Laye in 1632. Kirke was knighted by Charles I and given a charter for Newfoundland. In 1632 Champlain published his Voyages de la Nouvelle-France, dedicated to Richelieu, together with a treatise on seamanship and leadership. On 1 March 1633 he took up his command again for Richelieu and then crossed the Atlantic; he reached Quebec on 22 May 1633 after four years away. He held the title of lieutenant general, not governor, but many called him governor all the same.""",
            date=when(1632, 3, end=(1633, 5)), camera={"center": [-35.0, 49.0], "zoom": 2.8},
            entities=[ent(*FR, role="regained the colony", show=True), ent("Cardinal Richelieu", "Q26702", role="patron")])
    st.state("quebec", state="held")
    st.state("r1629", active=False)
    st.state("r1633", active=True, line=chain(SEG_RETURN))
    st.hide("kirke")
    st.hide("champ")
    st.put("champ", start=list(HONFLEUR), at=list(QUEBEC), move="sail", via=SEG_RETURN[1:-1])
    conj(st)

    st.step("last-years", "Trois-Rivières and death", "1633 to December 1635", """In August 1634 Champlain reported to Richelieu that he had rebuilt on the ruins of Quebec, enlarged its fortifications and founded two more habitations, one fifteen leagues upstream and one at Trois-Rivières. He also began an offensive against the Haudenosaunee, whom he wanted either wiped out or brought to reason. A severe stroke struck him in October 1635 and he died at Quebec on 25 December, with no immediate heirs; Jesuit records say he died in the care of his friend and confessor Charles Lallemant. His exact burial site in the town is still unknown.""",
            date=when(1634, 8, end=(1635, 12)), camera={"center": [-71.9, 46.6], "zoom": 7.5},
            entities=[ent(*NF, role="colony", show=True), ent("Cardinal Richelieu", "Q26702", role="patron")])
    st.state("r1633", active=False)
    st.state("trois", active=True, state="founded")

    features = [
        city("honfleur", HONFLEUR, "Honfleur", name="Honfleur", qid="Q839129" if False else None, kind="port"),
        city("tadoussac", TADOUSSAC, "Tadoussac", name="Tadoussac", kind="port"),
        city("quebec", QUEBEC, "Quebec", name="Quebec", qid="Q2145", kind="city"),
        city("trois", TROIS, "Trois-Rivières", name="Trois-Rivières", kind="town"),
        city("portroyal", PORTROYAL, "Port Royal", name="Port-Royal", qid="Q3398298", kind="port"),
        city("london", LONDON, "London", name="London", kind="city"),
        city("gaspe", GASPE, "Gaspé", name="Gaspé", kind="port"),
        site("stcroix", STCROIX, "Saint Croix Island, winter 1604-05", "Saint Croix Island", None),
        site("chatham", CHATHAM, "Mallebar (Chatham)", "Chatham", None),
        site("ticonderoga", TICONDEROGA, "Fight of 30 July 1609 (site debated)", "Ticonderoga", None, conjectural=True),
        site("allumettes", ALLUMETTES, "Allumettes Island, Tessouat", "Allumettes Island", None),
        site("cobden", COBDEN, "Astrolabe found 1867", "Cobden", None, conjectural=True),
        site("nipissing", NIPISSING, "Lake Nipissing", "Lake Nipissing", None),
        site("cahiague", CAHIAGUE, "Cahiagué (Wendat town)", "Cahiagué", None, conjectural=True),
        site("oneida", ONEIDA_FORT, "Assault of October 1615 (site debated)", "Haudenosaunee village attacked in 1615", None, conjectural=True),
        site("fort", QUEBEC, "Fort Saint-Louis", "Fort Saint-Louis", None),
        site("tourmente", TOURMENTE, "Cap Tourmente sacked, July 1628", "Cap Tourmente", None),
        march("r1603", "1603 voyage", sea_chain(SEG_1603), route_kind="voyage"),
        march("r1604", "1604-07 Acadia and coast", sea_chain(A2), route_kind="voyage"),
        march("r1608", "1608 voyage to Quebec", sea_chain(SEG_QUEBEC), route_kind="voyage"),
        march("r1609", "1609 Richelieu and Lake Champlain", chain(SEG_RICH), route_kind="campaign"),
        march("r1613", "1613 Ottawa River", chain(SEG_OTT), route_kind="voyage"),
        march("r1615", "1615 to the Wendat and the war", chain(SEG_HURON, SEG_WAR[1:]), route_kind="campaign"),
        march("r1616", "1616 return to Quebec", chain(SEG_BACK), route_kind="voyage"),
        march("r1629", "1629 to London", sea_chain(SEG_EXILE), route_kind="voyage"),
        march("r1633", "1633 return to Quebec", sea_chain(SEG_RETURN), route_kind="voyage"),
        region("reach", "extent", "Country Champlain explored", hull(STCROIX, PORTROYAL, CHATHAM, km=40), side="f", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="samuel-de-champlain", kind="exploration",
        entity={"name": "Samuel de Champlain", "wikidata": "Q68529"},
        title="Samuel de Champlain: founding Quebec and exploring the St Lawrence, 1603-1635",
        date_label="1603–1635", year=1603,
        period={"start": {"year": 1603, "month": 3}, "end": {"year": 1635, "month": 12}},
        camera={"center": [-60.0, 46.0], "zoom": 3.0},
        intro="Between 1603 and 1635 the French navigator Samuel de Champlain crossed the Atlantic more than twenty times and, with allies from the Innu, Algonquin and Wendat peoples, opened the St Lawrence valley and the Great Lakes to France. He first saw the river at Tadoussac in 1603, helped found the colony at Port Royal in Acadia, and in July 1608 founded Quebec. He mapped Lake Champlain, travelled up the Ottawa River, reached Lake Huron and wintered among the Wendat. He lost Quebec to English privateers in 1629, saw it returned to France by treaty in 1632 and died in the town in December 1635. This story follows the main voyages and journeys in order.",
        outcome="Quebec was founded in 1608 and became the base of New France; Champlain's maps and accounts gave Europe its first full picture of the north-east and the Great Lakes.",
        uncertainty="The Atlantic crossings are reconstructed: Honfleur, the port the 1608 fleet left from, is assumed for the other departures, and the courses are conjectural. The canoe routes on the Richelieu, Ottawa, French River and Trent country are conjectural, as are the 1615 overland route round the east end of Lake Ontario, the site of Cahiagué, the site of the 1615 assault (the traditional location, Nichols Pond, is regularly disproved by archaeologists, though many still claim it) and that of the Lake Champlain fight (near Ticonderoga or Crown Point). Modern scholars question whether the Cobden astrolabe was Champlain's. Accounts differ on several points: the 1608 fleet is given as three ships from Honfleur, or as two, the Lévrier sailing on 5 April and the Don-de-Dieu on 13 April; Champlain's career is counted as between 21 and 29 voyages across the Atlantic, or as more than 25 round-trip crossings without losing a ship; the surrender of Quebec is dated 20 July 1629, the day after Kirke appeared, or 19 July; his return is dated 22 May 1633, or 1632; and he is said to have held a commission as lieutenant general but never the title of governor, or to have been named governor of New France by Richelieu. The people Brûlé went to rally in 1615 are named as the Susquehannock, with Carantouan as their principal village, though whether Carantouan's people were the Susquehannock is also called uncertain. Other episodes, among them the Battle of Sorel of 19 June 1610, are left out.",
        legend=[{"swatch": "#1d4ed8", "label": "Route (reconstructed)", "style": "line"}, {"swatch": "#1d4ed8", "label": "Country explored (loose)", "style": "fill"}],
        sources=[{"title": "Samuel de Champlain — Wikipedia", "url": "https://en.wikipedia.org/wiki/Samuel_de_Champlain", "kind": "web"}],
        sides=[{"id": "f", "name": "France", "color": "#1d4ed8", "polity": {"name": FR[0], "wikidata": FR[1]}},
               {"id": "e", "name": "English privateers", "color": "#b91c1c"}],
        units=[{"id": "champ", "side": "f", "kind": "expedition", "label": "Champlain"},
               {"id": "kirke", "side": "e", "kind": "fleet", "label": "Kirke's ships"}],
        features=features,
    )
