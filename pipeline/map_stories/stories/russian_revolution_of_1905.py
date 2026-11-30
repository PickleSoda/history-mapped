"""Russian Revolution of 1905, 1905-1907 - map story builder (schema 3, event).
Sources: the Wikipedia articles on the Russian Revolution of 1905, the Moscow uprising of 1905, the battleship
Potemkin and the Chita Republic, read through `brief` and `research`.
Anchors: city points from Wikidata P625 or OSM centres (`places`); Tendra Spit, Ostrowiec and Zaglebie from OSM.
Reconstructed (conjectural): the strike-spread line, the strike-area hulls, the Baltic unrest hull, the Potemkin route
and the punitive column's path; the positions of troops and crowds are schematic."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain

SPB = (30.317, 59.95)
PUTILOV = (30.26, 59.88)
WINTER = (30.314, 59.940)
MOSCOW = (37.618, 55.751)
PRESNYA = (37.56, 55.762)
WARSAW = (21.011, 52.23)
LODZ = (19.479, 51.773)
RIGA = (24.107, 56.948)
TALLINN = (24.757, 59.437)
TAMPERE = (23.762, 61.498)
HELSINKI = (24.944, 60.167)
IVANOVO = (40.963, 57.009)
ODESA = (30.733, 46.484)
CONSTANTA = (28.651, 44.177)
SEVASTOPOL = (33.523, 44.605)
KYIV = (30.524, 50.45)
KHARKIV = (36.231, 49.9925)
ROSTOV = (39.71, 47.222)
TBILISI = (44.80, 41.69)
BAKU = (49.835, 40.367)
CHITA = (113.50, 52.033)
KISHINEV = (28.832, 47.025)
RUJIENA = (25.33, 57.90)
JELGAVA = (23.72, 56.65)
PARNU = (24.50, 58.38)
LIEPAJA = (21.01, 56.51)
KULDIGA = (21.97, 56.97)
CESIS = (25.27, 57.31)
HAAPSALU = (23.54, 58.94)
RAKVERE = (26.36, 59.35)
VALGA = (26.05, 57.78)
TUKUMS = (23.16, 56.97)
TENDRA = (31.80, 46.12)
OSTROWIEC = (21.40, 50.94)
ZAGLEBIE = (19.20, 50.32)

SPREAD1 = [SPB, (27.0, 58.3), RIGA]
SPREAD2 = [RIGA, (22.5, 54.6), WARSAW]
SPREAD3 = [WARSAW, (26.0, 51.2), KYIV, KHARKIV, ROSTOV, (42.0, 44.0), TBILISI]
POT = [TENDRA, ODESA, (30.2, 45.4), CONSTANTA]
PUNI = [RIGA, (24.8, 57.4), RUJIENA]
POLAND_AREA = hull(WARSAW, LODZ, ZAGLEBIE, OSTROWIEC, km=30)
# Estonia, northern Livonia (Rujiena-Parnu line) and Courland as three land hulls, so the Gulf of Riga stays open
BALTIC_AREA = merge_rings(hull(TALLINN, HAAPSALU, PARNU, RUJIENA, VALGA, RAKVERE, km=15),
                          hull(PARNU, RUJIENA, VALGA, CESIS, RIGA, km=15),
                          hull(RIGA, TUKUMS, KULDIGA, LIEPAJA, JELGAVA, km=15))

EMPIRE = ("Russian Empire", "Q34266")
POLAND = ("Congress Poland", "Q221457")


def build() -> dict:
    st = Story()
    st.step("sunday", "Putilov strike and Bloody Sunday", "Dec 1904 - Jan 1905", """A strike at the Putilov works in December 1904 drew sympathy strikes across St Petersburg that raised the number of strikers to 150,000 in 382 factories, and by 21 January the city had no electricity. On Sunday 22 January (9 January in the old calendar) the priest Georgy Gapon led a great procession towards the Winter Palace to hand the tsar a petition. Troops guarding the palace fired on it. Witte put the dead at about 200; other estimates reach 1,000. Many scholars take the shooting as the start of the active phase of the revolution.""",
            date=when(1905, 1, end=(1905, 1)), camera={"center": [30.3, 59.9], "zoom": 8.5},
            entities=[ent(*EMPIRE, role="ruled by Nicholas II", show=True),
                      ent("Bloody Sunday (1905)", "Q185642", role="the shooting"),
                      ent("Georgy Gapon", "Q299681", role="led the procession"),
                      ent("Nicholas II", "Q40787", role="tsar")])
    st.state("spb", active=True)
    st.state("putilov", active=True)
    st.state("palace", active=True, state="contested")
    st.put("procession", start=list(PUTILOV), at=list(WINTER), move="march")
    conj(st)

    st.step("january", "Strikes across the empire", "Late January 1905", """News of the shooting set off strikes in the industrial centres. Polish socialists, both the PPS and the SDKPiL, called a general strike, and by the end of January over 400,000 workers in Russian Poland were out. In Riga troops fired on demonstrators on 26 January; the dead are counted as 130 in one account and as 73 in another. A few days later over 100 strikers were shot in Warsaw. Strikes also reached Finland and the Baltic coast.""",
            date=when(1905, 1, end=(1905, 2)), camera={"center": [27.0, 56.0], "zoom": 4.6},
            entities=[ent(*EMPIRE, show=True), ent(*POLAND, role="400,000 strikers", show=True),
                      ent("Polish Socialist Party", "Q210431", role="called a general strike"),
                      ent("Social Democracy of the Kingdom of Poland and Lithuania", "Q967759", role="called a general strike")])
    st.hide("procession")
    st.state("strikecore", active=True, area=hull(SPB, RIGA, WARSAW, LODZ, km=40))
    st.state("spread", active=True, line=chain(SPREAD1, SPREAD2))
    st.state("riga", active=True, state="contested")
    st.state("warsaw", active=True, state="contested")
    st.put("troopswarsaw", at=list(WARSAW))

    st.step("spring", "The Caucasus and the Urals", "February - April 1905", """The Caucasus was on strike by February and the Urals and lands beyond by April. In March all higher academic institutions were closed for the rest of the year, which pushed radical students into the strikes. Grand Duke Sergei Alexandrovich was assassinated on 17 February, and on 2 March the tsar issued the Bulygin Rescript promising a consultative assembly. Mounting defeats in the war with Japan, at Mukden and Port Arthur, fed unrest among reservists.""",
            date=when(1905, 2, end=(1905, 4)), camera={"center": [37.0, 52.0], "zoom": 3.6},
            entities=[ent(*EMPIRE, show=True),
                      ent("Grand Duke Sergei Alexandrovich of Russia", "Q248900", role="assassinated 17 February"),
                      ent("Russo-Japanese War", "Q159950", role="the war and its defeats")])
    st.state("strikecore", area=hull(SPB, RIGA, WARSAW, KYIV, KHARKIV, ROSTOV, MOSCOW, km=40))
    st.state("strikecaucasus", active=True, area=hull(ROSTOV, TBILISI, BAKU, km=40))
    st.state("spread", line=chain(SPREAD1, SPREAD2, SPREAD3))
    st.state("tbilisi", active=True, state="contested")
    st.state("baku", active=True, state="contested")
    st.hide("troopswarsaw")

    st.step("ivanovo", "The Ivanovo strike", "May - July 1905", """In the textile town of Ivanovo, nicknamed the Russian Manchester, the local revolutionaries were overwhelmingly Bolshevik. Their leadership called a strike on 11 May, and next day the mills stopped. On 13 May 40,000 workers gathered before the Administration Building to hand over their demands, and on 14 and 15 May they elected delegates for each mill to negotiate. Cossacks broke up a meeting on 3 June, a mill was burned, and the police chief resigned on 9 June. Workers agreed to go back on 1 July. The episode is known as the Ivanovo Soviet.""",
            date=when(1905, 5, end=(1905, 7)), camera={"center": [40.0, 56.5], "zoom": 6.0},
            entities=[ent(*EMPIRE, show=True), ent("Bolsheviks", "Q83372", role="most of Ivanovo's revolutionaries")])
    st.state("ivanovo", active=True, state="contested")
    st.state("moscow", active=True)

    st.step("lodz", "Peasants and the Lodz rising", "June - July 1905", """In June and July 1905 there were many peasant uprisings in which peasants seized land and tools. Only one landlord was recorded killed, while 50 deaths were recorded among peasants outside the commune. In Congress Poland the unrest culminated in the Lodz insurrection of June 1905. Poland stayed at the vanguard of the movement until November, and 93.2 percent of its industrial workers struck in 1905. Further south the Ostrowiec and Zaglebie republics were proclaimed, until martial law restored tsarist control there.""",
            date=when(1905, 6, end=(1905, 7)), camera={"center": [21.5, 51.5], "zoom": 6.2},
            entities=[ent(*POLAND, role="centre of the unrest", show=True), ent("Lodz", "Q580", role="city of the June insurrection")])
    st.state("lodz", active=True, state="contested")
    st.state("polandrising", active=True, area=POLAND_AREA)

    st.step("potemkin", "Mutiny on the Potemkin", "June - July 1905", """There were naval mutinies in 1905 at Sevastopol, Vladivostok and Kronstadt, peaking in June with the battleship Potemkin. On 27 June, at gunnery practice near Tendra Spit, her crew refused rotten meat and rose against their officers, then sailed to Odesa, where a general strike had been called. After voyages to Constanta and the Crimea, the mutineers surrendered the ship to the Romanian authorities at Constanta on 8 July in return for asylum, and Romania handed her back to Russia the next day. The mutinies were disorganised and quickly crushed, and the armed forces largely stayed loyal.""",
            date=when(1905, 6, end=(1905, 7)), camera={"center": [31.0, 45.5], "zoom": 6.0},
            entities=[ent(*EMPIRE, show=True), ent("Odesa", "Q1874", role="the mutineers' first port, on strike"),
                      ent("Sevastopol", "Q7525", role="naval base, also mutinous in 1905")])
    st.state("odesa", active=True, state="contested")
    st.state("constanta", active=True)
    st.state("polandrising", active=False)
    st.state("potemkinroute", active=True, line=sea_chain(POT))
    st.put("potemkin", start=list(TENDRA), at=list(CONSTANTA), move="sail", via=POT[1:-1])
    conj(st)

    st.step("october", "The October general strike", "October 1905", """A railway strike that began on 21 October (8 October in the old calendar) grew into a general strike in St Petersburg and Moscow. Workers set up councils, among them the St Petersburg Soviet of Workers' Deputies, which mixed Bolsheviks and Mensheviks; Trotsky pressed strike action in more than 200 factories. By 26 October over 2 million workers were out and almost no railway ran. Growing ethnic strife across the Caucasus also brought Armenian-Tatar massacres that heavily damaged its cities and the Baku oilfields.""",
            date=when(1905, 10, end=(1905, 10)), camera={"center": [36.0, 54.0], "zoom": 3.8},
            entities=[ent(*EMPIRE, show=True), ent("Saint Petersburg Soviet", "Q2907485", role="workers' council"),
                      ent("Leon Trotsky", "Q33391", role="strike leader")])
    st.hide("potemkin")
    st.state("potemkinroute", active=False)
    st.state("strikecore", state="peak", area=hull(SPB, RIGA, WARSAW, KYIV, KHARKIV, ROSTOV, MOSCOW, IVANOVO, km=60))
    st.state("strikecaucasus", state="peak")

    st.step("manifesto", "The October Manifesto", "30 October 1905", """The tsar signed on 30 October the manifesto drafted by Witte and Alexis Obolenskii. It granted basic civil rights, allowed political parties, widened the franchise towards universal suffrage and made the Duma the central legislative body. Nicholas said he acted to avoid a massacre and because he lacked the force for alternatives; he regretted it, saying he felt sick with shame. Crowds cheered in the main cities and the strikes ended, but radical socialists called for an armed rising, and there was a conservative backlash, with right-wing attacks on strikers, left-wingers and Jews. In October anti-tsarist protests also turned on the Jews of Kishinev in a pogrom.""",
            date=when(1905, 10, end=(1905, 10)), camera={"center": [32.0, 55.0], "zoom": 4.2},
            entities=[ent(*EMPIRE, role="issued the manifesto", show=True), ent("Sergei Witte", "Q155329", role="drafted it"),
                      ent("Nicholas II", "Q40787", role="signed it"), ent("State Duma", "Q1649453", role="promised legislature"),
                      ent("Dmitri Trepov", "Q2599683", role="governor general of St Petersburg")])
    st.state("strikecore", state="recovered")
    st.state("strikecaucasus", state="recovered")
    st.state("kishinev", active=True)

    st.step("baltic", "Finland and the Baltic provinces", "October - December 1905", """In Finland the Social Democrats organised a general strike from 30 October to 6 November; Red Guards were formed and the Red Declaration was published in Tampere, and the revolution replaced the four Estates with a modern parliament. In Tallinn troops fired on a street meeting on 29 October, killing 94. In Latvia the focus had moved to the countryside and parishes elected their own bodies; in autumn armed conflict with the Baltic German nobility began. Martial law came in Courland in August and in Livonia in late November.""",
            date=when(1905, 10, end=(1905, 12)), camera={"center": [24.5, 58.5], "zoom": 5.6},
            entities=[ent(*EMPIRE, show=True), ent("Tallinn", "Q1770", role="29 October shooting"), ent("Riga", "Q1773", role="Latvian centre")])
    st.state("strikecore", active=False)
    st.state("strikecaucasus", active=False)
    st.state("spread", active=False)
    st.state("balticunrest", active=True, area=BALTIC_AREA)
    st.state("tallinn", active=True, state="contested")
    st.state("tampere", active=True)
    st.state("helsinki", active=True)

    st.step("sevastopol", "Sevastopol and the Chita Republic", "November 1905 - January 1906", """In November a rising at Sevastopol, headed by the retired naval lieutenant Pyotr Schmidt, was partly aimed at the government and partly undirected; it was put down only after a fierce battle. Far to the east, striker committees and soldiers back from Manchuria took the Trans-Baikal railroad. At Chita a Soviet of Soldiers' and Cossacks' Deputies, headed from 22 November by Anton Kostiushko-Voliuzhanich, took the city and declared a republic in December. The tsar sent loyal troops along the Trans-Siberian Railway, and they occupied Chita on 22 January 1906.""",
            date=when(1905, 11, end=(1906, 1)), camera={"center": [34.0, 47.0], "zoom": 5.0},
            entities=[ent(*EMPIRE, show=True), ent("Chita Republic", "Q3456394", role="Soviet republic, 1905-06"),
                      ent("Sevastopol", "Q7525", role="November uprising")])
    st.state("sevastopol", active=True, state="contested")
    st.hide("troopswarsaw")

    st.step("moscow", "The Moscow Uprising", "7 - 18 December 1905", """The climax came in Moscow, where thousands of workers took up arms from 7 to 18 December, centred on the Presnensky district. Lenin had called for an armed uprising, and the arrest of the St Petersburg Soviet on 3 December was the final provocation. Barricades went up, and by 12 December six of seven railway stations were in revolutionary hands, but not the Nikolayevsky station: through it the Semyonovsky Regiment arrived from St Petersburg on 15 December, and on 17 December Presnya was shelled. 35 soldiers and 1,059 rebels were killed. The defeat provoked a swift counter-revolution that lasted until 1907.""",
            date=when(1905, 12, end=(1905, 12)), camera={"center": [37.6, 55.76], "zoom": 10.0},
            entities=[ent("Moscow Uprising of 1905", "Q4156944", role="armed rising"), ent(*EMPIRE, show=True),
                      ent("Russian Social Democratic Labour Party", "Q204911", role="its Bolsheviks and Mensheviks fought"),
                      ent("Semyonovsky Regiment", "Q2001351", role="crushed the rising")])
    st.state("moscow", state="contested")
    st.state("presnya", active=True, state="contested")
    st.put("troopsmoscow", at=[37.617, 55.752])
    st.put("insurgents", start=[37.54, 55.77], at=list(PRESNYA), move="march")
    conj(st)

    st.step("punish", "Punitive expeditions", "December 1905 - 1906", """The government answered with repression. In mid-December special punitive expeditions went into Latvia and executed 1,170 people without trial and burned 300 peasant homes; thousands were exiled to Siberia. In Estonia martial law fell on Tallinn in December, 160 manors had been looted and about 400 workers and peasants were killed by the army. Executions of civilians rose sharply in the revolutionary years, and the figures do not count summary killings by punitive detachments.""",
            date=when(1905, 12, end=(1906, 6)), camera={"center": [24.5, 57.6], "zoom": 6.0},
            entities=[ent(*EMPIRE, role="sent the expeditions", show=True), ent("Imperial Russian Army", "Q1078222", role="punitive detachments")])
    st.hide("troopsmoscow")
    st.hide("insurgents")
    st.state("balticunrest", state="recovered")
    st.state("riga", state="held")
    st.put("punitive", start=list(RIGA), at=list(RUJIENA), move="march", via=PUNI[1:-1])
    conj(st)

    st.step("duma", "A Duma and the Sveaborg mutiny", "1906", """The Duma promised in October met in 1906 under the new constitution, with limited powers; in July Nicholas dissolved it after 73 days and made Pyotr Stolypin prime minister in place of Witte. On 30 July (17 July in the old calendar) 1906 artillerymen and engineers rose in the fortress of Sveaborg at Helsinki, and the Finnish Red Guards backed them with a general strike. Loyal troops and Baltic Fleet ships put it down within 60 hours. Strikes declined in 1906 and 1907, though larger strikes still happened more often in Poland than elsewhere.""",
            date=when(1906, 7, end=(1906, 7)), camera={"center": [28.0, 58.0], "zoom": 4.6},
            entities=[ent(*EMPIRE, role="a constitutional monarchy now", show=True), ent("State Duma", "Q1649453", role="first elected legislature"),
                      ent("Sergei Witte", "Q155329", role="replaced as prime minister"),
                      ent("Pyotr Stolypin", "Q138487", role="new prime minister")])
    st.state("helsinki", state="contested")
    st.state("balticunrest", active=False)
    st.hide("punitive")

    st.step("end", "Stolypin's law and the end", "1907", """Mass strikes and protests declined in 1906 and 1907, while combat groups turned to assassinations and robberies. In June 1907 the second Duma was dissolved and an electoral law favouring the propertied class was decreed. Under Stolypin's law the pro-autonomy Ukrainian deputies lost their seats, and the government repressed the Ukrainian press that had sprung up in Kyiv, Kharkiv and other cities. The revolution is dated as ending on 16 June 1907.""",
            date=when(1907, 6, end=(1907, 6)), camera={"center": [32.0, 54.0], "zoom": 3.6},
            entities=[ent(*EMPIRE, show=True), ent("State Duma", "Q1649453", role="curbed in 1907"),
                      ent("Pyotr Stolypin", "Q138487", role="his electoral law, 1907")])
    st.state("kyiv", active=True)
    st.state("kharkiv", active=True)

    cities = [
        city("spb", SPB, "St Petersburg", name="Saint Petersburg", qid="Q656"),
        city("moscow", MOSCOW, "Moscow", name="Moscow", qid="Q649"),
        city("warsaw", WARSAW, "Warsaw", name="Warsaw", qid="Q270"),
        city("riga", RIGA, "Riga", name="Riga", qid="Q1773", kind="port"),
        city("odesa", ODESA, "Odesa", name="Odessa", qid="Q1874", kind="port"),
        city("sevastopol", SEVASTOPOL, "Sevastopol", name="Sevastopol", qid="Q7525", kind="port"),
        city("baku", BAKU, "Baku", name="Baku", qid="Q9248"),
        city("kyiv", KYIV, "Kyiv", name="Kyiv", qid="Q1899"),
        city("kharkiv", KHARKIV, "Kharkiv", name="Kharkiv", qid="Q42308"),
        city("lodz", LODZ, "Lodz", name="Lodz", qid="Q580"),
        city("tallinn", TALLINN, "Tallinn", name="Tallinn", qid="Q1770", kind="port"),
        city("tbilisi", TBILISI, "Tbilisi", name="Tbilisi"),
        city("ivanovo", IVANOVO, "Ivanovo", name="Ivanovo"),
        city("constanta", CONSTANTA, "Constanta", name="Constanta", kind="port"),
        city("kishinev", KISHINEV, "Kishinev", name="Chisinau"),
        city("tampere", TAMPERE, "Tampere", name="Tampere"),
        city("helsinki", HELSINKI, "Helsinki (Sveaborg)", name="Helsinki", kind="port"),
        city("putilov", PUTILOV, "Putilov works", name="Putilov plant", kind="site"),
        city("palace", WINTER, "Winter Palace", name="Winter Palace", qid="Q182147", kind="site"),
        city("presnya", PRESNYA, "Presnya district", name="Presnya", kind="site"),
    ]
    feats = cities + [
        march("spread", "Strikes spread from St Petersburg (reconstructed)", chain(SPREAD1, SPREAD2, SPREAD3), route_kind="campaign"),
        march("potemkinroute", "Potemkin: Tendra Spit, Odesa, Constanta", sea_chain(POT), route_kind="voyage"),
        region("strikecore", "extent", "Strike zone", hull(SPB, RIGA, WARSAW, km=40), side="rev"),
        region("strikecaucasus", "extent", "Caucasus strikes", hull(ROSTOV, TBILISI, BAKU, km=40), side="rev"),
        region("polandrising", "front", "Polish unrest", POLAND_AREA, side="rev"),
        region("balticunrest", "front", "Baltic unrest", BALTIC_AREA, side="rev"),
    ]
    return st.doc(
        schema=3, slug="russian-revolution-of-1905", kind="event",
        entity={"name": "Russian Revolution of 1905", "wikidata": "Q184928"},
        title="The Russian Revolution of 1905", date_label="1905-1907", year=1905,
        period={"start": {"year": 1905, "month": 1}, "end": {"year": 1907, "month": 6}},
        camera={"center": [36.0, 55.0], "zoom": 3.4},
        intro="The Russian Revolution of 1905 began on 22 January, Bloody Sunday, when guards fired on a peaceful workers' procession led by Georgy Gapon to the Winter Palace in St Petersburg. Strikes spread through the industrial centres of the empire, in Poland, the Baltic provinces, the Caucasus and the Urals, while defeats in the war with Japan stirred unrest in army reserve units and sailors mutinied. Peasants seized land, workers elected councils, and in October a general strike forced Nicholas II to sign the October Manifesto. The revolution ended with the crushed Moscow rising of December, punitive expeditions, and a Duma curbed by 1907.",
        outcome="Government victory: the tsar kept his throne but granted a Duma and the constitution of 1906, curbed again by the electoral law of 1907.",
        uncertainty="The strike-zone and unrest areas, the spread line from St Petersburg and the Potemkin and punitive-column routes are reconstructions; troop and crowd positions are schematic. Sources differ on the dead: Witte gives about 200 for Bloody Sunday, others up to 1,000, and the Riga toll appears as 130 and as 73. Totals for the whole revolution are given without a named source: 15,000 revolutionaries killed, 20,000 wounded and 38,000 captured, against 3,611 government killed or wounded and 17,000 civilians killed by revolutionaries. The Moscow toll of 35 soldiers and 1,059 rebels killed is likewise given without a named source. Kostiushko-Voliuzhanich is recorded heading the Chita soviet on 22 November 1905, but the declaration of the republic is dated only to December 1905. The end date is given as 16 June 1907, while the dissolution of the second Duma is dated only to June 1907.",
        legend=[{"swatch": "#b91c1c", "label": "Unrest area (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Spread and voyage routes (reconstructed)", "style": "line"}],
        sources=[{"title": "Russian Revolution of 1905 - Wikipedia", "url": "https://en.wikipedia.org/wiki/Russian_Revolution_of_1905", "kind": "web"},
                 {"title": "Moscow uprising of 1905 - Wikipedia", "url": "https://en.wikipedia.org/wiki/Moscow_uprising_of_1905", "kind": "web"},
                 {"title": "Russian battleship Potemkin - Wikipedia", "url": "https://en.wikipedia.org/wiki/Russian_battleship_Potemkin", "kind": "web"},
                 {"title": "Chita Republic - Wikipedia", "url": "https://en.wikipedia.org/wiki/Chita_Republic", "kind": "web"}],
        sides=[{"id": "gov", "name": "Imperial government", "color": "#1d4ed8", "polity": {"name": EMPIRE[0], "wikidata": EMPIRE[1]}},
               {"id": "rev", "name": "Revolutionaries", "color": "#b91c1c"}],
        units=[{"id": "procession", "side": "rev", "kind": "group", "label": "Gapon's procession"},
               {"id": "troopswarsaw", "side": "gov", "kind": "army", "label": "Troops in Warsaw"},
               {"id": "potemkin", "side": "rev", "kind": "ship", "label": "Battleship Potemkin"},
               {"id": "troopsmoscow", "side": "gov", "kind": "army", "label": "Troops in Moscow"},
               {"id": "insurgents", "side": "rev", "kind": "group", "label": "Presnya insurgents"},
               {"id": "punitive", "side": "gov", "kind": "army", "label": "Punitive column"}],
        features=feats,
    )
