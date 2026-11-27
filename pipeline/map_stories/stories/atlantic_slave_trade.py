"""The Atlantic slave trade, 1501–1867 — map story builder (schema 3, migration).

Anchors: port and town points are the Wikidata P625 of each place as returned by
`research`; Cape Coast Castle and Elmina stand 12 km apart. Facts come from the
Wikipedia articles "Atlantic slave trade" (lead, Slavery in Portugal and Spain,
Atlantic exploration and travel, 16th–18th centuries, Triangular trade,
Participants, Economics, Captives' experience, Clandestine slave trade after
1808, British Royal Navy enforcement, Brazil ends the trade, Abolitionist
movements, Sierra Leone, Liberia) and "Portuguese Mozambique", read through
`research`. The per-region numbers of the Trans-Atlantic Slave Trade Database
are in a table the text extract does not carry, so no regional figure is drawn.

Reconstructed: every sea lane is a schematic line through named capes and
passages (the Canaries, Cape Verde, Cape Palmas, Cape Three Points, the Mona
Passage, the Cape of Good Hope), not a course any ship steered; the
embarkation and destination regions are hulls round named ports with a few
unnamed inland vertices; the ship markers are illustrative.
"""

from pipeline.map_stories.geo import ellipse, hull_region, merge_rings
from pipeline.map_stories.layout import Story, ent, route, when

LISBON = (-9.13902, 38.70804)
GOREE = (-17.39833, 14.66694)
ELMINA = (-1.35, 5.08333)
CAPE_COAST = (-1.24125, 5.10358)
OUIDAH = (2.08333, 6.36667)
BONNY = (7.16667, 4.43333)
CALABAR = (8.325, 4.95)
SAO_TOME = (6.72833, 0.3375)
LUANDA = (13.23, -8.815)
BENGUELA = (13.41667, -12.55)
MOZAMBIQUE_I = (40.73278, -15.03667)
SANTO_DOMINGO = (-69.93611, 18.4625)
CARTAGENA = (-75.52528, 10.42361)
VERACRUZ = (-96.15333, 19.19028)
BUENOS_AIRES = (-58.38194, -34.59972)
SALVADOR = (-38.49278, -12.98306)
RECIFE = (-34.88083, -8.05389)
RIO = (-43.20556, -22.91111)
BRIDGETOWN = (-59.61667, 13.0975)
KINGSTON = (-76.79306, 17.97139)
CAP_HAITIEN = (-72.2, 19.75)
HAVANA = (-82.35889, 23.13667)
CHARLESTON = (-79.93194, 32.78333)
GALVESTON = (-94.795, 29.30139)
MOBILE = (-88.05267, 30.72767)
LIVERPOOL = (-2.99167, 53.40722)
BRISTOL = (-2.5975, 51.45361)
NANTES = (-1.55389, 47.21722)
AMSTERDAM = (4.88333, 52.36667)
FREETOWN = (-13.23556, 8.48722)

CHRONICLE = "the-atlantic-slave-trade-c-1441-1750-ce"
CHRONICLE_ENTRIES = {
    "portugal-guinea": 17,
    "kongo-hawkins": 23,
    "brazil-asiento": 31,
    "dutch-rivals": 34,
    "england-france": 56,
    "utrecht-asiento": 86,
    "slave-coast": 94,
}
MONROVIA = (-10.80472, 6.31056)

# ── sea lanes: waypoints in sailing order ───────────────────────────────────
LISBON_GOREE = [LISBON, (-9.8, 37.0), (-12.5, 33.0), (-19.5, 27.5), (-18.8, 21.0), (-18.4, 17.0), (-17.7, 14.7), GOREE]
GUINEA = [GOREE, (-18.0, 12.5), (-16.5, 9.6), (-14.0, 7.2), (-9.8, 4.6), (-7.7, 3.8), (-4.0, 4.0), (-2.4, 4.35), (-1.8, 4.4),
          ELMINA, CAPE_COAST, (0.3, 5.0), (1.5, 5.7), OUIDAH, (3.5, 5.8), (5.0, 5.0), (6.0, 4.0), BONNY]
BIGHT_SAO_TOME = [BONNY, (6.9, 3.0), SAO_TOME]
TO_LUANDA = [SAO_TOME, (8.0, -1.8), (10.0, -4.6), (11.0, -6.6), (12.4, -8.9), LUANDA, (12.9, -9.8), (12.8, -11.5), (12.8, -12.5), BENGUELA]
SAO_TOME_HISPANIOLA = [SAO_TOME, (0.0, 1.0), (-8.0, 2.0), (-20.0, 4.0), (-35.0, 7.0), (-48.0, 11.0), (-58.0, 15.5), (-60.0, 18.8),
                       (-63.0, 20.0), (-66.5, 20.3), (-67.7, 18.8), (-68.5, 17.8), (-69.5, 18.2), SANTO_DOMINGO]
HAWKINS = [(-14.2, 8.0), (-30.0, 9.0), (-50.0, 10.5), (-57.0, 12.6), (-62.2, 12.8), (-66.0, 12.4), (-67.9, 10.9)]
LUANDA_SALVADOR = [LUANDA, (12.0, -9.0), (0.0, -10.5), (-15.0, -11.5), (-30.0, -12.2), (-37.0, -13.0), SALVADOR]
BENGUELA_RIO = [BENGUELA, (12.5, -13.0), (5.0, -16.0), (-10.0, -20.0), (-25.0, -22.0), (-40.0, -23.5), (-43.0, -23.3), RIO]
MOZAMBIQUE_RIO = [MOZAMBIQUE_I, (41.5, -17.0), (37.5, -24.0), (32.0, -31.5), (24.0, -36.0), (15.0, -35.0), (0.0, -29.0), (-22.0, -24.0),
                  (-40.0, -23.5), (-43.0, -23.3), RIO]
CAPE_COAST_BARBADOS = [CAPE_COAST, (-1.2, 3.9), (-8.0, 3.8), (-20.0, 5.0), (-34.0, 8.0), (-47.0, 11.0), (-56.5, 13.1), (-59.4, 12.9), BRIDGETOWN]
LIVERPOOL_OUT = [LIVERPOOL, (-4.9, 53.7), (-5.9, 52.0), (-7.5, 50.0), (-9.0, 47.0), (-11.0, 43.0), (-11.5, 39.0), (-14.0, 34.0),
                 (-19.5, 27.5), (-18.8, 21.0), (-18.4, 17.0), (-17.7, 14.7)]
SUGAR_RETURN = [BRIDGETOWN, (-60.0, 13.4), (-59.8, 15.6), (-52.0, 25.0), (-40.0, 36.0), (-26.0, 45.0), (-14.0, 49.5), (-7.5, 50.0),
                (-5.9, 52.0), (-4.9, 53.7), LIVERPOOL]


def _sea(*segments: list) -> list:
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts, sea=True)


def _hull(*pts, km: float = 25) -> list:
    return hull_region(list(pts), km, max_points=32)


# ── regions (schematic hulls round named ports plus unnamed inland vertices) ──
SENEGAMBIA = _hull((-16.5, 16.0), (-16.9, 14.8), (-16.6, 13.4), (-14.2, 13.5), (-13.2, 15.0), (-14.5, 16.3))
GOLD_COAST = _hull((-2.2, 4.85), ELMINA, (0.0, 5.62), (-0.4, 6.9), (-1.6, 6.7), (-2.6, 6.0))
BIGHT_BENIN = _hull((1.0, 6.15), OUIDAH, (3.4, 6.45), (3.0, 7.9), (1.9, 7.2))
BIGHT_BIAFRA = _hull((6.6, 4.5), BONNY, CALABAR, (8.6, 5.9), (7.4, 6.0), (6.3, 5.4))
WEST_CENTRAL = _hull((11.9, -4.9), (12.2, -5.55), LUANDA, BENGUELA, (15.5, -12.0), (16.5, -9.0), (15.0, -6.0))
SOUTH_EAST = _hull((40.6, -14.9), (39.9, -16.2), (38.0, -15.0), (37.5, -17.0))
BRAZIL = _hull(RECIFE, SALVADOR, RIO, (-44.5, -22.7), (-46.0, -19.0), (-43.5, -13.0), (-41.0, -8.5))
CARIBBEAN = merge_rings(ellipse((-71.2, 19.0), 330_000, 130_000), ellipse((-77.3, 18.15), 120_000, 45_000),
                        ellipse((-79.0, 21.8), 560_000, 70_000, rotate=10), ellipse((-59.55, 13.15), 20_000, 20_000))


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    # 1 ── 1501–1525
    st.step("portugal-guinea", "Portugal's trade and the first crossing", "1501–1525", """
        Europeans had bought and seized people on the Guinea coast since the 1440s: in 1441 captains of Prince
        Henry's took twelve at Cape Blanc, and in 1444 six caravels landed 235 at Lagos. Ivana Elbl reckons that
        between 1450 and 1521 Portugal shipped about 2,164 people a year, some 155,800 in all, to Portugal and
        the sugar islands. By 1494 the Portuguese crown had agreements with coastal rulers. The Atlantic
        crossing itself began in 1525, when people were carried from Portuguese São Tomé to Hispaniola. Spain
        was barred from African ports by the Treaty of Tordesillas and relied on Portuguese ships. Every one
        of these people was bought, held and shipped against their will.""",
        date=when(1501, end=(1525,)), camera={"center": [-35.0, 12.0], "zoom": 2.7},
        entities=[ent("Portuguese Empire", "Q200464", role="near-monopoly of the early trade", show=True),
                  ent("Prince Henry the Navigator", "Q182897", role="sent the first Guinea voyages"),
                  ent("Lagos", "Q732548", role="landing of 1444"), ent("São Tomé", "Q3932", role="depot for the crossing, from 1525"),
                  ent("Santo Domingo", "Q34820", role="first American landfall of the direct voyages")])
    for fid in ("lisbon", "goree", "elmina", "ouidah", "bonny", "sao-tome", "santo-domingo", "r-lisbon-guinea", "r-bight-sao-tome", "r-sao-tome-hispaniola"):
        st.state(fid, active=True)
    st.put("ship-1525", start=SAO_TOME, move="sail", via=SAO_TOME_HISPANIOLA[1:-1], at=list(SANTO_DOMINGO), mlabel="direct crossing from 1525")
    conj()

    # 2 ── 1526–1567
    st.step("kongo-hawkins", "Kongo's protest and Hawkins's voyages", "1526–1567", """
        In 1526 Afonso I of Kongo wrote to King João III of Portugal that his own people were being kidnapped
        and sold. The Spanish colonies kept asking for labour: some 1,000 Black people lived in greater Peru by
        the late 1530s and about 3,000 by the 1550s. English ships then joined in. John Hawkins sailed to Sierra
        Leone in 1562 and, by Hakluyt's account, took 300 Africans to Hispaniola; in 1564 he took more than 400,
        partly by direct capture and partly by purchase from the Portuguese, and reached Borburata in Venezuela
        on 3 April 1565. His third voyage, in 1567, ended in disaster.""",
        date=when(1526, end=(1567,)), camera={"center": [-30.0, 13.0], "zoom": 3.0},
        entities=[ent("Kingdom of Kongo", "Q796583", role="Afonso I protested the kidnappings, 1526", show=True),
                  ent("John Hawkins", "Q315490", role="began the English slave trade, 1562"),
                  ent("Santo Domingo", "Q34820", role="Hispaniola")])
    st.state("r-hawkins", active=True)
    st.hide("ship-1525")
    st.put("ship-hawkins", start=HAWKINS[0], move="sail", via=HAWKINS[1:-1], at=list(HAWKINS[-1]), mlabel="Hawkins, 1564–65")
    conj()

    # 3 ── 1560–1640
    st.step("brazil-asiento", "Brazil, Angola and the asiento", "1560–1640", """
        Around 1560 the Portuguese began carrying people to Brazil. In 1571 Portugal, backed by Kongo, took
        control of south-western Angola, and from 1580 to 1640 the Iberian crowns were united. Spain licensed
        the supply of its colonies through the asiento, awarded to Genoese bankers, then to Portuguese
        contractors. Cartagena, Veracruz, Buenos Aires and Hispaniola received most of the arrivals, mainly
        from Angola, and Mexico was Spanish America's largest market until the mid-17th century. David Eltis
        counts 439,500 people carried in Portuguese ships in 1601–1650, before about 20 per cent mortality on
        the short South Atlantic route.""",
        date=when(1560, end=(1640,)), camera={"center": [-30.0, -8.0], "zoom": 3.0},
        entities=[ent("Portuguese Empire", "Q200464", show=True), ent("Spanish Empire", "Q80702", role="asiento licensor", show=True),
                  ent("Asiento de Negros", "Q21099469", role="licence to supply Spanish America"),
                  ent("Luanda", "Q3897", role="main embarkation port"), ent("Salvador", "Q36947", role="Brazilian arrival port"),
                  ent("Cartagena", "Q657461", role="Spanish American port"), ent("Veracruz", "Q173270", role="port for Mexico")])
    for fid in ("luanda", "benguela", "salvador", "rio", "cartagena", "veracruz", "buenos-aires", "r-to-luanda", "r-luanda-salvador",
                "reg-west-central", "reg-brazil"):
        st.state(fid, active=True)
    st.hide("ship-hawkins")
    st.put("ship-south", start=LUANDA, move="sail", via=LUANDA_SALVADOR[1:-1], at=list(SALVADOR), mlabel="South Atlantic crossing")
    conj()

    # 4 ── 1621–1674
    st.step("dutch-rivals", "The Dutch and the end of the Iberian grip", "1621–1674", """
        The Dutch West India Company was chartered in 1621, and the Dutch sugar colony of Dutch Brazil
        centred on Recife drew on the traffic. In Angola the queen Nzinga, at war with Portugal from 1626,
        later allied with the company and between 1641 and 1647 won back much of Ndongo. After Portugal broke
        from the Iberian Union in 1640, Spain's own traffic shrank to trivial levels from 1641, and the trade was
        opened to Spain's enemies, so the Dutch, French and English took a large share. A New West India Company
        took a deeper part in the trade in 1674.""",
        date=when(1621, end=(1674,)), camera={"center": [-20.0, 4.0], "zoom": 3.0},
        entities=[ent("Dutch Republic", "Q170072", role="rising slave-trading power", show=True),
                  ent("Dutch West India Company", "Q617066", role="chartered 1621"), ent("Recife", "Q48344", role="centre of Dutch Brazil"),
                  ent("Amsterdam", "Q727", role="the company's home city")])
    for fid in ("recife", "amsterdam"):
        st.state(fid, active=True)
    st.hide("ship-south")
    st.note((-34.0, -7.0), "Dutch Brazil: Recife", "label")

    # 5 ── 1672–1698
    st.step("england-france", "England and France reach the coast", "1672–1698", """
        The Royal African Company was founded in 1672. From 1677 the French Compagnie du Sénégal housed the
        people it bought on Gorée. The English company sold to all comers from its factories at Kingston in
        Jamaica and Bridgetown in Barbados, and in 1682 Spain let its governors at Havana, Porto Bello, Panama
        and Cartagena buy people from Jamaica. By the 1690s the English were shipping the most from Guinea. When
        the company lost its monopoly in 1698, merchants of Bristol and Liverpool crowded in. The northern
        wheel of winds and currents now carried most voyages to the Caribbean.""",
        date=when(1672, end=(1698,)), camera={"center": [-30.0, 22.0], "zoom": 3.0},
        entities=[ent("Kingdom of England", "Q179876", role="the Royal African Company's home", show=True),
                  ent("Kingdom of France", "Q70972", role="Compagnie du Sénégal, Gorée", show=True),
                  ent("Royal African Company", "Q769519", role="chartered 1672; monopoly lost 1698"),
                  ent("Gorée", "Q244347", role="French holding house, from 1677"),
                  ent("Bristol", "Q23154", role="entered the trade after 1698"), ent("Liverpool", "Q24826", role="entered the trade after 1698")])
    for fid in ("cape-coast", "bridgetown", "kingston", "havana", "bristol", "liverpool", "r-north-bridgetown", "reg-senegambia", "reg-gold-coast"):
        st.state(fid, active=True)
    st.put("ship-north", start=CAPE_COAST, move="sail", via=CAPE_COAST_BARBADOS[1:-1], at=list(BRIDGETOWN), mlabel="Gold Coast to Barbados")
    conj()

    # 6 ── 1713
    st.step("utrecht-asiento", "The asiento passes to Britain", "1713", """
        After the War of the Spanish Succession the Treaty of Utrecht in 1713 granted the asiento to the
        British South Sea Company, and Britain became the largest shipper across the Atlantic for the rest of the
        century. Angola again became one of the principal sources, and by mid-century French Saint-Domingue was
        the foremost island of the Caribbean, with the most sugar and the largest enslaved population in the West
        Indies. Most of the whole trade happened in the 18th century, and the Portuguese, British and French
        carried nine in ten of those taken.""",
        date=when(1713), camera={"center": [-45.0, 12.0], "zoom": 2.9},
        entities=[ent("Peace of Utrecht", "Q154674", role="1713; asiento to the South Sea Company"),
                  ent("South Sea Company", "Q1210696", role="held the asiento"),
                  ent("Kingdom of Great Britain", "Q161885", role="largest carrier of the century", show=True),
                  ent("Cap-Haïtien", "Q216835", role="port of Saint-Domingue")])
    for fid in ("cap-haitien", "reg-caribbean"):
        st.state(fid, active=True)
    st.hide("ship-north")
    st.put("ship-british", start=CAPE_COAST, move="sail", via=CAPE_COAST_BARBADOS[1:-1], at=list(BRIDGETOWN), mlabel="British voyages, 18th century")
    conj()

    # 7 ── 1724–1727
    st.step("slave-coast", "Dahomey and the suppliers on the coast", "1724–1727", """
        Africans were not only victims: rulers, merchants and military elites sold captives, mostly taken in war,
        and Europeans seldom raided themselves. In the Bight of Benin constant wars fed the trade, and King Agaja
        of Dahomey conquered Allada in 1724 and Whydah in 1727, making the sale of captives a state monopoly. Bonny
        was the predominant market, and the Loango kingdoms kept Europeans out of forts. Marches to the coast
        killed 10 to 15 per cent of captives on average, and far more in Angola, before anyone reached a ship.""",
        date=when(1724, end=(1727,)), camera={"center": [3.0, 5.0], "zoom": 4.6},
        entities=[ent("Kingdom of Dahomey", "Q468814", role="conquered Allada 1724, Whydah 1727", show=True),
                  ent("Ouidah", "Q850031", role="Whydah, taken 1727"), ent("Bonny", "Q604978", role="predominant slave market"),
                  ent("Elmina", "Q968662", role="fort on the Gold Coast")])
    for fid in ("calabar", "reg-bight-benin", "reg-bight-biafra"):
        st.state(fid, active=True)
    st.hide("ship-british")

    # 8 ── 1750–1790
    st.step("triangle", "The triangular trade at its height", "1750–1790", """
        In the triangular trade a ship left Europe with guns, gunpowder, alcohol and Indian cloth, exchanged them
        on the African coast for people, carried them across the Atlantic, and came home with sugar, tobacco,
        cotton, coffee and rum. Liverpool alone landed more than 1,171,000 people in the New World, but ships
        from Rio de Janeiro, Salvador and Recife together carried more than those of London, Liverpool, Bristol
        and Nantes. Thomas Kitchin put the Caribbean intake at 52,000 a year in 1778, and Saint-Domingue took
        some 30,000 a year before the French Revolution. The traffic peaked in the last two decades of the century.""",
        date=when(1750, end=(1790,)), camera={"center": [-30.0, 32.0], "zoom": 2.7},
        entities=[ent("Liverpool", "Q24826", role="foremost British port of origin"), ent("Bristol", "Q23154", role="slaving port"),
                  ent("Nantes", "Q12191", role="major French slaving port"), ent("Triangular trade", "Q647110", role="the three legs"),
                  ent("Kingdom of Great Britain", "Q161885", show=True), ent("Kingdom of France", "Q70972", show=True)])
    for fid in ("nantes", "r-liverpool-guinea", "r-sugar-return"):
        st.state(fid, active=True)
    st.put("ship-liverpool", start=LIVERPOOL, move="sail", via=LIVERPOOL_OUT[1:] + GUINEA[1:10], at=list(CAPE_COAST), mlabel="Liverpool to the Gold Coast")
    conj()

    # 9 ── January 1789
    st.step("middle-passage", "The Middle Passage", "January 1789", """
        The crossing was the middle leg of the triangle. In January 1789 the abolition society published the
        plan of the Liverpool ship Brooks, which has come to stand for the horror; it carried more than double
        the usual number, which was about 267 captives for a British vessel and 325 for a French one. People were
        packed below for weeks, force-fed if they refused food, and made to exercise on deck. Up to two million
        died at sea, and about 1.8 million at least were buried at sea. Voyages that took two and a half months in
        the 1700s were shorter in the 1800s, and mortality fell with them.""",
        date=when(1789, 1), camera={"center": [-30.0, 14.0], "zoom": 2.9},
        entities=[ent("Middle Passage", "Q2500942", role="the crossing"), ent("Kingston", "Q34692", role="Jamaican market"),
                  ent("Bridgetown", "Q36168", role="Barbadian market")])
    for fid in ("r-north-bridgetown",):
        st.state(fid, active=True)
    st.hide("ship-liverpool")
    st.put("ship-north", start=CAPE_COAST, move="sail", via=CAPE_COAST_BARBADOS[1:-1], at=list(BRIDGETOWN), mlabel="forced crossing, 2½ months")
    conj()

    # 10 ── 1791–1804
    st.step("revolution-bans", "Revolution and the first bans", "1791–1804", """
        In August 1791 the enslaved of Saint-Domingue rose in the revolution that ended in 1804 with Haiti's
        independence. Denmark passed the first law against the trade in 1792, to take effect in 1803, and Congress
        barred the outfitting of US ships for it in 1794. William Wilberforce had been leading the fight in
        Parliament since 1789. In Africa, Granville Sharp's colony of Freetown began with 459 settlers in 1787
        and passed to the Sierra Leone Company in 1791; in 1792 some 1,200 Black Loyalists came from Nova Scotia.""",
        date=when(1791, 8, end=(1804,)), camera={"center": [-35.0, 18.0], "zoom": 2.8},
        entities=[ent("Haitian Revolution", "Q689128", role="1791–1804"), ent("William Wilberforce", "Q207672", role="British campaigner"),
                  ent("Freetown", "Q3780", role="settlement founded 1787, Company from 1791"), ent("Cap-Haïtien", "Q216835", role="Saint-Domingue")])
    st.state("freetown", active=True)
    st.hide("ship-north")
    st.note(CAP_HAITIEN, "Saint-Domingue rises, 1791", "event")

    # 11 ── 1807–1808
    st.step("abolition-acts", "Abolition by act of Parliament and Congress", "1807–1808", """
        On 22 February 1807 the House of Commons voted 283 to 16 to abolish the slave trade in British ships;
        slavery itself stayed legal in the British colonies until 1833. The United States passed its own Act
        Prohibiting Importation of Slaves on 2 March 1807, in force from 1 January 1808, the first date the
        Constitution allowed, but it left the domestic traffic untouched. Britain then pressed others by treaty:
        Portugal in 1810, Sweden in 1813, France and the Dutch in 1814, and the Congress of Vienna condemned the
        trade in general terms.""",
        date=when(1807, 2, end=(1808, 1)), camera={"center": [-30.0, 38.0], "zoom": 2.6},
        entities=[ent("Slave Trade Act 1807", "Q770832", role="British ban, 1807"),
                  ent("Act Prohibiting Importation of Slaves", "Q343039", role="US ban, in force 1 January 1808"),
                  ent("Congress of Vienna", "Q46362", role="general condemnation, 1814–15"),
                  ent("United States", "Q30", show=True), ent("Charleston", "Q47716", role="port of the US trade")])
    st.state("charleston", active=True)
    st.state("r-sugar-return", active=False)
    st.hide("ship-liverpool")

    # 12 ── 1808–1867
    st.step("west-africa-squadron", "The West Africa Squadron", "1808–1867", """
        The Royal Navy's West Africa Squadron was set up in 1808 and by 1848 had about 25 vessels. Over a quarter
        of those carried across the Atlantic, some 3.2 million people, embarked after British abolition, when the
        trade was illegal. About 2.8 million of them survived the crossing, and about 175,000 were freed by ships
        that stopped the slavers. Between 1800 and 1867 Britain detained 1,596 slave vessels. Freed people were
        landed at Freetown, and from 1820 the American Colonization Society sent African Americans to Liberia.""",
        date=when(1808, end=(1867,)), camera={"center": [-5.0, 6.0], "zoom": 4.0},
        entities=[ent("West Africa Squadron", "Q17020194", role="Royal Navy, 1808–1870"), ent("Freetown", "Q3780", role="landing place of the freed"),
                  ent("Monrovia", "Q3748", role="Liberia's capital")])
    for fid in ("monrovia",):
        st.state(fid, active=True)
    st.put("squadron", start=FREETOWN, move="blockade", via=[(-12.0, 6.0), (-6.0, 4.0)], at=list((1.0, 5.2)), mlabel="West Africa Squadron")
    conj()

    # 13 ── 1810–1860
    st.step("brazil-cuba", "Brazil and Cuba keep buying", "1810–1860", """
        After abolition the traffic did not stop. Between 1810 and 1860 over 3.5 million people were carried, 850,000
        of them in the 1820s. Brazil outlawed the trade in 1831 but ended it only with the Queirós Law of 1850,
        and Spain's 1817 treaty with Britain made the trade to Cuba illegal from 1820, yet colonial officials
        colluded with the traffickers; for the last sixteen years Spain was the only empire still carrying people.
        Ships from Mozambique now rounded the Cape for Rio, though the sources used give no figures for them. Into
        the United States, no more than 54,000 were smuggled in 1808–1861, by Curtin's estimate.""",
        date=when(1810, end=(1860,)), camera={"center": [-30.0, -5.0], "zoom": 2.6},
        entities=[ent("Spanish Empire", "Q80702", role="last transatlantic slave-trading empire", show=True),
                  ent("Eusébio de Queirós Law", "Q3258180", role="1850, ended the Brazilian trade"),
                  ent("Havana", "Q1563", role="Cuban market"), ent("Rio de Janeiro", "Q8678", role="largest Brazilian slaving port"),
                  ent("Portuguese Mozambique", "Q889394", role="supplied captives, no figures here"), ent("Galveston", "Q135744", role="smuggling base")])
    for fid in ("mozambique-island", "galveston", "r-benguela-rio", "r-mozambique-rio", "reg-south-east", "reg-brazil", "reg-caribbean"):
        st.state(fid, active=True)
    st.hide("squadron")
    st.put("ship-moz", start=MOZAMBIQUE_I, move="sail", via=MOZAMBIQUE_RIO[1:-1], at=list(RIO), mlabel="Mozambique to Rio")
    conj()

    # 14 ── 1850–1867
    st.step("last-voyages", "The last voyages", "1850–1867", """
        The Queirós Law of 1850 closed Brazil's trade. In 1860 the schooner Clotilda smuggled 110 Africans into
        Mobile Bay, the last slave ship known to land on US soil; slavery there ended with the war in 1865.
        The last slave ship known to reach Cuba made its voyage in 1867, though Cuban slavery lasted until 1886
        and Brazil's until 1888. About 12.5 million people had been taken from Africa since the 16th century, and
        10.7 million lived to land in the Americas.""",
        date=when(1850, end=(1867,)), camera={"center": [-60.0, 20.0], "zoom": 3.4},
        entities=[ent("Mobile", "Q79875", role="Clotilda landed here, 1860"), ent("Havana", "Q1563", role="last ship to Cuba, 1867"),
                  ent("Empire of Brazil", "Q217230", role="ended the trade in 1850", show=True), ent("Spanish Empire", "Q80702", show=True)])
    st.state("mobile", active=True)
    st.hide("ship-moz")
    st.put("ship-last", start=(-72.0, 24.5), move="sail", at=list((-82.1, 23.4)), mlabel="last ship, 1867")
    conj()
    st.note(MOBILE, "Clotilda, 110 people, 1860", "event")

    def port(fid: str, kind: str, at, label: str, name: str, qid: str | None, **extra) -> dict:  # noqa: ANN001
        d = {"id": fid, "kind": kind, "label": label, "at": list(at), "active": False, **extra}
        if qid:
            d["entity"] = ent(name, qid)
        return d

    def lane(fid: str, kind: str, label: str, line: list, **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "line": line, "active": False, "conjectural": True, **extra}

    def region(fid: str, label: str, area, kind: str = "extent") -> dict:
        return {"id": fid, "kind": "region", "region_kind": kind, "label": label, "area": area, "active": False, "conjectural": True}

    features = [
        port("lisbon", "port", LISBON, "Lisbon", "Lisbon", "Q597"),
        port("goree", "port", GOREE, "Gorée", "Gorée", "Q244347"),
        port("elmina", "port", ELMINA, "Elmina", "Elmina", "Q968662"),
        port("cape-coast", "port", CAPE_COAST, "Cape Coast Castle", "", None),
        port("ouidah", "port", OUIDAH, "Ouidah", "Ouidah", "Q850031"),
        port("bonny", "port", BONNY, "Bonny", "Bonny", "Q604978"),
        port("calabar", "port", CALABAR, "Calabar", "Calabar", "Q844091"),
        port("sao-tome", "port", SAO_TOME, "São Tomé", "São Tomé", "Q3932"),
        port("luanda", "port", LUANDA, "Luanda", "Luanda", "Q3897"),
        port("benguela", "port", BENGUELA, "Benguela", "Benguela", "Q214248"),
        port("mozambique-island", "port", MOZAMBIQUE_I, "Island of Mozambique", "Mozambique Island", "Q331099"),
        port("santo-domingo", "city", SANTO_DOMINGO, "Santo Domingo", "Santo Domingo", "Q34820"),
        port("cartagena", "port", CARTAGENA, "Cartagena", "Cartagena de Indias", "Q657461"),
        port("veracruz", "port", VERACRUZ, "Veracruz", "Veracruz", "Q173270"),
        port("buenos-aires", "port", BUENOS_AIRES, "Buenos Aires", "Buenos Aires", "Q1486"),
        port("salvador", "port", SALVADOR, "Salvador", "Salvador", "Q36947"),
        port("recife", "port", RECIFE, "Recife", "Recife", "Q48344"),
        port("rio", "port", RIO, "Rio de Janeiro", "Rio de Janeiro", "Q8678"),
        port("bridgetown", "port", BRIDGETOWN, "Bridgetown", "Bridgetown", "Q36168"),
        port("kingston", "port", KINGSTON, "Kingston", "Kingston", "Q34692"),
        port("cap-haitien", "port", CAP_HAITIEN, "Cap-Haïtien", "Cap-Haïtien", "Q216835"),
        port("havana", "port", HAVANA, "Havana", "Havana", "Q1563"),
        port("charleston", "port", CHARLESTON, "Charleston", "Charleston", "Q47716"),
        port("galveston", "port", GALVESTON, "Galveston", "Galveston", "Q135744"),
        port("mobile", "port", MOBILE, "Mobile Bay", "Mobile", "Q79875"),
        port("liverpool", "port", LIVERPOOL, "Liverpool", "Liverpool", "Q24826"),
        port("bristol", "port", BRISTOL, "Bristol", "Bristol", "Q23154"),
        port("nantes", "port", NANTES, "Nantes", "Nantes", "Q12191"),
        port("amsterdam", "port", AMSTERDAM, "Amsterdam", "Amsterdam", "Q727"),
        port("freetown", "port", FREETOWN, "Freetown", "Freetown", "Q3780"),
        port("monrovia", "port", MONROVIA, "Monrovia", "Monrovia", "Q3748"),
        lane("r-lisbon-guinea", "trade", "Lisbon to the Guinea coast", _sea(LISBON_GOREE, GUINEA), bidirectional=True),
        lane("r-bight-sao-tome", "migration", "Bight of Biafra to São Tomé (forced)", _sea(BIGHT_SAO_TOME)),
        lane("r-sao-tome-hispaniola", "migration", "São Tomé to Hispaniola (forced crossing)", _sea(SAO_TOME_HISPANIOLA)),
        lane("r-hawkins", "migration", "Hawkins's voyage, 1564–65 (forced)", _sea(HAWKINS)),
        lane("r-to-luanda", "migration", "São Tomé to Luanda and Benguela", _sea(TO_LUANDA)),
        lane("r-luanda-salvador", "migration", "Luanda to Salvador (forced crossing)", _sea(LUANDA_SALVADOR)),
        lane("r-benguela-rio", "migration", "Benguela to Rio (forced crossing)", _sea(BENGUELA_RIO)),
        lane("r-mozambique-rio", "migration", "Mozambique to Rio by the Cape (forced)", _sea(MOZAMBIQUE_RIO)),
        lane("r-north-bridgetown", "migration", "Gold Coast to Barbados (forced crossing)", _sea(CAPE_COAST_BARBADOS)),
        lane("r-liverpool-guinea", "trade", "Liverpool to the Guinea coast", _sea(LIVERPOOL_OUT, GUINEA[:11]),
             goods=["guns", "gunpowder", "alcohol", "textiles"]),
        lane("r-sugar-return", "trade", "Barbados to Liverpool", _sea(SUGAR_RETURN), goods=["sugar", "tobacco", "cotton", "coffee", "rum"]),
        region("reg-senegambia", "Senegambia", SENEGAMBIA),
        region("reg-gold-coast", "Gold Coast", GOLD_COAST),
        region("reg-bight-benin", "Bight of Benin", BIGHT_BENIN),
        region("reg-bight-biafra", "Bonny and Calabar coast (Bight of Biafra)", BIGHT_BIAFRA),
        region("reg-west-central", "West Central Africa", WEST_CENTRAL),
        region("reg-south-east", "Mozambique coast", SOUTH_EAST),
        region("reg-brazil", "Brazil", BRAZIL, "affected"),
        region("reg-caribbean", "Caribbean islands", CARIBBEAN, "affected"),
    ]

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        schema=3,
        slug="atlantic-slave-trade",
        kind="migration",
        entity={"name": "Atlantic slave trade", "wikidata": "Q10701282"},
        chronicle={"slug": CHRONICLE},
        title="The Atlantic slave trade, 1501–1867",
        date_label="16th–19th century",
        year=1501,
        period={"start": {"year": 1501}, "end": {"year": 1867}},
        camera={"center": [-25.0, 10.0], "zoom": 2.7},
        intro=(
            "Between the sixteenth and nineteenth centuries about 12.5 million people were taken from Africa and put on "
            "ships bound for the Americas; some 10.7 million survived the crossing. It was a forced migration: the "
            "people were seized in war and raids, sold on the African coast, carried in chains and sold again on arrival "
            "to labour on plantations and in mines. Portugal, Britain, Spain, France, the Netherlands, the United States "
            "and Denmark ran the traffic, with African rulers and merchants as suppliers. This map follows the lanes from "
            "the Portuguese beginnings to the last voyage to Cuba in 1867, the main regions of embarkation and arrival, "
            "the triangle of goods, and the long campaign of abolition."
        ),
        outcome="About 12.5 million people were embarked and about 10.7 million landed; Britain and the United States banned the trade in 1807 and the illegal traffic lasted until 1867.",
        uncertainty=(
            "Every sea lane is schematic, drawn through named capes and passages, and the embarkation and destination "
            "regions are hulls round named ports, not borders; the Bight of Biafra label is the mainstream geography, "
            "while the text read names Bonny and Calabar. Totals differ by source: 12.5 million embarked and 10.7 million "
            "landed (Anderson), 12.75 million loaded (lead), 12 million and 10.5 million (Manning); deaths at sea 1.8 "
            "million, up to 2 million, or 1.5 million. After 1807 the text gives both 3.2 million and over 3.5 million "
            "for 1810–1860. Hawkins's first voyage is dated 1562 by Hakluyt's account and 1564 elsewhere. No regional "
            "figures are drawn; the Mozambique trade has no figures in the sources used."
        ),
        legend=[
            {"swatch": "#b91c1c", "label": "Forced crossing (route of enslaved people)", "style": "line"},
            {"swatch": "#b45309", "label": "Trade lane for goods", "style": "line"},
            {"swatch": "#7c3aed", "label": "Region of embarkation", "style": "fill"},
            {"swatch": "#0f766e", "label": "Region of arrival", "style": "fill"},
            {"swatch": "#1e3a8a", "label": "Port or fort", "style": "dot"},
        ],
        sources=[
            {"title": "Atlantic slave trade — Wikipedia", "url": "https://en.wikipedia.org/wiki/Atlantic_slave_trade", "kind": "web"},
            {"title": "Portuguese Mozambique — Wikipedia", "url": "https://en.wikipedia.org/wiki/Portuguese_Mozambique", "kind": "web"},
        ],
        sides=[],
        units=[
            {"id": "ship-1525", "kind": "ship", "label": "Portuguese crossing, 1525"},
            {"id": "ship-hawkins", "kind": "ship", "label": "Hawkins's ships"},
            {"id": "ship-south", "kind": "ship", "label": "Slave ship, South Atlantic"},
            {"id": "ship-north", "kind": "ship", "label": "Slave ship, North Atlantic"},
            {"id": "ship-british", "kind": "ship", "label": "British slave ship"},
            {"id": "ship-liverpool", "kind": "merchant_ship", "label": "Liverpool ship, outward leg"},
            {"id": "squadron", "kind": "fleet", "label": "West Africa Squadron"},
            {"id": "ship-moz", "kind": "ship", "label": "Slave ship from Mozambique"},
            {"id": "ship-last", "kind": "ship", "label": "Last known ship to Cuba, 1867"},
        ],
        features=features,
    )
