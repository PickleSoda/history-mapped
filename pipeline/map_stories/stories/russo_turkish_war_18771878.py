"""Russo-Turkish War (1877-1878) - map story builder (schema 3, war).
Sources: Wikipedia "Russo-Turkish War (1877-1878)" (Course of the war: Balkan theatre, Caucasian theatre; Aftermath:
Intervention by the Great Powers), read through `brief` and `research`.
Anchors: towns from OSM/Wikidata points via `places`; Plevna and Tashkessen from their P625.
Reconstructed: all army moves, the route lines, the Russian-held area hulls, the Bulgaria and Kars outlines.

SUPPORT:
declaration: Russo-Turkish War (1877-1878) > Balkan theatre/Romanian War of Independence; Caucasian theatre
danube-fleet: Russo-Turkish War (1877-1878) > Balkan theatre/Romanian War of Independence; Caucasian theatre
crossing: Russo-Turkish War (1877-1878) > Balkan theatre/Romanian War of Independence
advance: Russo-Turkish War (1877-1878) > Balkan theatre/Romanian War of Independence; Iosif Gurko > Career; Siege of Plevna > First battle
plevna-shipka: Russo-Turkish War (1877-1878) > Balkan theatre/Romanian War of Independence; Battle of Shipka Pass > lead
siege: Russo-Turkish War (1877-1878) > Balkan theatre/Romanian War of Independence; Iosif Gurko > Career
kars: Russo-Turkish War (1877-1878) > Caucasian theatre
plevna-falls: Russo-Turkish War (1877-1878) > Balkan theatre/Romanian War of Independence; Siege of Plevna > Fourth battle
serbia: Russo-Turkish War (1877-1878) > Balkan theatre/Romanian War of Independence
balkans: Russo-Turkish War (1877-1878) > Balkan theatre/Romanian War of Independence; Battle of Tashkessen > lead; Iosif Gurko > Career; Battle of Shipka Pass > lead
truce: Russo-Turkish War (1877-1878) > Intervention by the Great Powers; Caucasian theatre; Iosif Gurko > Career
san-stefano: Russo-Turkish War (1877-1878) > Intervention by the Great Powers; Treaty of San Stefano > lead; Principality of Bulgaria > lead
berlin: Russo-Turkish War (1877-1878) > Intervention by the Great Powers; Caucasian theatre; Greek involvement; Kars Oblast > lead; Batumi Oblast > lead
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

UNGHENI = (27.80, 47.21)
BUCHAREST = (26.10, 44.43)
GALATI = (28.055, 45.434)
ZIMNICEA = (25.366, 43.654)
SVISHTOV = (25.351, 43.616)
NIKOPOL = (24.900, 43.707)
RUSE = (25.954, 43.848)
VIDIN = (22.877, 43.986)
PLEVNA = (24.618, 43.409)
KAZANLAK = (25.393, 42.619)
ORHANIE = (23.9, 43.0)
OLTU = (41.996, 40.546)
SARIKAMISH = (42.573, 40.338)
YEREVAN = (44.513, 40.178)
TARNOVO = (25.632, 43.082)
SHIPKA = (25.321, 42.748)
STARA_ZAGORA = (25.626, 42.425)
TASHKESSEN = (23.775, 42.724)
SOFIA = (23.322, 42.698)
PLOVDIV = (24.750, 42.142)
EDIRNE = (26.559, 41.676)
SAN_STEFANO = (28.825, 40.963)
CONSTANTINOPLE = (28.976, 41.012)
NIS = (21.896, 43.321)
BAYAZID = (44.079, 39.548)
ARDAHAN = (42.746, 41.037)
KARS = (43.095, 40.607)
ERZURUM = (41.273, 39.906)
BATUM = (41.636, 41.651)
ALEXANDROPOL = (43.84, 40.79)
SORTIE_NW = (24.54, 43.45)  # north-west of Plevna, across the Vit, towards Opanets
STR_PASS = [(24.0, 42.85), (23.9, 42.78)]

ROAD_DAN = [UNGHENI, (27.0, 46.0), (27.2, 45.2), BUCHAREST, ZIMNICEA]
RU_GURKO = [SVISHTOV, (25.5, 43.35), TARNOVO, (25.7, 42.85), (25.75, 42.68), KAZANLAK, SHIPKA]
GURKO2 = [ORHANIE, (23.85, 42.85), TASHKESSEN, SOFIA]
GURKO3 = [SOFIA, (24.0, 42.45), PLOVDIV, (25.5, 41.9), EDIRNE, (27.5, 41.4), SAN_STEFANO]
OSMAN = [VIDIN, (23.6, 43.8), (24.2, 43.55), PLEVNA]
CAUC = [ALEXANDROPOL, KARS]
RUS = ("Russian Empire", "Q34266")
OTT = ("Ottoman Empire", "Q12560")
ROM = ("United Principalities of Moldavia and Wallachia", "Q958291")
SRB = ("Principality of Serbia", "Q684030")
MNE = ("Principality of Montenegro", "Q779011")
BUL = ("Principality of Bulgaria", "Q815731")
GRE = ("Kingdom of Greece", "Q209065")
AH = ("Austria-Hungary", "Q28513")


def build() -> dict:
    st = Story()

    st.step("declaration", "War declared, the Danube and Armenia", "April 1877",
            """Romania allowed Russian troops to cross its territory on 12 April 1877. Russia declared war on 24 April, and its columns entered Romania over the newly built bridge over the Prut near Ungheni. In the Caucasus, a Russian force under Ter-Gukasov, advancing from the Yerevan area, took the town of Bayazid on 27 April. The Ottoman commanders at Constantinople assumed that the Russians would march along the Black Sea coast, where the strongest fortresses stood, and left most of the Danube line lightly held.""",
            date=when(1877, 4, end=(1877, 4)), camera={"center": [32.0, 44.5], "zoom": 4.2},
            entities=[ent(*RUS, role="declared war", show=True), ent(*OTT, role="defender", show=True),
                      ent(*ROM, role="gave passage", show=True)])
    st.state("route-dan", active=True, line=chain(ROAD_DAN))
    st.state("bayazid", active=True, state="captured", by="r")
    st.state("bucharest", active=True)
    st.put("ru-dan", start=list(UNGHENI), at=list(BUCHAREST), move="march", via=ROAD_DAN[1:3])
    conj(st)
    st.put("ru-cauc", start=list(YEREVAN), at=list(BAYAZID), move="advance")
    conj(st)

    st.step("danube-fleet", "Romania independent, Danube cleared", "May 1877",
            """On 10 May 1877 the Principality of Romania, nominally under Ottoman suzerainty, declared its independence. On the Danube the Russians and Romanians had destroyed vessels and mined the river, so that the army could cross at any point without resistance from the Ottoman navy. A Russian battery destroyed the turret ship Lutf-u Celil on 11 May, and on the night of 25-26 May a Romanian torpedo boat with a mixed crew sank the monitor Seyfi. In the Caucasus the Russians took Ardahan on 17 May and besieged Kars in the last week of May, but Ottoman reinforcements lifted the siege.""",
            date=when(1877, 5, end=(1877, 5)), camera={"center": [34.0, 43.5], "zoom": 4.0},
            entities=[ent(*ROM, role="declared independence", show=True), ent(*RUS, show=True), ent(*OTT, show=True)])
    st.state("ardahan", active=True, state="captured", by="r")
    st.put("ru-dan", at=list(ZIMNICEA), move="march", via=[(25.9, 44.1)])
    conj(st)
    st.put("ru-cauc", at=list(ARDAHAN), move="advance", via=[(44.0, 40.2), (43.7, 40.95)])
    conj(st)
    st.put("ot-cauc", start=list(KARS), at=list(KARS))
    st.note((25.7, 43.76), "Danube mined", "event")

    st.step("crossing", "Crossing the Danube at Svishtov", "27-28 June 1877",
            """On the night of 27-28 June 1877 under Major-General Dragomirov the Russians built a pontoon bridge over the Danube at Svishtov. After a short fight, in which they lost 812 killed and wounded, they secured the far bank and drove off the Ottoman brigade there. The army was then divided: an Eastern Detachment under the Tsarevich Alexander Alexandrovich was to take Ruschuk and cover the eastern flank; a Western Detachment was to take Nikopol; and Gurko's Advance Detachment was to move by Veliko Tarnovo into the Balkan Mountains. The Ottomans had expected a crossing nearer the coast.""",
            date=when(1877, 6, end=(1877, 6)), camera={"center": [25.3, 43.5], "zoom": 7.0},
            entities=[ent(*RUS, show=True), ent(*OTT, show=True)])
    st.hide("ru-cauc"); st.hide("ot-cauc")
    st.state("route-dan", line=chain(ROAD_DAN, [ZIMNICEA, SVISHTOV]))
    st.state("svishtov", active=True, state="captured", by="r")
    st.state("held", active=True, area=hull(SVISHTOV, (25.42, 43.5), km=12))
    st.put("ru-dan", at=list(SVISHTOV), move="march")
    st.put("ru-gurko", start=list(SVISHTOV), at=list(SVISHTOV))

    st.step("advance", "Gurko over the Balkans, Osman to Plevna", "July 1877",
            """Gurko's detachment took Veliko Tarnovo, crossed the Balkan range by the Haim Boaz pass, took Kazanlak and attacked the Shipka Pass, which the Ottomans evacuated; meanwhile the Western Detachment captured Nikopol. Ordered east from Vidin to hold Nikopol, Osman Nuri Pasha found it already taken and instead occupied the crossroads town of Plevna on 19 July with about 15,000 men. A Russian force of about 9,000 under Schilder-Schuldner arrived outside the town on 19 July and attacked the next day. Two Russian assaults were beaten back with heavy losses; with no reserves left, the Russians went on the defensive, and the siege of Plevna began.""",
            date=when(1877, 7, end=(1877, 7)), camera={"center": [25.0, 43.2], "zoom": 7.2},
            entities=[ent("Siege of Plevna", "Q780367", role="siege begins"), ent("Osman Nuri Pasha", "Q546595", role="Ottoman commander"),
                      ent(*RUS, show=True), ent(*OTT, show=True)])
    st.state("route-gurko", active=True, line=chain(RU_GURKO))
    st.state("held", area=hull(SVISHTOV, NIKOPOL, TARNOVO, km=15))
    st.state("route-osman", active=True, line=chain(OSMAN))
    st.state("plevna", active=True, state="contested")
    st.state("nikopol", active=True, state="captured", by="r")
    st.put("ru-gurko", at=list(SHIPKA), move="advance", via=RU_GURKO[1:-1])
    st.put("ot-osman", start=list(VIDIN), at=list(PLEVNA), move="march", via=OSMAN[1:3])
    conj(st)
    st.put("ru-west", start=list(SVISHTOV), at=list(PLEVNA), move="advance", via=[(24.9, 43.6)])
    conj(st)

    st.step("plevna-shipka", "Shipka Pass held, Romanians join", "August 1877",
            """In August Suleiman Pasha tried to relieve Osman with about 30,000 men but was stopped at the Shipka Pass, where the defenders included Bulgarian volunteers; after three days of fighting a Russian force under Radetsky relieved them, and the Ottoman force withdrew. Soon afterwards the Romanian army crossed the Danube and joined the siege, and on 16 August at Gorni Studen the forces around Plevna were placed under Prince Carol I of Romania, assisted by Zotov and Cernat. The Russians lacked the troops to blockade the town properly until late August, and the pause delayed the campaign by about two months.""",
            date=when(1877, 8, end=(1877, 8)), camera={"center": [25.0, 43.0], "zoom": 7.3},
            entities=[ent("Carol I of Romania", "Q57146", role="commanded the siege army"), ent(*ROM, show=True), ent(*RUS, show=True), ent(*OTT, show=True)])
    st.state("shipka", active=True, state="contested")
    st.put("ot-suleiman", start=list(STARA_ZAGORA), at=[25.33, 42.70], move="attack")
    conj(st)
    st.put("ro-army", start=list(BUCHAREST), at=[24.75, 43.5], move="march", via=[ZIMNICEA, (25.0, 43.65)])
    conj(st)

    st.step("siege", "The ring closes round Plevna", "September-November 1877",
            """Russian and Romanian forces gradually reduced the Ottoman strongpoints around Plevna. The Romanian 4th Division under Manu took the Grivitsa redoubt after four bloody assaults and held it to the end. Rahova (Oryahovo) was captured in November by a Russian and Romanian force under Slaniceanu and Meyendorf. In October Gurko, now commanding the allied cavalry, attacked Plevna's line of communication to Orhanie, taking Gorni Dubnik, Telish and Vratsa, and Orhanie itself in mid-November. Once all supply routes into Plevna had been cut, the garrison's supplies ran low. Further south, Ottoman attacks on the Shipka Pass failed to reopen the route to Osman; the attempt is regarded as one of the war's mistakes, because other passes were almost unguarded.""",
            date=when(1877, 9, end=(1877, 11)), camera={"center": [25.0, 43.3], "zoom": 7.6},
            entities=[ent("Siege of Plevna", "Q780367", role="the siege tightens"), ent(*RUS, show=True), ent(*ROM, show=True)])
    st.state("plevna", state="contested")
    st.state("grivitsa", active=True, state="captured", by="r")
    st.put("ro-army", at=[24.72, 43.45], move="advance")
    st.put("ru-west", at=[24.65, 43.44], move="advance")
    st.put("ru-gurko", at=list(ORHANIE), move="advance", via=[(25.2, 43.0), (24.7, 43.25), (24.2, 43.3)])

    st.step("kars", "Kars taken", "November 1877",
            """In the Caucasus, reinforced Russian forces under Lazarev attacked Kars again in November 1877, suppressed the southern forts that guarded the approach, and captured the city on 18 November. The Russian 1st Caucasus Army Corps, about 50,000 men and 202 guns, faced the Ottoman army of Ahmed Muhtar Pasha; the Russians were better prepared but outgunned in heavy artillery by the long-range Krupp guns Germany had supplied to the Ottomans. The corps was led by four Armenian generals: Loris-Melikov, Ter-Gukasov, Lazarev and Shelkovnikov.""",
            date=when(1877, 11, end=(1877, 11)), camera={"center": [43.3, 40.6], "zoom": 7.4},
            entities=[ent("Ahmed Muhtar Pasha", "Q401411", role="Ottoman commander"), ent("Arshak Ter-Gukasov", "Q2429538", role="Russian general"),
                      ent(*RUS, show=True), ent(*OTT, show=True)])
    st.state("kars", active=True, state="captured", by="r")
    st.put("ru-cauc", start=list(ARDAHAN), at=list(KARS), move="attack", via=[(43.3, 40.8)])
    conj(st)

    st.step("plevna-falls", "The sortie and surrender of Plevna", "9-10 December 1877",
            """Short of supplies, Osman Pasha tried to break out to the north-west, towards Opanets. In the middle of the night of 9 December the Ottomans bridged the Vit, crossed, and broke through the first line of Russian trenches; there was hand-to-hand fighting. The Russians, who outnumbered them almost five to one, drove them back over the river. Osman was wounded in the leg when a stray bullet killed his horse. Driven back into the city, the Ottomans lost about 5,000 men to the Russians' 2,000. On 10 December Osman surrendered the garrison to the Romanian colonel Mihail Cerchez, and many of the prisoners died in the snow on the march into captivity.""",
            date=when(1877, 12, end=(1877, 12)), camera={"center": [24.6, 43.4], "zoom": 8.3},
            entities=[ent("Siege of Plevna", "Q780367", role="falls", show=False), ent("Osman Nuri Pasha", "Q546595", role="surrendered"), ent(*RUS, show=True), ent(*ROM, show=True), ent(*OTT, show=True)])
    st.hide("ru-cauc")
    st.state("plevna", state="captured", by="r")
    st.put("ot-osman", at=list(SORTIE_NW), move="attack", state="routed")

    st.step("serbia", "Serbia reenters the war", "December 1877",
            """After Plevna fell, Serbia, having obtained financial aid from Russia, declared war on the Ottoman Empire again. Under the nominal command of Prince Milan, with the chief of staff Kosta Protic holding the effective command, the Serbian army advanced in what is now eastern south Serbia. A planned move into the Sanjak of Novi Pazar was cancelled under strong Austro-Hungarian diplomatic pressure, since Vienna wanted to keep Serbia and Montenegro apart. By the end of the fighting the Serbs held Ak-Palanka (Bela Palanka), Pirot, Nis and Vranje.""",
            date=when(1877, 12, end=(1878, 1)), camera={"center": [22.0, 43.2], "zoom": 7.2},
            entities=[ent(*SRB, role="declared war", show=True), ent("Kosta Protic", "Q4381809", role="chief of staff"), ent(*AH, role="blocked the Novi Pazar move"), ent(*MNE, show=True)])
    st.state("nis", active=True, state="captured", by="r")
    st.put("serb", start=[21.8, 43.9], at=list(NIS), move="advance", via=[(21.7, 43.6)])
    conj(st)

    st.step("balkans", "Across the Balkan range to Sofia", "December 1877-January 1878",
            """After Plevna fell, Gurko led his troops over a high, snowy pass of the Balkan range in winter, guided and helped by local Bulgarians; the Ottoman army had not expected the crossing. He defeated the Ottomans at Tashkessen on 31 December 1877 and took Sofia, and the way lay open through Plovdiv and Adrianople towards Constantinople. In January 1878 a final Russian offensive crushed the Ottomans around the Shipka Pass. A huge Ottoman force remained fortified along the Black Sea coast and took little part in the operations.""",
            date=when(1877, 12, end=(1878, 1)), camera={"center": [24.6, 42.8], "zoom": 7.6},
            entities=[ent("Battle of Tashkessen", "Q3394726", role="Ottoman defeat"), ent("Iosif Gurko", "Q701635", role="Russian commander"), ent(*RUS, show=True), ent(*OTT, show=True)])
    st.state("route-gurko2", active=True, line=chain(GURKO2))
    st.state("tashkessen", active=True, state="captured", by="r")
    st.state("sofia", active=True, state="captured", by="r")
    st.state("held", area=hull(SVISHTOV, NIKOPOL, PLEVNA, ORHANIE, SOFIA, SHIPKA, TARNOVO, km=20))
    st.put("ru-gurko", at=list(SOFIA), move="advance", via=[(23.85, 42.85), TASHKESSEN])
    conj(st)

    st.step("truce", "Truce and the road to Adrianople", "January-February 1878",
            """Gurko defeated Suleiman Pasha at the Battle of Philippopolis and occupied Adrianople (Edirne). Under British pressure, Russia accepted an Ottoman offer of a truce on 31 January 1878, yet its forces kept moving towards Constantinople, and the British sent a fleet of battleships to deter them from entering the city. In the Caucasus the fortress of Erzurum fell to the Russians on 19 February 1878 after a lengthy siege; the Russians later gave it back at the end of the war. """,
            date=when(1878, 1, end=(1878, 2)), camera={"center": [35.0, 41.2], "zoom": 4.4},
            entities=[ent(*RUS, show=True), ent(*OTT, show=True), ent("Constantinople", "Q16869", role="the objective")])
    st.state("route-gurko3", active=True, line=chain(GURKO3[:5]))
    st.state("edirne", active=True, state="captured", by="r")
    st.state("erzurum", active=True, state="captured", by="r")
    st.put("ru-gurko", at=list(EDIRNE), move="advance", via=[(24.0, 42.45), PLOVDIV, (25.5, 41.9)])
    conj(st)
    st.put("ru-cauc", start=list(KARS), at=list(ERZURUM), move="advance", via=[(42.4, 40.1)])
    conj(st)
    st.put("brit", start=[26.2, 40.0], at=[28.0, 40.85], move="sail", via=[(26.4, 40.15), (26.7, 40.4), (27.4, 40.75)])
    conj(st)

    st.step("san-stefano", "Treaty of San Stefano", "3 March 1878",
            """The Russian army halted at San Stefano, then a village west of Constantinople, and the treaty was signed there on 3 March 1878. The Ottoman Empire was to recognise the independence of Romania, Serbia and Montenegro, and the autonomy of Bulgaria. Bulgarians celebrate the day of the signing as Liberation Day. The large Bulgaria envisaged at San Stefano stretched from the Black Sea to the Aegean and included most of Moesia, Thrace and Macedonia, but this enlargement was never implemented.""",
            date=when(1878, 3, end=(1878, 3)), camera={"center": [25.5, 42.2], "zoom": 5.4},
            entities=[ent(*BUL, role="autonomy agreed", show=True), ent(*RUS, show=True), ent(*OTT, show=True), ent(*SRB, show=True), ent(*MNE, show=True), ent(*ROM, show=True)])
    st.state("route-gurko3", line=chain(GURKO3))
    st.hide("ru-cauc")
    st.state("sanstefano", active=True)
    st.state("bulgaria-ss", active=True, area=hull(VIDIN, SVISHTOV, RUSE, (27.9, 43.2), (27.6, 42.35), (25.1, 40.95), (23.9, 40.9), (20.8, 41.1), (21.5, 42.2), (22.6, 43.5), km=15))
    st.put("ru-dan", at=list(SAN_STEFANO), move="advance", via=[TARNOVO, SHIPKA, STARA_ZAGORA, EDIRNE, (27.5, 41.4)])
    conj(st)

    st.step("berlin", "After San Stefano", "1878",
            """Alarmed by the extension of Russian power through the new Bulgaria and its closeness to the Straits, the Great Powers had the treaty revised at the Congress of Berlin. Bulgaria was split: a northern principality, and an autonomous southern province, Eastern Rumelia; the Macedonian region went back to direct Ottoman rule. In the Caucasus, Russia acquired Batum, Ardahan, Kars, Olti and Sarikamish, and it annexed southern Bessarabia from Romania. Romania took northern Dobruja, Britain occupied Cyprus and Austria-Hungary occupied Bosnia; three years later, by the Convention of Constantinople, Greece gained most of Thessaly and Arta.""",
            date=when(1878, 7, end=(1878, 7)), camera={"center": [33.0, 42.0], "zoom": 4.6},
            entities=[ent(*BUL, show=True), ent("Kars Oblast", "Q60011", role="Russian gain", show=True), ent("Batumi Oblast", "Q72670", role="Russian gain"), ent(*GRE, role="gained Thessaly"), ent(*AH, role="occupied Bosnia"), ent(*RUS, show=True), ent(*OTT, show=True)])
    st.state("bulgaria-ss", active=False)
    st.state("bulgaria-n", active=True, area=hull(VIDIN, SVISHTOV, RUSE, (27.9, 43.2), (26.0, 42.9), (23.3, 42.7), km=15))
    st.state("rumelia", active=True, area=hull(PLOVDIV, STARA_ZAGORA, (26.9, 42.1), (25.5, 41.8), km=15))
    st.state("kars-oblast", active=True, area=hull(KARS, ARDAHAN, BATUM, OLTU, SARIKAMISH, (43.4, 40.0), km=30))
    st.hide("ru-gurko"); st.hide("brit"); st.hide("ru-cauc"); st.hide("ru-dan")

    features = [
        city("bucharest", BUCHAREST, "Bucharest", name="Bucharest", kind="city"),
        city("svishtov", SVISHTOV, "Svishtov", name="Svishtov", kind="town"),
        city("nikopol", NIKOPOL, "Nikopol", name="Nikopol", kind="town"),
        city("sofia", SOFIA, "Sofia", name="Sofia", kind="city"),
        city("nis", NIS, "Nis", name="Nis", kind="city"),
        city("edirne", EDIRNE, "Adrianople", name="Edirne", kind="city"),
        city("erzurum", ERZURUM, "Erzurum", name="Erzurum", kind="city"),
        city("kars", KARS, "Kars", name="Kars", kind="city"),
        city("ardahan", ARDAHAN, "Ardahan", name="Ardahan", kind="town"),
        city("bayazid", BAYAZID, "Bayazid", name="Dogubayazit", kind="town"),
        city("sanstefano", SAN_STEFANO, "San Stefano", name="San Stefano", kind="town"),
        site("plevna", PLEVNA, "Siege of Plevna, 1877", "Siege of Plevna", "Q780367"),
        site("tashkessen", TASHKESSEN, "Tashkessen, 1877", "Battle of Tashkessen", "Q3394726"),
        city("shipka", SHIPKA, "Shipka Pass, 1877", name="Shipka Pass", kind="site"),
        city("grivitsa", (24.72, 43.45), "Grivitsa redoubt", name="Grivitsa redoubt", kind="site"),
        march("route-dan", "Russian approach to the Danube", chain(ROAD_DAN), route_kind="campaign"),
        march("route-gurko", "Gurko to the Shipka Pass", chain(RU_GURKO), route_kind="campaign"),
        march("route-osman", "Osman Pasha from Vidin", chain(OSMAN), route_kind="campaign"),
        march("route-gurko2", "Across the Balkan range", chain(GURKO2), route_kind="campaign"),
        march("route-gurko3", "To the gates of Constantinople", chain(GURKO3), route_kind="campaign"),
        region("held", "extent", "Russian-held Bulgaria (approx.)", hull(SVISHTOV, TARNOVO, km=18), side="r"),
        region("bulgaria-ss", "extent", "Bulgaria as at San Stefano (approx.)", hull(SVISHTOV, SOFIA, km=15), side="r"),
        region("bulgaria-n", "extent", "Principality of Bulgaria (approx.)", hull(SVISHTOV, SOFIA, km=15), side="r"),
        region("rumelia", "extent", "Eastern Rumelia (approx.)", hull(PLOVDIV, STARA_ZAGORA, km=15), side="o"),
        region("kars-oblast", "extent", "Kars and Batum oblasts (approx.)", hull(KARS, ARDAHAN, BATUM, km=30), side="r"),
    ]
    return st.doc(
        schema=3, slug="russo-turkish-war-18771878", kind="war",
        entity={"name": "Russo-Turkish War (1877-1878)", "wikidata": "Q174205"},
        title="Russo-Turkish War, 1877-1878", date_label="1877-1878", year=1877,
        period={"start": {"year": 1877, "month": 4}, "end": {"year": 1878, "month": 7}},
        camera={"center": [32.0, 43.0], "zoom": 4.2},
        intro="""On 24 April 1877 Russia declared war on the Ottoman Empire, at the head of a coalition that included Romania, Serbia and Montenegro. Its aims included recovering territory lost in the Crimean War of 1853-1856 and supporting Balkan peoples seeking freedom from Ottoman rule. The war was fought in two theatres. In the Balkans the Russians crossed the Danube at Svishtov in June, were held for months by Osman Pasha's fortified stand at Plevna, then crossed the Balkan Mountains in winter and reached the gates of Constantinople. In the Caucasus they took Ardahan, Kars and Erzurum. After a truce, and with a British fleet sent to deter them from entering Constantinople, they stopped at San Stefano, where a treaty was signed on 3 March 1878.""",
        outcome="The Russian-led coalition won; Romania, Serbia and Montenegro were recognised as independent, Bulgaria became autonomous, and Russia gained Kars and Batum.",
        uncertainty="""All army routes and the Russian-held, Bulgarian, Eastern Rumelian and Kars and Batum outlines are reconstructions: hulls drawn around named towns, not surveyed borders. Suleiman Pasha's August attack on the Shipka Pass is dated 9 August 1877 in one account, which also dates Prince Carol's command at Gorni Studen to 16 August, and 21-26 August in another; the defenders are given as Bulgarian volunteers relieved by Radetsky in the first, and as 5,000 Bulgarian volunteers and 2,500 Russian troops in the second. For the first Russian assault on Plevna, strengths of 6,500 Russians and 5,000 Ottomans are also given. In the Caucasus the Ottoman army is put at 100,000 under Ahmed Muhtar Pasha in one account and at 70,000 at the outbreak of war in another, which gives 75,000 for the Russian Caucasian Army at the start. One account places Batum with Kars, Ardahan, Olti and Sarikamish in the Kars Oblast; in another, the Kars Oblast bordered a separate Batum Oblast to the north. Gurko's occupation of Adrianople is dated only as before the armistice at the end of January 1878. The Russian expeditionary force that crossed the Danube in June is put at about 185,000; Ottoman totals are given as 281,000, and for spring 1877 as 378,000 (Barry) or 490,000-530,000 (Olender). Positions of armies at Shipka, Kars and Edirne are approximate, and the British fleet's position is conjectural.""",
        legend=[{"swatch": "#b91c1c", "label": "Russian-led advance", "style": "line"},
                {"swatch": "#15803d", "label": "Ottoman moves", "style": "line"},
                {"swatch": "#b91c1c", "label": "Russian-held area (approx.)", "style": "fill"}],
        sources=[{"title": "Russo-Turkish War (1877-1878) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Russo-Turkish_War_(1877%E2%80%931878)", "kind": "web"}],
        sides=[{"id": "r", "name": "Russia and allies", "color": "#b91c1c", "polity": {"name": RUS[0], "wikidata": RUS[1]}},
               {"id": "o", "name": "Ottoman Empire", "color": "#15803d", "polity": {"name": OTT[0], "wikidata": OTT[1]}},
               {"id": "b", "name": "British Royal Navy", "color": "#1d4ed8"}],
        units=[{"id": "ru-dan", "side": "r", "kind": "army", "label": "Russian Army of the Danube"},
               {"id": "ru-gurko", "side": "r", "kind": "army", "label": "Gurko's force"},
               {"id": "ru-west", "side": "r", "kind": "army", "label": "Western Detachment"},
               {"id": "ro-army", "side": "r", "kind": "army", "label": "Romanian army"},
               {"id": "serb", "side": "r", "kind": "army", "label": "Serbian army"},
               {"id": "ru-cauc", "side": "r", "kind": "army", "label": "Russian Caucasus corps"},
               {"id": "ot-osman", "side": "o", "kind": "army", "label": "Osman Pasha's army"},
               {"id": "ot-suleiman", "side": "o", "kind": "army", "label": "Suleiman Pasha's army"},
               {"id": "ot-cauc", "side": "o", "kind": "army", "label": "Ottoman army of the Caucasus"},
               {"id": "brit", "side": "b", "kind": "fleet", "label": "British fleet"}],
        features=features,
    )
