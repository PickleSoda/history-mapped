"""The Fourth Crusade, 1201-1261 — map story builder (schema 3, campaign).
Sources: the Wikipedia articles Fourth Crusade, Siege of Zara, Siege of Constantinople (1203),
Sack of Constantinople and Latin Empire, read through `brief` and `research`.
Anchors: Venice, Zadar, Constantinople, Thessalonica, Acre, Adrianople and Mosynopolis from their
own points; reconstructed: every sea and land route, the troop positions and the hand-made areas."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain

# ── places (lon, lat) ──
VENICE = (12.335, 45.437)         # P625 / OSM
ZARA = (15.235, 44.117)           # Zadar centre; Siege of Zara P625 15.2278,44.1142
CORFU = (19.919, 39.622)          # Corfu town
CONST = (28.976, 41.012)          # Constantinople P625
GALATA = (28.973, 41.025)         # Galata quarter
CHALCEDON = (29.025, 40.991)      # across the Bosphorus
BLACH = (28.945, 41.0375)         # Sack of Constantinople P625 (Blachernae side)
ADRIAN = (26.559, 41.676)         # Adrianople
MOSYN = (25.325, 41.129)          # Mosynopolis (Wikidata Q1856344)
THESSAL = (22.936, 40.640)        # Thessalonica
ATHENS = (23.717, 38.004)         # Duchy of Athens P625
ACRE = (35.076, 32.928)           # Acre
PIACENZA = (9.695, 45.053)
SIPONTO = (15.891, 41.610)
NICAEA = (29.719, 40.429)         # Empire of Nicaea P625
TREBIZOND = (39.731, 41.006)      # Empire of Trebizond P625

# ── routes, as waypoint segments ──
SEA_ZARA = [VENICE, (12.9, 45.1), (13.5, 44.6), (14.2, 44.1), (14.9, 43.95), ZARA]
SEA_CORFU = [ZARA, (15.6, 43.7), (16.8, 42.9), (18.3, 41.6), (19.4, 40.2), CORFU]
SEA_MARMARA = [CORFU, (19.3, 38.9), (20.4, 37.3), (21.5, 36.2), (23.0, 36.25), (24.6, 37.4), (25.4, 38.7),
               (25.9, 39.9), (26.17, 40.02), (26.33, 40.11), (26.393, 40.148), (26.385, 40.2),
               (26.53, 40.3), (26.68, 40.38), (26.95, 40.46), (27.3, 40.6), (27.6, 40.8), (28.5, 40.9),
               CHALCEDON]
SEA_GALATA = [CHALCEDON, (29.0, 41.0), GALATA]
LAND_SOUTH = [PIACENZA, (12.57, 44.06), (13.5, 43.6), (14.2, 42.46), SIPONTO]
SEA_ACRE = [SIPONTO, (16.3, 41.55), (17.2, 41.25), (18.2, 40.75), (18.75, 40.1), (18.6, 39.6), (19.0, 38.5), (21.0, 36.0), (24.5, 34.5), (30.0, 33.9), ACRE]
LAND_ADRIAN = [CONST, (27.9, 41.3), ADRIAN]
LAND_FLIGHT = [CONST, (27.9, 41.3), (26.0, 41.4), MOSYN]

THRACE = hull((29.03, 41.2), (28.95, 41.0), (28.2, 41.06), (27.5, 40.97), (26.6, 41.6), (27.4, 41.75),
              (28.4, 41.45), km=8)
GREECE = hull((22.95, 40.8), (22.3, 40.8), (21.8, 39.75), (22.35, 39.1), (22.95, 39.35), (22.6, 40.2), km=10)
ACHAEA = hull((21.6, 37.7), (22.4, 37.9), (22.4, 36.95), (21.9, 36.95), km=8)

BYZ = ("Byzantine Empire", "Q12544")
VEN = ("Republic of Venice", "Q4948")
HUN = ("Kingdom of Hungary", "Q1470101")
LATIN = ("Latin Empire", "Q178897")


def build() -> dict:
    st = Story()

    # 1
    st.step("contract", "A fleet ordered from Venice", "March 1201", """Pope Innocent III preached a new crusade from 1198. The barons who took it up chose to go by sea to Egypt, the dominant Muslim power of the eastern Mediterranean, and sent envoys to bargain for ships. Genoa had no interest. In March 1201 Doge Enrico Dandolo of Venice agreed to carry 33,500 crusaders, and the republic then spent a full year building a fleet and halting much of its trade. Count Theobald of Champagne, the elected leader, died that year, and Boniface of Montferrat took command.""",
            date=when(1201, 3), camera={"center": [11.0, 45.0], "zoom": 5.2},
            entities=[ent(*VEN, role="built the fleet", show=True),
                      ent("Enrico Dandolo", "Q205688", role="doge of Venice"),
                      ent("Boniface I, Marquess of Montferrat", "Q312369", role="leader after Theobald"),
                      ent("Pope Innocent III", "Q128076", role="called the crusade")])
    st.state("venice", active=True)
    st.put("fleet", start=list(VENICE), at=list(VENICE), state="ready")
    st.note((11.2, 45.9), "33,500 men contracted", "event")

    # 2
    st.step("lido", "The debt at Venice", "May to October 1202", """By May 1202 only about 12,000 crusaders had gathered, not the 33,500 promised, because many sailed from other ports. They could not pay the 85,000 silver marks owed. Dandolo, aged and blind, proposed that they settle by helping Venice retake Zara, a Dalmatian port that had rebelled against Venice and now stood under the king of Hungary and Croatia, himself a crusader. Many knights objected and some, such as Simon de Montfort, left. The fleet of galleys and transports sailed in early October.""",
            date=when(1202, 5, end=(1202, 10)), camera={"center": [13.8, 44.8], "zoom": 6.6},
            entities=[ent(*VEN, role="owed payment", show=True),
                      ent(*HUN, role="protected Zara", show=True),
                      ent("Simon de Montfort, 5th Earl of Leicester", "Q303703", role="refused to attack Zara")])
    st.note((13.2, 45.9), "50 galleys, 450 transports waited", "event")

    # 4
    st.step("south", "Crusaders by other roads", "Summer 1202 to spring 1203", """Not everyone went to Venice. Several parties turned south at Piacenza in summer 1202 for south Italian ports, and some hundreds of knights reached the Holy Land that way, too few to break King Aimery's truce with the Ayyubids. After Zara more men left: about 2,000 slipped away from the army, and two ships carrying them sank. Abbot Martin of Pairis reached Acre on 25 April 1203 amid plague. Simon de Montfort and his followers avoided Zara, camped in Hungary and later sailed for Palestine from Italy.""",
            date=when(1202, 7, end=(1203, 4)), camera={"center": [19.0, 40.0], "zoom": 4.2},
            entities=[ent("Ayyubid dynasty", "Q180114", role="held the truce with Jerusalem"),
                      ent("Simon de Montfort, 5th Earl of Leicester", "Q303703", role="led defectors from Zara")])
    st.state("route2", active=True, line=chain(LAND_SOUTH, SEA_ACRE))
    st.state("acre", active=True)
    st.put("south", start=list(PIACENZA), at=list(ACRE), move="march",
           via=LAND_SOUTH[1:] + SEA_ACRE[1:-1], state="ready")
    conj(st)
    st.note((14.5, 43.1), "About 2,000 left after Zara", "event")

    # 3
    st.step("zara", "The sack of Zara", "November 1202", """The army reached Zara on 10 and 11 November. The townspeople hung crosses from their walls to show they were Catholics, but the city fell on 24 November after a short siege and was pillaged, and Venetians and other crusaders came to blows over the spoils. It was the first assault by a crusading army on a Catholic city. Innocent III, who had forbidden such attacks, excommunicated the participants, but the leaders hid the letter from the rank and file. The Venetians then pulled down Zara's fortifications.""",
            date=when(1202, 11, end=(1202, 11)), camera={"center": [13.8, 44.8], "zoom": 6.6},
            entities=[ent("Siege of Zara", "Q604739", role="the first diversion"),
                      ent(*HUN, role="lost its port", show=True),
                      ent(*VEN, role="retook Zara", show=True)])
    st.hide("south")
    st.state("route", active=True, line=sea_chain(SEA_ZARA))
    st.state("zara", active=True, state="captured", by="ven")
    st.put("fleet", at=list(ZARA), move="sail", via=SEA_ZARA[1:-1])
    conj(st)
    st.note((15.45, 44.3), "Captured 24 Nov 1202", "capture")

    # 5
    st.step("offer", "A prince's bargain", "January to April 1203", """While the army wintered at Zara, an offer arrived on 1 January 1203 from Alexios Angelos, son of the deposed emperor Isaac II. At the court of Philip of Swabia, which Boniface had visited, he promised to clear the debt, pay 200,000 silver marks, supply 10,000 troops and place the Greek Church under Rome if the crusaders restored his father. Dandolo, who bore Byzantium a personal grudge according to the Chronicle of Novgorod, backed the plan, and most leaders accepted. In February Innocent lifted the excommunication from the non-Venetians. Dissenters under Renaud of Montmirail sailed to Syria.""",
            date=when(1203, 1, end=(1203, 4)), camera={"center": [17.5, 42.0], "zoom": 5.0},
            entities=[ent("Alexios IV Angelos", "Q37069", role="pretender to the Byzantine throne"),
                      ent("Alexios III Angelos", "Q37065", role="reigning emperor"),
                      ent(*BYZ, role="the target", show=True)])

    # 6
    st.step("sail", "Sailing for Constantinople", "Late April to June 1203", """The remaining fleet, some 60 war galleys, 100 horse transports and 50 large transports manned by about 10,000 Venetian oarsmen and marines, sailed from Zara late in April 1203 with 300 siege engines aboard. Alexios Angelos joined it at Corfu, and the main army reached Constantinople on 23 June. The sources used give no track: the line drawn round the Peloponnese and up the Aegean and the Dardanelles is a plausible sea lane. Innocent hedged, ordering no more attacks on Christians unless they hindered the crusade, but he did not condemn the scheme outright.""",
            date=when(1203, 4, end=(1203, 6)), camera={"center": [23.0, 39.5], "zoom": 5.0},
            entities=[ent(*VEN, role="supplied the fleet", show=True),
                      ent(*BYZ, role="the destination", show=True)])
    st.state("route", line=sea_chain(SEA_ZARA, SEA_CORFU, SEA_MARMARA))
    st.state("corfu", active=True)
    st.put("fleet", at=list(CHALCEDON), move="sail", via=SEA_CORFU[1:-1] + [CORFU] + SEA_MARMARA[1:-1])
    st.put("alex", start=list(CORFU), at=list(CHALCEDON), move="sail", via=SEA_MARMARA[1:-1], state="ready")
    conj(st)
    st.state("chalcedon", active=True)

    # 7
    st.step("galata", "The chain broken", "July 1203", """About 200 ships ferried the army across the Bosphorus, where Alexios III had drawn up his men north of Galata. The knights charged straight out of the horse transports and the Byzantines fled. The crusaders besieged the Tower of Galata, which anchored the chain across the Golden Horn, and took it after a sally went wrong. On 6 July the great ship Aquila broke the chain, and the Venetian fleet entered the harbour. The crusaders paraded the claimant under the walls, but the citizens jeered rather than welcomed him.""",
            date=when(1203, 7, end=(1203, 7)), camera={"center": [28.95, 41.02], "zoom": 10.5},
            entities=[ent("Siege of Constantinople", "Q767844", role="first siege"),
                      ent(*BYZ, role="defended the city", show=True),
                      ent("Constantinople", "Q16869", role="the capital")])
    st.state("constantinople", active=True, state="contested")
    st.state("galata", active=True, state="captured", by="cru")
    st.state("route", line=sea_chain(SEA_ZARA, SEA_CORFU, SEA_MARMARA, SEA_GALATA))
    st.put("fleet", at=list(GALATA), move="sail", via=SEA_GALATA[1:-1])
    st.put("alex", at=list(GALATA), move="sail", via=SEA_GALATA[1:-1])
    st.note((29.0, 41.04), "Chain broken 6 July", "event")

    # 8
    st.step("assault", "Fire and flight", "11 July to 1 August 1203", """On 11 July the crusaders camped opposite the Blachernae palace. On 17 July four divisions attacked the land walls while the Venetians assailed the sea walls from the Golden Horn. The Venetians took about 25 towers but pulled back under cover of a fire that left some 20,000 people homeless. Alexios III then led out his army but lost his nerve and went back inside, and soon after he fled to Mosynopolis in Thrace. The officials freed Isaac II, and on 1 August the crusaders had his son crowned co-emperor as Alexios IV.""",
            date=when(1203, 7, end=(1203, 8)), camera={"center": [27.4, 41.1], "zoom": 7.3},
            entities=[ent("Alexios III Angelos", "Q37065", role="fled the city"),
                      ent("Alexios IV Angelos", "Q37069", role="crowned co-emperor"),
                      ent(*BYZ, role="deposed its emperor", show=True)])
    st.state("blach", active=True, state="contested")
    st.put("a3", start=list(CONST), at=list(MOSYN), move="retreat", via=LAND_FLIGHT[1:-1], state="ready")
    conj(st)
    st.note((28.78, 41.2), "Alexios III flees", "event")

    # 9
    st.step("reign", "A reign on borrowed time", "August 1203 to January 1204", """Alexios IV could not meet his promises: melting down icons for their gold and silver raised only about 100,000 silver marks, and the Greeks saw it as sacrilege. He persuaded the crusaders to extend their stay to April 1204 and led 6,000 of them against his uncle at Adrianople. While he was away in August, rioters killed a number of Latin residents; armed Westerners struck back and set the Great Fire of 19 to 21 August to cover their retreat, leaving perhaps 100,000 people homeless. Isaac II died in January 1204 and the Senate's choice of a successor declined the crown.""",
            date=when(1203, 8, end=(1204, 1)), camera={"center": [27.6, 41.2], "zoom": 7.2},
            entities=[ent("Alexios IV Angelos", "Q37069", role="co-emperor in debt"),
                      ent("Isaac II Angelos", "Q37135", role="blind co-emperor, died January 1204"),
                      ent(*BYZ, role="in unrest", show=True)])
    st.hide("a3")
    st.hide("alex")
    st.put("adr", start=list(CONST), at=list(ADRIAN), move="march", via=LAND_ADRIAN[1:-1], state="ready")
    conj(st)
    st.state("adrianople", active=True)
    st.state("fire", active=True, state="burning")
    st.note((28.95, 41.07), "Great Fire, 19-21 August", "event")

    # 10
    st.step("mourtzouphlos", "The coup and the failed assault", "February to 9 April 1204", """Alexios Doukas, called Mourtzouphlos, led the anti-Latin party. He imprisoned Alexios IV, declared himself emperor as Alexios V on 5 February, had his prisoner strangled on 8 February and strengthened the walls. The crusaders and Venetians demanded the old contract be honoured, and on 9 April they attacked again. Missiles shattered siege engines, a wind from the shore kept most ships from the walls, and only five towers were engaged and none held. Latin clergy then told the army that the attack on murderers of their lord was righteous, and the Pope's letter forbidding it was suppressed.""",
            date=when(1204, 2, end=(1204, 4)), camera={"center": [28.9, 41.02], "zoom": 10.5},
            entities=[ent("Alexios V Doukas", "Q37076", role="seized the throne"),
                      ent("Alexios IV Angelos", "Q37069", role="strangled in February"),
                      ent(*BYZ, role="under Alexios V", show=True)])
    st.hide("adr")
    st.put("fleet", at=[28.95, 41.03], move="attack")
    st.state("blach", state="held")
    st.state("fire", state="recovered")
    st.note((28.93, 41.055), "Assault of 9 April fails", "clash")

    # 11
    st.step("sack", "The fall and sack of the city", "12 to 15 April 1204", """On 12 April a northern wind let Venetian ships close on the walls, and about seventy crusaders won a way in, some through breaches only a few knights wide. They took the Blachernae quarter and a second fire, set as a barrier, left another 15,000 homeless. Alexios V fled in the night when the unpaid Varangians left, and the city was entirely taken on 13 April. For three days the crusaders looted churches, monasteries and convents. The plunder was said to total about 900,000 silver marks, and Innocent III rebuked the army.""",
            date=when(1204, 4, end=(1204, 4)), camera={"center": [28.9, 41.02], "zoom": 10.5},
            entities=[ent("Sack of Constantinople (1204)", "Q1750892", role="the city's capture"),
                      ent("Constantinople", "Q16869", role="sacked"),
                      ent("Pope Innocent III", "Q128076", role="rebuked the crusaders")])
    st.state("constantinople", state="destroyed")
    st.state("blach", state="captured", by="cru")
    st.put("fleet", at=list(CONST), move="landing")
    st.note((28.94, 41.0), "Three days of looting", "event")

    # 12
    st.step("partition", "The empire divided", "May 1204 to 1205", """The leaders had agreed in March 1204 to share the empire between Venice and the crusaders. On 9 May Baldwin of Flanders was elected Latin emperor, and Boniface, who lost that vote, received Thessalonica as a kingdom. Under the Partitio Romaniae, signed on 1 October 1204, Venice took three-eighths of the empire, including Crete, other islands and part of Constantinople. Other crusader lords carved out Achaea, the Duchy of Athens and further lordships, while duchies planned in Asia Minor stayed on paper. When Baldwin campaigned in Thrace, its Byzantine lords called in the Bulgarian tsar Kaloyan, who crushed him at Adrianople on 14 April 1205.""",
            date=when(1204, 5, end=(1205, 12)), camera={"center": [24.5, 39.5], "zoom": 5.2},
            entities=[ent(*LATIN, role="founded 1204", show=True),
                      ent("Partitio terrarum imperii Romaniae", "Q3544805", role="the partition treaty"),
                      ent("Baldwin I of Constantinople", "Q298896", role="first Latin emperor"),
                      ent("Kingdom of Thessalonica", "Q325461", role="Boniface's kingdom", show=True),
                      ent("Principality of Achaea", "Q332005", role="Peloponnesian principality", show=True)])
    st.state("thrace", active=True, state="held")
    st.state("greece", active=True, state="held")
    st.state("achaea", active=True, state="held")
    st.state("thessalonica", active=True, state="founded")
    st.state("athens", active=True, state="founded")
    st.state("constantinople", state="held")

    # 13
    st.step("after", "Latin states and Greek successors", "1205 to 1261", """The conquest broke the empire into rivals. Greek successor states formed at Nicaea, Trebizond and Epirus, and the Second Bulgarian Empire fought the Latins in Thrace. Boniface was killed fighting the Bulgarians and the Kingdom of Thessalonica fell to Epirus in 1224. Achaea grew into the strongest Latin state, and the Duchy of the Archipelago began in 1207. Worn down by war with Bulgaria and the Greek claimants, the Latin Empire lost Constantinople to the Nicaeans on 25 July 1261, while its garrison and the Venetian fleet were away on a raid. The period of Frankish rule in Greece, the Frankokratia, lasted far longer in some islands and the Peloponnese.""",
            date=when(1205, 6, end=(1261, 7)), camera={"center": [27.0, 39.8], "zoom": 5.0},
            entities=[ent("Empire of Nicaea", "Q181254", role="reconquered the capital", show=True),
                      ent("Despotate of Epirus", "Q187684", role="took Thessalonica", show=True),
                      ent("Second Bulgarian Empire", "Q420759", role="fought the Latins", show=True),
                      ent("Empire of Trebizond", "Q178913", role="Greek successor state", show=True),
                      ent("Reconquest of Constantinople", "Q1400402", role="the end, 1261")])
    st.state("thessalonica", state="captured", by="grk")
    st.state("nicaea", active=True)
    st.state("trebizond", active=True)
    st.state("constantinople", state="recovered")
    st.state("thrace", state="contested")
    st.hide("fleet")

    features = [
        city("venice", VENICE, "Venice", side="ven", name="Republic of Venice", qid="Q4948", kind="port"),
        city("zara", ZARA, "Zara (Zadar)", name="Zadar", kind="port"),
        city("corfu", CORFU, "Corfu", kind="port"),
        city("chalcedon", CHALCEDON, "Chalcedon", kind="town"),
        city("constantinople", CONST, "Constantinople", name="Constantinople", qid="Q16869", kind="city"),
        city("galata", GALATA, "Tower of Galata", kind="site"),
        city("blach", BLACH, "Blachernae", kind="site"),
        city("fire", (28.955, 41.01), "Great Fire quarter", kind="site"),
        city("adrianople", ADRIAN, "Adrianople", kind="town"),
        city("thessalonica", THESSAL, "Thessalonica", name="Kingdom of Thessalonica", qid="Q325461", kind="city"),
        city("athens", ATHENS, "Athens", name="Duchy of Athens", qid="Q334714", kind="city"),
        city("acre", ACRE, "Acre", kind="port"),
        city("nicaea", NICAEA, "Nicaea", name="Empire of Nicaea", qid="Q181254", kind="city"),
        city("trebizond", TREBIZOND, "Trebizond", name="Empire of Trebizond", qid="Q178913", kind="port"),
        march("route", "The fleet's route, Venice to Constantinople, 1202-1203",
              sea_chain(SEA_ZARA, SEA_CORFU, SEA_MARMARA, SEA_GALATA), side="cru", route_kind="voyage"),
        march("route2", "Crusaders by the southern route, 1202-1203",
              chain(LAND_SOUTH, SEA_ACRE), side="cru", route_kind="campaign"),
        region("thrace", "extent", "Latin Empire's core in Thrace", THRACE, side="cru"),
        region("greece", "extent", "Kingdom of Thessalonica's heartland", GREECE, side="cru"),
        region("achaea", "extent", "Principality of Achaea", ACHAEA, side="cru"),
    ]
    return st.doc(
        schema=3, slug="fourth-crusade", kind="campaign",
        entity={"name": "Fourth Crusade", "wikidata": "Q51656"},
        title="The Fourth Crusade, 1202-1204, and the Latin Empire", date_label="1201-1261", year=1201,
        period={"start": {"year": 1201, "month": 3}, "end": {"year": 1261, "month": 7}},
        camera={"center": [19.0, 41.5], "zoom": 4.4},
        intro="""The Fourth Crusade was called by Pope Innocent III to strike Egypt, the centre of Ayyubid power, and to reach Jerusalem from there. In 1201 the French and Flemish barons contracted with Venice for a fleet, but too few men appeared to pay for it. To settle the debt, Doge Enrico Dandolo had the army take the Christian port of Zara in 1202, and an exiled Byzantine prince then offered money and troops for help against his uncle. The fleet went to Constantinople instead. After a first siege in 1203, a palace coup and a failed assault, the crusaders stormed the city in April 1204, looted it for three days and shared out the empire, creating a Latin Empire that lasted until 1261.""",
        outcome="The crusade never reached Egypt or Jerusalem. The Byzantine capital fell, the empire split into Latin and Greek states, and the Latin Empire held Constantinople until 1261.",
        uncertainty="Every sea and land route, the troop positions and the three hand-made areas (Latin core in Thrace, the Thessalonica heartland, Achaea) are conjectural reconstructions from named places, not recorded tracks; the fleet's exact lane is not given in the sources used. Historians differ on whether the capture of Constantinople was the aim from the start, and Dandolo's personal grudge rests on the Chronicle of Novgorod. The Fourth Crusade article puts the contract at 33,500 men and 85,000 marks and Zara's revolt in 1181; the Siege of Zara article gives 35,000 men, 94,000 marks and 1183. The 12,000 gathered is the sources' figure, and the 900,000 marks of loot is only what was said. The failed first assault of April 1204 is dated 8 April in one article and 9 April in another; this story follows 9 April.",
        legend=[{"swatch": "#1d4ed8", "label": "Crusader and Venetian fleet route (reconstructed)", "style": "line"},
                {"swatch": "#7c3aed", "label": "Southern route to Acre (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Latin-held land (approximate)", "style": "fill"}],
        sources=[{"title": "Fourth Crusade, Wikipedia", "url": "https://en.wikipedia.org/wiki/Fourth_Crusade", "kind": "web"},
                 {"title": "Siege of Zara, Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Zara", "kind": "web"},
                 {"title": "Siege of Constantinople (1203), Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Constantinople_(1203)", "kind": "web"},
                 {"title": "Sack of Constantinople, Wikipedia", "url": "https://en.wikipedia.org/wiki/Sack_of_Constantinople", "kind": "web"},
                 {"title": "Latin Empire, Wikipedia", "url": "https://en.wikipedia.org/wiki/Latin_Empire", "kind": "web"}],
        sides=[{"id": "cru", "name": "Crusaders", "color": "#b91c1c"},
               {"id": "ven", "name": "Venice", "color": "#1d4ed8", "polity": {"name": VEN[0], "wikidata": VEN[1]}},
               {"id": "byz", "name": "Byzantine Empire", "color": "#7c3aed", "polity": {"name": BYZ[0], "wikidata": BYZ[1]}},
               {"id": "grk", "name": "Greek successor states", "color": "#047857"}],
        units=[{"id": "fleet", "side": "cru", "kind": "fleet", "label": "Crusader and Venetian fleet"},
               {"id": "south", "side": "cru", "kind": "group", "label": "Crusaders going by the south Italian ports"},
               {"id": "alex", "side": "cru", "kind": "commander", "label": "Alexios Angelos with the fleet"},
               {"id": "a3", "side": "byz", "kind": "commander", "label": "Alexios III's flight"},
               {"id": "adr", "side": "cru", "kind": "army", "label": "Alexios IV with 6,000 crusaders"}],
        features=features,
    )
