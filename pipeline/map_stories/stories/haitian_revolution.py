"""Haitian Revolution, 1791-1804 — map story builder (schema 3, war).
Sources: Wikipedia, "Haitian Revolution" (sections on the 1791 rising, the British and Spanish intervention,
Louverture, the war of independence and the free Black republic), "Bois Caiman", "Battle of Crete-a-Pierrot",
read through `brief` and `research`.
Anchors: towns and sites from their own P625 or OSM points (Cap-Haitien, Port-au-Prince, Jacmel, Gonaives, Jeremie,
Mole-Saint-Nicolas, Crete-a-Pierrot, Vertieres, Bois Caiman, Fort de Joux).
Reconstructed: every unit's path, the Atlantic voyages, and all shaded areas (hulls around named towns)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
CAP = (-72.2, 19.75)            # Cap-Haitien P625 (Le Cap, Cap Francais)
BOIS = (-72.273, 19.723)        # Bois Caiman P625 (the exact ceremony site is not certain)
PAP = (-72.340, 18.547)         # Port-au-Prince P625
JACMEL = (-72.535, 18.234)      # P625
LEOGANE = (-72.633, 18.511)     # OSM place
PETIT = (-72.865, 18.433)       # Petit-Goave, OSM place
JEREMIE = (-74.114, 18.647)     # P625
MOLE = (-73.377, 19.807)        # Mole-Saint-Nicolas, OSM place
GONAIVES = (-72.688, 19.446)    # P625
SAINTMARC = (-72.700, 19.102)   # OSM place
CRETE = (-72.45, 19.117)        # Battle of Crete-a-Pierrot P625
VERT = (-72.2244, 19.7333)      # Battle of Vertieres P625
LESCAYES = (-73.751, 18.195)    # OSM place
TIBURON = (-74.396, 18.327)     # OSM place
OUANA = (-71.726, 19.549)       # Ouanaminthe, OSM place
RAPHAEL = (-72.199, 19.439)     # Saint-Raphael, OSM place
SANTIAGO = (-70.69, 19.45)      # Santiago de los Caballeros, in the Spanish east (approximate)
JOUX = (6.374, 46.872)          # Fort de Joux P625
KINGSTON = (-76.79, 17.97)      # Kingston, Jamaica (approximate)
OFF_CAP = (-72.2, 19.95)        # open water off Le Cap
BREST = (-4.49, 48.39)          # a French Atlantic port (conjectural point of departure)
FR_PORT = (-4.8, 48.15)         # landfall in France for Toussaint (conjectural)

VOY_FR = [BREST, (-12.0, 44.0), (-30.0, 36.0), (-50.0, 28.0), (-65.0, 22.5), (-70.5, 21.0), OFF_CAP]
VOY_TOU = [OFF_CAP, (-60.0, 28.0), (-40.0, 34.0), (-20.0, 41.0), (-9.0, 45.5), FR_PORT]
# at sea: out of Kingston harbour, round Morant Point and through the Jamaica Channel to west of Cap Dame-Marie
JAM_EAST = [(-76.8, 17.84), (-76.15, 17.72), (-75.3, 18.15), (-74.7, 18.55)]
# at sea: north of Jérémie, then the Gulf of Gonâve south of Gonâve island into the bay of Port-au-Prince
GULF = [(-74.4, 18.85), (-73.6, 18.72), (-73.0, 18.62), (-72.5, 18.62)]
CHANNEL = [KINGSTON] + JAM_EAST[:3] + [(-74.8, 18.9), (-74.2, 19.3), (-73.7, 20.1), (-72.6, 20.1), OFF_CAP]

PUB = ("French First Republic", "Q58296")
KING = ("French constitutional monarchy", "Q69323")
SD = ("Saint-Domingue", "Q861551")
GB = ("Kingdom of Great Britain", "Q161885")
UK = ("United Kingdom of Great Britain and Ireland", "Q174193")
SPAIN = ("Spanish Empire", "Q80702")
HAITI = ("Haiti", "Q790")


def build() -> dict:
    st = Story()

    # 1 ── the rising
    st.step("bois-caiman", "Bois Caïman and the plain of the north", "August 1791",
            """Saint-Domingue produced sugar and coffee for France with the labour of several hundred thousand enslaved people,
            and a quarrel between white planters and free men of colour had already unsettled it. On 14 August a vodou
            ceremony at Bois Caïman, led by Dutty Boukman, is remembered as the signal. In the night of 21 August the
            plantations of the Northern Province rose. Within ten days the insurgents held the whole province and the
            whites kept only a few fortified camps. The rebels did not yet ask for independence: most claimed to fight for
            the king of France, who they believed had freed them.""",
            date=when(1791, 8, end=(1791, 9)), camera={"center": [-72.4, 19.4], "zoom": 7.2},
            entities=[ent(*SD, role="the colony", show=True), ent(*KING, role="metropole", show=True),
                      ent("Dutty Boukman", "Q1268017", role="vodou priest and leader"),
                      ent("Bois Caïman", "Q3010371", role="ceremony site")])
    st.state("north-rising", active=True)
    st.state("boiscaiman", active=True)
    st.state("cap", active=True)
    st.put("rebels-n", start=list(BOIS), at=list(CAP), move="advance")
    conj(st)

    # 2 ── the south
    st.step("south-rising", "Fire in the south", "September to December 1791",
            """In the south, from September, some thirteen thousand slaves under Romaine-la-Prophétesse burned plantations,
            freed the enslaved and occupied Léogâne and Jacmel. In the north, within two months of the rising, the
            rebels killed some 4,000 whites and burned or destroyed 180 sugar estates and hundreds of coffee and indigo
            plantations; the surviving whites formed militias and struck back, killing about 15,000 Black people.
            Violence on both sides set a pattern that the war never lost. The uprising in the south was later put down,
            in 1792, by a coalition of whites, rich free Black groups and an official sent from France.""",
            date=when(1791, 9, end=(1791, 12)), camera={"center": [-72.6, 18.9], "zoom": 6.6},
            entities=[ent(*SD, show=True), ent("Jacmel", "Q923362", role="occupied and burned")])
    st.state("south-rising", active=True)
    st.state("jacmel", active=True, state="burning")
    st.state("leogane", active=True, state="burning")
    st.put("rebels-s", start=list(PETIT), at=list(JACMEL), move="advance", via=[LEOGANE, (-72.6, 18.35)])
    conj(st)

    # 3 ── 1792
    st.step("commissioners", "France concedes and sends troops", "1792",
            """By 1792 the rebels controlled about a third of Saint-Domingue. The National Assembly granted civil and
            political rights to free men of colour in March and sent some 6,000 soldiers. A new commissioner from
            Paris, Léger-Félicité Sonthonax, fell out with the planters, whom he took for royalists. Many rebel leaders
            still professed loyalty to the French king. Which third of the colony the rebels held is uncertain; the
            area on the northern plain, stopping short of Le Cap, is a reconstruction.""",
            date=when(1792, 3, end=(1792, 12)), camera={"center": [-72.3, 19.4], "zoom": 6.8},
            entities=[ent(*SD, show=True), ent(*KING, role="granted rights, sent troops", show=True),
                      ent("Léger-Félicité Sonthonax", "Q1050194", role="commissioner")])
    st.state("north-rising", active=False)
    st.state("south-rising", active=False)
    st.state("jacmel", state="held")
    st.state("leogane", state="held")
    st.state("rebel-third", active=True)
    st.hide("rebels-s")
    st.put("rebels-n", at=list(GONAIVES), move="march", via=[(-72.45, 19.6), (-72.6, 19.5)])
    conj(st)
    st.put("republic", start=[-71.9, 20.0], at=list(CAP), move="landing")
    conj(st)

    # 4 ── emancipation
    st.step("emancipation", "Freedom proclaimed in the colony", "August to October 1793",
            """To keep the colony for the republic against Britain, Spain and the French royalists, the commissioners
            offered freedom to slaves who would fight for them. On 29 August 1793 Sonthonax proclaimed the abolition of slavery in the Northern Province and on 31
            October Étienne Polverel did the same in the west and south. Sonthonax later refused two ultimatums from a
            British commodore to surrender Port-au-Prince. The route of the republican troops between the north and the
            capital is not documented; a route along the coast is a plausible reconstruction.""",
            date=when(1793, 8, end=(1793, 10)), camera={"center": [-72.4, 19.1], "zoom": 6.6},
            entities=[ent(*SD, show=True), ent(*PUB, role="the commissioners' state", show=True),
                      ent("Étienne Polverel", "Q3296729", role="commissioner"),
                      ent("Léger-Félicité Sonthonax", "Q1050194", role="commissioner")])
    st.state("rebel-third", active=False)
    st.state("pap", active=True)
    st.hide("rebels-n")
    st.put("republic", at=list(PAP), move="march", via=[GONAIVES, SAINTMARC])
    conj(st)

    # 5 ── Britain and Spain
    st.step("britain-spain", "Britain and Spain strike", "From September 1793",
            """France declared war on Britain in 1793. White planters begged Jamaica for help against the republican
            commissioners and London, which prized the colony's wealth and feared rebellion in its own islands, agreed.
            A small British force landed and could hold only a few coastal enclaves, including Jérémie and
            Môle-Saint-Nicolas. From the Spanish east a force under Captain-General García marched into the north, and
            Toussaint Louverture, the ablest rebel general, joined it as a Spanish officer. By August 1793 only about
            3,500 French soldiers were left on the island.""",
            date=when(1793, 9, end=(1793, 12)), camera={"center": [-73.0, 19.3], "zoom": 6.2},
            entities=[ent(*GB, role="landed troops from Jamaica", show=True), ent(*SPAIN, role="invaded from the east", show=True),
                      ent("Toussaint Louverture", "Q205783", role="joined the Spanish"),
                      ent("Jérémie", "Q986301", role="British enclave"), ent(*SD, show=True)])
    st.state("brit-jeremie", active=True)
    st.state("brit-mole", active=True)
    st.state("jeremie", active=True, state="captured", by="britain")
    st.state("mole", active=True, state="captured", by="britain")
    st.put("british-fleet", start=list(KINGSTON), at=[-73.9, 18.85], move="sail", via=JAM_EAST + GULF[:1])
    conj(st)
    st.put("spain-army", start=list(SANTIAGO), at=list(OUANA), move="advance", via=[(-71.1, 19.5)])
    st.put("toussaint", start=[-71.9, 19.45], at=list(OUANA), move="march")
    conj(st)

    # 6 ── 1794
    st.step("toussaint-turns", "Toussaint changes sides", "February to December 1794",
            """On 4 February 1794 the Convention in Paris abolished slavery in all the colonies and made every man there
            a French citizen. In May Toussaint, who had been suspicious of the republic, turned on his Spanish allies,
            ambushing them as they left mass at Saint-Raphaël on 6 May, and soon drove them out. In the south André
            Rigaud held the British off, stormed Léogâne and retook Tiburon by surprise on Christmas Day. Yellow fever
            killed most of the British: of General Grey's 7,000 men sent to the West Indies, about 5,000 died of it.""",
            date=when(1794, 2, end=(1794, 12)), camera={"center": [-73.0, 19.0], "zoom": 6.2},
            entities=[ent(*PUB, role="decreed abolition", show=True), ent(*GB, show=True), ent(*SPAIN, show=True),
                      ent("André Rigaud", "Q289738", role="southern commander"),
                      ent("Yellow fever", "Q154874", role="killed the British army")])
    st.state("rigaud-south", active=True)
    st.state("brit-pap", active=True)
    st.state("pap", state="captured", by="britain")
    st.state("tiburon", active=True, state="captured", by="france")
    st.state("raphael", active=True)
    st.hide("republic")  # the British took Port-au-Prince in 1794 and let the French forces leave
    st.put("toussaint", at=list(RAPHAEL), move="march", via=[(-71.9, 19.4)])
    conj(st)
    st.put("spain-army", at=list(SANTIAGO), move="retreat", via=[(-71.4, 19.5)])
    conj(st)
    st.put("rigaud", start=list(LESCAYES), at=list(TIBURON), move="attack", via=[(-74.1, 18.3)])
    conj(st)

    # 7 ── the great push
    st.step("great-push", "Britain's \"great push\"", "March to December 1796",
            """Pitt's government sent the largest expedition Britain had yet mounted, about 30,000 men in 200 ships. It
            sailed in November 1795, was wrecked by a storm and set out again. Under Abercromby it reached the West
            Indies in March 1796 and sent Major General Forbes to British-held Port-au-Prince. His attempt on French-held Léogâne
            ended in disaster against ditch and palisade, for he had not brought heavy guns. Sickness did the rest, and
            service in the islands was already known as a death sentence.""",
            date=when(1796, 3, end=(1796, 12)), camera={"center": [-72.8, 18.8], "zoom": 6.6},
            entities=[ent(*GB, role="the great expedition", show=True), ent(*SD, show=True),
                      ent("Port-au-Prince", "Q34261", role="British-held capital")])
    st.state("leogane", active=True, state="contested")
    st.hide("spain-army")
    st.put("british-fleet", at=list(PAP), move="sail", via=[(-73.4, 18.9), (-72.9, 18.7)])
    conj(st)
    st.put("toussaint", at=list(GONAIVES), move="march", via=[(-72.0, 19.3), (-72.4, 19.35)])
    conj(st)

    # 8 ── British withdrawal
    st.step("withdrawal", "The British leave", "May to December 1798",
            """In July 1797 Simcoe and Maitland went to London to urge total withdrawal. Maitland returned with
            authority to leave Port-au-Prince at least, met Toussaint on 10 May 1798 for an armistice and left the city
            on 18 May. On 31 August the two men agreed that the British would quit all of Saint-Domingue, Toussaint
            promising not to meddle in Jamaica. Rigaud took Jérémie without a fight and Toussaint entered the fortress
            of Môle-Saint-Nicolas at the end of the year.""",
            date=when(1798, 5, end=(1798, 12)), camera={"center": [-73.2, 19.0], "zoom": 6.4},
            entities=[ent("Thomas Maitland", "Q3104280", role="British commander"), ent(*GB, show=True),
                      ent("Toussaint Louverture", "Q205783", role="took the ports"), ent(*SD, show=True)])
    st.state("brit-pap", active=False)
    st.state("brit-jeremie", active=False)
    st.state("brit-mole", active=False)
    st.state("pap", state="held")
    st.state("jeremie", state="captured", by="france")
    st.state("mole", state="captured", by="france")
    st.put("toussaint", at=list(PAP), move="march", via=[SAINTMARC])
    st.put("british-fleet", at=list(KINGSTON), move="sail", via=list(reversed(JAM_EAST + GULF)))
    conj(st)
    st.put("rigaud", at=list(JEREMIE), move="march", via=[(-74.0, 18.35)])
    conj(st)

    # 9 ── war of the south
    st.step("war-of-south", "Toussaint against Rigaud", "June 1799 to March 1800",
            """With the British gone, Toussaint turned on Rigaud, who held the south. In June 1799 Rigaud opened the War
            of the South with a ruthless offensive at Petit-Goâve and Grand-Goâve. The United States, which saw
            Rigaud's French ties as a danger to its trade, backed Toussaint, and the frigate General Greene shelled
            Jacmel as he besieged it. Toussaint took Jacmel on 11 March 1800 and Rigaud escaped on a French schooner.
            Toussaint, still professing loyalty to France, now ruled the colony in everything but name.""",
            date=when(1799, 6, end=(1800, 3)), camera={"center": [-73.0, 18.5], "zoom": 7.0},
            entities=[ent("War of the South", "Q4122570", role="civil war"), ent(*SD, show=True),
                      ent("Toussaint Louverture", "Q205783", role="victor"), ent("André Rigaud", "Q289738", role="defeated")])
    st.state("rigaud-south", active=True)
    st.state("jacmel", active=True, state="contested")
    st.put("rigaud", at=list(PETIT), move="attack", via=[(-73.5, 18.4), (-73.0, 18.45)])
    conj(st)
    st.put("toussaint", at=list(JACMEL), move="advance", via=[LEOGANE, (-72.6, 18.35)])
    conj(st)
    st.state("jacmel", state="captured", by="rebels")
    st.hide("british-fleet")

    # 10 ── the French expedition
    st.step("leclerc", "Leclerc's expedition reaches Le Cap", "February 1802",
            """Napoleon Bonaparte, now ruler of France, sent a large army under his brother-in-law Charles Leclerc to
            restore French authority and, as many suspected, slavery. The fleet arrived off Le Cap on 2 February 1802.
            Henri Christophe, who held the town, refused to hand it over, and when the French attacked the Haitians set
            Le Cap on fire rather than yield it. On 17 February Leclerc outlawed Toussaint and Christophe. The French
            departure port and the course across the Atlantic are reconstructed as the usual passage.""",
            date=when(1802, 2), camera={"center": [-60.0, 30.0], "zoom": 2.9},
            entities=[ent(*PUB, role="sent the expedition", show=True), ent(*SD, show=True),
                      ent("Charles Leclerc", "Q503201", role="expedition commander"),
                      ent("Henri Christophe", "Q353458", role="commander at Le Cap"),
                      ent("Cap-Haïtien", "Q216835", role="burned rather than surrendered")])
    st.state("voyage-fr", active=True, line=sea_chain(VOY_FR))
    st.state("cap", state="burning")
    st.state("rigaud-south", active=False)
    st.state("jacmel", state="held")
    st.hide("toussaint")
    st.hide("republic")
    st.hide("rigaud")  # fled after Jacmel fell in March 1800
    st.put("french-fleet", start=list(BREST), at=list(OFF_CAP), move="sail", via=VOY_FR[1:-1])
    conj(st)

    # 11 ── Crête-à-Pierrot
    st.step("crete", "Crête-à-Pierrot", "March 1802",
            """Toussaint took to the field and left Dessalines to hold Crête-à-Pierrot, a British-built hill fort, from
            which Dessalines saw three French columns converge. He threatened to blow up the fort rather than yield. Columns under Boudet, Dugua
            and Leclerc himself failed against a deep ditch and heavy fire: General Dugua was killed, Leclerc wounded
            and about 800 Frenchmen died. Rochambeau's artillery then silenced the Haitian guns, but the assaults still
            failed. After twenty days, with food and powder low, Dessalines led his men out on the night of 24 March.""",
            date=when(1802, 3, end=(1802, 3)), camera={"center": [-72.4, 19.3], "zoom": 8.0},
            entities=[ent("Battle of Crête-à-Pierrot", "Q3486058", role="siege", show=None),
                      ent("Jean-Jacques Dessalines", "Q212068", role="commanded the fort"),
                      ent("Donatien de Rochambeau", "Q1240667", role="French general"), ent(*SD, show=True)])
    st.state("crete", active=True, state="contested")
    st.state("cap", state="held")
    st.hide("french-fleet")
    st.put("leclerc", start=list(CAP), at=[-72.38, 19.2], move="advance", via=[(-72.3, 19.5), (-72.45, 19.35)])
    conj(st)
    st.put("dessalines", start=list(CRETE), at=list(CRETE), move="advance")
    st.state("crete", state="captured", by="france")  # abandoned on the night of 24 March, then taken

    # 12 ── Toussaint's surrender and capture
    st.step("toussaint-captured", "Toussaint surrenders and is taken", "April to June 1802",
            """On 25 April 1802 Christophe went over to the French with much of the Haitian army. On 6 May Toussaint,
            promised his freedom and the integration of his troops, agreed to terms, and Leclerc gave his word that
            slavery would not be restored. Toussaint was soon seized by the French and shipped to France, where he died
            in the Fort de Joux in April 1803. Dessalines also submitted and was given a command at Saint-Marc. The
            Atlantic crossing and the French landfall are reconstructed.""",
            date=when(1802, 4, end=(1802, 6)), camera={"center": [-45.0, 32.0], "zoom": 2.6},
            entities=[ent("Toussaint Louverture", "Q205783", role="deported", show=None),
                      ent("Henri Christophe", "Q353458", role="defected 25 April"),
                      ent("Fort de Joux", "Q1090706", role="where he died"), ent(*PUB, show=True)])
    st.state("voyage-tou", active=True, line=sea_chain(VOY_TOU))
    st.state("joux", active=True, state="founded")
    st.hide("toussaint")
    st.put("dessalines", at=list(SAINTMARC), move="march", via=[(-72.45, 19.12), (-72.6, 19.1)])
    conj(st)
    st.put("tou-ship", start=list(OFF_CAP), at=list(FR_PORT), move="sail", via=VOY_TOU[1:-1])
    conj(st)

    # 13 ── war renewed
    st.step("renewed", "The war renewed", "July 1802 to May 1803",
            """When it became clear that France meant to restore slavery, as it had nearly done on Guadeloupe, Black
            cultivators rose again in the summer of 1802. Yellow fever was destroying the French army: by mid-July some
            10,000 were dead and by September Leclerc counted only 8,000 men fit. Dessalines and Pétion left the French
            in October 1802. Leclerc died of the fever in November. His successor Rochambeau waged a more brutal war,
            and his atrocities rallied many former French loyalists to the rebel cause; Dessalines answered in kind.""",
            date=when(1802, 7, end=(1803, 5)), camera={"center": [-72.5, 19.2], "zoom": 6.6},
            entities=[ent("Alexandre Pétion", "Q353464", role="changed sides in October 1802"),
                      ent("Jean-Jacques Dessalines", "Q212068", role="took command"),
                      ent("Donatien de Rochambeau", "Q1240667", role="French commander"),
                      ent("Yellow fever", "Q154874", role="destroyed the French army"), ent(*SD, show=True)])
    st.state("voyage-tou", active=False)
    st.hide("tou-ship")
    st.put("dessalines", at=list(GONAIVES), move="march", via=[(-72.7, 19.25)])
    conj(st)
    st.put("leclerc", at=list(CAP), move="retreat", via=[(-72.35, 19.35), (-72.25, 19.6)])
    conj(st)

    # 14 ── blockade
    st.step("blockade", "The Royal Navy closes the ports", "May to October 1803",
            """War between Britain and France resumed on 18 May 1803, and the Royal Navy sent a squadron from Jamaica. It
            blockaded Le Cap and Môle-Saint-Nicolas, cut the French off from reinforcement and began to arm the
            Haitians. By the summer Dessalines' forces had overrun almost all of the colony; in the north the French
            were shut in the two ports and a few smaller places. On 24 July the main French squadron tried to break out
            and one of its ships of the line was taken under Haitian batteries. On 8 October the French gave up
            Port-au-Prince.""",
            date=when(1803, 5, end=(1803, 10)), camera={"center": [-73.0, 19.7], "zoom": 6.4},
            entities=[ent(*UK, role="blockaded the ports", show=True), ent("Indigenous Army", "Q55164990", role="Haitian army"),
                      ent(*SD, show=True)])
    st.hide("leclerc")
    st.state("mole", state="captured", by="france")
    st.state("pap", state="captured", by="rebels")  # the French abandoned it on 8 October 1803
    st.put("british-fleet", at=list(OFF_CAP), move="blockade", via=CHANNEL[1:-1])
    conj(st)
    st.put("dessalines", at=[-72.3, 19.6], move="advance", via=[(-72.5, 19.4)])
    conj(st)

    # 15 ── Vertières
    st.step("vertieres", "Vertières", "November 1803",
            """On 18 November 1803 the Haitian army, with François Capois among its commanders, attacked the French
            lines at Vertières outside Le Cap, and Rochambeau pulled back knowing he was beaten. With his garrison
            starving he was forced to surrender to the British; Commodore Loring refused the French leave to sail and
            agreed terms with Dessalines for their evacuation by 1 December. On the night of 30 November some 8,000 French soldiers and hundreds of civilians boarded British ships. At
            Môle-Saint-Nicolas General Noailles sailed for Havana on 3 December and was mortally wounded in a chase.""",
            date=when(1803, 11, end=(1803, 12)), camera={"center": [-72.4, 19.7], "zoom": 8.2},
            entities=[ent("Battle of Vertières", "Q2484240", role="decisive battle", show=None),
                      ent("Jean-Jacques Dessalines", "Q212068", role="commander in chief"),
                      ent("Cap-Haïtien", "Q216835", role="French evacuation"), ent(*UK, show=True)])
    st.state("vertieres", active=True, state="peak")
    st.state("cap", state="captured", by="rebels")
    st.put("dessalines", at=list(VERT), move="attack")
    st.put("british-fleet", at=[-72.3, 19.9], move="sail")

    # 16 ── independence
    st.step("independence", "Independence, 1 January 1804", "1 January 1804",
            """On 1 January 1804, from Gonaïves, Dessalines declared the former colony independent and renamed it Haiti
            after the old Arawak name for the island. It became the first independent state in Latin America and the
            only one born of a successful slave rebellion. The proclamation was followed from February to April 1804 by
            a massacre of most of the remaining whites on Dessalines' order, killing some 3,000 to 5,000 people. The
            country, its farms wrecked, was to be rebuilt as a state of soldiers and bound plantation workers.""",
            date=when(1804, 1), camera={"center": [-72.5, 19.2], "zoom": 6.6},
            entities=[ent(*HAITI, role="the new state", show=True), ent("Jean-Jacques Dessalines", "Q212068", role="proclaimed independence"),
                      ent("Gonaïves", "Q852550", role="place of the declaration")])
    st.state("gonaives", active=True, state="founded")
    st.put("dessalines", at=list(GONAIVES), move="march", via=[(-72.25, 19.55), (-72.5, 19.5)])
    conj(st)
    st.hide("british-fleet")

    features = [
        city("cap", CAP, "Le Cap", name="Cap-Haïtien", qid="Q216835", kind="port"),
        city("pap", PAP, "Port-au-Prince", name="Port-au-Prince", qid="Q34261", kind="port"),
        city("jacmel", JACMEL, "Jacmel", name="Jacmel", qid="Q923362"),
        city("leogane", LEOGANE, "Léogâne"),
        city("jeremie", JEREMIE, "Jérémie", name="Jérémie", qid="Q986301", kind="port"),
        city("mole", MOLE, "Môle-Saint-Nicolas", kind="port"),
        city("gonaives", GONAIVES, "Gonaïves", name="Gonaïves", qid="Q852550"),
        city("tiburon", TIBURON, "Tiburon"),
        city("raphael", RAPHAEL, "Saint-Raphaël"),
        site("boiscaiman", BOIS, "Bois Caïman, 14 August 1791", "Bois Caïman", "Q3010371"),
        site("crete", CRETE, "Crête-à-Pierrot, March 1802", "Battle of Crête-à-Pierrot", "Q3486058"),
        site("vertieres", VERT, "Vertières, 18 November 1803", "Battle of Vertières", "Q2484240"),
        site("joux", JOUX, "Fort de Joux", "Fort de Joux", "Q1090706"),
        region("north-rising", "extent", "Northern Province in revolt, 1791",
               hull(CAP, (-72.7, 19.7), (-71.9, 19.55), (-72.35, 19.4), km=20), side="rebels"),
        region("south-rising", "extent", "Southern rising, 1791", hull(LEOGANE, JACMEL, PETIT, km=18), side="rebels"),
        region("rebel-third", "extent", "Rebel-held north, 1792 (a guess)",
               hull((-72.3, 19.52), GONAIVES, (-71.88, 19.55), (-72.0, 19.2), km=15), side="rebels"),  # keeps clear of Le Cap
        region("brit-jeremie", "front", "British at Jérémie", hull(JEREMIE, (-74.0, 18.55), km=25), side="britain"),
        region("brit-mole", "front", "British at Môle-Saint-Nicolas", hull(MOLE, (-73.2, 19.7), km=22), side="britain"),
        region("brit-pap", "front", "British around Port-au-Prince", hull(PAP, (-72.42, 18.68), km=15), side="britain"),  # Leogane stayed French
        region("rigaud-south", "extent", "Rigaud's south", hull(LESCAYES, JACMEL, TIBURON, (-73.3, 18.45), km=25), side="france"),
        march("voyage-fr", "Leclerc's expedition, 1802", sea_chain(VOY_FR), route_kind="voyage", side="france"),
        march("voyage-tou", "Toussaint taken to France, 1802", sea_chain(VOY_TOU), route_kind="voyage", side="france"),
    ]
    return st.doc(
        schema=3, slug="haitian-revolution", kind="war",
        entity={"name": "Haitian Revolution", "wikidata": "Q689128"},
        title="The Haitian Revolution, 1791-1804", date_label="1791–1804", year=1791,
        period={"start": {"year": 1791, "month": 8}, "end": {"year": 1804, "month": 1}},
        camera={"center": [-72.6, 19.1], "zoom": 6.4},
        intro="""On the night of 21 August 1791 the enslaved people of the north of Saint-Domingue, the richest colony in
        the Caribbean, rose against their masters. What followed was more than twelve years of war among rebels, free men of colour,
        white planters, republican commissioners, and the armies of Spain, Britain and Napoleonic France. The story
        follows the revolt from Bois Caïman, the emancipation decrees, the invasions and the rise of Toussaint Louverture
        to the French expedition of 1802, the renewed rising under Dessalines, the victory at Vertières and the
        declaration of independence at Gonaïves on 1 January 1804. It remains the only slave rebellion to have won a nation its independence.""",
        outcome="Haiti declared independence on 1 January 1804, the first independent nation in Latin America and the only one whose independence was won by a successful slave rebellion.",
        uncertainty="""Every unit path, the Atlantic crossings of Leclerc's fleet and of Toussaint, and all areas of control
        (the northern rising, the southern rising, the third of the colony in 1792, the British enclaves and Rigaud's
        south) are reconstructed from named towns. No exact site is recorded for the Bois Caïman ceremony (the
        woods near Le Cap, or the northern mountains), so its position is approximate. Sources differ on the date of the ceremony (14, 21 or 24 August), one critic doubts it took place at all, and
        casualty estimates vary widely.
        Toussaint's position before May 1794 and the British enclave dates are approximate.""",
        legend=[{"swatch": "#b91c1c", "label": "Rebels and Haitian army", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "France", "style": "fill"},
                {"swatch": "#dc2626", "label": "Britain", "style": "fill"},
                {"swatch": "#ca8a04", "label": "Spain", "style": "fill"},
                {"swatch": "#475569", "label": "Voyage (reconstructed)", "style": "line"}],
        sources=[{"title": "Haitian Revolution — Wikipedia", "url": "https://en.wikipedia.org/wiki/Haitian_Revolution", "kind": "web"},
                 {"title": "Battle of Crête-à-Pierrot — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Cr%C3%AAte-%C3%A0-Pierrot", "kind": "web"},
                 {"title": "Bois Caïman — Wikipedia", "url": "https://en.wikipedia.org/wiki/Bois_Ca%C3%AFman", "kind": "web"}],
        sides=[{"id": "rebels", "name": "Insurgents and Haitian army", "color": "#b91c1c", "polity": {"name": SD[0], "wikidata": SD[1]}},
               {"id": "france", "name": "France", "color": "#1d4ed8", "polity": {"name": PUB[0], "wikidata": PUB[1]}},
               {"id": "britain", "name": "Britain", "color": "#dc2626", "polity": {"name": GB[0], "wikidata": GB[1]}},
               {"id": "spain", "name": "Spain", "color": "#ca8a04", "polity": {"name": SPAIN[0], "wikidata": SPAIN[1]}}],
        units=[{"id": "rebels-n", "side": "rebels", "kind": "army", "label": "Insurgents of the north"},
               {"id": "rebels-s", "side": "rebels", "kind": "army", "label": "Romaine's insurgents"},
               {"id": "republic", "side": "france", "kind": "army", "label": "Republican commissioners' troops"},
               {"id": "british-fleet", "side": "britain", "kind": "fleet", "label": "British fleet"},
               {"id": "spain-army", "side": "spain", "kind": "army", "label": "Spanish army"},
               {"id": "toussaint", "side": "rebels", "kind": "army", "label": "Toussaint's army"},
               {"id": "rigaud", "side": "france", "kind": "army", "label": "Rigaud's army"},
               {"id": "french-fleet", "side": "france", "kind": "fleet", "label": "Leclerc's fleet"},
               {"id": "leclerc", "side": "france", "kind": "army", "label": "Leclerc's army"},
               {"id": "dessalines", "side": "rebels", "kind": "army", "label": "Dessalines' army"},
               {"id": "tou-ship", "side": "france", "kind": "ship", "label": "Ship carrying Toussaint"}],
        features=features,
    )
