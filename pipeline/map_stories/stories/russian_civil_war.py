"""Russian Civil War, 1917-1922 - map story builder (schema 3, war).
Sources: the Wikipedia article "Russian Civil War" (Q79911), read through `brief` and `research`.
Anchors: cities at their own points from `places` (OSM) or the DB; Makhno's base from Q1436243 P625.
Reconstructed: every march line, unit position between towns, the Ufa-Elabuga front line of spring 1919,
the northern Taurida position of Wrangel's army, the rail line of the Czechoslovak Legion, and every
hand-made region (areas held by a side), all marked conjectural.

SUPPORT:
revolution-don: Russian Civil War > Initial anti-Bolshevik uprisings; Geography and chronology
ice-march: Russian Civil War > Ukraine, South Russia, and Caucasus (1918)
czech-revolt: Russian Civil War > Eastern Russia, Siberia and the Far East (1918)
second-kuban: Russian Civil War > Ukraine, South Russia, and Caucasus (1918); Pyotr Wrangel > Joining the Volunteer Army; Anton Denikin > Commander-in-Chief
kazan-omsk: Russian Civil War > Eastern Russia, Siberia and the Far East (1918)
kolchak-offensive: Russian Civil War > Siberia (1919)
moscow-directive: Russian Civil War > South Russia (1919)
orel-voronezh: Russian Civil War > South Russia (1919)
petrograd-1919: Russian Civil War > Estonia, Latvia and Petrograd
siberian-retreat: Russian Civil War > Siberia (1919); Siberia and the Far East (1920-1923); Alexander Kolchak > Defeat and death
novorossiysk: Russian Civil War > South Russia, Ukraine and Kronstadt (1920-1921); Northern Russia (1919)
wrangel-crimea: Russian Civil War > South Russia, Ukraine and Kronstadt (1920-1921); Geography and chronology; Pyotr Wrangel > Defeat and evacuation; Nestor Makhno > Alliance with the Bolsheviks; Makhnovshchina > Starobilsk peace
novorossiysk markers: Kharkiv > Revolution and war of independence; Kyiv > Soviet era; Volgograd > Tsaritsyn
wrangel-evacuation: Russian Civil War > South Russia, Ukraine and Kronstadt (1920-1921); Evacuations
kronstadt: Russian Civil War > South Russia, Ukraine and Kronstadt (1920-1921); Kronstadt rebellion > lead, Aftermath
vladivostok: Russian Civil War > Siberia and the Far East (1920-1923); Casualties
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# places (lon, lat): OSM place points from `places`, or DB / P625
PETROGRAD = (30.316, 59.939)
KRONSTADT = (29.775, 59.991)
NARVA = (28.192, 59.377)
GATCHINA = (30.125, 59.568)
PULKOVO = (30.271, 59.799)
TALLINN = (24.757, 59.437)
MOSCOW = (37.617, 55.751)
TULA = (37.618, 54.193)
ORYOL = (36.100, 52.968)
KURSK = (36.192, 51.727)
KASTORNOYE = (38.131, 51.829)
VORONEZH = (39.201, 51.661)
KHARKIV = (36.231, 49.992)
KYIV = (30.524, 50.450)
ROSTOV = (39.720, 47.222)
NOVOCH = (40.102, 47.411)
MARIUPOL = (37.550, 47.096)
KRASNODAR = (38.977, 45.035)
NOVOROSSIYSK = (37.769, 44.724)
VOLGOGRAD = (44.515, 48.708)
PEREKOP = (33.694, 46.162)
SEVASTOPOL = (33.522, 44.605)
HULIAIPOLE = (36.25, 47.65)          # Q1436243 P625
CONSTANTINOPLE = (28.976, 41.006)
KAZAN = (49.112, 55.795)
ULYANOVSK = (48.403, 54.315)         # Simbirsk
SAMARA = (50.101, 53.196)
UFA = (55.947, 54.726)
YEKATERINBURG = (60.601, 56.838)
OMSK = (73.372, 54.991)
NOVOSIBIRSK = (82.923, 55.029)
KRASNOYARSK = (92.87, 56.01)
IRKUTSK = (104.280, 52.289)
CHITA = (113.501, 52.033)
VLADIVOSTOK = (131.886, 43.115)
MURMANSK = (33.075, 68.971)
ARKHANGELSK = (40.529, 64.541)
EKATERINOSLAV = (35.042, 48.468)     # Dnipro, OSM place point
CHELYABINSK = (61.403, 55.160)       # OSM place point; the Reds took it on 25 July 1919

# approximate positions (conjectural)
TOBOL_FRONT = (65.34, 55.44)         # Kurgan on the Tobol, standing in for the Tobol front of autumn 1919
ELABUGA = (52.06, 55.76)             # Yelabuga; the Red 5th Army reached it on 26 May 1919
FRONT_APR19 = (51.5, 55.0)           # east of the Glazov-Chistopol-Bugulma line, approximate
TAURIDA = (35.0, 46.9)               # northern Taurida, Wrangel's push, approximate

# route segments
ICE1 = [ROSTOV, (39.1, 46.2), (38.9, 45.4), (38.97, 45.05)]
ICE2 = [(38.97, 45.05), (39.8, 46.0), NOVOCH]
RAIL = [SAMARA, UFA, YEKATERINBURG, OMSK, NOVOSIBIRSK, KRASNOYARSK, IRKUTSK, (107.5, 51.8), CHITA, (123.9, 54.0), (128.1, 51.4), (135.07, 48.48), VLADIVOSTOK]
SOUTH1 = [ROSTOV, (38.0, 48.6), KHARKIV]
SOUTH2 = [KHARKIV, KURSK, ORYOL]
YUD = [NARVA, GATCHINA, PULKOVO]
RETREAT = [OMSK, NOVOSIBIRSK, KRASNOYARSK, IRKUTSK, (107.5, 51.8), CHITA]
NOVO1 = [ROSTOV, (39.2, 46.0), KRASNODAR, NOVOROSSIYSK]
NOVO_SEA = [NOVOROSSIYSK, (35.5, 44.0), (33.3, 44.35), SEVASTOPOL]
EVAC_SEA = [SEVASTOPOL, (32.5, 43.6), (30.5, 42.2), (29.2, 41.25), CONSTANTINOPLE]

RSFSR = ("Russian Soviet Federative Socialist Republic", "Q2184")
WHITES = ("White movement", "Q104309")


def build() -> dict:
    st = Story()

    # 1 -- Revolution and the Don
    st.step("revolution-don", "The Don rises against the Bolsheviks", "November-December 1917", """
        The Bolsheviks took power in Petrograd in the October Revolution, and not everyone accepted it. General Kaledin of the Don Cossacks refused to recognise the new government and took authority in the Don region, where General Alekseev began forming the Volunteer Army at Novocherkassk from officers, cadets and students. In December Kornilov, Denikin and other officers who had escaped from jail joined him. On 9 December the Military Revolutionary Committee in Rostov rose and held the city for five days before the Alekseev Organization helped Kaledin retake it. Peter Kenez regards that operation as the beginning of the civil war.""",
            date=when(1917, 11, end=(1917, 12)),
            camera={"center": [40.0, 48.0], "zoom": 5.2},
            entities=[ent(*RSFSR, role="Bolshevik-led state", show=True),
                      ent(*WHITES, role="anti-Bolshevik movement"),
                      ent("Bolsheviks", "Q83372", role="seized power in Petrograd"),
                      ent("Lavr Kornilov", "Q276193", role="joined the Volunteer Army"),
                      ent("Anton Denikin", "Q108314", role="joined the Volunteer Army")])
    st.state("petrograd", active=True)
    st.state("novocherkassk", active=True)
    st.state("rostov", active=True, state="contested")
    st.put("white-vol", at=list(NOVOCH))
    st.put("red-south", at=list(ROSTOV))

    # 2 -- Ice March
    st.step("ice-march", "The Ice March", "February-May 1918", """
        The German-Austrian offensive Operation Faustschlag, begun on 18 February, led the Bolsheviks to accept the Treaty of Brest-Litovsk in March and had by April removed them from Ukraine. In the south the Volunteer Army, pressed by Soviet forces, began its Ice March toward the Kuban on 22 February 1918 and joined the Kuban Cossacks for a failed assault on Yekaterinodar. The Soviets retook Rostov the day after the march began. Kornilov was killed on 13 April and Denikin took command. Fighting off pursuers without respite, the army broke back toward the Don by May, where a Cossack uprising against the Bolsheviks had begun.""",
            date=when(1918, 2, end=(1918, 5)),
            camera={"center": [39.5, 46.3], "zoom": 5.6},
            entities=[ent(*RSFSR, show=True),
                      ent("Treaty of Brest-Litovsk", "Q122371", role="peace with the Central Powers"),
                      ent("Lavr Kornilov", "Q276193", role="killed 13 April"),
                      ent("Anton Denikin", "Q108314", role="took command")])
    st.state("ice-route", active=True, line=chain(ICE1, ICE2))
    st.state("krasnodar", active=True, state="contested")
    st.hide("red-south")
    st.put("white-vol", start=list(NOVOCH), at=list(NOVOCH), move="march", via=ICE1[1:] + ICE2[1:-1])
    conj(st)

    # 3 -- Czechoslovak Legion and Komuch
    st.step("czech-revolt", "The Czechoslovak Legion and the Volga governments", "May-July 1918", """
        The revolt of the Czechoslovak Legion broke out in May 1918, and the legion came to hold the Trans-Siberian Railway from Ufa to Vladivostok while uprisings overthrew Bolshevik rule in other towns. With its support, Mensheviks and Socialist-Revolutionaries took Samara and Saratov and set up the Committee of Members of the Constituent Assembly, the Komuch, whose authority by July covered much of the area the legion held. On 7 July the western part of the legion declared a new eastern front. On 17 July, shortly before Yekaterinburg fell, the former tsar and his family were murdered.""",
            date=when(1918, 5, end=(1918, 7)),
            camera={"center": [62.0, 54.5], "zoom": 3.2},
            entities=[ent(*RSFSR, show=True),
                      ent(*WHITES, role="anti-Bolshevik movement")])
    st.state("rail-route", active=True, line=chain(RAIL))
    st.state("samara", active=True, state="captured", by="czech")
    st.state("ufa", active=True)
    st.state("yekaterinburg", active=True)
    st.state("omsk", active=True)
    st.put("czech", at=list(SAMARA))

    # 4 -- Second Kuban campaign
    st.step("second-kuban", "The Volunteer Army takes the Kuban", "June 1918-January 1919", """
        In June 1918 the Volunteer Army, some 9,000 men, began its Second Kuban campaign and captured Yekaterinodar on 16 August, followed by Armavir and Stavropol. By early 1919 it controlled the Northern Caucasus. General Alekseev died on 8 October; on 8 January 1919 Denikin became Supreme Commander of the Armed Forces of South Russia, uniting the Volunteer Army with Krasnov's Don Army. In that reorganisation Wrangel was given command of the Caucasian Volunteer Army, the main fighting force in the Northern Caucasus. In December three-fourths of the army was in the Northern Caucasus.""",
            date=when(1918, 6, end=(1919, 1)),
            camera={"center": [40.5, 46.0], "zoom": 5.4},
            entities=[ent(*WHITES, role="anti-Bolshevik movement"),
                      ent("Anton Denikin", "Q108314", role="Supreme Commander from 8 January 1919"),
                      ent("Pyotr Wrangel", "Q108260", role="commanded the Caucasian Volunteer Army"),
                      ent(*RSFSR, show=True)])
    st.state("krasnodar", state="captured", by="whites")
    st.state("novorossiysk", active=True)
    st.state("white-south", active=True, area=hull(NOVOCH, KRASNODAR, NOVOROSSIYSK, km=30))
    st.put("white-vol", start=list(NOVOCH), at=list(KRASNODAR), move="march", via=[(40.0, 46.0)])
    conj(st)
    st.hide("czech")

    # 5 -- Kazan to Omsk
    st.step("kazan-omsk", "From Kazan to Kolchak's coup", "August-December 1918", """
        Colonel Kappel's White detachment captured Kazan on 7 August; Red forces retook it on 8 September, Simbirsk fell on 11 September and Samara on 8 October, and the Whites fell back to Ufa and Orenburg. In September the Komuch, the Siberian Provisional Government and others agreed at Ufa on a new government in Omsk under a five-man Directory. In Omsk its War Minister, Rear-Admiral Kolchak, gained the upper hand, and a coup on 18 November made him Supreme Ruler. In mid-December the Whites left Ufa but took Perm on 24 December.""",
            date=when(1918, 8, end=(1918, 12)),
            camera={"center": [56.0, 55.0], "zoom": 3.9},
            entities=[ent("Alexander Kolchak", "Q185718", role="Supreme Ruler from 18 November", show=False),
                      ent(*WHITES, role="anti-Bolshevik movement"),
                      ent(*RSFSR, role="held Moscow", show=True)])
    st.hide("white-vol")
    st.state("kazan", active=True)
    st.state("ulyanovsk", active=True)
    st.state("samara", state="captured", by="reds")
    st.state("rail-route", line=chain(RAIL[:6]))
    st.state("kolchak-east", active=True, area=hull(UFA, OMSK, YEKATERINBURG, KRASNOYARSK, km=60))
    st.put("white-east", start=list(KAZAN), at=list(UFA), move="retreat", via=[(52.5, 55.0)])
    conj(st)
    st.put("red-east", start=list(KAZAN), at=list(SAMARA), move="advance", via=[ULYANOVSK])
    st.note(OMSK, "Kolchak proclaimed Supreme Ruler, 18 Nov", "event")

    # 6 -- Kolchak's offensive and the Red counterstroke
    st.step("kolchak-offensive", "Kolchak's spring offensive", "March-June 1919", """
        At the start of March 1919 the Whites opened a general offensive on the eastern front. Ufa was retaken on 13 March, and by mid-April the White army had halted along the Glazov-Chistopol-Bugulma-Buguruslan-Sharlyk line. The Reds counterattacked at the end of April: the 5th Army under Tukhachevsky took Elabuga on 26 May, Sarapul on 2 June and Izhevsk on the 7th and kept pushing. Both sides had victories and losses, but by midsummer the Red Army was the larger and had recovered territory.""",
            date=when(1919, 3, end=(1919, 6)),
            camera={"center": [53.5, 55.0], "zoom": 5.0},
            entities=[ent("Alexander Kolchak", "Q185718", role="Supreme Ruler"),
                      ent(*RSFSR, show=True),
                      ent("Red Army", "Q251395", role="counteroffensive from late April")])
    st.state("ufa", state="captured", by="whites")
    st.put("white-east", start=list(UFA), at=list(FRONT_APR19), move="advance", via=[(53.5, 54.9)])
    conj(st)
    st.put("red-east", start=list(SAMARA), at=list(ELABUGA), move="advance", via=[(50.5, 54.8)])
    conj(st)

    # 7 -- Moscow directive
    st.step("moscow-directive", "Denikin's march on Moscow begins", "June-August 1919", """
        Britain supplied Denikin's Armed Forces of South Russia with money, weapons and munitions during 1919, while the French landing at Odessa ended in evacuation in April. On 22 May Wrangel's Caucasian Army defeated the Soviet 10th Army at Velikoknyazheskaya and took Tsaritsyn on 1 July. May-Mayevsky captured Kharkov on 25 June and Ekaterinoslav on 30 June, and Sidorin advanced toward Voronezh. On 3 July Denikin issued his Moscow directive, ordering his armies to converge on the capital. The Reds had retaken Kiev on 3 February.""",
            date=when(1919, 6, end=(1919, 8)),
            camera={"center": [40.0, 48.5], "zoom": 4.6},
            entities=[ent(*WHITES, role="Armed Forces of South Russia"),
                      ent("Anton Denikin", "Q108314", role="Moscow directive, 3 July"),
                      ent("Pyotr Wrangel", "Q108260", role="Caucasian Army, Tsaritsyn"),
                      ent(*RSFSR, show=True)])
    st.state("kharkiv", active=True, state="captured", by="whites")
    st.state("volgograd", active=True, state="captured", by="whites")
    st.state("south-route", active=True, line=chain(SOUTH1))
    st.state("white-south", area=hull(EKATERINOSLAV, ROSTOV, VOLGOGRAD, KHARKIV, KRASNODAR, NOVOROSSIYSK, km=40))
    st.hide("white-east")
    st.hide("red-east")
    st.put("white-vol", start=list(KRASNODAR), at=list(KHARKIV), move="advance", via=[ROSTOV, (38.0, 48.6)])
    conj(st)
    st.put("white-cauc", start=list(KRASNODAR), at=list(VOLGOGRAD), move="advance", via=[(41.0, 46.5), (43.0, 47.5)])
    conj(st)

    # 8 -- Orel to Voronezh
    st.step("orel-voronezh", "Orel, Voronezh and the turn", "August-December 1919", """
        On 14 August the Bolsheviks launched a Southern Front counteroffensive; after six weeks it failed. The Red Army was forced out of Kiev on 30 August, and the Whites took Kursk on 20 September and Orel on 14 October, 330 km from Moscow and their closest point. Peter Kenez writes that in October Denikin ruled over forty million people. Then the Reds, with a hundred thousand new soldiers, struck back: May-Mayevsky had to evacuate Orel on 20 October, Budyonny's cavalry took Voronezh on 24 October, and the Red Army took the rail junction of Kastornoye on 15 November and retook Kursk in mid-November. Denikin's overstretched line broke, and his reserves were tied down against Makhno's forces in the rear.""",
            date=when(1919, 8, end=(1919, 12)),
            camera={"center": [37.0, 50.5], "zoom": 5.0},
            entities=[ent(*WHITES, role="Armed Forces of South Russia"),
                      ent("Nestor Makhno", "Q47900", role="Insurgent Army in the White rear"),
                      ent("Makhnovshchina", "Q1436243", role="anarchist Insurgent Army"),
                      ent(*RSFSR, show=True)])
    st.state("kyiv", active=True, state="captured", by="whites")
    st.state("oryol", active=True, state="abandoned")
    st.state("kursk", active=True, state="captured", by="reds")
    st.state("voronezh", active=True, state="captured", by="reds")
    st.state("south-route", line=chain(SOUTH1, SOUTH2))
    st.state("white-south", area=hull(ORYOL, KYIV, ROSTOV, VOLGOGRAD, KRASNODAR, NOVOROSSIYSK, km=40))
    st.put("white-vol", start=list(KHARKIV), at=list(ORYOL), move="advance", via=[KURSK])
    conj(st)
    st.hide("white-cauc")
    st.put("red-south", start=list(VORONEZH), at=list(KURSK), move="advance", via=[KASTORNOYE])
    conj(st)
    st.put("makhno", at=list(HULIAIPOLE))

    # 9 -- Petrograd
    st.step("petrograd-1919", "Yudenich before Petrograd", "October-November 1919", """
        General Yudenich spent the summer organising the Northwestern Army in Estonia with local and British support. In October he attacked Petrograd with about 20,000 men, using night attacks and cavalry to turn the Red flanks, and had six British tanks. By 19 October he reached the outskirts. Some Bolshevik leaders in Moscow would have given up the city, but Trotsky refused and organised its defence, arming workers and bringing troops from Moscow; within weeks the defenders had tripled and outnumbered Yudenich three to one. Short of supplies, he withdrew. Estonia disarmed and interned units that crossed its border.""",
            date=when(1919, 10, end=(1919, 11)),
            camera={"center": [29.5, 59.6], "zoom": 6.3},
            entities=[ent("Leon Trotsky", "Q33391", role="organised the defence"),
                      ent("Estonian War of Independence", "Q1127302", role="Estonia's war with Soviet Russia"),
                      ent(*RSFSR, show=True),
                      ent(*WHITES, role="Northwestern Army")])
    st.state("narva", active=True)
    st.state("tallinn", active=True)
    st.state("yudenich-route", active=True, line=chain(YUD))
    for u in ("white-vol", "white-east", "red-east", "makhno"):
        st.hide(u)
    st.put("white-nw", start=list(NARVA), at=list(PULKOVO), move="advance", via=[GATCHINA])
    conj(st)
    st.put("red-north", at=list(PETROGRAD))

    # 10 -- Siberia
    st.step("siberian-retreat", "The fall of Omsk and the winter retreat", "October 1919-February 1920", """
        In September 1919 the Whites made a last offensive on the Tobol, but the Reds counterattacked on 14 October and the Whites began an unbroken retreat east. The Red Army captured Omsk on 14 November, and by December the White forces in Siberia had essentially ceased to exist. After about three months, in mid-February 1920, the survivors crossed Lake Baikal and reached the Chita area, joining Ataman Semenov. Kolchak gave up command, was arrested by the Czechoslovak Legion on his way to Irkutsk and was handed over to the socialist Political Centre there; on 6-7 February he and Prime Minister Pepelyaev were shot.""",
            date=when(1919, 10, end=(1920, 2)),
            camera={"center": [88.0, 54.5], "zoom": 3.1},
            entities=[ent("Alexander Kolchak", "Q185718", role="shot 6-7 February 1920"),
                      ent(*RSFSR, show=True),
                      ent("Red Army", "Q251395", role="took Omsk")])
    st.state("omsk", state="captured", by="reds")
    st.state("ufa", state="captured", by="reds")
    st.state("irkutsk", active=True)
    st.state("chita", active=True)
    st.state("retreat-route", active=True, line=chain(RETREAT))
    st.state("kolchak-east", area=hull(IRKUTSK, CHITA, km=60))
    for u in ("white-vol", "makhno", "white-nw", "red-north"):
        st.hide(u)
    st.put("white-east", start=list(TOBOL_FRONT), at=list(CHITA), move="retreat", via=[OMSK] + RETREAT[1:-1])
    conj(st)
    st.put("red-east", start=list(CHELYABINSK), at=list(OMSK), move="advance", via=[TOBOL_FRONT])
    conj(st)
    st.note(offset(IRKUTSK, east=0, north=70_000), "Kolchak shot, 6-7 Feb 1920", "death")

    # 11 -- Novorossiysk and the North
    st.step("novorossiysk", "Retreat to Novorossiysk and the Crimea", "January-March 1920", """
        On 6 January 1920 the Reds reached the Black Sea at Mariupol and Taganrog, and on 9 January Rostov. Kenez notes that the Whites had lost all their 1919 gains. Denikin's army fell back across the Kuban toward Novorossiysk, and Russian and Allied ships carried about 40,000 of his men to Crimea without horses or heavy equipment, while about 20,000 were left behind to disperse or be captured. In the north the British had pulled out of Murmansk and Arkhangelsk before the winter, and Miller's remaining Whites evacuated the region in February 1920. Denikin stepped down.""",
            date=when(1920, 1, end=(1920, 3)),
            camera={"center": [37.5, 46.2], "zoom": 4.9},
            entities=[ent("Anton Denikin", "Q108314", role="stepped down after the evacuation"),
                      ent(*WHITES, role="Armed Forces of South Russia"),
                      ent(*RSFSR, show=True)])
    for u in ("red-east", "white-nw", "red-north"):
        st.hide(u)
    st.state("murmansk", active=True)
    st.state("arkhangelsk", active=True)
    st.state("rostov", state="captured", by="reds")
    st.state("novorossiysk", state="abandoned")
    st.state("krasnodar", state="abandoned")
    st.state("kharkiv", state="captured", by="reds")
    st.state("volgograd", state="captured", by="reds")
    st.state("kyiv", state="abandoned")
    st.state("kolchak-east", active=False)
    st.state("white-south", area=hull(ROSTOV, KRASNODAR, NOVOROSSIYSK, km=30))
    st.state("novo-route", active=True, line=chain(NOVO1))
    st.put("red-south", start=list(KURSK), at=list(ROSTOV), move="advance", via=[KHARKIV, (38.0, 48.2)])
    conj(st)
    st.put("white-vol", start=list(ORYOL), at=list(NOVOROSSIYSK), move="retreat", via=[KHARKIV, ROSTOV, KRASNODAR])
    conj(st)
    st.put("white-fleet", start=list(NOVOROSSIYSK), at=list(SEVASTOPOL), move="sail", via=NOVO_SEA[1:-1])
    conj(st)

    # 12 -- Wrangel in Crimea
    st.step("wrangel-crimea", "Wrangel in the Crimea", "March-October 1920", """
        The military council chose Wrangel to command, and he rebuilt the army into a force able to fight as a regular body; it remained an organised force in the Crimea. In June 1920 he launched the Northern Taurida Operation, broke out of the Crimea and took a large territory to the north, helped by the diversion of Red Army forces to the Polish-Soviet War. After this White offensive the Bolsheviks and Makhno's insurgents allied again: Makhno's army narrowly voted for the pact in August, and in October the Insurgent Army drove the Whites out of Huliaipole for the last time; it attacked and defeated several of Wrangel's regiments in southern Ukraine. After Poland signed an armistice with the Soviets in October, the Red Army concentrated overwhelming forces against Wrangel and halted his offensive.""",
            date=when(1920, 3, end=(1920, 10)),
            camera={"center": [35.0, 46.5], "zoom": 5.8},
            entities=[ent("Pyotr Wrangel", "Q108260", role="Commander-in-Chief"),
                      ent("Makhnovshchina", "Q1436243", role="allied with Moscow in 1920"),
                      ent("Polish-Soviet War", "Q186284", role="drew Red Army forces away"),
                      ent(*RSFSR, show=True)])
    st.state("sevastopol", active=True)
    st.state("perekop", active=True)
    st.state("white-south", active=False)
    st.state("crimea-held", active=True, area=hull(PEREKOP, SEVASTOPOL, (36.45, 45.25), km=15))
    st.hide("white-vol")
    st.put("white-crimea", start=list(SEVASTOPOL), at=list(TAURIDA), move="advance", via=[PEREKOP])
    conj(st)
    st.put("makhno", start=list(HULIAIPOLE), at=[35.3, 47.2], move="attack")

    # 13 -- Wrangel evacuation
    st.step("wrangel-evacuation", "Evacuation from the Crimea", "November 1920", """
        Wrangel's northern offensive failed, and his troops were forced south by the Red Army and the Insurgent Army, which pursued them into the Crimea. On 14 November 1920 Wrangel's fleet evacuated him and his army to Constantinople, ending the struggle between Reds and Whites in southern Russia. Around one to two million people, many with Wrangel, left Russia as White emigres; they included a large share of the educated and skilled population. After the defeat of Wrangel the Red Army repudiated its alliance with Makhno and moved against his forces.""",
            date=when(1920, 11),
            camera={"center": [32.0, 44.5], "zoom": 5.3},
            entities=[ent("Pyotr Wrangel", "Q108260", role="evacuated 14 November"),
                      ent("Nestor Makhno", "Q47900", role="ally turned target"),
                      ent(*RSFSR, show=True)])
    st.state("constantinople", active=True)
    st.state("evac-route", active=True, line=sea_chain(EVAC_SEA))
    st.put("white-crimea", start=list(TAURIDA), at=list(PEREKOP), move="retreat")
    st.put("red-south", start=list(ROSTOV), at=list(PEREKOP), move="advance", via=[MARIUPOL, (35.4, 46.8)])
    conj(st)
    st.put("makhno", start=[35.3, 47.2], at=[34.4, 46.5], move="advance")
    st.put("white-fleet", start=list(SEVASTOPOL), at=list(CONSTANTINOPLE), move="sail", via=EVAC_SEA[1:-1])
    conj(st)

    # 14 -- Kronstadt
    st.step("kronstadt", "Kronstadt and the end of war communism", "March 1921", """
        Strikes and demonstrations in Moscow, Petrograd and the countryside marked early 1921, the product of war communism. In March the workers of Petrograd were joined by the sailors of the island fortress of Kronstadt; the rebels demanded newly elected soviets including socialists and anarchists, economic freedom for peasants and workers and an end to bureaucratic organs. Red Army forces crushed the rising: rebels were killed in battle and executed in the following weeks, and many more fled abroad and to the countryside. The rising coincided with the 10th Party Congress and hastened the New Economic Policy, which replaced war communism; Lenin also issued a temporary ban on factions. The campaign against Makhno's anarchists intensified through 1921.""",
            date=when(1921, 3),
            camera={"center": [29.9, 60.0], "zoom": 8.0},
            entities=[ent("Vladimir Lenin", "Q1394", role="banned party factions"),
                      ent(*RSFSR, show=True),
                      ent("Red Army", "Q251395", role="suppressed the rising")])
    st.state("kronstadt", active=True, state="captured", by="reds")
    st.hide("white-crimea")
    st.hide("makhno")
    st.hide("white-fleet")
    st.put("red-north", start=list(PETROGRAD), at=list(KRONSTADT), move="attack")

    # 15 -- Vladivostok
    st.step("vladivostok", "Vladivostok and the Far East", "June-October 1922", """
        Remnants of Kolchak's army had held Chita with Japanese support, but after the Japanese withdrew from Transbaikalia Ataman Semenov was driven out by the Red Army in November 1920 and took refuge in China. The Japanese, who had considered annexing the Amur region, pulled out of the Priamurye between June and October 1922 as the Far Eastern Republic's People's Revolutionary Army retook most of the area. Vladivostok fell to the Red Army on 25 October 1922 and the Provisional Priamur Government ended. The last pocket, Ayano-Maysky, surrendered in June 1923.""",
            date=when(1922, 6, end=(1922, 10)),
            camera={"center": [122.0, 49.0], "zoom": 3.7},
            entities=[ent(*RSFSR, show=True),
                      ent("Red Army", "Q251395", role="took Vladivostok"),
                      ent("Vladivostok", "Q959", role="fell 25 October 1922")])
    st.state("vladivostok", active=True, state="captured", by="reds")
    st.state("far-route", active=True, line=chain([CHITA, (123.9, 54.0), (128.1, 51.4), (135.07, 48.48), VLADIVOSTOK]))
    st.hide("white-east")
    st.hide("red-north")
    st.put("red-far", start=list(CHITA), at=list(VLADIVOSTOK), move="advance", via=[(123.9, 54.0), (128.1, 51.4), (135.07, 48.48)])
    conj(st)

    features = [
        city("petrograd", PETROGRAD, "Petrograd", name="Saint Petersburg", qid="Q656"),
        city("novocherkassk", NOVOCH, "Novocherkassk", name="Novocherkassk", qid="Q175452"),
        city("rostov", ROSTOV, "Rostov", name="Rostov-on-Don", qid="Q908"),
        city("krasnodar", KRASNODAR, "Yekaterinodar", name="Krasnodar", qid="Q3646"),
        city("novorossiysk", NOVOROSSIYSK, "Novorossiysk", name="Novorossiysk", qid="Q15760", kind="port"),
        city("samara", SAMARA, "Samara", name="Samara", qid="Q894"),
        city("ufa", UFA, "Ufa", name="Ufa", qid="Q911"),
        city("yekaterinburg", YEKATERINBURG, "Yekaterinburg", name="Yekaterinburg", qid="Q887"),
        city("omsk", OMSK, "Omsk", name="Omsk", qid="Q898"),
        city("kazan", KAZAN, "Kazan", name="Kazan", qid="Q900"),
        city("ulyanovsk", ULYANOVSK, "Simbirsk", name="Ulyanovsk", qid="Q5627"),
        city("kharkiv", KHARKIV, "Kharkov", name="Kharkiv", qid="Q42308"),
        city("volgograd", VOLGOGRAD, "Tsaritsyn", name="Volgograd"),
        city("kyiv", KYIV, "Kiev", name="Kyiv", qid="Q1899"),
        city("oryol", ORYOL, "Orel", name="Oryol", qid="Q3118"),
        city("kursk", KURSK, "Kursk", name="Kursk", qid="Q3159"),
        city("voronezh", VORONEZH, "Voronezh", name="Voronezh", qid="Q3426"),
        city("narva", NARVA, "Narva", name="Narva", qid="Q102158"),
        city("tallinn", TALLINN, "Tallinn", name="Tallinn", qid="Q1770", kind="port"),
        city("irkutsk", IRKUTSK, "Irkutsk", name="Irkutsk", qid="Q6576"),
        city("chita", CHITA, "Chita", name="Chita", qid="Q53139"),
        city("murmansk", MURMANSK, "Murmansk", name="Murmansk", kind="port"),
        city("arkhangelsk", ARKHANGELSK, "Arkhangelsk", name="Arkhangelsk", qid="Q1851", kind="port"),
        city("sevastopol", SEVASTOPOL, "Sevastopol", name="Sevastopol", qid="Q7525", kind="port"),
        city("perekop", PEREKOP, "Perekop", name="Perekop", qid="Q17682271"),
        city("constantinople", CONSTANTINOPLE, "Constantinople", name="Constantinople", qid="Q16869", kind="port"),
        city("kronstadt", KRONSTADT, "Kronstadt", name="Kronstadt", kind="port"),
        city("vladivostok", VLADIVOSTOK, "Vladivostok", name="Vladivostok", qid="Q959", kind="port"),
        march("ice-route", "Ice March, 1918", chain(ICE1, ICE2), route_kind="campaign"),
        march("rail-route", "Czechoslovak Legion on the railway, 1918", chain(RAIL), route_kind="campaign"),
        march("south-route", "White advance on Moscow, 1919", chain(SOUTH1, SOUTH2), route_kind="campaign"),
        march("yudenich-route", "Yudenich's advance, October 1919", chain(YUD), route_kind="campaign"),
        march("retreat-route", "White retreat from Omsk, 1919-20", chain(RETREAT), route_kind="campaign"),
        march("novo-route", "Retreat to Novorossiysk, 1920", chain(NOVO1), route_kind="campaign"),
        march("evac-route", "Evacuation from the Crimea, November 1920", sea_chain(EVAC_SEA), route_kind="voyage"),
        march("far-route", "Red advance to Vladivostok, 1922", chain([CHITA, (123.9, 54.0), (128.1, 51.4), (135.07, 48.48), VLADIVOSTOK]), route_kind="campaign"),
        region("white-south", "extent", "White-held south, reconstructed", hull(NOVOCH, KRASNODAR, NOVOROSSIYSK, km=30), side="whites"),
        region("kolchak-east", "extent", "Kolchak's territory, reconstructed", hull(UFA, OMSK, YEKATERINBURG, km=60), side="whites"),
        region("crimea-held", "extent", "Wrangel's Crimea, reconstructed", hull(PEREKOP, SEVASTOPOL, km=15), side="whites"),
    ]
    return st.doc(
        schema=3, slug="russian-civil-war", kind="war",
        entity={"name": "Russian Civil War", "wikidata": "Q79911"},
        title="Russian Civil War, 1917-1922", date_label="1917-1922", year=1917,
        period={"start": {"year": 1917, "month": 11}, "end": {"year": 1922, "month": 10}},
        camera={"center": [60.0, 54.0], "zoom": 2.6},
        intro="""The Russian Civil War was a multi-party civil war in the former Russian Empire that began after the Bolsheviks overthrew the Provisional Government in the October Revolution of 1917 and became a full-scale war in May-June 1918. Its two main sides were the Red Army, fighting for a Bolshevik-led socialist state under Lenin, and the White movement, led mainly by right-leaning officers of the old army and united around Kolchak. Anarchists of the Makhnovshchina, Left Socialist-Revolutionaries, national independence movements and foreign powers also took part. This story follows the White fronts on the Don and Kuban, in Siberia, in the Baltic and in the Crimea until the Red Army's victory at Vladivostok.""",
        outcome="Bolshevik victory; the RSFSR and later the Soviet Union emerged over most of the former empire, at a cost of millions of lives.",
        uncertainty="""Marches, unit positions, 1919 fronts, Wrangel's Taurida position, the legion's railway and shaded areas are reconstructed. Unattributed figures give peak strengths of 5,498,000 Red and 1,023,000 White, and losses of 939,755 Red killed and missing and 650,000 White killed; Soviet demographer Boris Urlanis estimated 300,000 killed in action in this war and the Polish-Soviet War, and 450,000 military dead of disease. As many as 10 million people died as a result of the war, mostly civilians; casualties are also put at 7 to 12 million. Western historians have no consensus on Red Terror deaths: estimates run from 50,000 to 200,000 executed, most about 100,000; Robert Conquest gives 140,000 shot, Jonathan Smele perhaps less than half that, Vadim Erlikhman at least 1,200,000 victims and Sergei Volkov 2 million, which other major scholars do not appear to have confirmed. An unattributed estimate puts the White Terror at about 300,000 killed. Unattributed figures give about a thousand Kronstadt rebels killed in battle and another thousand executed in the following weeks; another account has hundreds of prisoners killed in Kronstadt and hundreds more shot when the Petrograd jails were full. Kursk's recapture is dated 15 November, or two days after Kastornoye fell that day. Wrangel is also named Denikin's chief of staff in 1919. One account puts the Makhno alliance and Wrangel's retreat before the harvest ahead of his attack north, to exploit Red defeats late in the Polish-Soviet War.""",
        legend=[{"swatch": "#b91c1c", "label": "Red forces", "style": "fill"},
                {"swatch": "#f8fafc", "label": "White forces", "style": "fill"},
                {"swatch": "#171717", "label": "Insurgent Army (Makhno)", "style": "fill"},
                {"swatch": "#16a34a", "label": "Czechoslovak Legion", "style": "fill"},
                {"swatch": "#475569", "label": "Marches and voyages (reconstructed)", "style": "line"}],
        sources=[{"title": "Russian Civil War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Russian_Civil_War", "kind": "web"}],
        sides=[{"id": "reds", "name": "Red Army / RSFSR", "color": "#b91c1c", "polity": {"name": RSFSR[0], "wikidata": RSFSR[1]}},
               {"id": "whites", "name": "White movement", "color": "#e2e8f0", "polity": {"name": WHITES[0], "wikidata": WHITES[1]}},
               {"id": "makhno", "name": "Insurgent Army (Makhno)", "color": "#171717", "polity": {"name": "Makhnovshchina", "wikidata": "Q1436243"}},
               {"id": "czech", "name": "Czechoslovak Legion", "color": "#16a34a"}],
        units=[{"id": "white-vol", "side": "whites", "kind": "army", "label": "Volunteer Army / Armed Forces of South Russia"},
               {"id": "white-cauc", "side": "whites", "kind": "army", "label": "Caucasian Army (Wrangel)"},
               {"id": "white-east", "side": "whites", "kind": "army", "label": "Eastern White armies (Kolchak)"},
               {"id": "white-nw", "side": "whites", "kind": "army", "label": "Northwestern Army (Yudenich)"},
               {"id": "white-crimea", "side": "whites", "kind": "army", "label": "Wrangel's army"},
               {"id": "white-fleet", "side": "whites", "kind": "fleet", "label": "Evacuation ships"},
               {"id": "red-south", "side": "reds", "kind": "army", "label": "Red Southern Front"},
               {"id": "red-east", "side": "reds", "kind": "army", "label": "Red Eastern Front"},
               {"id": "red-north", "side": "reds", "kind": "army", "label": "Red forces at Petrograd"},
               {"id": "red-far", "side": "reds", "kind": "army", "label": "Far Eastern Republic army"},
               {"id": "makhno", "side": "makhno", "kind": "army", "label": "Insurgent Army"},
               {"id": "czech", "side": "czech", "kind": "army", "label": "Czechoslovak Legion"}],
        features=features,
    )
