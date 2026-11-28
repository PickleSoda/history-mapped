"""Philippine Revolution, 1896-1902 — map story builder (schema 3, war).
Sources: Wikipedia "Philippine Revolution" (sections Course of the Revolution, Revolution in Cavite, Tejeros Convention,
Execution of Bonifacio, Kakarong de Sili, Biak-na-Bato, Return to the Philippines, Renewal of the Struggle, Declaration of
Independence, Capture of Manila, First Philippine Republic), read through `brief` and `research`.
Anchors: town points from OSM/Wikidata via `places`; Hong Kong, Manila Bay, Biak-na-Bato approximate.
Reconstructed: all marches and sea passages, the areas held by the rebels, the Biak-na-Bato camp position."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

MANILA = (120.977, 14.596)
BALINTAWAK = (121.004, 14.657)
SANJUAN = (121.030, 14.604)
PASIG = (121.076, 14.561)
MORONG = (121.238, 14.515)
KAWIT = (120.900, 14.433)
IMUS = (120.937, 14.429)
TEJEROS = (120.855, 14.417)
TANZA = (120.857, 14.401)
NAIC = (120.764, 14.319)
MARAGONDON = (120.735, 14.274)
INDANG = (120.878, 14.196)
CAVITE = (120.909, 14.482)
PANDI = (120.957, 14.865)
MALOLOS = (120.811, 14.844)
SANFERNANDO = (120.687, 15.027)
BIAK = (121.050, 15.120)
HONGKONG = (114.170, 22.285)
LIPA = (121.164, 13.941)
BATANGAS = (121.059, 13.755)
ROSARIO = (121.206, 13.846)
SANTAMESA = (121.012, 14.603)
MONTALBAN = (121.14, 14.73)
BAY = (120.93, 14.49)

SPAIN = ("Spanish Empire", "Q29")
CAPT = ("Captaincy General of the Philippines", "Q2721139")
KAT = ("Katipunan", "Q673018")
BIAKREP = ("Republic of Biak-na-Bato", "Q575132")
FPR = ("First Philippine Republic", "Q1361989")
TEJ = ("Tejeros Convention", "Q13565027")

BONI = ("Andrés Bonifacio", "Q313604")
AGUI = ("Emilio Aguinaldo", "Q188939")
RIZAL = ("José Rizal", "Q1500")

# Overland, round the east of Spanish-held Manila (the source only says "northward, from one town to the next").
RET = [MARAGONDON, (120.95, 14.24), (121.03, 14.38), (121.045, 14.50), (121.12, 14.62), MONTALBAN, (121.08, 14.93), BIAK]
# Off the Zambales coast, south of Corregidor through the bay mouth, round Sangley Point.
SEA_IN = [(116.0, 19.5), (118.5, 16.8), (119.8, 15.0), (120.2, 14.4), (120.6, 14.33), (120.82, 14.50)]
SEA_OUT = [HONGKONG, *SEA_IN, CAVITE]


def build() -> dict:
    st = Story()

    st.step("discovery", "The Katipunan is discovered", "August 1896",
            """The Katipunan, a secret society founded in 1892, was exposed to the Spanish authorities in Manila in August 1896. Arrests followed, and Andrés Bonifacio called the members together at Balintawak and the neighbouring Kangkong and Pugad Lawin, in Caloocan. The Cry, with its tearing of tax certificates, is placed on different days and at different houses, and the Philippine government has endorsed two dates. By August 24 more than a thousand were gathered, and before the fighting Bonifacio reorganised the Katipunan into an open revolutionary government with himself as president.""",
            date=when(1896, 8, end=(1896, 8)), camera={"center": [121.0, 14.6], "zoom": 9.5},
            entities=[ent(*KAT, role="the secret society that rose", show=True), ent(*CAPT, role="Spanish colony", show=True),
                      ent(*BONI, role="Supremo of the Katipunan")])
    st.state("manila", active=True, state="held")
    st.state("balintawak", active=True)
    st.put("kat", start=list(BALINTAWAK), at=list(BALINTAWAK), state="ready")
    st.put("spmanila", start=list(MANILA), at=list(MANILA))

    st.step("manila", "Attack on Manila and San Juan del Monte", "August 29-30, 1896",
            """On the evening of August 29 hundreds of rebels attacked the Civil Guard post at Pasig, while Bonifacio gathered his men at San Juan del Monte and went for its powder magazine and the water station feeding Manila at about 4 a.m. on the 30th. The outnumbered Spaniards fought a delaying action until reinforcements came, then drove the rebels off with heavy losses. The usual account treats this as a single failed raid; some newer studies see a wider battle for Manila. The rebels never took the capital.""",
            date=when(1896, 8, end=(1896, 8)), camera={"center": [121.03, 14.6], "zoom": 10.5},
            entities=[ent(*KAT, show=True), ent(*CAPT, show=True), ent(*BONI, role="led the raid")])
    st.put("kat", at=list(SANJUAN), move="attack", mlabel="Raid on the powder magazine")
    st.state("sanjuan", active=True, state="contested")
    st.state("pasig", active=True)

    st.step("cavite", "Cavite and Bulacan rise", "September-December 1896",
            """The revolt spread beyond Manila. In Cavite the Magdalo and Magdiwang councils, under Baldomero Aguinaldo and Mariano Álvarez, won early set battles, among them Imus on September 1, the first victory of Edilberto Evangelista, the engineer who planned their defences, and later Binakayan and Dalahican. Emilio Aguinaldo's prestige rose with these victories. By December there were three centres of revolt: Cavite under Aguinaldo, Bulacan under Mariano Llanera and Morong under Bonifacio, who fought as a guerrilla leader. Governor-General Blanco had about 10,000 regulars by November.""",
            date=when(1896, 9, end=(1896, 12)), camera={"center": [121.0, 14.7], "zoom": 8.8},
            entities=[ent(*KAT, show=True), ent(*CAPT, show=True), ent(*AGUI, role="Magdalo commander in Cavite"),
                      ent("Cavite", "Q13785", role="province of the main rebel stronghold")])
    st.state("cavitezone", active=True, state="contested")
    st.state("imus", active=True)
    st.put("kat", start=list(SANJUAN), at=list(MORONG), move="march")
    st.put("cav", start=list(KAWIT), at=list(IMUS), move="advance", mlabel="Imus, September 1")
    st.put("bul", start=list(PANDI), at=list(PANDI))
    conj(st)

    st.step("rizal", "Rizal executed, Polavieja takes command", "December 1896 - January 1897",
            """José Rizal had written a manifesto in prison condemning the uprising, but the authorities suppressed it, and he was executed for rebellion on December 30, 1896. Camilo de Polavieja, who had replaced Blanco as governor-general, steadily gained ground with troops from Spain. On January 1, 1897, a large Spanish force under General José Olaguer Feliú destroyed the Kakarong de Sili fort in Pandi, Bulacan, where about 6,000 Katipuneros under Eusebio Roque had set up a republic. Counts of the dead differ: more than 3,000 in one account, 1,200 on the 1924 memorial.""",
            date=when(1896, 12, end=(1897, 1)), camera={"center": [121.0, 14.7], "zoom": 9.0},
            entities=[ent(*RIZAL, role="executed December 30, 1896"), ent(*CAPT, show=True),
                      ent("Bulacan", "Q13755", role="province of Kakarong de Sili")])
    st.state("kakarong", active=True, state="destroyed")
    st.put("spexp", start=list(MANILA), at=list(PANDI), move="advance", via=[(121.0, 14.75)])
    st.put("bul", state="routed")

    st.step("tejeros", "The Tejeros Convention", "December 1896 - March 1897",
            """An assembly at Imus on December 31 failed to settle who led the movement. On March 22, 1897, a second meeting at Tejeros chose officers for a revolutionary government. Bonifacio chaired it and lost: Aguinaldo, away fighting at Pasong Santol, became president, and Bonifacio's own election as Director of the Interior was questioned by Daniel Tirona, which led him to declare the vote void. Aguinaldo took his oath at Santa Cruz de Malabon (Tanza) the next day, while Bonifacio moved to Naic and issued the Acta de Tejeros.""",
            date=when(1897, 3, end=(1897, 3)), camera={"center": [120.85, 14.37], "zoom": 10.8},
            entities=[ent(*TEJ, role="the election of 22 March 1897"), ent(*AGUI, role="elected president"), ent(*BONI, role="repudiated the result")])
    st.state("tejeros", active=True)
    st.state("naic", active=True)
    st.put("kat", start=list(MORONG), at=list(NAIC), move="march", via=[(121.12, 14.58), (121.045, 14.50), (120.95, 14.36)])
    conj(st)
    st.put("cav", at=list(TANZA), move="march")

    st.step("imusfall", "Spain retakes Imus", "March-June 1897",
            """Reinforced with recruits from Spain, government troops took Imus on March 25, 1897, and General José de Lachambre, at the head of the expeditionary force, offered amnesty to those who would surrender. In May they captured Maragondon, pushing the rebel government to Mount Buntis. By June they had taken a string of smaller Cavite towns with little resistance, and the Spanish plans included gathering the rebels' relatives and friends in camps. Within a few months most of the Cavite heartland was lost.""",
            date=when(1897, 3, end=(1897, 6)), camera={"center": [120.85, 14.35], "zoom": 10.3},
            entities=[ent(*CAPT, show=True), ent("José de Lachambre", "Q3547487", role="Spanish field commander")])
    st.state("imus", state="captured", by="s")
    st.state("maragondon", active=True, state="captured", by="s")
    st.put("spexp", start=list(PANDI), at=list(IMUS), move="advance", via=[(120.98, 14.7), (121.0, 14.55), (120.98, 14.46)])
    st.put("cav", at=list(MARAGONDON), move="retreat")

    st.step("bonifacio", "The death of Bonifacio", "April-May 1897",
            """Aguinaldo's officers arrested Bonifacio after the Naic agreement and reports of abuses. On April 28 Colonel Agapito Bonzon's men attacked him at Limbon, in Indang, wounding him and his brother Procopio and killing Ciriaco. A war council sentenced Andrés and Procopio to death on May 10. Aguinaldo had favoured deporting them but yielded to pressure from Pío del Pilar and other officers. They were executed the same day at the foot of Mount Buntis near Maragondon. Apolinario Mabini later wrote that the killing smothered enthusiasm for the cause and hastened the failure of the rising in Cavite.""",
            date=when(1897, 4, end=(1897, 5)), camera={"center": [120.8, 14.27], "zoom": 11.2},
            entities=[ent(*BONI, role="tried and executed"), ent(*AGUI, role="president of the Tejeros government")])
    st.state("indang", active=True)
    st.note(MARAGONDON, "Bonifacio executed, 10 May 1897", "death")
    st.put("kat", at=list(INDANG), move="retreat", state="routed")

    st.step("biak", "Retreat to Biak-na-Bato", "June-November 1897",
            """Pushed out of Cavite, Aguinaldo and his men withdrew northward from town to town until they settled at Biak-na-Bato, in San Miguel de Mayumo, Bulacan. There they set up the Republic of Biak-na-Bato in November, under a constitution drafted by Isabelo Artacho and Felix Ferrer on the Cuban model. The camp's exact position is only roughly placed here. Some of Bonifacio's associates, such as Emilio Jacinto and Macario Sakay, never placed their commands under Aguinaldo's authority.""",
            date=when(1897, 6, end=(1897, 11)), camera={"center": [121.0, 14.8], "zoom": 8.6},
            entities=[ent(*BIAKREP, role="Aguinaldo's government in the mountains", show=True), ent(*AGUI, role="president of the republic")])
    st.state("biakcamp", active=True, state="held")
    st.state("cavitezone", active=False)
    st.hide("kat")
    st.put("cav", at=list(BIAK), move="retreat", via=RET[1:-1])
    st.state("routebiak", active=True, line=chain(RET))
    conj(st)

    st.step("pact", "The Pact of Biak-na-Bato", "December 1897",
            """Governor-General Fernando Primo de Rivera held that he could take Biak-na-Bato but could not end the rebellion, and offered terms. The lawyer Pedro Paterno shuttled between Manila and the camp for four months. The pact signed on December 14 and 15 provided for the surrender of arms, amnesty and the exile of the leaders, with an indemnity in three instalments. Accounts of the sum differ: 400,000 Mexican pesos in one, 800,000 by the reckoning of Aguinaldo and the historian Teodoro Agoncillo. Aguinaldo and his officers sailed into exile in Hong Kong with the first 400,000. Not all rebel generals complied, and armed clashes resumed.""",
            date=when(1897, 12, end=(1897, 12)), camera={"center": [117.0, 18.2], "zoom": 4.6},
            entities=[ent("Pact of Biak-na-Bato", "Q2268076", role="the truce"), ent(*BIAKREP, show=True), ent("Fernando Primo de Rivera", "Q608679", role="Spanish governor-general")])
    # The source does not say by which road and port the exiles left, so no route is drawn.
    st.hide("cav")
    st.put("junta", at=list(HONGKONG))
    st.state("hongkong", active=True)

    st.step("manilabay", "Dewey destroys the Spanish fleet", "May 1, 1898",
            """With the Spanish-American War begun, Commodore George Dewey brought the US Asiatic Squadron from the China coast to Manila Bay and destroyed the Spanish squadron at the Battle of Manila Bay on May 1, 1898. The American victory changed the position of the exiles in Hong Kong, who met on May 4 and agreed that Aguinaldo should go home to lead a renewed struggle, with American help arranged through the consuls. Dewey's route from Hong Kong is drawn schematically.""",
            date=when(1898, 5, end=(1898, 5)), camera={"center": [117.0, 18.0], "zoom": 4.6},
            entities=[ent("Battle of Manila Bay", "Q528550", role="American naval victory"), ent("George Dewey", "Q467093", role="US commodore"),
                      ent("Spanish–American War", "Q12583", role="the wider war")])
    st.put("usfleet", start=list(HONGKONG), at=list(BAY), move="sail", via=[*SEA_IN, (120.92, 14.535)])
    conj(st)
    st.state("manilabay", active=True)

    st.step("return", "Aguinaldo returns", "May 17-24, 1898",
            """Aguinaldo left Hong Kong on May 17 aboard the American revenue cutter USS McCulloch and reached Cavite on May 19. He met Dewey aboard the Olympia. Aguinaldo later said Dewey promised that the United States wanted no colonies and would recognise independence; Dewey denied making any official commitment. Arms bought in Hong Kong were landed, and on May 24 Aguinaldo announced that he was taking command of all Filipino forces under a dictatorial government, to give way later to an elected president. The two men's accounts of their talks differ.""",
            date=when(1898, 5, end=(1898, 5)), camera={"center": [118.0, 17.5], "zoom": 4.8},
            entities=[ent(*AGUI, role="returned from exile"), ent("Spanish–American War", "Q12583", role="the wider war"), ent("Cavite", "Q13785", role="province where he landed")])
    st.state("routesea", active=True, line=sea_chain(SEA_OUT))
    st.put("junta", at=list(CAVITE), move="sail", via=SEA_OUT[1:-1])
    conj(st)
    st.state("caviteport", active=True, state="contested")

    st.step("uprising", "Luzon rises again", "May-June 1898",
            """After unloading the arms, Aguinaldo issued proclamations and ordered the Cavite shipyard at Dalahican occupied. On May 21 he called for a general rising at noon on May 31. Filipino volunteers deserted the Spanish army. Within a week the rebels held Imus, Parañaque, Bacoor and Las Piñas and about 5,000 prisoners; in Pampanga they took San Fernando and Macabebe. By June nearly all of Luzon, apart from Manila and the port of Cavite, was in Filipino hands and Manila was besieged.""",
            date=when(1898, 5, end=(1898, 6)), camera={"center": [121.0, 14.5], "zoom": 8.4},
            entities=[ent(*AGUI, role="leader of the renewed uprising"), ent(*CAPT, show=True), ent("Manila", "Q1461", role="besieged capital")])
    st.state("northfree", active=True, state="held")
    st.state("southfree", active=True, state="held")
    st.state("manila", state="contested")
    st.hide("junta")
    st.put("cav", start=list(KAWIT), at=list(MANILA), move="advance", state="engaged", mlabel="Siege of Manila", via=[(120.94, 14.43), (120.99, 14.47), (121.0, 14.54)])
    st.put("bul", start=list(PANDI), at=list(SANFERNANDO), move="march", state="ready", via=[(120.8, 14.95)])
    st.hide("spexp")
    conj(st)

    st.step("independence", "Independence proclaimed at Kawit", "June 12, 1898",
            """On June 12, 1898, Aguinaldo proclaimed Philippine independence at his house in Cavite El Viejo, now Kawit. Ambrosio Rianzares Bautista wrote the declaration and read it in Spanish; the flag, first raised in victory at Alapan on May 28, was unfurled again, and the national anthem was played for the first time. Under Apolinario Mabini's urging the dictatorship became a revolutionary government on June 23. Neither Spain nor the United States recognised the declaration, and the American generals grew suspicious of Aguinaldo's intentions.""",
            date=when(1898, 6, end=(1898, 6)), camera={"center": [120.9, 14.45], "zoom": 10.8},
            entities=[ent("Philippine Declaration of Independence", "Q69772", role="12 June 1898"), ent("Kawit", "Q62755", role="the proclamation site"), ent(*AGUI, role="proclaimed independence")])
    st.state("kawit", active=True, state="founded")

    st.step("fallmanila", "Manila surrenders to the Americans", "August-September 1898",
            """The Eighth Army Corps under Major General Wesley Merritt arrived and, by a secret arrangement among Dewey, Merritt and the acting governor-general Fermín Jáudenes, the Spanish agreed to a staged battle and surrender of Intramuros. On August 13 the Americans took the city; Filipino troops made their own attack. Aguinaldo asked for a joint occupation, but Washington ordered that the Americans alone hold Manila, and after further talks the Filipino forces withdrew from the city on September 15. The exclusion was deeply resented.""",
            date=when(1898, 8, end=(1898, 9)), camera={"center": [120.98, 14.58], "zoom": 10.6},
            entities=[ent("Wesley Merritt", "Q889233", role="US commander"), ent("Manila", "Q1461", role="surrendered 13 August"), ent(*CAPT, show=True)])
    st.state("manila", state="captured", by="u")
    st.put("us", start=list(CAVITE), at=list(MANILA), move="landing", state="engaged")
    st.put("cav", at=list(PASIG), move="retreat")
    st.put("spmanila", state="captured", by="u")

    st.step("malolos", "The republic at Malolos", "September 1898 - January 1899",
            """The revolutionary government held elections and the Malolos Congress met at Barasoain Church in Malolos on September 15. It drafted the Malolos Constitution, which Aguinaldo signed on January 21, 1899 after changes demanded by Mabini. Two days later the Philippine Republic was inaugurated at Malolos with Aguinaldo as president. In December 1898 the Treaty of Paris between Spain and the United States transferred the islands, a settlement to which the Filipinos were not party.""",
            date=when(1898, 9, end=(1899, 1)), camera={"center": [120.9, 14.75], "zoom": 9.3},
            entities=[ent(*FPR, role="Malolos republic", show=True), ent("Treaty of Paris (1898)", "Q847137", role="Spain cedes the islands")])
    st.state("malolos", active=True, state="founded")
    st.hide("spmanila")
    st.put("cav", at=list(MALOLOS), move="march", via=[(121.0, 14.7)])

    st.step("war", "The Philippine-American War begins", "February-June 1899",
            """On February 4, 1899, an American sentry patrolling between the Filipino and American lines round Manila shot a Filipino soldier, and the fire that was returned grew into a second battle for Manila and a new war. Aguinaldo sent word that the firing had been against his orders; by his account General Elwell Otis replied that the fighting, having begun, must go on, and on June 2 the republic formally declared war. The revolution against Spain thus turned into the war with the United States, which the American side counted as an insurrection.""",
            date=when(1899, 2, end=(1899, 6)), camera={"center": [120.98, 14.7], "zoom": 9.4},
            entities=[ent("Philippine–American War", "Q214456", role="the successor conflict"), ent(*FPR, show=True)])
    st.state("manila", state="contested")
    st.put("us", at=list(MANILA), state="engaged")
    st.put("cav", at=list(SANTAMESA), move="advance", state="engaged", mlabel="Battle of Manila, Feb 1899", via=[(120.97, 14.67)])
    conj(st)

    st.step("malvar", "Malvar's surrender in Batangas", "April 1902",
            """Aguinaldo was captured on March 23, 1901 and pledged allegiance to the United States in April, but the war went on. General Miguel Malvar took over the leadership and reorganised the forces of southern Luzon. From January 1902 General J. Franklin Bell's scorched-earth campaign in Batangas wore them down, and on April 16, 1902 Malvar surrendered to Bell at Rosario. A 2002 proclamation by the Philippine president dates the end of the war to that surrender; the United States ended its military government on July 2 and proclaimed an amnesty on July 4.""",
            date=when(1902, 4, end=(1902, 7)), camera={"center": [121.0, 14.1], "zoom": 8.4},
            entities=[ent("Miguel Malvar", "Q954412", role="surrendered April 16, 1902"), ent("Philippine–American War", "Q214456", role="the successor conflict")])
    st.hide("cav")
    st.hide("us")
    st.hide("usfleet")
    st.hide("bul")
    st.state("northfree", active=False)
    st.state("southfree", active=False)
    st.put("malvar", start=list(LIPA), at=list(ROSARIO), state="routed")
    st.state("rosario", active=True)

    features = [
        city("manila", MANILA, "Manila", name="Manila", qid="Q1461", kind="city"),
        city("balintawak", BALINTAWAK, "Balintawak", name="Balintawak", kind="town"),
        city("sanjuan", SANJUAN, "San Juan del Monte", name="San Juan del Monte", kind="town"),
        city("pasig", PASIG, "Pasig", name="Pasig", kind="town"),
        city("imus", IMUS, "Imus", name="Imus", kind="town"),
        city("tejeros", TEJEROS, "Tejeros", name="Tejeros", kind="village"),
        city("naic", NAIC, "Naic", name="Naic", kind="town"),
        city("maragondon", MARAGONDON, "Maragondon", name="Maragondon", kind="town"),
        city("indang", INDANG, "Indang", name="Indang", kind="town"),
        city("kawit", KAWIT, "Kawit", name="Kawit", qid="Q62755", kind="town"),
        city("caviteport", CAVITE, "Cavite", name="Cavite City", kind="port"),
        city("malolos", MALOLOS, "Malolos", name="Malolos", kind="town"),
        city("lipa", LIPA, "Lipa", name="Lipa", kind="town"),
        city("rosario", ROSARIO, "Rosario", name="Rosario, Batangas", kind="town"),
        city("hongkong", HONGKONG, "Hong Kong", name="Hong Kong", kind="port"),
        site("kakarong", PANDI, "Kakarong de Sili", "Kakarong de Sili", None),
        site("biakcamp", BIAK, "Biak-na-Bato (approximate)", "Biak-na-Bato", None),
        site("manilabay", BAY, "Battle of Manila Bay, 1898", "Battle of Manila Bay", "Q528550"),
        region("cavitezone", "front", "Rebel-held Cavite", hull(KAWIT, IMUS, TEJEROS, NAIC, INDANG, MARAGONDON, km=4), side="k"),
        region("northfree", "extent", "Rebel-held central Luzon, June 1898", hull(MALOLOS, SANFERNANDO, BIAK, MONTALBAN, (121.1, 15.3), km=6), side="k"),
        region("southfree", "extent", "Rebel-held southern Luzon, June 1898", hull(IMUS, INDANG, LIPA, BATANGAS, MORONG, km=5), side="k"),
        march("routebiak", "Retreat to Biak-na-Bato, 1897", chain(RET), route_kind="campaign"),
        march("routesea", "Aguinaldo's passage Hong Kong to Cavite, 1898", sea_chain(SEA_OUT), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="philippine-revolution", kind="war",
        entity={"name": "Philippine Revolution", "wikidata": "Q422082"},
        title="Philippine Revolution, 1896-1902", date_label="1896-1902", year=1896,
        period={"start": {"year": 1896, "month": 8}, "end": {"year": 1902, "month": 7}},
        camera={"center": [120.9, 14.8], "zoom": 8.2},
        intro="""The Philippine Revolution was the rising of the Katipunan, a secret society led by Andrés Bonifacio, against three centuries of Spanish rule. It broke out near Manila in August 1896 after the society was discovered, failed against the capital, and found its strength in Cavite under Emilio Aguinaldo, where a quarrel over leadership ended in Bonifacio's execution in 1897. The rebels fell back to Biak-na-Bato and accepted a paid exile in December 1897. American victory at Manila Bay brought Aguinaldo home in May 1898, and within weeks almost all of Luzon was in rebel hands. Independence was proclaimed on June 12, but the Americans took Manila and the islands, and the revolution turned into the Philippine-American War.""",
        outcome="Spanish rule collapsed outside Manila and independence was declared in 1898, but Spain ceded the islands to the United States and the republic was fought down by 1902.",
        uncertainty="""Routes, the retreat to Biak-na-Bato and Aguinaldo's passage from Hong Kong are reconstructed; the road and port by which the exiles left in December 1897 are not drawn. The rebel-held areas of 1896 and 1898 are rough hulls round named towns, not borders; the Biak-na-Bato camp and Manila Bay point are approximate. The Cry of Balintawak or Pugad Lawin has several proposed dates and places. Whether the August 1896 attack was a single raid on San Juan del Monte or part of a wider battle for Manila is debated. The dead at Kakarong de Sili are given as more than 3,000 or 1,200. The Biak-na-Bato indemnity is given as 400,000 or 800,000 Mexican pesos, and Aguinaldo's companions in exile as eighteen or twenty-five. Dewey's and Aguinaldo's accounts of their talks differ.""",
        legend=[{"swatch": "#b91c1c", "label": "Katipunan and republic", "style": "fill"},
                {"swatch": "#ca8a04", "label": "Spanish forces", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "American forces", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Route (reconstructed)", "style": "line"}],
        sources=[{"title": "Philippine Revolution - Wikipedia", "url": "https://en.wikipedia.org/wiki/Philippine_Revolution", "kind": "web"},
                 {"title": "Pact of Biak-na-Bato - Wikipedia", "url": "https://en.wikipedia.org/wiki/Pact_of_Biak-na-Bato", "kind": "web"},
                 {"title": "José Rizal - Wikipedia", "url": "https://en.wikipedia.org/wiki/Jos%C3%A9_Rizal", "kind": "web"},
                 {"title": "Emilio Aguinaldo - Wikipedia", "url": "https://en.wikipedia.org/wiki/Emilio_Aguinaldo", "kind": "web"},
                 {"title": "First Philippine Republic - Wikipedia", "url": "https://en.wikipedia.org/wiki/First_Philippine_Republic", "kind": "web"},
                 {"title": "Miguel Malvar - Wikipedia", "url": "https://en.wikipedia.org/wiki/Miguel_Malvar", "kind": "web"}],
        sides=[{"id": "k", "name": "Katipunan and Philippine republic", "color": "#b91c1c", "polity": {"name": KAT[0], "wikidata": KAT[1]}},
               {"id": "s", "name": "Spain", "color": "#ca8a04", "polity": {"name": CAPT[0], "wikidata": CAPT[1]}},
               {"id": "u", "name": "United States", "color": "#1d4ed8"}],
        units=[{"id": "kat", "side": "k", "kind": "army", "label": "Bonifacio's Katipuneros"},
               {"id": "cav", "side": "k", "kind": "army", "label": "Aguinaldo's army"},
               {"id": "bul", "side": "k", "kind": "army", "label": "Bulacan and central Luzon rebels"},
               {"id": "malvar", "side": "k", "kind": "army", "label": "Malvar's command"},
               {"id": "junta", "side": "k", "kind": "expedition", "label": "Aguinaldo and the exiles"},
               {"id": "spmanila", "side": "s", "kind": "army", "label": "Manila garrison"},
               {"id": "spexp", "side": "s", "kind": "army", "label": "Spanish field army"},
               {"id": "usfleet", "side": "u", "kind": "fleet", "label": "Dewey's squadron"},
               {"id": "us", "side": "u", "kind": "army", "label": "US Eighth Army Corps"}],
        features=features,
    )
