"""War of the Spanish Succession, 1701-1714 — map story builder (schema 3, war).
Sources: Wikipedia articles War of the Spanish Succession (Q150701), Battle of Blenheim, Malplaquet, Siege of Turin, read through `brief` and `research`.
Anchors: battle sites and cities from their P625 or OSM points (`places`); reconstructed: army routes between named places, the Iberian
and Rhine regions, the fleet's route, every unit position away from a named battlefield.

SUPPORT:
succession: War of the Spanish Succession > Prelude to war
italy-1701: War of the Spanish Succession > Military campaigns; 1701–1708 > Italy
low-countries-1702: War of the Spanish Succession > Prelude to war; War of the Spanish Succession > Military campaigns; 1701–1708 > Low Countries, Rhine, and Danube
vigo-bay: Battle of Vigo Bay > lead; Battle of Vigo Bay > Allied pursuit; War of the Spanish Succession > Military campaigns; 1701–1708 > Spain and Portugal
rhine-1703: War of the Spanish Succession > Military campaigns; 1701–1708 > Low Countries, Rhine, and Danube; War of the Spanish Succession > Military campaigns; 1701–1708 > Italy
iberia-1704: War of the Spanish Succession > Military campaigns; 1701–1708 > Spain and Portugal; Capture of Gibraltar > lead; Capture of Gibraltar > Prelude
danube-march: Battle of Blenheim > lead; Battle of Blenheim > Protagonists march to the Danube; War of the Spanish Succession > Military campaigns; 1701–1708 > Low Countries, Rhine, and Danube
blenheim: Battle of Blenheim > lead; Battle of Blenheim > The battlefield; Battle of Blenheim > Final positioning; War of the Spanish Succession > Military campaigns; 1701–1708 > Low Countries, Rhine, and Danube
ramillies: Battle of Ramillies > lead; Battle of Ramillies > Initial dispositions; War of the Spanish Succession > Military campaigns; 1701–1708 > Low Countries, Rhine, and Danube; War of the Spanish Succession > Military campaigns; 1701–1708 > Italy
spain-1706: War of the Spanish Succession > Military campaigns; 1701–1708 > Spain and Portugal
turin: Siege of Turin > lead; Siege of Turin > Siege; Siege of Turin > Battle; War of the Spanish Succession > Military campaigns; 1701–1708 > Italy
almansa-toulon: Battle of Almansa > lead; Battle of Almansa > Background; Battle of Almansa > Battle; Siege of Turin > Aftermath; War of the Spanish Succession > Military campaigns; 1701–1708 > Spain and Portugal; War of the Spanish Succession > Military campaigns; 1701–1708 > Italy
oudenarde: Battle of Oudenarde > lead; War of the Spanish Succession > Military campaigns; 1701–1708 > Low Countries, Rhine, and Danube
malplaquet: Battle of Malplaquet > lead; Battle of Malplaquet > Prelude; War of the Spanish Succession > Towards peace; 1709–1715 > Diplomacy and renewed war
spain-1710: Battle of Villaviciosa > lead; War of the Spanish Succession > Towards peace; 1709–1715 > Diplomacy and renewed war; War of the Spanish Succession > Towards peace; 1709–1715 > Negotiations
london-1711: War of the Spanish Succession > Towards peace; 1709–1715 > Negotiations
denain: Battle of Denain > Battle; Battle of Denain > Aftermath; War of the Spanish Succession > Towards peace; 1709–1715 > Peace of Utrecht
peace: War of the Spanish Succession > Towards peace; 1709–1715 > Peace of Utrecht; War of the Spanish Succession > Towards peace; 1709–1715 > Treaties of Rastatt and Baden; War of the Spanish Succession > Aftermath > Spain
"""
from pipeline.map_stories.geo import merge_rings, offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
MADRID = (-3.7035, 40.4168)
LISBON = (-9.1366, 38.7078)
BARCELONA = (2.1771, 41.3826)
VALENCIA = (-0.3763, 39.4697)
TORTOSA = (0.5209, 40.8110)
ZARAGOZA = (-0.8809, 41.6521)
VIENNA = (16.3725, 48.2083)
MILAN = (9.1896, 45.4642)
MANTUA = (10.7917, 45.1567)
TRENTO = (11.1258, 46.0664)
TURIN = (7.6825, 45.0678)
ALESSANDRIA = (8.6155, 44.9130)
TOULON = (5.9305, 43.1257)
LILLE = (3.0635, 50.6366)
TOURNAI = (3.3878, 50.6057)
GHENT = (3.7250, 51.0538)
BRUSSELS = (4.3525, 50.8467)
ANTWERP = (4.3997, 51.2211)
NAMUR = (4.8662, 50.4665)
NIJMEGEN = (5.839, 51.8426)
KAISERSWERTH = (6.7355, 51.3015)
VENLO = (6.1512, 51.3925)
LIEGE = (5.5700, 50.6333)
BEDBURG = (6.5768, 50.9972)
HEIDELBERG = (8.6947, 49.4094)
WIESLOCH = (8.6984, 49.2941)
CARMAGNOLA = (7.7178, 44.8467)
COLLEGNO = (7.5786, 45.0786)
ULM = (9.9913, 48.3985)
DONAUWORTH = (10.7807, 48.7180)
LANDAU = (8.1123, 49.1983)
KEHL = (7.8114, 48.5734)
BREISACH = (7.5895, 48.0269)
LANDRECIES = (3.6913, 50.1250)
NAPLES = (14.2488, 40.8359)
BLENHEIM = (10.6, 48.645)          # Q154635 P625
RAMILLIES = (4.91528, 50.63639)    # Q161325 P625
OUDENAARDE = (3.6, 50.83)          # Q316139 P625
MALPLAQUET = (3.87639, 50.33611)   # Q316897 P625
TURIN_SIEGE = (7.67417, 45.07111)  # Q693282 P625
ALMANSA = (-1.09369, 38.87444)     # Q320394 P625
GIBRALTAR = (-5.35387, 36.13971)   # Q694073 P625
VIGO = (-8.675, 42.275)            # Q311759 P625
DENAIN = (3.39583, 50.32944)       # Q41320 P625
VILLAVICIOSA = (-2.83639, 40.78639)  # Q390286 P625
BRIHUEGA = (-2.87035, 40.75925)

# routes
MARL = [BEDBURG, (7.40, 50.35), WIESLOCH, (9.2, 48.9), (10.1, 48.85), DONAUWORTH]   # reconstructed: Coblenz, Wiesloch, over the Swabian Jura (Ulm was Franco-Bavarian)
FLEET1 = [(-6.6, 36.45), (-9.3, 36.95), (-9.75, 38.6), (-9.9, 40.0), (-9.6, 43.3), (-9.3, 42.2)]   # home from Cadiz, turned back off Finisterre
FLEET2 = [(-9.3, 42.2), (-9.9, 40.0), (-9.75, 38.65), (-9.3, 36.95), (-8.7, 36.95), (-6.4, 36.1), (-5.7, 35.95), (-5.40, 36.08)]   # via Lisbon and Lagos
IB1706 = [LISBON, (-7.2, 38.9), (-5.5, 39.5), MADRID]
IB1710 = [(2.0, 41.5), (0.6, 41.7), ZARAGOZA, (-1.9, 41.1), MADRID, BRIHUEGA]

def build() -> dict:
    st = Story()
    FR = ("Kingdom of France", "Q70972")
    SP = ("Spanish Empire", "Q80702")
    HRE = ("Holy Roman Empire", "Q12548")
    DUT = ("Dutch Republic", "Q170072")
    GB = ("Kingdom of Great Britain", "Q161885")
    SAV = ("Duchy of Savoy", "Q426025")
    BAV = ("Electorate of Bavaria", "Q256961")
    POR = ("Kingdom of Portugal", "Q45670")
    CAT = ("Principality of Catalonia", "Q15581")
    HAB = ("Habsburg monarchy", "Q153136")
    MIL = ("Duchy of Milan", "Q153529")
    MAN = ("Duchy of Mantua", "Q766501")
    SNL = ("Spanish Netherlands", "Q622783")

    # 1 ── succession
    st.step("succession", "A will, and a crisis", "1700–1701",
            """Charles II of Spain died childless in November 1700, leaving his realm to Philip of Anjou, grandson of Louis XIV. Philip was proclaimed king on 16 November. Louis then registered Philip's place in the French succession in early 1701, and in February the Duchy of Milan and the Duchy of Mantua declared for Philip and took in French troops. Through 1701 the pro-French governor of the Spanish Netherlands let French troops replace Dutch garrisons in the Barrier fortresses. Together these moves made war with Emperor Leopold, the Dutch and England very likely.""",
            date=when(1701, 2),
            camera={"center": [5.0, 45.5], "zoom": 3.9},
            entities=[ent(*SP, role="inherited by Philip of Anjou", show=True),
                      ent(*FR, role="Louis XIV backed his grandson", show=True),
                      ent(*HAB, role="Archduke Charles's claim", show=True),
                      ent(*MIL, role="declared for Philip", show=True),
                      ent(*MAN, role="declared for Philip", show=True),
                      ent("Philip V", "Q170467", role="heir named in the will"),
                      ent("Louis XIV", "Q7742", role="King of France")])
    st.state("lombardy", active=True)
    st.state("madrid", active=True)
    st.state("milan", active=True, state="held", by="bourbon")
    st.state("mantua", active=True, state="held", by="bourbon")

    # 2 ── Italy 1701
    st.step("italy-1701", "Eugene opens the war in Lombardy", "May 1701 – 1702",
            """In May 1701 an Imperial army under Prince Eugene of Savoy entered northern Italy. By February 1702 victories at Carpi, Chiari and Cremona had forced the French behind the Adda river. Victor Amadeus II of Savoy was still allied with France, and his daughter Maria Luisa had married Philip V. Vendome then took command for France and was strongly reinforced, and Eugene managed a draw at Luzzara. The French recovered most of the ground lost the year before.""",
            date=when(1701, 5, end=(1702, 12)),
            camera={"center": [10.2, 45.3], "zoom": 6.0},
            entities=[ent("Prince Eugene of Savoy", "Q152428", role="Imperial commander"),
                      ent(*SAV, role="allied with France until 1703", show=True),
                      ent(*HRE, role="sent the army", show=True)])
    st.put("eug", start=list(TRENTO), at=[10.04, 45.2], move="march")
    conj(st)
    st.put("fr-it", at=[9.5, 45.3])

    # 3 ── Low Countries 1702
    st.step("low-countries-1702", "The Allies secure the Dutch frontier", "May – autumn 1702",
            """The Dutch Republic declared war on 8 May 1702, followed by Britain and Leopold on 15 May and the Imperial Diet on 30 September. The first Allied aim was to secure the Dutch frontier against France, Bavaria and Joseph Clemens of Bavaria, ruler of Liege and Cologne. The Allies turned back an assault on Nijmegen and took Kaiserswerth on the Rhine, then moved into the Meuse valley, where they took Venlo, Roermond and Stevensweert. The campaign ended with the capture of Liege. In 1703 they took Bonn but failed to take Antwerp.""",
            date=when(1702, 5, end=(1702, 11)),
            camera={"center": [5.6, 51.0], "zoom": 6.4},
            entities=[ent(*DUT, role="declared war on 8 May", show=True),
                      ent(*SNL, role="Barrier fortresses", show=True)])
    st.put("ally-n", start=list(NIJMEGEN), at=list(LIEGE), move="march", via=[KAISERSWERTH, VENLO])
    conj(st)
    st.hide("eug")

    # 4 ── Vigo Bay
    st.step("vigo-bay", "The fleet at Vigo Bay", "October 1702",
            """On 23 October 1702 an Anglo-Dutch fleet, on its way home from a failed attempt on Cadiz, won the naval battle of Vigo Bay on the Galician coast. The victory persuaded Peter II of Portugal to change sides, which gave the Allies a base in the peninsula. British involvement in this theatre was driven chiefly by the need to protect Mediterranean trade routes, and Britain hoped through Archduke Charles for commercial privileges in the Spanish Empire. With the Dutch focused on Flanders after 1704, the theatre came to depend largely on British naval and military support.""",
            date=when(1702, 10),
            camera={"center": [-8.0, 42.5], "zoom": 5.4},
            entities=[ent("Battle of Vigo Bay", "Q311759", role="Allied naval victory"),
                      ent(*POR, role="changed sides after the battle", show=True)])
    st.put("fleet", start=list(FLEET1[0]), at=[-8.95, 42.2], move="sail", via=FLEET1[1:])
    conj(st)
    st.state("vigo", active=True, state="contested")

    # 5 ── 1703
    st.step("rhine-1703", "Rhine and Savoy, 1703", "1703",
            """On the Upper Rhine the Imperial forces under Louis William of Baden stayed on the defensive in 1703. Backed by the Bavarians, the French retook Landau, won at Friedlingen, Hochstadt and Speyerbach, and took Kehl and Breisach. With Austrian strength tied down by Rakoczi's revolt in Hungary, the Franco-Bavarian plan for 1704 was a march on Vienna. In October 1703 Victor Amadeus II of Savoy changed sides and declared war on France.""",
            date=when(1703, 10),
            camera={"center": [9.0, 47.8], "zoom": 5.2},
            entities=[ent(*BAV, role="Franco-Bavarian partner", show=True),
                      ent(*SAV, role="declared war on France in October", show=True),
                      ent(*FR, role="took Kehl and Breisach", show=True)])
    st.state("rhine-front", active=True)
    st.state("landau", active=True, state="captured", by="bourbon")
    st.put("bav", at=[10.55, 48.6])

    # 6 ── Iberia 1704
    st.step("iberia-1704", "Charles lands at Lisbon; Gibraltar falls", "March – August 1704",
            """Archduke Charles landed at Lisbon in March 1704 to begin a land campaign from Portuguese soil. In August the Anglo-Dutch capture of Gibraltar dealt a heavy blow to Bourbon prestige, and an attempt to retake it was beaten off that month. A land siege was given up in April 1705. Control of Gibraltar, together with the capture of Menorca in 1708, later let the Royal Navy dominate the western Mediterranean.""",
            date=when(1704, 3, end=(1704, 8)),
            camera={"center": [-7.0, 38.5], "zoom": 5.2},
            entities=[ent(*POR, role="base for the Allied land campaign", show=True),
                      ent(*SP, role="contested by Philip and Charles", show=True),
                      ent("Capture of Gibraltar", "Q694073", role="Anglo-Dutch capture")])
    st.put("iberia", start=[-9.8, 38.6], at=list(LISBON), move="sail")
    conj(st)
    st.put("fleet", at=[-5.40, 36.08], move="sail", via=FLEET2[1:-1])
    conj(st)
    st.state("fleet-route", active=True, line=chain(FLEET1, FLEET2))
    st.state("gibraltar", active=True, state="captured", by="alliance")
    st.state("lisbon", active=True)

    # 7 ── Danube march
    st.step("danube-march", "Marlborough marches to the Danube", "May – July 1704",
            """To relieve pressure on Vienna, which Franco-Bavarian forces threatened from the west and Hungarian rebels from the east, Marlborough marched south from Bedburg on 19 May. Deception and good administration let him cover about 400 km from the Low Countries to the Danube in five weeks. He marched up the Rhine, joined Louis of Baden and Prince Eugene, and crossed the Danube on 2 July. After securing Donauworth, he failed to force the Franco-Bavarian commanders to fight before Tallard's reinforcements arrived.""",
            date=when(1704, 5, end=(1704, 7)),
            camera={"center": [8.5, 49.6], "zoom": 5.2},
            entities=[ent("John Churchill", "Q153803", role="Allied commander"),
                      ent("Prince Eugene of Savoy", "Q152428", role="joined him on the Danube"),
                      ent(*HRE, role="Vienna at risk", show=True),
                      ent(*BAV, role="Franco-Bavarian army", show=True)])
    st.put("ally-n", start=list(LIEGE), at=list(DONAUWORTH), move="march", via=MARL[:-1])
    conj(st)
    st.state("marl-route", active=True, line=chain(MARL))
    st.state("vienna", active=True)

    # 8 ── Blenheim
    st.step("blenheim", "Blenheim", "13 August 1704",
            """On 13 August 1704 the Allies decisively defeated the Franco-Bavarian army at Blenheim, a victory that secured Vienna and kept the reconstituted Grand Alliance together. The defeat forced Bavaria out of the war, and the Treaty of Ilbersheim placed it under Austrian rule. The battle did not win the war, but it shifted the war's momentum and ended French plans to knock Emperor Leopold out of the war.""",
            date=when(1704, 8),
            camera={"center": [10.6, 48.65], "zoom": 8.0},
            entities=[ent("Battle of Blenheim", "Q154635", role="Allied victory"),
                      ent("John Churchill", "Q153803", role="Allied commander"),
                      ent("Camille d'Hostun, duc de Tallard", "Q112932", role="French marshal"),
                      ent(*BAV, role="forced out of the war", show=True)])
    st.put("ally-n", at=offset(BLENHEIM, east=2500, north=500), move="attack")
    st.put("bav", at=offset(BLENHEIM, east=-1500, north=1500))
    st.state("blenheim", active=True, state="held", by="alliance")
    st.state("marl-route", line=chain(MARL, [DONAUWORTH, BLENHEIM]))

    # 9 ── Ramillies
    st.step("ramillies", "Ramillies and the Spanish Netherlands", "23 May 1706",
            """On 23 May 1706 the French were comprehensively defeated at Ramillies by an Allied army under Marlborough. Within two weeks the Allies occupied much of the Spanish Netherlands, and France took a largely defensive posture for the rest of the war. In July Vendome and every man France could spare were sent from Italy to strengthen the northern frontier.""",
            date=when(1706, 5),
            camera={"center": [4.6, 50.7], "zoom": 7.0},
            entities=[ent("Battle of Ramillies", "Q161325", role="Allied victory"),
                      ent("John Churchill", "Q153803", role="Allied commander"),
                      ent(*SNL, role="occupied by the Allies", show=True),
                      ent(*DUT, role="Allied partner", show=True)])
    st.put("ally-n", start=[5.15, 50.80], at=offset(RAMILLIES, east=3000, north=0), move="march")
    conj(st)
    st.put("fr-n", at=offset(RAMILLIES, east=-1000, north=0))
    st.hide("bav")
    st.state("landau", active=True, state="captured", by="alliance")
    st.state("rhine-front", active=False)
    st.state("ramillies", active=True, state="held", by="alliance")
    st.state("brussels", active=True, state="captured", by="alliance")

    # 10 ── Spain 1706
    st.step("spain-1706", "Madrid taken and lost", "May – November 1706",
            """In May 1706 Philip V tried to retake Barcelona but was repulsed. His absence let an Allied force from Portugal enter Madrid and Zaragoza. Archduke Charles meanwhile convened the last General Court of Catalonia in Barcelona, and Catalonia gave him recognition and military and economic aid. But lack of popular support and supply problems meant the Allies could not hold ground away from the coast. By November Philip controlled Castile, Murcia and parts of Valencia.""",
            date=when(1706, 5, end=(1706, 11)),
            camera={"center": [-2.5, 40.0], "zoom": 5.3},
            entities=[ent(*CAT, role="supported Archduke Charles", show=True),
                      ent(*SP, role="contested", show=True),
                      ent("Philip V", "Q170467", role="Bourbon king"),
                      ent("Charles VI, Holy Roman Emperor", "Q150665", role="Archduke Charles")])
    st.put("phil", at=offset(BARCELONA, east=-8000, north=5000))
    st.put("iberia", start=list(LISBON), at=list(MADRID), move="march", via=IB1706[1:-1])
    conj(st)
    st.state("ib1706-route", active=True, line=chain(IB1706))
    st.state("allied-east", active=True)
    st.state("madrid", active=True, state="captured", by="alliance")
    st.state("barcelona", active=True)

    # 11 ── Turin
    st.step("turin", "Eugene relieves Turin", "June – September 1706",
            """By May 1706 France held most of Savoy except Turin, while victories at Cassano and Calcinato had forced the Imperialists into the Trentino valley. The French siege of Turin began on 2 June. Prince Eugene, reinforced by German auxiliaries, reached Carmagnola south of Turin, where Victor Amadeus II joined him with 7,000 cavalry. Though outnumbered overall, the Allies concentrated their forces, and on 7 September they attacked the French lines and broke through. The French left northern Italy, and Victor Amadeus recovered most of Piedmont.""",
            date=when(1706, 6, end=(1706, 9)),
            camera={"center": [8.0, 45.1], "zoom": 7.0},
            entities=[ent("Siege of Turin", "Q693282", role="Allied relief"),
                      ent("Prince Eugene of Savoy", "Q152428", role="relieved the city"),
                      ent("Victor Amadeus II", "Q209579", role="Duke of Savoy"),
                      ent(*SAV, role="held its capital", show=True)])
    st.put("fr-it", start=[9.5, 45.3], at=offset(TURIN_SIEGE, east=-3000, north=500), move="march")
    conj(st)
    st.put("eug", start=list(CARMAGNOLA), at=offset(COLLEGNO, east=500, north=0), move="march", via=[(7.55, 44.97)])
    conj(st)
    st.state("turin-siege", active=True, state="held", by="alliance")
    st.hide("phil")
    st.hide("iberia")

    # 12 ── Almansa, Toulon
    st.step("almansa-toulon", "Almansa and the failure at Toulon", "March – August 1707",
            """In March 1707, to his allies' fury, Emperor Joseph signed the Convention of Milan, which gave French troops in Lombardy free passage to southern France. Allied efforts to regain the initiative in Spain ended in defeat at Almansa on 25 April 1707, a Bourbon victory that reclaimed most of eastern Spain for Philip. A Savoyard and Imperial attack on Toulon, planned for April, was put off when Imperial troops were diverted to seize the Bourbon Kingdom of Naples. By the time they besieged Toulon in the summer the French were too strong, and they withdrew. Fighting in Italy ceased by the end of the year.""",
            date=when(1707, 3, end=(1707, 8)),
            camera={"center": [1.5, 41.5], "zoom": 4.9},
            entities=[ent("Battle of Almansa", "Q320394", role="Bourbon victory"),
                      ent(*SAV, role="Toulon attack", show=True),
                      ent("Kingdom of Naples", "Q173065", role="seized by Imperial troops", show=True),
                      ent(*SP, role="most of the east reclaimed for Philip", show=True)])
    st.put("iberia", start=offset(ALMANSA, east=20000, north=3000), at=offset(ALMANSA, east=3000, north=0), move="attack")
    conj(st)
    st.put("phil", at=offset(ALMANSA, east=-1000, north=0))
    st.put("eug", start=list(TURIN), at=[6.02, 43.15], move="march", via=[(7.27, 43.7), (6.4, 43.4)])
    conj(st)
    st.put("fr-it", at=[5.93, 43.16], move="march", via=[(7.33, 44.88), (6.6, 44.2)])
    conj(st)
    st.state("madrid", active=True, state="held", by="bourbon")
    st.state("lombardy", active=False)
    st.state("milan", active=True, state="held", by="alliance")
    st.state("mantua", active=True, state="held", by="alliance")
    st.state("milan-austria", active=True)
    st.state("almansa", active=True, state="held", by="bourbon")
    st.state("toulon", active=True)
    st.state("allied-east", active=False)

    # 13 ── Oudenaarde
    st.step("oudenarde", "Oudenaarde and Lille", "1708",
            """In 1708 the focus of both sides returned almost entirely to the Low Countries. The French surprised the Allied garrisons at Ghent and Bruges, but the offensive failed when the Allies defeated them at Oudenaarde on 11 July. The Allies went on to capture Lille, the strongest fortress in the French fortress belts. A French assault on Brussels was repelled, and Ghent and Bruges were recovered. Despite these losses, France prevented an irreparable breach in its frontier.""",
            date=when(1708, 7),
            camera={"center": [3.6, 50.7], "zoom": 7.2},
            entities=[ent("Battle of Oudenarde", "Q316139", role="Allied victory"),
                      ent(*FR, role="counteroffensive failed", show=True),
                      ent(*SNL, role="contested ground", show=True)])
    st.put("ally-n", at=offset(OUDENAARDE, east=2500, north=-800), move="march")
    st.put("fr-n", at=offset(OUDENAARDE, east=-2500, north=1200), move="advance", via=[GHENT])
    conj(st)
    st.hide("fr-it")
    st.hide("eug")
    st.state("oudenaarde", active=True, state="held", by="alliance")
    st.state("lille", active=True, state="captured", by="alliance")
    st.state("ghent", active=True)
    st.state("tournai", active=True)
    st.state("ramillies", active=False)

    # 14 ── Malplaquet
    st.step("malplaquet", "Failed peace and Malplaquet", "May – September 1709",
            """In May 1709 the Allies presented France with the preliminaries of the Hague, which required Philip to give up his throne within two months and Louis to remove him by force if he refused. Louis found that stipulation unacceptable, and the French resolved to fight on. After taking Tournai, the Allies besieged Mons. At Malplaquet on 11 September a French army of around 75,000 under Villars met an Allied force of 86,000 under Marlborough. The Allies won a narrow victory but suffered heavy casualties. The battle did not improve the French strategic position, but it showed that the French army could still fight, and it increased war-weariness in Britain and the Dutch Republic.""",
            date=when(1709, 5, end=(1709, 9)),
            camera={"center": [3.7, 50.45], "zoom": 8.0},
            entities=[ent("Battle of Malplaquet", "Q316897", role="costly Allied victory"),
                      ent("Claude Louis Hector de Villars", "Q158654", role="French commander"),
                      ent("John Churchill", "Q153803", role="Allied commander"),
                      ent(*FR, role="fought on after the Hague terms", show=True)])
    st.put("ally-n", at=offset(MALPLAQUET, east=-3000, north=2500), move="march", via=[TOURNAI])
    st.put("fr-n", at=offset(MALPLAQUET, east=2500, north=-1500), move="march")
    conj(st)
    st.state("malplaquet", active=True, state="held", by="alliance")
    st.state("tournai", active=True, state="captured", by="alliance")
    st.state("oudenaarde", active=False)

    # 15 ── Spain 1710
    st.step("spain-1710", "Brihuega and Villaviciosa", "1710",
            """Archduke Charles re-entered Madrid in 1710 after victories at Almenar and Saragossa, but the Allies could not hold the interior and had to retreat. A British force of 3,500 surrendered at Brihuega in December, and the Battle of Villaviciosa that followed confirmed Bourbon control of Spain. Peace talks reopened at Geertruidenberg in March 1710 had broken down again. Britain's October 1710 election gave the pro-peace Tories a landslide, and the Dutch were close to bankruptcy.""",
            date=when(1710, 3, end=(1710, 12)),
            camera={"center": [-1.5, 40.8], "zoom": 5.8},
            entities=[ent("Battle of Villaviciosa", "Q390286", role="Bourbon victory"),
                      ent(*GB, role="troops surrendered at Brihuega", show=True),
                      ent(*SP, role="Philip's hold confirmed", show=True)])
    st.put("iberia", start=[2.0, 41.5], at=list(BRIHUEGA), move="march", via=IB1710[1:-1])
    conj(st)
    st.put("phil", start=list(ALMANSA), at=offset(VILLAVICIOSA, east=1500, north=500), move="march", via=[MADRID])
    conj(st)
    st.state("ib1710-route", active=True, line=chain(IB1710))
    st.state("villaviciosa", active=True, state="held", by="bourbon")
    st.state("zaragoza", active=True)
    st.state("almansa", active=False)
    st.state("madrid", active=True, state="captured", by="bourbon")

    # 16 ── London 1711
    st.step("london-1711", "Britain talks to France", "April – October 1711",
            """When Emperor Joseph died in April 1711, his brother Archduke Charles was elected emperor. For the Dutch and British this weakened a main reason to go on, since a union of Spain with Austria was as unwelcome as one with France. The British secretly negotiated with France, and the Preliminary Articles of London were signed on 8 October 1711. France accepted the Act of Settlement and a separation of the French and Spanish crowns, and was to see Gibraltar and Menorca ceded to Britain along with a thirty-year Asiento monopoly.""",
            date=when(1711, 4, end=(1711, 10)),
            camera={"center": [2.0, 46.0], "zoom": 3.9},
            entities=[ent(*GB, role="negotiated secretly", show=True),
                      ent(*FR, role="accepted the preliminaries", show=True),
                      ent("Charles VI, Holy Roman Emperor", "Q150665", role="elected emperor in 1711"),
                      ent(*DUT, role="excluded from the talks", show=True)])
    st.state("gibraltar", active=True, state="captured", by="alliance")
    st.hide("iberia")

    # 17 ── Denain
    st.step("denain", "Ormonde stands aside; Denain", "June – July 1712",
            """With the peace conference at Utrecht under way, the new British government ordered Marlborough's replacement, the Duke of Ormonde, to take no part in offensive operations against the French. The Dutch and Austrians fought on. An Austro-Dutch army under Prince Eugene took Le Quesnoy in June and besieged Landrecies, but was defeated at Denain on 24 July. Over the following months the French recovered Le Quesnoy, Marchiennes, Douai and Bouchain. The French showed that their army was still able, and the Dutch had reached the limit of their will to continue.""",
            date=when(1712, 6, end=(1712, 7)),
            camera={"center": [3.5, 50.3], "zoom": 8.0},
            entities=[ent("Battle of Denain", "Q41320", role="French victory"),
                      ent("James Butler, 2nd Duke of Ormonde", "Q610327", role="ordered not to fight"),
                      ent("Prince Eugene of Savoy", "Q152428", role="Allied commander"),
                      ent(*DUT, role="Austro-Dutch army", show=True)])
    st.put("ally-n", start=offset(MALPLAQUET, east=-3000, north=2500), at=offset(DENAIN, east=-500, north=300), move="march", via=[LANDRECIES])
    conj(st)
    st.put("fr-n", at=[3.365, 50.305], move="attack", via=[(3.38, 50.25)])
    st.state("denain", active=True, state="held", by="bourbon")
    st.state("malplaquet", active=False)

    # 18 ── Peace
    st.step("peace", "Utrecht, Rastatt and Baden", "April 1713 – September 1714",
            """The Peace of Utrecht of 11 April 1713 was signed between France and the Allies other than Austria and the Empire. Philip V was confirmed as King of Spain but renounced his place in the French line. Spain ceded the Spanish Netherlands, Milan, Naples and Sardinia to Austria, Sicily to Savoy, and Gibraltar and Menorca to Britain. Austria made peace at Rastatt on 7 March 1714 and the Empire at Baden on 7 September. Catalonia fought on, and Barcelona fell to the Bourbons in September 1714.""",
            date=when(1713, 4, end=(1714, 9)),
            camera={"center": [4.0, 44.5], "zoom": 3.8},
            entities=[ent("Peace of Utrecht", "Q154674", role="1713 settlement"),
                      ent("Treaty of Rastatt", "Q163236", role="Austria's peace"),
                      ent("Treaty of Baden", "Q688939", role="the Empire's peace"),
                      ent(*SP, role="lost its European dependencies", show=True),
                      ent(*HAB, role="gained Milan, Naples and the Netherlands", show=True),
                      ent(*CAT, role="fought on until September 1714", show=True)])
    st.state("snl-austria", active=True)
    st.state("milan-austria", active=True)
    st.state("barcelona", active=True, state="captured", by="bourbon")
    st.state("gibraltar", active=True, state="captured", by="alliance")
    st.state("landau", active=True, state="captured", by="bourbon")

    features = [
        city("madrid", MADRID, "Madrid", name="Madrid", qid="Q2807", kind="city"),
        city("lisbon", LISBON, "Lisbon", name="Lisbon", qid="Q597", kind="port"),
        city("barcelona", BARCELONA, "Barcelona", name="Barcelona", qid="Q1492", kind="city"),
        city("vienna", VIENNA, "Vienna", name="Vienna", qid="Q1741", kind="city"),
        city("milan", MILAN, "Milan", name="Milan", kind="city"),
        city("mantua", MANTUA, "Mantua", name="Mantua", kind="city"),
        city("lille", LILLE, "Lille", name="Lille", kind="city"),
        city("ghent", GHENT, "Ghent", name="Ghent", kind="city"),
        city("brussels", BRUSSELS, "Brussels", name="Brussels", kind="city"),
        city("tournai", TOURNAI, "Tournai", name="Tournai", kind="city"),
        city("toulon", TOULON, "Toulon", name="Toulon", kind="port"),
        city("zaragoza", ZARAGOZA, "Zaragoza", name="Zaragoza", kind="city"),
        city("landau", LANDAU, "Landau", name="Landau", kind="city"),
        site("vigo", VIGO, "Battle of Vigo Bay, 1702", "Battle of Vigo Bay", "Q311759"),
        site("gibraltar", GIBRALTAR, "Gibraltar, 1704", "Capture of Gibraltar", "Q694073"),
        site("blenheim", BLENHEIM, "Blenheim, 1704", "Battle of Blenheim", "Q154635"),
        site("ramillies", RAMILLIES, "Ramillies, 1706", "Battle of Ramillies", "Q161325"),
        site("turin-siege", TURIN_SIEGE, "Siege of Turin, 1706", "Siege of Turin", "Q693282"),
        site("almansa", ALMANSA, "Almansa, 1707", "Battle of Almansa", "Q320394"),
        site("oudenaarde", OUDENAARDE, "Oudenaarde, 1708", "Battle of Oudenarde", "Q316139"),
        site("malplaquet", MALPLAQUET, "Malplaquet, 1709", "Battle of Malplaquet", "Q316897"),
        site("villaviciosa", VILLAVICIOSA, "Villaviciosa, 1710", "Battle of Villaviciosa", "Q390286"),
        site("denain", DENAIN, "Denain, 1712", "Battle of Denain", "Q41320"),
        march("marl-route", "Marlborough's march to the Danube, 1704", chain(MARL), route_kind="campaign", conjectural=True),
        march("fleet-route", "Allied fleet to Vigo Bay and Gibraltar, 1702–04", sea_chain(FLEET1), route_kind="voyage", conjectural=True),
        march("ib1706-route", "Allied advance from Portugal, 1706", chain(IB1706), route_kind="campaign", conjectural=True),
        march("ib1710-route", "Allied advance and retreat, 1710", chain(IB1710), route_kind="campaign", conjectural=True),
        region("lombardy", "front", "Milan and Mantua, French-held from 1701", hull(MILAN, MANTUA, km=30), side="bourbon", conjectural=True),
        region("rhine-front", "front", "Upper Rhine fortresses held by France, 1703", hull(LANDAU, KEHL, BREISACH, km=22), side="bourbon", conjectural=True),
        region("allied-east", "extent", "Territory loyal to Charles in the east, 1706", hull(BARCELONA, ZARAGOZA, VALENCIA, TORTOSA, km=35), side="alliance", conjectural=True),
        region("snl-austria", "extent", "Spanish Netherlands, passed to Austria", hull(BRUSSELS, ANTWERP, NAMUR, GHENT, km=20), side="alliance", conjectural=True),
        region("milan-austria", "extent", "Milan and Mantua, passed to Austria", hull(MILAN, MANTUA, km=35), side="alliance", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="war-of-the-spanish-succession", kind="war",
        entity={"name": "War of the Spanish Succession", "wikidata": "Q150701"},
        title="War of the Spanish Succession, 1701–1714", date_label="1701–1714", year=1701,
        period={"start": {"year": 1701, "month": 2}, "end": {"year": 1714, "month": 9}},
        camera={"center": [4.0, 45.5], "zoom": 3.8},
        intro="""When Charles II of Spain died childless in November 1700, he left his empire to Philip of Anjou, grandson of Louis XIV. The Emperor, the Dutch Republic and England feared that France and Spain would become one power, and backed Archduke Charles of Austria. The war that followed ran from Flanders to the Danube, northern Italy and the Spanish peninsula, and was linked to other conflicts, among them the Great Northern War and Queen Anne's War in North America. The Allies won at Blenheim, Ramillies, Oudenaarde and Malplaquet, but could not hold Spain. A change of government in Britain, and the accession of Charles as emperor, led to separate peace talks and the settlements of 1713 and 1714.""",
        outcome="Philip V kept Spain but renounced his place in the French succession; Austria gained the Spanish Netherlands, Milan, Naples and Sardinia, Savoy gained Sicily, and Britain Gibraltar and Menorca.",
        uncertainty="""Every army and fleet position away from a named battlefield is reconstructed, as are the routes (Marlborough's march up the Rhine to the Danube, the fleet's course, the Allied advances in Spain in 1706 and 1710) and the regions: Milan and Mantua, the Upper Rhine fortresses, the east of Spain loyal to Charles, and the lands ceded to Austria. The siege of Turin is placed at the city itself. One account puts the relieving attack of 7 September south of the city; another records that on 5 September the relieving army concentrated at Collegno, between the Dora Riparia and the Stura di Lanzo, near a weak spot in the French lines. The Allied attack on Toulon is dated to August 1707 in one account and to July in another. Brihuega and Villaviciosa are dated 8 and 10 December 1710 in one account; another dates Villaviciosa to 11 December, one day after Brihuega. At Malplaquet the armies are given as around 75,000 French and 86,000 Allied troops, or as ranges of 75,000 to 90,000 and 86,000 to 110,000. Historians give different losses for Almansa: Joaquim Albareda puts total Allied losses at around 7,000, Gaston Bodart at 12,000 (5,000 killed or wounded and 7,000 captured).""",
        legend=[{"swatch": "#1d4ed8", "label": "Bourbon side (France, Spain, Bavaria)", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Allied side (Britain, Dutch, Austria, Savoy)", "style": "fill"},
                {"swatch": "#444444", "label": "Route (reconstructed)", "style": "line"}],
        sources=[{"title": "War of the Spanish Succession — Wikipedia", "url": "https://en.wikipedia.org/wiki/War_of_the_Spanish_Succession", "kind": "web"},
                 {"title": "Battle of Blenheim — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Blenheim", "kind": "web"},
                 {"title": "Battle of Malplaquet — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Malplaquet", "kind": "web"},
                 {"title": "Siege of Turin — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Turin", "kind": "web"},
                 {"title": "Battle of Vigo Bay — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Vigo_Bay", "kind": "web"},
                 {"title": "Capture of Gibraltar — Wikipedia", "url": "https://en.wikipedia.org/wiki/Capture_of_Gibraltar", "kind": "web"},
                 {"title": "Battle of Ramillies — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Ramillies", "kind": "web"},
                 {"title": "Battle of Almansa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Almansa", "kind": "web"},
                 {"title": "Battle of Oudenarde — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Oudenarde", "kind": "web"},
                 {"title": "Battle of Villaviciosa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Villaviciosa", "kind": "web"},
                 {"title": "Battle of Denain — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Denain", "kind": "web"}],
        sides=[{"id": "bourbon", "name": "Bourbon side", "color": "#1d4ed8", "polity": {"name": FR[0], "wikidata": FR[1]}},
               {"id": "alliance", "name": "Grand Alliance", "color": "#b91c1c", "polity": {"name": HRE[0], "wikidata": HRE[1]}}],
        units=[{"id": "eug", "side": "alliance", "kind": "army", "label": "Imperial army in Italy"},
               {"id": "fr-it", "side": "bourbon", "kind": "army", "label": "French army in Italy"},
               {"id": "ally-n", "side": "alliance", "kind": "army", "label": "Allied army in the Low Countries"},
               {"id": "fr-n", "side": "bourbon", "kind": "army", "label": "French army in Flanders"},
               {"id": "bav", "side": "bourbon", "kind": "army", "label": "Franco-Bavarian army"},
               {"id": "fleet", "side": "alliance", "kind": "fleet", "label": "Anglo-Dutch fleet"},
               {"id": "iberia", "side": "alliance", "kind": "army", "label": "Allied army in Iberia"},
               {"id": "phil", "side": "bourbon", "kind": "army", "label": "Bourbon army in Spain"}],
        features=features,
    )
