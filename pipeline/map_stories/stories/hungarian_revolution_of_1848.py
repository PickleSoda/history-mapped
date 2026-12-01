"""Hungarian Revolution of 1848-49, from Pest to Világos — map story builder (schema 3, war).

Sources: the Wikipedia article "Hungarian Revolution of 1848", read through `brief` and `research`.
Anchors: towns from OSM-derived `places` points; Pest from its Wikidata P625; Pákozd battle site from the town point.
Reconstructed: every army move line, Görgey's northern and eastern marches (waypoints named in the article's account
only at the battle towns), Jelačić's approach, the extent of Hungarian-held land, and the Nagysalló, Dés and
Branyiszkó points (nearest town / pass point).

SUPPORT:
pest-march: Hungarian Revolution of 1848 > The one day bloodless revolution in Pest and Buda > Revolution in Pest; Hungary before the Revolution > "The Twelve Points" of the reformers; Sándor Petőfi > Hungarian Revolution of 1848
serbs-south: Hungarian Revolution of 1848 > War of Independence > Serbian revolt (Summer 1848); Szemere government and Regent-President Lajos Kossuth > Serbs of Vojvodina
pakozd: Hungarian Revolution of 1848 > War of Independence > Operations in the main theater of war; Szemere government > Croats; Josip Jelačić > War against the Kingdom of Hungary > Battle of Pákozd
schwechat: Hungarian Revolution of 1848 > War of Independence > Operations in the main theater of war; Artúr Görgei > Military career > Becoming a general
transylvania-autumn: Hungarian Revolution of 1848 > War of Independence > Operations in Transylvania
winter-invasion: Hungarian Revolution of 1848 > War of Independence > General situation and balance of power; Main theater of war – Western Front
north-and-bem: Hungarian Revolution of 1848 > War of Independence > Austrian invasion of northern Hungary; Transylvania; Main theater of war – Western Front
kapolna: Hungarian Revolution of 1848 > War of Independence > Hungarian counteroffensive under Dembiński; Liberation of Transylvania and Bácska
spring: Hungarian Revolution of 1848 > War of Independence > Main army campaign; Results of the Spring Campaign
buda-siege: Hungarian Revolution of 1848 > War of Independence > Main army campaign; Operations on other fronts in April and May; Avram Iancu > Conflict > Attrition
russians: Hungarian Revolution of 1848 > lead; War of Independence > Austria seeks Russian help; Battles between the armies
gorgey-east: Hungarian Revolution of 1848 > War of Independence > Battles between the armies; Fights in Transylvania and southern Hungary; Klapka's counterattack at Komárom; Sándor Petőfi > Death
vilagos: Hungarian Revolution of 1848 > War of Independence > Surrender; Szemere government and Regent-President Lajos Kossuth; Artúr Görgei > Military career > Surrender at Világos/Nagyszöllős
aftermath: Hungarian Revolution of 1848 > Aftermath; Szemere government and Regent-President Lajos Kossuth
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# ── places (lon, lat) ──
PEST = (19.1, 47.5)                 # Wikidata P625
BUDA = (19.0418, 47.4939)
POZSONY = (17.1083, 48.1435)
PAKOZD = (18.5437, 47.2172)
SZEKESFEHERVAR = (18.4108, 47.1910)
SCHWECHAT = (16.478, 48.1397)
VIENNA = (16.3725, 48.2084)
DEBRECEN = (21.626, 47.5314)
MOR = (18.209, 47.372)
KAPOLNA = (20.247, 47.7605)
ISASZEG = (19.4017, 47.5303)
KOMAROM = (18.1218, 47.7417)
VAC = (19.1278, 47.7783)
GYOR = (17.6343, 47.6835)
SZEGED = (20.1486, 46.2546)
TEMESVAR = (21.2258, 45.7538)
VILAGOS = (21.6386, 46.2673)        # Șiria / Világos
ARAD = (21.3196, 46.1754)
KOLOZSVAR = (23.5899, 46.7694)
NAGYSZEBEN = (24.1519, 45.7974)
SEGESVAR = (24.7935, 46.2202)
KASSA = (21.2497, 48.7172)
ZAGREB = (15.9773, 45.8131)
SZOLNOK = (20.1946, 47.1754)
SZENTTAMAS = (19.7911, 45.5452)
MAROSVASARHELY = (24.5612, 46.5446)
DES = (23.876, 47.1427)
HATVAN = (19.6744, 47.6684)
NAGYSALLO = (18.5442, 48.0975)
MISKOLC = (20.79, 48.103)
NAGYVARAD = (21.9285, 47.0549)
BRANYISZKO = (20.8827, 49.0121)
SELMEC = (18.899, 48.4581)
PIRSKI = (23.02, 45.85)             # near Piski, approximate

AUSTRIA = ("Austrian Empire", "Q131964")
HUNGARY = ("Kingdom of Hungary", "Q171150")
RUSSIA = ("Russian Empire", "Q34266")
CROATIA = ("Kingdom of Croatia", "Q623573")

ROUTE_JELACIC = [ZAGREB, (16.9, 46.1), (17.8, 46.36), (18.4, 46.9), (18.5, 47.1)]
ROUTE_SCHWECHAT = [PAKOZD, GYOR, (16.9, 47.9), SCHWECHAT]
ROUTE_WINTER = [VIENNA, POZSONY, GYOR, MOR, PEST]
ROUTE_GOV = [PEST, SZOLNOK, DEBRECEN]
ROUTE_NORTH = [VAC, SELMEC, BRANYISZKO, KASSA]
ROUTE_SPRING = [SZOLNOK, HATVAN, ISASZEG, VAC, NAGYSALLO, KOMAROM]
ROUTE_EAST = [KOMAROM, VAC, MISKOLC, DEBRECEN, NAGYVARAD, ARAD]


def build() -> dict:
    st = Story()
    H = lambda **k: ent(*HUNGARY, show=True, **k)  # noqa: E731
    A = lambda **k: ent(*AUSTRIA, show=True, **k)  # noqa: E731

    # 1 ── Pest
    st.step("pest-march", "A day in Pest", "15 March 1848",
            """News of the revolution in Paris reached the Diet at Pressburg on 1 March, and word of the Vienna rising
            reached the young radicals of Pest on the 14th, who brought their planned rally forward to the next day. On
            the 15th a small group of them met at the Pilvax coffee house, and Sándor Petőfi recited his National Song.
            The crowd moved through the university lecture halls, forced the press of Landerer to print the Twelve
            Points without censorship, and later gathered at the National Museum and the town hall. In the afternoon it
            went on to Buda to free the political prisoner Mihály Táncsics. The bloodless demonstrations forced the
            imperial governor to accept all twelve demands, which became the basis of the April Laws.""",
            date=when(1848, 3, 15), camera={"center": [19.1, 47.5], "zoom": 8.0},
            entities=[H(role="kingdom in revolt"), A(role="ruling dynasty's empire"),
                      ent("Sándor Petőfi", "Q81219", role="poet of the day"),
                      ent("Lajos Kossuth", "Q157040", role="radical leader of the Diet"),
                      ent("Pest", "Q210205")])
    st.state("pest", active=True)
    st.state("buda", active=True)

    # 2 ── Serbs
    st.step("serbs-south", "Serb rising in the south", "June to September 1848",
            """In the south, Serb assemblies demanded national recognition, and Kossuth answered that Hungary was one
            political nation. A Serb Main Committee formed at Karlóca; fighting began on
            12 June when Hungarian troops attacked Karlóca and had to withdraw. Serb reinforcements, backed from Serbia
            and by the Austrians, then took much of southern Bánát and Bácska. The Hungarians failed twice to take the
            Serb stronghold of Szenttamás, and won their first notable success only at Perlasz on 2 September.""",
            date=when(1848, 6, end=(1848, 9)), camera={"center": [20.2, 46.0], "zoom": 6.6},
            entities=[H(role="besieging Szenttamás"), A(role="backed the Serb rising")])
    st.put("gov", at=list(PEST))
    st.state("szenttamas", active=True, state="contested")
    st.put("hu-south", start=list(SZEGED), at=list(SZENTTAMAS), move="march")
    conj(st)
    st.state("vojvodina", active=True, area=hull(SZEGED, SZENTTAMAS, TEMESVAR, (20.7, 45.1), km=45))

    # 3 ── Pákozd
    st.step("pakozd", "Jelačić turned back at Pákozd", "11–29 September 1848",
            """On 11 September the Croatian Ban Josip Jelačić invaded Hungary with 50,000 troops. Hungarian forces under
            General János Móga fell back north toward Székesfehérvár, which Jelačić occupied on 26 September; on the
            29th they stood and repelled him at Pákozd. After a short truce Jelačić withdrew. Risings in Transdanubia cut his supply lines, and intercepted
            messages showed that Vienna backed him. In the same weeks the Batthyány government resigned, and the
            National Defence Commission under Kossuth took charge of the war.""",
            date=when(1848, 9, 11, end=(1848, 9, 29)), camera={"center": [17.6, 46.9], "zoom": 6.8},
            entities=[ent("Josip Jelačić", "Q154418", role="Ban of Croatia, invader"),
                      ent("Battle of Pákozd", "Q1241936", role="Hungarian defensive victory"),
                      ent(*CROATIA, role="Jelačić's kingdom, in union with Hungary", show=True), H(role="defender")])
    st.hide("hu-south")
    st.state("vojvodina", active=False)
    st.state("pakozd-site", active=True)
    st.put("au-croat", start=list(ZAGREB), at=[18.5, 47.1], move="advance", via=ROUTE_JELACIC[1:-1])
    conj(st)
    st.put("hu-main", at=[18.42, 47.25])

    # 4 ── Ozora and Schwechat
    st.step("schwechat", "Ozora and Schwechat", "October 1848",
            """While Hungarian forces followed Jelačić to the Austrian border, Colonels Artúr Görgei and Mór Perczel
            forced a Croatian corps of 9,000 to surrender at Ozora on 7 October. Vienna had risen on 6 October and the
            emperor fled the city, but the Hungarian commanders hesitated to intervene. Under pressure from Kossuth
            they advanced on 30 October, and the next day at Schwechat the troops of Field Marshal Windisch-Grätz and
            Jelačić routed their army, made up mainly of inexperienced national guards and peasants.""",
            date=when(1848, 10), camera={"center": [17.4, 47.8], "zoom": 6.8},
            entities=[ent("Alfred I, Prince of Windisch-Grätz", "Q455008", role="imperial field marshal"),
                      ent("Artúr Görgey", "Q716001", role="colonel"), A(role="imperial side"), H(role="advanced on Vienna")])
    st.hide("au-croat")
    st.put("au-main", at=list(VIENNA))
    st.put("hu-main", at=offset(SCHWECHAT, east=25_000, north=-8_000), move="advance", via=ROUTE_SCHWECHAT[1:-1])
    conj(st)
    st.note(list(SCHWECHAT), "Schwechat, 31 October", "clash")

    # 5 ── Transylvania
    st.step("transylvania-autumn", "Transylvania lost", "October to December 1848",
            """In Transylvania the Romanians' September assembly at Balázsfalva rejected Hungarian rule. General Anton
            Puchner turned openly against the Hungarian government on 18 October and, from the Saxon districts and with
            Romanian insurgents, overran the Hungarian militias; many Hungarian civilians were killed in towns such as
            Zalatna and Gyulafehérvár. The Székelys, lacking guns, lost at Marosvásárhely on 5 November, and the last force
            near Kolozsvár was beaten at Dés on 25 November. Only the Székelys of Háromszék kept on fighting.""",
            date=when(1848, 10, 18, end=(1848, 12)), camera={"center": [24.0, 46.5], "zoom": 6.6},
            entities=[ent("Avram Iancu", "Q720450", role="Romanian leader"), A(role="Puchner's side"),
                      H(role="lost Transylvania")])
    st.state("marosvasarhely", active=True, state="contested")
    st.hide("gov")
    st.hide("hu-main")
    st.hide("au-main")
    st.put("au-trans", start=list(NAGYSZEBEN), at=list(DES), move="advance",
           via=[SEGESVAR, MAROSVASARHELY])
    conj(st)

    # 6 ── Winter invasion
    st.step("winter-invasion", "Windisch-Grätz takes Pest", "December 1848 to January 1849",
            """In December Franz Joseph replaced Ferdinand as emperor and the court moved to restore absolutism.
            Windisch-Grätz massed Austrian forces round Vienna, which with Serbian, Transylvanian and Croatian troops
            totalled nearly 150,000 men. On 14 December he crossed into Hungary, took Pozsony and Győr almost
            unopposed and beat Perczel at Mór on 30 December. The Hungarian government left Pest for
            Debrecen, Kossuth carrying the Crown of St Stephen. The Hungarian army regrouped behind the Tisza and
            retook Szolnok in January, but lost the fortresses of Lipótvár and Eszék.""",
            date=when(1848, 12, 14, end=(1849, 1)), camera={"center": [19.5, 47.6], "zoom": 6.4},
            entities=[ent("Franz Joseph I of Austria", "Q51056", role="new emperor"),
                      ent("Alfred I, Prince of Windisch-Grätz", "Q455008", role="invading commander"), A(role="invader"),
                      H(role="government fled to Debrecen")])
    st.state("route-winter", active=True, line=chain(ROUTE_WINTER))
    st.state("debrecen", active=True)
    st.put("au-main", start=list(VIENNA), at=list(PEST), move="advance", via=ROUTE_WINTER[1:-1], state="ready")
    conj(st)
    st.put("hu-main", start=[16.7, 48.07], at=[20.1, 47.2], move="retreat", via=[GYOR, MOR, PEST], state="ready")
    conj(st)
    st.put("gov", start=list(PEST), at=list(DEBRECEN), move="march", via=[SZOLNOK], state="ready")
    conj(st)
    st.hide("au-trans")

    # 7 ── Northern march and Bem
    st.step("north-and-bem", "Görgei in the north, Bem in Transylvania", "January to February 1849",
            """Görgei's corps drew a large Austrian force after it by withdrawing through northern Hungary, and beat
            Austrian troops at Branyiszkó on 5 February. Colonel György Klapka had meanwhile thrown Franz Schlik's
            corps back from the Tokaj district, and on 10 February Görgei joined him at Kassa. In Transylvania the
            Polish general Józef Bem took command in December with 12,500 men and had cleared the north by January.
            After Bem repelled Puchner at Szelindek on 30 January, 7,000 Russian troops arrived to support Puchner and
            were stationed in Brassó and Nagyszeben. Bem was heavily beaten at Vízakna on 4 February, but he won at
            Piski on 9 February.""",
            date=when(1849, 1, end=(1849, 2)), camera={"center": [21.8, 47.9], "zoom": 5.8},
            entities=[ent("Artúr Görgey", "Q716001", role="corps commander"), ent("György Klapka", "Q18712", role="colonel at Kassa"),
                      ent("Józef Bem", "Q266339", role="commander in Transylvania"), H(), A()])
    st.state("route-north", active=True, line=chain(ROUTE_NORTH))
    st.put("hu-north", start=list(VAC), at=list(KASSA), move="march", via=ROUTE_NORTH[1:-1])
    conj(st)
    st.put("hu-trans", start=list(KOLOZSVAR), at=list(PIRSKI), move="advance",
           via=[(23.9, 46.3), offset(NAGYSZEBEN, north=12_000)])
    conj(st)

    # 8 ── Kápolna
    st.step("kapolna", "Kápolna and the turn at Szolnok", "February to March 1849",
            """Kossuth made Henryk Dembiński commander-in-chief on 29 January. At Kápolna on 26 and 27 February
            Windisch-Grätz defeated him, though the Hungarian army kept its fighting strength and repelled the pursuing
            cavalry at Mezőkövesd. On 5 March Damjanich and Vécsey won the Second Battle of Szolnok. By early March
            the Hungarians held only the east of the country. On 11 March Bem won the Second Battle of Nagyszeben and
            the imperial and Russian troops left Transylvania, apart from the fortresses of Gyulafehérvár and Déva.""",
            date=when(1849, 2, 26, end=(1849, 3, 11)), camera={"center": [21.0, 47.4], "zoom": 6.2},
            entities=[ent("Henryk Dembiński", "Q970945", role="commander-in-chief"),
                      ent("János Damjanich", "Q695383", role="corps commander"), H(role="held the east"), A()])
    st.hide("hu-north")
    st.state("kapolna-site", active=True)
    st.state("held", active=True, area=hull(DEBRECEN, SZEGED, KOLOZSVAR, KASSA, (21.5, 46.2), km=45))
    st.put("hu-main", at=list(KAPOLNA), move="march")
    st.put("au-main", at=offset(KAPOLNA, east=-12_000), move="advance")
    conj(st)
    st.put("hu-trans", at=list(NAGYSZEBEN), move="advance")

    # 9 ── Spring campaign
    st.step("spring", "The spring campaign", "April 1849",
            """From 1 April the main army under Görgei, now temporary commander-in-chief, struck west. The Hungarians beat Schlik at Hatvan on 2 April and the Austrians
            again at Tápióbicske on 4 April, and on 6 April Görgei defeated Windisch-Grätz himself at Isaszeg.
            The army went north, won at Vác on 10 April and at Nagysalló on 19 April, and relieved Komárom on 26
            April. Windisch-Grätz was replaced by Welden. On 14 April, at Debrecen, Kossuth issued the Declaration of
            Independence and was named governor; several generals resigned over it, but Görgei stayed on.""",
            date=when(1849, 4), camera={"center": [19.0, 47.6], "zoom": 7.0},
            entities=[ent("Lajos Kossuth", "Q157040", role="governor-president"),
                      ent("Artúr Görgey", "Q716001", role="commander of the main army"), H(role="declared independence"), A()])
    st.state("route-spring", active=True, line=chain(ROUTE_SPRING))
    st.hide("hu-trans")
    st.state("isaszeg-site", active=True)
    st.state("held", area=hull(PEST, KOMAROM, KASSA, KOLOZSVAR, TEMESVAR, SZEGED, DEBRECEN, km=45))
    st.put("hu-main", at=list(KOMAROM), move="march", via=ROUTE_SPRING[1:-1])
    conj(st)
    st.put("au-main", at=list(GYOR), move="retreat", via=[PEST])
    conj(st)

    # 10 ── Buda siege
    st.step("buda-siege", "Buda Castle retaken", "May 1849",
            """After the relief of Komárom, Görgei turned on Buda. The siege began on 4 May and was slow, because the
            defences were strong and the Hungarian artillery weak; the final assault on 21 May recaptured the castle.
            In the south Bem and Perczel pushed Serb and Austrian troops back to Syrmia and held most of Bács and
            Bánát except Arad and Temesvár. In Transylvania the Hungarian guerrilla leader Imre Hatvani twice entered
            Abrudbánya in May and had to retreat each time, and a massacre of Hungarians followed.""",
            date=when(1849, 5), camera={"center": [20.0, 46.9], "zoom": 6.4},
            entities=[ent("Artúr Görgey", "Q716001", role="besieging general"), ent("Józef Bem", "Q266339", role="southern campaign"),
                      H(role="regained the capital")])
    st.state("buda", state="captured", by="hu")
    st.put("hu-main", at=list(BUDA), move="march")
    st.put("hu-south", start=list(SZENTTAMAS), at=offset(TEMESVAR, east=-15_000), move="advance", state="ready")
    conj(st)

    # 11 ── Russians
    st.step("russians", "The Tsar's army enters", "June to July 1849",
            """By 14 June nearly the whole country was in Hungarian hands, and the area held had grown from 95,000 to
            250,000 square kilometres. Because of these successes Austria had sought Russian help: Franz Joseph met
            Tsar Nicholas I in Warsaw on 21 May, and under the Treaty of Warsaw the Tsar sent about 200,000 troops
            under Field Marshal Paskevich. Julius Jacob von Haynau was given command of 180,000 Austrian troops,
            along with Jelačić's southern army and Clam-Gallas's Transylvanian corps. The Austrians advanced by Győr
            and Komárom and the Russians by Kassa and Miskolc, while Transylvania was attacked jointly. Görgei's
            preemptive attacks failed at Pered on 20 and 21 June, Haynau won at Győr on 28 June, and Görgei held him at
            Komárom on 2 July but was wounded and missed the failed attempt of 11 July.""",
            date=when(1849, 6, end=(1849, 7, 11)), camera={"center": [19.3, 48.0], "zoom": 6.6},
            entities=[ent("Ivan Paskevich", "Q126656", role="Russian field marshal"),
                      ent("Julius Jacob von Haynau", "Q78597", role="Austrian commander-in-chief"),
                      ent("Nicholas I of Russia", "Q130734", role="sent the army"), ent(*RUSSIA, role="intervened", show=True),
                      H(role="at its widest"), A()])
    st.put("ru", start=list(KASSA), at=list(MISKOLC), move="advance")
    st.put("gov", at=list(PEST), move="march")
    conj(st)
    st.hide("hu-south")
    st.put("hu-main", at=list(KOMAROM), move="march")
    st.put("au-main", at=offset(KOMAROM, east=-12_000), move="advance")
    conj(st)
    st.state("route-spring", active=False)
    st.state("held", area=hull(PEST, GYOR, KASSA, KOLOZSVAR, TEMESVAR, SZEGED, DEBRECEN, (19.0, 46.0), km=50))

    # 12 ── Görgei's march east
    st.step("gorgey-east", "Görgei marches for Arad", "July to August 1849",
            """After the failed breakthrough at Komárom, Görgei marched east to avoid the Russians. At the Second Battle
            of Vác on 15 to 17 July he slipped behind Paskevich's lines and made him abandon his advance south; he
            reached Arad on 9 August, days ahead of the Russians. In Transylvania Bem lost to the Russian general von
            Lüders at Segesvár on 31 July, where Petőfi was last seen, and his last hopes there ended at Nagycsűr. On 3 August
            Klapka broke the siege of Komárom in a surprise sortie, too late to change the war.""",
            date=when(1849, 7, 15, end=(1849, 8, 9)), camera={"center": [21.0, 47.6], "zoom": 5.8},
            entities=[ent("Artúr Görgey", "Q716001", role="marched the main army east"),
                      ent("György Klapka", "Q18712", role="held Komárom"), ent("Sándor Petőfi", "Q81219", role="last seen at Segesvár"),
                      H(), RUSSIA and ent(*RUSSIA, show=True)])
    st.state("route-east", active=True, line=chain(ROUTE_EAST))
    st.put("hu-main", at=list(ARAD), move="march", via=ROUTE_EAST[1:-1])
    conj(st)
    st.put("hu-trans", start=list(NAGYSZEBEN), at=list(SEGESVAR), move="march", state="ready")
    st.hide("gov")
    st.put("ru", at=list(DEBRECEN), move="advance", via=[offset(VAC, east=10_000), MISKOLC])
    conj(st)
    st.put("au-main", at=offset(KOMAROM, east=-12_000))

    # 13 ── Világos
    st.step("vilagos", "Temesvár and Világos", "August 1849",
            """General Dembiński evacuated Szeged when Austrian troops arrived, and on 5 August Haynau crossed the Tisza
            and beat him at Szőreg. Bem took command on 9 August but lost decisively at Temesvár, partly because
            Dembiński had mismanaged the artillery supplies. Görgei's army, fewer than 30,000 men, could not reverse
            this. On 11 August Kossuth resigned in his favour, and on 13 August Görgei surrendered to the Russians at
            Világos. The remaining units gave up mostly to the Russians, and Komárom held out until early October.""",
            date=when(1849, 8, 5, end=(1849, 8, 13)), camera={"center": [21.0, 46.4], "zoom": 7.2},
            entities=[ent("Lajos Kossuth", "Q157040", role="resigned the regency"),
                      ent("Artúr Görgey", "Q716001", role="surrendered the army"),
                      ent("Julius Jacob von Haynau", "Q78597", role="victor at Szőreg"),
                      ent("Józef Bem", "Q266339", role="beaten at Temesvár"), H(), A(), ent(*RUSSIA, show=True)])
    st.state("temesvar-site", active=True, state="contested")
    st.put("hu-south", at=offset(TEMESVAR, east=-15_000), state="ready")
    st.hide("gov")
    st.hide("hu-trans")
    st.state("vilagos", active=True, state="captured", by="ru")
    st.put("hu-main", at=list(VILAGOS), move="march")
    st.put("au-main", at=list(TEMESVAR), move="advance", via=[PEST, (19.69, 46.9), SZEGED])
    conj(st)
    st.put("ru", at=list(VILAGOS), move="march", via=[NAGYVARAD])
    conj(st)

    # 14 ── Aftermath
    st.step("aftermath", "Reprisals and exile", "October 1849 and after",
            """Haynau was made plenipotentiary to restore order. At Arad he had thirteen Hungarian generals executed,
            and Prime Minister Batthyány was shot in Pest the same day. Kossuth went into exile in the Ottoman
            Empire; in 1851 he went on to the United States at the invitation of Congress and stayed until the summer
            of 1852, and Kossuth County, Iowa, was named for him. Archduke Albrecht governed Hungary as regent from
            1851 to 1860 and pursued a policy of Germanisation. The ideas of the Reform Age became law
            again after the Compromise of 1867, and 15 March remains a national holiday.""",
            date=when(1849, 10), camera={"center": [20.2, 47.0], "zoom": 6.2},
            entities=[ent("Lajos Batthyány", "Q702016", role="executed in Pest"),
                      ent("Julius Jacob von Haynau", "Q78597", role="ordered the executions"),
                      ent("Lajos Kossuth", "Q157040", role="went into exile"), A(role="restored rule"), H()])
    st.state("arad", active=True)
    st.state("held", active=False)
    st.hide("ru")
    st.hide("hu-main")
    st.hide("hu-south")

    features = [
        city("pest", PEST, "Pest", name="Pest", qid="Q210205"),
        city("buda", BUDA, "Buda", name="Buda"),
        city("debrecen", DEBRECEN, "Debrecen", name="Debrecen"),
        city("szenttamas", SZENTTAMAS, "Szenttamás", name="Szenttamás"),
        city("marosvasarhely", MAROSVASARHELY, "Marosvásárhely", name="Marosvásárhely"),
        city("temesvar-site", TEMESVAR, "Temesvár", name="Temesvár"),
        city("vilagos", VILAGOS, "Világos", name="Világos"),
        city("arad", ARAD, "Arad", name="Arad"),
        site("pakozd-site", PAKOZD, "Battle of Pákozd", "Battle of Pákozd", "Q1241936"),
        site("kapolna-site", KAPOLNA, "Kápolna", "Battle of Kápolna", None),
        site("isaszeg-site", ISASZEG, "Isaszeg", "Battle of Isaszeg", None),
        march("route-winter", "Austrian invasion, winter 1848-49", chain(ROUTE_WINTER), side="au"),
        march("route-north", "Görgei's northern march", chain(ROUTE_NORTH), side="hu"),
        march("route-spring", "Spring campaign, April 1849", chain(ROUTE_SPRING), side="hu"),
        march("route-east", "Görgei's march to Arad", chain(ROUTE_EAST), side="hu"),
        region("vojvodina", "front", "Serb-Hungarian front, 1848",
               hull(SZEGED, SZENTTAMAS, TEMESVAR, (20.7, 45.1), km=45), side="hu"),
        region("held", "extent", "Land held by Hungarian forces", hull(DEBRECEN, SZEGED, KOLOZSVAR, KASSA, km=45), side="hu"),
    ]
    return st.doc(
        schema=3, slug="hungarian-revolution-of-1848", kind="war",
        entity={"name": "Hungarian Revolution of 1848", "wikidata": "Q473716"},
        title="Hungarian Revolution and War of Independence, 1848-49", date_label="1848–1849", year=1848,
        period={"start": {"year": 1848, "month": 3}, "end": {"year": 1849, "month": 10}},
        camera={"center": [20.0, 47.2], "zoom": 5.8},
        intro="""The Hungarian Revolution began in Pest on 15 March 1848 and turned into war as the court in Vienna
        backed Croat, Serb and Romanian forces against the new Hungarian government; the new emperor Franz Joseph's
        revocation of the April Laws escalated the conflict. After a first invasion was stopped at Pákozd, the
        Hungarians lost Pest in the winter, fell back behind the Tisza and governed from Debrecen. In the spring
        campaign Görgei's army won a string of victories; the Declaration of Independence was issued at Debrecen on
        14 April 1849, and the army went on to relieve Komárom and retake Buda Castle. Austria turned to Tsar
        Nicholas I for help. A joint Russian and Austrian invasion in June overwhelmed the Hungarians, and Görgei
        surrendered to the Russians at Világos on 13 August 1849.""",
        outcome="Austro-Russian victory: Görgei surrendered to the Russians at Világos on 13 August 1849, Komárom fell in early October, and Habsburg rule was restored.",
        uncertainty="""Every army move is reconstructed from the battle towns and dates: Jelačić's approach from Zagreb,
        the Austrian winter invasion route, Görgei's northern march, spring campaign and eastern march to Arad,
        Haynau's advance south, and the Russian moves from Kassa by Vác and Debrecen to Világos. The Hungarian-held
        region and the Serb front are hulls round named towns, not mapped frontiers. Nagysalló, Dés, Branyiszkó and
        the point near Piski are town or pass points, not battlefields. Strength totals vary: the Hungarian army is
        put at 100,000–110,000 men in mid-December 1848 and at 170,000 at the beginning of 1849; Haynau's command at
        180,000 Austrian troops, against another tally of 170,000 Austrian and 200,000 Russian troops; and the Tsar's
        army at 200,000 men with 80,000 auxiliaries. The figure of 5,000 for May 1849 is given in one account as
        Hungarian civilians massacred by the Romanians in revenge for Hatvani's attacks on Abrudbánya, and in another
        as the losses of Hatvani's own troops, most of whom were massacred after their defeat on 22 May. Petőfi is believed to have
        been killed at Segesvár, but his body was never found, and one theory has him among the prisoners marched to
        Siberia, dying there in 1856. Görgei's surrender is usually placed at Világos; one account puts it on the
        meadows at Szöllős, not at Világos itself.""",
        legend=[{"swatch": "#b91c1c", "label": "Hungarian march (reconstructed)", "style": "line"},
                {"swatch": "#1f2937", "label": "Austrian march (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Land held by Hungary (approximate)", "style": "fill"}],
        sources=[{"title": "Hungarian Revolution of 1848 — Wikipedia", "url": "https://en.wikipedia.org/wiki/Hungarian_Revolution_of_1848", "kind": "web"}],
        sides=[{"id": "hu", "name": "Hungarian revolutionaries", "color": "#b91c1c", "polity": {"name": HUNGARY[0], "wikidata": HUNGARY[1]}},
               {"id": "au", "name": "Habsburg and allied forces", "color": "#1f2937", "polity": {"name": AUSTRIA[0], "wikidata": AUSTRIA[1]}},
               {"id": "ru", "name": "Russian intervention", "color": "#15803d", "polity": {"name": RUSSIA[0], "wikidata": RUSSIA[1]}}],
        units=[{"id": "gov", "side": "hu", "kind": "commander", "label": "Kossuth and the government"},
               {"id": "hu-main", "side": "hu", "kind": "army", "label": "Hungarian main army"},
               {"id": "hu-north", "side": "hu", "kind": "army", "label": "Görgei's corps"},
               {"id": "hu-trans", "side": "hu", "kind": "army", "label": "Bem's army"},
               {"id": "hu-south", "side": "hu", "kind": "army", "label": "Southern forces"},
               {"id": "au-main", "side": "au", "kind": "army", "label": "Imperial main army"},
               {"id": "au-croat", "side": "au", "kind": "army", "label": "Jelačić's Croatian army"},
               {"id": "au-trans", "side": "au", "kind": "army", "label": "Puchner's force"},
               {"id": "ru", "side": "ru", "kind": "army", "label": "Russian army"}],
        features=features,
    )
