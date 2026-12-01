"""Battle of Bannockburn, 23-24 June 1314 - map story builder.

Anchors: St Ninians (places, -3.94561 56.10324) is the local origin; Stirling Castle and Bannockburn
town from places; the Bannock Burn line from places --geometry stream. Scots stood in the New Park
wood south of St Ninians facing south (day 1) then advanced east onto the carse (day 2) facing east,
the English camped on the carse beyond the burn facing west with the burn at their backs.
The exact field is disputed (Dryfield vs Carse/Wetfield of Balquhiderock); all positions are
reconstruction, marked conjectural.

SUPPORT:
approach: Battle of Bannockburn > lead; Prelude
dispositions: Battle of Bannockburn > Prelude; First day of battle
bohun: Battle of Bannockburn > First day of battle; Humphrey de Bohun, 4th Earl of Hereford > Battle of Bannockburn; Gilbert de Clare, 8th Earl of Gloucester > Death at Bannockburn
clifford: Battle of Bannockburn > First day of battle
night: Battle of Bannockburn > First day of battle; Second day of battle
dawn: Battle of Bannockburn > Second day of battle; James Douglas, Lord of Douglas > Bannockburn; Thomas Randolph, 1st Earl of Moray > War of Independence
gloucester: Battle of Bannockburn > Second day of battle; Gilbert de Clare, 8th Earl of Gloucester > Death at Bannockburn; Humphrey de Bohun, 4th Earl of Hereford > Battle of Bannockburn
schiltrons: Battle of Bannockburn > Second day of battle
keith: Battle of Bannockburn > Second day of battle; Humphrey de Bohun, 4th Earl of Hereford > Battle of Bannockburn; Robert II Keith > Bannockburn
uncertainty: Battle of Bannockburn > lead; Background; Location of the battlefield; infobox; Gilbert de Clare > Death at Bannockburn; James Douglas > Bannockburn; Thomas Randolph > War of Independence; Edward II > Battle of Bannockburn; Robert the Bruce > Battle of Bannockburn
rout: Battle of Bannockburn > Second day of battle; English retreat
flight: Battle of Bannockburn > English retreat
aftermath: Battle of Bannockburn > Aftermath; English retreat
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, facing_off, local_frame

ANCHOR = (-3.94561, 56.10324)  # St Ninians
P = local_frame(ANCHOR)
CASTLE = (-3.94801, 56.12403)
BANNOCKBURN = (-3.91323, 56.09089)

BANNOCK_BURN = [[-3.99955, 56.08215], [-3.99873, 56.08299], [-3.99708, 56.08364], [-3.99567, 56.08502], [-3.99636, 56.08529], [-3.99762, 56.08663], [-3.99719, 56.08718], [-3.99777, 56.08779], [-3.99571, 56.08914], [-3.99528, 56.09004], [-3.99438, 56.09071], [-3.99425, 56.09146], [-3.99303, 56.09208], [-3.9902, 56.09279], [-3.98827, 56.09249], [-3.98267, 56.09401], [-3.98059, 56.09428], [-3.97936, 56.09418], [-3.97788, 56.09356], [-3.97601, 56.09346], [-3.9749, 56.09236], [-3.97239, 56.09151], [-3.96614, 56.09047], [-3.96471, 56.09078], [-3.96344, 56.09061], [-3.96239, 56.09115], [-3.96056, 56.09149], [-3.95737, 56.09152], [-3.95662, 56.09245], [-3.95557, 56.09267], [-3.95375, 56.09143], [-3.95345, 56.09076], [-3.95384, 56.09042], [-3.95378, 56.08978], [-3.9532, 56.08881], [-3.95116, 56.08906], [-3.94979, 56.0889], [-3.94793, 56.08955], [-3.94767, 56.08994], [-3.94698, 56.08984], [-3.92742, 56.08559], [-3.92673, 56.0863], [-3.92439, 56.08718], [-3.92315, 56.08713], [-3.92275, 56.08685], [-3.9218, 56.08738], [-3.92108, 56.08737], [-3.92048, 56.08702], [-3.91996, 56.08707], [-3.91951, 56.08757], [-3.91986, 56.0882], [-3.92166, 56.08841], [-3.92168, 56.08901], [-3.92306, 56.08971], [-3.9232, 56.09009], [-3.92216, 56.09128], [-3.92008, 56.09203], [-3.91888, 56.09182], [-3.91535, 56.09204], [-3.91364, 56.09283], [-3.91148, 56.09526], [-3.91241, 56.09623], [-3.91201, 56.09685], [-3.90612, 56.10162], [-3.90563, 56.10142], [-3.90531, 56.1007], [-3.90621, 56.10058], [-3.90639, 56.1003], [-3.90465, 56.0998], [-3.90465, 56.09917], [-3.90406, 56.09892], [-3.90278, 56.09932], [-3.90212, 56.09907], [-3.90146, 56.09913], [-3.90156, 56.09958], [-3.90282, 56.10002], [-3.90183, 56.10039], [-3.90202, 56.1007], [-3.90274, 56.10078], [-3.90289, 56.10132], [-3.90204, 56.10142], [-3.90255, 56.10186], [-3.90141, 56.10235], [-3.90141, 56.10307], [-3.90014, 56.10288], [-3.90041, 56.10332], [-3.89963, 56.10368], [-3.89956, 56.10434], [-3.90159, 56.10463], [-3.90177, 56.10578], [-3.90305, 56.10602], [-3.90406, 56.10732], [-3.90492, 56.10769], [-3.90503, 56.10801], [-3.90427, 56.10831], [-3.90387, 56.10942], [-3.90339, 56.10971], [-3.90352, 56.11017]]


def build() -> dict:
    st = Story()

    # ---- 1 approach
    st.step("approach", "The English army hurries to Stirling", "23 June 1314, morning",
        """Edward II's army had marched about seventy miles in a week to relieve Stirling Castle, and the men and horses were tired and hungry. On the morning of 23 June the armies were still some eight miles apart and it was not certain that a battle would be fought. Bruce had gathered his force in the New Park, wooded ground south of Stirling, and arranged his men in four divisions of pikemen: Randolph's, Edward Bruce's, a division under Douglas and the young Walter Stewart, and his own. The English column came up the road from the south, apparently in four divisions.""")
    st.put("s-moray", at=P(100, -150), facing=180, width=120, depth=30, conjectural=True)
    st.put("s-edward", at=P(-250, -600), facing=180, width=120, depth=30, conjectural=True)
    st.put("s-douglas", at=P(450, -650), facing=180, width=120, depth=30, conjectural=True)
    st.put("s-bruce", at=P(-250, -1100), facing=180, width=130, depth=30, conjectural=True)
    st.put("s-keith", at=P(-900, -700), facing=180, width=100, depth=14, conjectural=True)
    st.put("e-van", at=P(1200, -3800), facing=335, width=160, depth=40, conjectural=True)
    st.put("e-clifford", at=P(1900, -3800), facing=335, width=100, depth=20, conjectural=True)
    st.put("e-main", at=P(2300, -5300), facing=335, width=300, depth=90, frame=False, conjectural=True)
    st.put("e-foot", at=P(2900, -6000), facing=335, width=400, depth=120, frame=False, conjectural=True)

    # ---- 2 dispositions
    st.step("dispositions", "Bruce waits in the New Park", "23 June 1314",
        """Bruce chose the New Park because the woodland gave his foot soldiers an advantage over the English cavalry. Randolph held the northern side toward Stirling, Douglas the east, and Bruce's own division the rear to the south, at the entrance to the New Park; Keith's 500 horsemen stood in reserve to the west. The English vanguard under Hereford and Gloucester crossed the Bannock Burn and moved north toward the wood, while a separate party of about 300 men-at-arms under Clifford and Beaumont kept to the open ground nearer the Forth, making for the castle.""")
    st.put("e-van", at=P(0, -1380), facing=345, move="advance", conjectural=True)
    st.put("e-clifford", at=P(1300, -1600), facing=335, move="advance", conjectural=True)
    st.put("e-main", at=P(2300, -3800), move="advance", conjectural=True)
    st.put("e-foot", at=P(2900, -4400), move="advance", conjectural=True)

    # ---- 3 bohun
    st.step("bohun", "Bruce kills de Bohun", "23 June 1314",
        """Bruce was riding in front of his line, lightly armed for reconnaissance. Henry de Bohun, a kinsman of the Earl of Hereford, saw the king and charged him. Bruce is said to have split his head with an axe. The Vita Edwardi Secundi tells it differently: Bohun chased what looked like fleeing Scots to the edge of the wood, found the king emerging from it, turned back, and was struck down. Either way the Scots then fell on the English vanguard, which fell back over the Bannock Burn.""")
    st.put("s-robert", at=P(-230, -1210), state="engaged", conjectural=True)
    st.put("e-bohun", at=P(-200, -1280), state="killed", conjectural=True)
    st.put("e-van", at=P(0, -1380), state="engaged", conjectural=True)
    st.put("s-bruce", state="engaged")
    st.note(P(-200, -1280), "Bohun killed by Bruce", "death")
    st.put("e-van", at=P(500, -2150), facing=345, move="retreat", state="wavering", conjectural=True)
    st.put("s-bruce", state="ready")
    st.put("s-robert", state="ready")

    # ---- 4 clifford
    st.step("clifford", "Randolph meets Clifford and Beaumont", "23 June 1314",
        """Clifford and Beaumont, with about 300 men-at-arms, rode toward the castle past the wood. Randolph heard that his uncle had beaten the English vanguard and led his division out onto the open ground to meet them. Beaumont told his men to wait and let the Scots come on; Sir Thomas Grey of Heaton, father of the chronicler of the same name, objected, and when Beaumont told him to be off if he was afraid, he charged, lost his horse on the pikes and was captured. The Scottish pikemen routed the squadron, and some of the English fled to the castle and some to the main army.""")
    st.hide("e-bohun")
    st.put("s-moray", at=P(600, -300), facing=135, move="attack", state="engaged", conjectural=True)
    st.put("e-clifford", at=P(850, -500), facing=315, move="advance", state="engaged", conjectural=True)
    st.note(P(700, -420), "Grey unhorsed and captured", "capture")

    # ---- 5 night
    st.step("night", "The English camp on the carse", "Night of 23 to 24 June 1314",
        """The main English army left the road through the wood and crossed the Bannock Burn onto the low, wet ground by the Forth. The chronicler Thomas Grey records them unharnessing there for the night, their confidence badly shaken. Sir Alexander Seton, a Scot serving in Edward's army, slipped away to Bruce and reported that morale was low and an attack could win. Bruce decided to launch a full attack the next day.""")
    st.put("e-clifford", at=P(1900, -250), facing=270, move="retreat", state="wavering", conjectural=True)
    st.put("e-van", at=P(1750, -800), facing=270, move="retreat", state="wavering", conjectural=True)
    st.put("e-main", at=P(2050, -150), facing=270, move="advance", conjectural=True)
    st.put("e-foot", at=P(2250, 250), facing=270, width=400, depth=120, move="advance", conjectural=True)
    st.put("s-moray", at=P(300, -250), facing=90, move="retreat", state="ready", conjectural=True)
    st.put("e-seton", at=P(1650, -600), conjectural=True)
    st.put("e-seton", at=P(-150, -1130), move="march", conjectural=True)
    st.note(P(1650, -700), "Seton deserts to Bruce", "event")

    # ---- 6 dawn
    st.step("dawn", "The Scots advance at dawn", "24 June 1314, early morning",
        """Soon after daybreak Edward was surprised to see the Scottish pikemen come out from the trees of the New Park and advance toward his position. In the traditional Scottish account Edward Bruce led the right wing, Randolph the vanguard and Douglas the left, with the king's division in the rear. As they drew nearer the Scots halted and knelt to pray; Edward is reported to have said they were asking for mercy, and one of his attendants answered that they asked it of God, not of him.""")
    st.put("s-douglas", at=P(900, 150), facing=90, move="advance", conjectural=True)
    st.put("s-moray", at=P(950, -250), facing=90, move="advance", conjectural=True)
    st.put("s-edward", at=P(1000, -650), facing=90, move="advance", conjectural=True)
    st.put("s-bruce", at=P(650, -300), facing=90, move="advance", conjectural=True)
    st.put("s-keith", at=P(500, -750), facing=90, move="advance", conjectural=True)
    st.put("s-robert", at=P(650, -220), move="advance", conjectural=True)
    st.put("e-archers", at=P(2000, 450), facing=270, width=140, depth=20, conjectural=True)
    st.hide("e-seton")

    # ---- 7 gloucester
    st.step("gloucester", "Gloucester charges and falls", "24 June 1314",
        """Gloucester and Hereford had quarrelled over who should lead the vanguard. Gloucester had argued for putting the battle off and was accused of cowardice. Stung, he rode against the Scots with few followers. He reached the Scottish lines and was quickly surrounded and killed at the start of the battle, and the English army soon fell into disarray.""")
    st.put("e-glouc", at=P(1900, -450), conjectural=True)
    st.put("e-glouc", at=P(1030, -250), move="charge", state="killed", conjectural=True)
    st.note(P(1030, -250), "Gloucester killed", "death")

    # ---- 8 schiltrons
    st.step("schiltrons", "The pikemen grind the English down", "24 June 1314",
        """The Scots used their schiltrons offensively, advancing in close order and pressing the cavalry back. The English longbowmen tried to support the knights but were ordered to stop shooting to avoid hitting their own men. The English horse could not deploy with the burn at their backs and were gradually pushed back and ground down.""")
    st.hide("e-glouc")
    st.put("e-van", at=P(1650, -700), facing=270, move="advance", state="engaged", conjectural=True)
    st.put("e-clifford", at=P(1750, -200), facing=270, move="advance", state="engaged", conjectural=True)
    st.put("s-douglas", at=P(1550, 150), facing=90, move="advance", state="engaged", conjectural=True)
    st.put("s-moray", at=P(1550, -250), facing=90, move="advance", state="engaged", conjectural=True)
    st.put("s-edward", at=P(1450, -650), facing=90, move="advance", state="engaged", conjectural=True)
    st.put("s-bruce", at=P(1150, -300), facing=90, move="advance", conjectural=True)
    st.put("e-main", state="engaged")

    # ---- 9 keith
    st.step("keith", "Keith's horse scatter the archers", "24 June 1314",
        """The English tried to bring their English and Welsh longbowmen, who might have broken up the schiltrons, round to shoot the Scots in the flank. Sir Robert Keith, marischal of Scotland, led his 500 horsemen against them and dispersed them. Keith's horsemen are sometimes called light cavalry, but this appears to misread Barbour, who describes men-at-arms on lighter horses than the English. With the archers gone and the cavalry unable to keep formation against the pikes, the English ranks began to break.""")
    st.put("s-keith", at=P(1580, 420), facing=80, width=100, depth=14, move="flank", state="engaged", conjectural=True)
    st.put("e-archers", at=P(1700, 400), facing=270, move="flank", state="wavering", conjectural=True)
    st.put("e-main", state="wavering")
    st.put("e-van", state="wavering")

    # ---- 10 rout
    st.step("rout", "Edward is led from the field", "24 June 1314",
        """Aymer de Valence and Giles d'Argentan judged the battle lost and seized the king's reins to lead him away, followed by about 500 knights of his bodyguard. D'Argentan, having seen Edward to safety, turned back into the Scots and was killed. With the king gone panic spread through the remaining troops and the defeat became a rout. The Scots pressed in from the front and the English were driven toward the burn.""")
    st.put("e-edward", at=P(2050, -50), conjectural=True)
    st.put("e-edward", at=P(-150, 2200), move="rout", conjectural=True)
    st.put("e-main", state="routed")
    st.put("e-van", state="routed")
    st.put("e-clifford", state="routed")
    st.put("e-archers", state="routed")
    st.put("e-foot", at=P(2250, 250), state="wavering")
    st.put("s-douglas", at=P(1850, 250), facing=90, move="pursuit", conjectural=True)
    st.put("s-moray", at=P(1850, -150), state="engaged")
    st.put("s-edward", at=P(1900, -500), state="engaged")

    # ---- 11 flight
    st.step("flight", "Flight to Dunbar and the border", "24 June 1314",
        """Edward rode first for Stirling Castle, but its commander, Sir Philip de Moubray, turned him away because the castle was about to be surrendered. Pursued by Douglas with a small mounted party, the king went on to Dunbar Castle and from there took ship to Berwick. The remainder of the army tried to reach the border about 90 miles south, and many were killed by the Scots or by country people on the way. Peter Reese notes that only one sizeable group of foot soldiers, Welsh spearmen under Maurice de Berkeley, got away, mostly to Carlisle.""")
    st.put("e-foot", at=P(1500, -7000), facing=180, move="rout", state="routed", frame=False, conjectural=True)
    st.put("s-douglas", at=P(300, 1300), facing=0, move="pursuit", conjectural=True)
    st.note(P(-150, 2316), "Castle turns Edward away", "event")

    # ---- 12 aftermath
    st.step("aftermath", "Stirling and Bothwell surrender", "After 24 June 1314",
        """Stirling Castle surrendered to Bruce, who then slighted it so that it could not be retaken. Bothwell Castle, where Hereford and other English nobles had taken refuge, also surrendered, and Dunbar and Jedburgh fell. In exchange for the captured nobles Edward released Bruce's wife, sisters and daughter and Bishop Wishart of Glasgow, held in England for eight years. Scottish losses appear light, with two knights among the dead. The north of England was opened to Scottish raids, and in 1328 the Treaty of Edinburgh-Northampton recognised Bruce as king.""")
    st.put("s-bruce", at=P(-100, 1700), facing=0, width=130, depth=30, move="march", state="ready", conjectural=True)
    st.put("s-robert", at=P(-150, 1800), move="march", conjectural=True)
    st.note(P(-150, 2316), "Stirling Castle surrenders", "capture")

    terrain = [
        {"id": "bannock-burn", "kind": "stream", "label": "Bannock Burn", "line": BANNOCK_BURN},
        {"id": "new-park", "kind": "woods", "label": "New Park", "conjectural": True,
         "area": ellipse(P(-600, -700), 900, 700)},
        {"id": "carse", "kind": "marsh", "label": "Carse (marshy ground)", "conjectural": True,
         "area": ellipse(P(2000, 0), 1000, 900)},
        {"id": "balquhiderock", "kind": "woods", "label": "Balquhiderock Wood", "conjectural": True,
         "area": ellipse(P(1100, -1250), 350, 250)},
        {"id": "stirling-road", "kind": "road", "label": "Road to Stirling", "conjectural": True,
         "line": [P(1600, -5500), P(1300, -3800), P(500, -1700), P(100, -300), P(-150, 2316)]},
        {"id": "st-ninians", "kind": "village", "label": "St Ninians", "at": list(ANCHOR)},
        {"id": "bannockburn", "kind": "village", "label": "Bannockburn", "at": list(BANNOCKBURN)},
        {"id": "stirling-castle", "kind": "building", "label": "Stirling Castle", "at": list(CASTLE)},
    ]

    sides = [
        {"id": "scots", "name": "Kingdom of Scotland", "color": "#1d4ed8",
         "polity": {"name": "Kingdom of Scotland", "wikidata": "Q230791"},
         "commanders": [
             {"name": "Robert the Bruce", "wikidata": "Q187312", "role": "King of Scots"},
             {"name": "Edward Bruce", "wikidata": "Q385362", "role": "division commander"},
             {"name": "Thomas Randolph, Earl of Moray", "wikidata": "Q1685918", "role": "division commander"},
             {"name": "James Douglas", "wikidata": "Q648516", "role": "division commander"},
             {"name": "Walter Stewart", "wikidata": "Q1100898", "role": "nominal head of a division"},
             {"name": "Robert Keith", "wikidata": "Q7345780", "role": "marischal, cavalry"}],
         "strength": "c. 5,000-8,000 (estimates vary)", "losses": "light; only two knights are recorded among the dead"},
        {"id": "english", "name": "Kingdom of England", "color": "#b91c1c",
         "polity": {"name": "Kingdom of England", "wikidata": "Q179876"},
         "commanders": [
             {"name": "Edward II", "wikidata": "Q5236", "role": "King of England"},
             {"name": "Earl of Hereford", "wikidata": "Q2527958", "role": "vanguard"},
             {"name": "Earl of Gloucester", "wikidata": "Q2002601", "role": "vanguard; killed"},
             {"name": "Earl of Pembroke", "wikidata": "Q1247422", "role": "led the king from the field"},
             {"name": "Robert de Clifford", "wikidata": "Q7351392", "role": "cavalry detachment; killed"},
             {"name": "Henry de Beaumont", "wikidata": "Q645900", "role": "cavalry detachment"}],
         "strength": "c. 20,000-25,000 (estimates vary)",
         "losses": "Walsingham gives 700 men-at-arms killed and 500 spared for ransom; Reese doubts that even a third of the foot soldiers returned to England"},
    ]

    units = [
        {"id": "s-bruce", "side": "scots", "kind": "pikemen", "label": "Bruce's division"},
        {"id": "s-edward", "side": "scots", "kind": "pikemen", "label": "Edward Bruce's division"},
        {"id": "s-moray", "side": "scots", "kind": "pikemen", "label": "Randolph's division"},
        {"id": "s-douglas", "side": "scots", "kind": "pikemen", "label": "Douglas and Stewart"},
        {"id": "s-keith", "side": "scots", "kind": "cavalry", "label": "Keith's horse", "strength": "c. 500"},
        {"id": "s-robert", "side": "scots", "kind": "commander", "label": "Robert the Bruce"},
        {"id": "e-van", "side": "english", "kind": "heavy_cavalry", "label": "Hereford and Gloucester"},
        {"id": "e-clifford", "side": "english", "kind": "heavy_cavalry", "label": "Clifford and Beaumont",
         "strength": "c. 300 men-at-arms"},
        {"id": "e-main", "side": "english", "kind": "heavy_cavalry", "label": "Main English cavalry"},
        {"id": "e-foot", "side": "english", "kind": "infantry", "label": "English and Welsh foot"},
        {"id": "e-archers", "side": "english", "kind": "archers", "label": "English longbowmen"},
        {"id": "e-bohun", "side": "english", "kind": "commander", "label": "Henry de Bohun"},
        {"id": "e-glouc", "side": "english", "kind": "commander", "label": "Earl of Gloucester"},
        {"id": "e-edward", "side": "english", "kind": "commander", "label": "Edward II"},
        {"id": "e-seton", "side": "scots", "kind": "commander", "label": "Alexander Seton"},
    ]

    return st.doc(
        slug="battle-of-bannockburn", kind="battle",
        entity={"name": "Battle of Bannockburn", "wikidata": "Q222520"},
        title="Battle of Bannockburn", date_label="23-24 June 1314", year=1314,
        intro="""In June 1314 Edward II led the largest English army ever to enter Scotland north to relieve Stirling Castle, an English-held royal fortress that the Scottish army was besieging. Bruce held a position in the New Park, wooded ground south of the town, and organised his men in four divisions of pikemen. On the first day a series of skirmishes went the Scots' way, including the death of Henry de Bohun at Bruce's hand. That night the English camped on the wet carse beyond the Bannock Burn. At dawn the Scots advanced instead of waiting, hemmed the English cavalry against the burn and routed them. The victory was a turning point in the war: by 1315 only Berwick lay outside Bruce's control, and in 1328 England recognised Scottish independence.""",
        outcome="Decisive Scottish victory; Edward II fled, Stirling Castle surrendered and the English were driven from the field with heavy losses.",
        uncertainty="""The site is disputed: most modern historians reject the traditional site of the first day; for the second day the candidates are the Dryfield south of Balquhiderock Wood and the Carse of Balquhiderock (the Wetfield) to its north, which the National Trust for Scotland accepts as most likely. The fighting probably ended on the carse. All unit positions are reconstructed. The Scots are put at 5,000 to 8,000, 5,500 to 6,500, 6,000, or about 7,000 with no more than 500 mounted. The English are put at 20,000 to 25,000 or 15,000 to 20,000; Edward is said to have summoned 25,000 infantry and 2,000 horses, or requested 2,000 heavy cavalry and 13,000 infantry, of whom no more than half the infantry is estimated to have arrived. Modern researchers put the English at one and a half to three times the Scots; another estimate makes the Scots roughly a quarter of the English. Contemporary English accounts give three Scottish divisions; Barbour and traditional Scottish accounts give four. Scottish losses are presumed, at around 100 by one estimate. Bohun is called Hereford's nephew and also his cousin; the Vita Edwardi Secundi tells his death differently. Edward reportedly accused Gloucester of cowardice; elsewhere the younger men around the king called his advice cowardly and, in the Vita, Edward accused him of treason. The Vita has Gloucester unhorsed while fending off Scottish attacks and killed when his men failed to rescue him. The English route and the Scottish camps are conjectural.""",
        sources=[
            {"title": "Battle of Bannockburn", "url": "https://en.wikipedia.org/wiki/Battle_of_Bannockburn", "kind": "web"},
            {"title": "Vita Edwardi Secundi", "url": "https://en.wikipedia.org/wiki/Vita_Edwardi_Secundi", "kind": "primary"},
        ],
        sides=sides, units=units, terrain=terrain, schema=2)
