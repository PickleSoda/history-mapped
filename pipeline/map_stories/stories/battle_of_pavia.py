"""Battle of Pavia, 24 February 1525 - map story builder.

Anchors: Pavia (places, 9.15464,45.186); Mirabello castle, San Genesio (Porta Pescarina breach)
and Cascina Repentita from `places`; the Roggia Vernavola line from OSM. The Visconti Park wall
and woods are hand-drawn (conjectural) from the Wikipedia outline: park N/NE of the city, Imperial
camp outside its east wall, breach near San Genesio in the north-east. Times follow Konstam's
reconstruction as given in the English Wikipedia battle section.
Orientation: the French (Francis' camp in the park around Mirabello, lines around Pavia) face
east and north-east toward the Imperial relief army; the Imperials enter from the north-east,
Pescara and Lannoy through the woods to the west of the French camp. The Ticino lies south of
Pavia and is drawn by the base map.
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, local_frame

PAVIA = (9.15464, 45.186)
P = local_frame(PAVIA)

MIRABELLO = (9.16643, 45.2197)
SAN_GENESIO = (9.17683, 45.23589)
REPENTITA = (9.15096, 45.23028)
BREACH = P(1700, 5350)

VERNAVOLA = [[9.18506, 45.18153], [9.18515, 45.17957], [9.17801, 45.1754], [9.17867, 45.1747], [9.17996, 45.17452], [9.1803, 45.17377], [9.18149, 45.17389], [9.18155, 45.17221], [9.1826, 45.17179], [9.18237, 45.17115], [9.18327, 45.17121], [9.18291, 45.17059], [9.18419, 45.16858], [9.18706, 45.16954]]

PARK_WALL = [P(1900, 1100), P(1950, 2600), P(1850, 4100), P(1750, 5350), P(1000, 6000)]
PARK_WOODS = ellipse(P(0, 4700), 1500, 1300, 0)


def build() -> dict:
    st = Story()

    # Step 1
    st.step("siege", "The siege and the two camps", "Winter 1525",
            """Francis I has held Pavia under siege since late October 1524; when the siege began, Antonio de Leyva had
            about nine thousand men inside. The king's main force sits in the walled Visconti Park of Mirabello north of
            the city, between the garrison and the relief army under Lannoy, Pescara and Bourbon. Montmorency, who crossed
            the Ticino and closed the ring from the south by 2 November, has 3,000 Swiss on the siege lines. Lannoy's Imperial army, short
            of supplies, waits outside the park's east wall.""",
            light="day")
    st.put("fr-gendarmes", at=P(350, 3300), facing=60, width=450, depth=45, shape="block", state="ready")
    st.put("fr-swiss", at=P(750, 2800), facing=60, width=260, depth=45, state="ready", conjectural=True)
    st.put("fr-blackband", at=P(150, 2700), facing=60, width=250, depth=40, state="ready", conjectural=True)
    st.put("fr-guns", at=P(-150, 3700), facing=60, width=90, depth=25, state="ready", conjectural=True)
    st.put("fr-rear", at=P(-2100, 900), facing=60, width=200, depth=40, state="ready", conjectural=True, frame=False)
    st.put("fr-siege-swiss", at=P(1300, -300), facing=270, width=170, depth=35, state="ready", conjectural=True, frame=False)
    st.put("imp-garrison", at=P(0, 250), facing=0, width=180, depth=40, state="ready", frame=False)
    st.put("imp-vasto", at=P(3500, 2500), facing=270, width=200, depth=30, state="ready", conjectural=True)
    st.put("imp-frundsberg", at=P(3400, 3000), facing=270, width=260, depth=55, state="ready", conjectural=True)
    st.put("imp-pescara", at=P(3350, 2000), facing=270, width=200, depth=45, state="ready", conjectural=True)
    st.put("imp-lannoy", at=P(3700, 1600), facing=270, width=300, depth=40, state="ready", conjectural=True)
    st.put("fr-francis", at=P(350, 3300))
    st.pin("fr-francis", "fr-gendarmes")
    st.put("imp-leyva", at=P(0, 250))
    st.pin("imp-leyva", "imp-garrison")
    st.note(MIRABELLO, "Mirabello castle", "label")

    # Step 2
    st.step("march", "Night march along the park wall", "Evening 23 February",
            """Lannoy and his commanders have resolved on a blow at Mirabello, where they believe the French headquarters
            lie. After dark the army marches north outside the east wall of the park. Konstam has the Imperial guns firing
            on the siege lines to conceal the movement; the soldier Oznaya says the Imperials burned their tents to look as if they were retreating.
            Engineers meanwhile cut breaches in the wall near San Genesio.""",
            light="night")
    st.put("imp-vasto", at=P(2500, 5000), facing=0, move="march", conjectural=True)
    st.put("imp-frundsberg", at=P(2500, 4600), facing=0, move="march", conjectural=True)
    st.put("imp-pescara", at=P(2500, 4100), facing=0, move="march", conjectural=True)
    st.put("imp-lannoy", at=P(2500, 3500), facing=0, move="march", conjectural=True)
    st.note(P(3000, 2200), "Imperial camp left burning", "event", conjectural=True)

    # Step 3
    st.step("breach", "Through the breach at Porta Pescarina", "Before 5:00",
            """By five o'clock Alfonso d'Avalos, marquis of Vasto, has about three thousand arquebusiers through the breach
            by the village of San Genesio and moving on Mirabello castle. Imperial light cavalry fans out through the park
            to catch any French movement. Frundsberg's landsknechts and the horse and Spanish foot of Lannoy and Pescara
            follow through the gaps in the wall. For some time the French do not realize how large the attack is.""",
            light="night")
    st.put("imp-vasto", at=P(1550, 5000), facing=225, move="advance", state="ready", via=[BREACH])
    st.put("imp-frundsberg", at=P(1950, 5300), facing=270, move="advance", conjectural=True)
    st.put("imp-pescara", at=P(2000, 4900), facing=270, move="advance", conjectural=True)
    st.put("imp-lannoy", at=P(2100, 4500), facing=270, move="advance", conjectural=True)
    st.note(BREACH, "Breach, Porta Pescarina", "event")

    # Step 4
    st.step("mirabello", "Mirabello falls; the Swiss meet the landsknechts", "5:00 to 7:00",
            """Charles Tiercelin's French horse skirmish with the Imperial light cavalry, and the Swiss under Robert de la
            Marck advance to help, overrunning a Spanish battery. They miss Vasto's arquebusiers, who by 6:30 have come out of
            the woods near the castle and swiftly overrun it. The Swiss instead run into six thousand of Frundsberg's landsknechts
            near the breach, and by seven a full infantry battle is under way.""",
            light="dawn")
    st.put("imp-vasto", at=P(980, 3950), facing=210, move="attack", conjectural=True)
    st.put("fr-swiss", at=P(1350, 4850), facing=45, move="advance", state="engaged", conjectural=True)
    st.put("imp-frundsberg", at=P(1650, 5050), facing=225, move="advance", state="engaged", conjectural=True, via=[BREACH])
    st.put("imp-pescara", at=P(900, 5000), facing=250, move="march", conjectural=True, via=[BREACH])
    st.put("imp-lannoy", at=P(700, 5300), facing=250, move="march", conjectural=True, via=[BREACH])
    st.note(P(1550, 4950), "Swiss meet landsknechts", "clash", conjectural=True)

    # Step 5
    st.step("western-wood", "Pescara and Lannoy emerge in the west", "c. 7:20",
            """A third column, Lannoy's German and Spanish heavy cavalry and Pescara's Spanish foot, has gone through the
            woods to the west, nearer to Francis's tents. The French do not grasp the scale of the attack until about 7:20,
            when a French battery spots Pescara's men and opens fire. The cannonade alerts the king, who rides out to
            answer the threat.""",
            light="day")
    st.put("imp-pescara", at=P(-250, 4450), facing=225, move="advance", conjectural=True)
    st.put("imp-lannoy", at=P(250, 4900), facing=200, move="advance", conjectural=True)
    st.fire("fr-guns", P(-250, 4450), mlabel="French guns open fire")
    st.put("fr-gendarmes", facing=0, state="ready")

    # Step 6
    st.step("charge", "Francis charges the Imperial horse", "c. 7:40",
            """Francis leads the whole of the French gendarmes, some two thousand men, at Lannoy's outnumbered cavalry
            and scatters it by 7:40. Lannoy follows his retreating horsemen. Pescara forms his Spaniards at the edge of
            the woods and sends to Bourbon, Frundsberg and Vasto for help. The charge has carried the king away from his
            own infantry under Richard de la Pole and François de Lorraine, and it masks the fire of his own artillery.""",
            light="day")
    st.put("fr-gendarmes", at=P(80, 4350), facing=0, move="charge", state="engaged")
    st.put("imp-lannoy", at=P(-1100, 5150), facing=300, move="rout", state="routed", conjectural=True)
    st.put("imp-pescara", state="ready", facing=180)
    st.note(P(-100, 4500), "Charge scatters Lannoy's horse", "clash", conjectural=True)

    # Step 7
    st.step("infantry-lost", "The French foot is left unsupported", "c. 7:40 to 8:00",
            """Away to the east Frundsberg's landsknechts maul the outnumbered Swiss. Tiercelin and la Marck, Seigneur de la
            Flourance, cannot hold their troops together, and the French foot begins to run. Richard de la Pole and
            François de Lorraine, with the Black Band of renegade landsknechts of perhaps four or five thousand, push
            forward to follow the king, but the victorious landsknechts under Frundsberg are arriving across their path.""",
            light="day")
    st.put("fr-swiss", at=P(1050, 4300), facing=225, move="retreat", state="routed", conjectural=True)
    st.put("imp-frundsberg", at=P(1000, 4350), facing=225, move="pursuit", state="engaged", conjectural=True)
    st.put("fr-blackband", at=P(450, 3500), facing=0, move="advance", state="engaged", conjectural=True)

    # Step 8
    st.step("encirclement", "The gendarmes are surrounded", "c. 8:00",
            """By eight o'clock Imperial pikemen and arquebusiers close in on the French cavalry from all sides. Hemmed in
            by the surrounding woods, the gendarmes have no room to manoeuvre and are cut down. Pescara strikes their flank
            with arquebusiers and light horse, his marksmen advancing from shelter to shelter and keeping up a continuous
            fire until the pikemen arrive. The French artillery, behind the horse, cannot fire
            without hitting its own side.""",
            light="day")
    st.put("imp-pescara", at=P(-150, 4330), facing=80, state="engaged", move="attack")
    st.put("imp-vasto", at=P(450, 4400), facing=265, state="engaged", move="attack", conjectural=True)
    st.put("fr-gendarmes", state="wavering")
    st.note(P(80, 4350), "Gendarmes cut down in the woods", "death", conjectural=True)

    # Step 9
    st.step("black-band", "The Black Band is destroyed", "After 8:00",
            """The French infantry is broken and routed, and Richard de la Pole and François de Lorraine are killed. In a
            particularly bitter contest between Imperial and freelance landsknechts, the Black Band of renegade
            landsknechts in French pay is surrounded by Frundsberg's pikemen and wiped out where it stands.""",
            light="day")
    st.put("imp-frundsberg", at=P(450, 3750), facing=215, state="engaged", move="attack", conjectural=True)
    st.put("fr-blackband", at=P(330, 3550), facing=60, state="destroyed", conjectural=True)
    st.put("fr-swiss", state="routed")
    st.note(P(380, 3600), "Black Band exterminated", "death", conjectural=True)

    # Step 10
    st.step("capture", "The king is taken", "Before 9:00",
            """Francis fights on after his horse is killed under him, reportedly by the condottiero Cesare Hercolani.
            Surrounded by Spanish arquebusiers and German landsknechts, he is taken prisoner and led from the field. Who
            exactly took his surrender is disputed: Lannoy, three Spanish soldiers, unnamed Germans, the count of Salm
            and Hercolani all have claimants. He was taken at the Repentita farm on the Cantone Tre Miglia road, where by
            tradition he was then housed.""",
            light="day")
    st.put("fr-gendarmes", at=P(-120, 4650), state="destroyed", conjectural=True)
    st.put("fr-francis", state="captured", by="imp", at=P(-290, 4900), conjectural=True)
    st.note(P(-290, 4920), "Francis captured", "capture")

    # Step 11
    st.step("sortie", "Leyva's sortie and the rout", "8:00 to 9:00",
            """Meanwhile Antonio de Leyva sorties with the garrison of Pavia and overruns the 3,000 Swiss under Montmorency
            who man the siege lines. The remnants of the Swiss, Montmorency's and la Marck's alike, try to flee across the
            river and suffer heavy casualties as they go. Alençon, commanding the French rearguard, has taken no part;
            seeing what has happened in the park, he begins to retreat toward Milan. By nine the battle is over.""",
            light="day")
    st.put("imp-garrison", at=P(850, -250), facing=90, move="attack", state="engaged", frame=True)
    st.put("fr-siege-swiss", at=P(1300, -300), state="engaged", frame=True)
    st.put("fr-siege-swiss", at=P(1550, -1350), facing=165, move="rout", state="routed", conjectural=True, frame=True)
    st.put("fr-rear", at=P(-1950, 3300), facing=0, move="retreat", frame=False, conjectural=True)
    st.note(P(1450, -900), "Swiss driven toward the river", "clash", conjectural=True)

    return st.doc(
        slug="battle-of-pavia", kind="battle", schema=2,
        entity={"name": "Battle of Pavia", "wikidata": "Q63468"},
        title="Battle of Pavia", date_label="24 February 1525", year=1525,
        intro="""On the morning of 24 February 1525 an Imperial and Spanish army broke into the walled Visconti Park outside
        Pavia, where most of the French army lay encamped. Francis I had besieged the city since October 1524. Lannoy,
        Pescara and Bourbon, short of supplies and wrongly believing the French outnumbered them, breached the park wall by
        night and attacked Mirabello castle. In about four hours the French king's cavalry charge pulled him away from his
        infantry and masked his own artillery, the landsknechts and arquebusiers of the Empire destroyed the French foot,
        and Francis himself was taken. Many of France's leading nobles were killed or captured, and the king was held in
        Madrid until the Treaty of Madrid was signed.""",
        outcome="Decisive Habsburg victory: Francis I captured, the French army broken and its remnants withdrawn across the Alps.",
        uncertainty="""Mirabello, the San Genesio breach and the Repentita farm are known; formations, park wall and woods are
        reconstructed. The Imperial camp lay outside the park's east wall, or by other accounts north of it. Le Fur has
        Alençon's rearguard in the park and Montmorency with much of the infantry at San Antonio; Le Roux and Le Gall
        put Alençon at San Lanfranco, west of the city, and Le Gall the Swiss east of it. The rearguard follows Le Gall;
        the siege-line Swiss are placed by conjecture. Times follow Konstam. In one account the French were slow to
        grasp the scale of the attack; in another Francis expected it that night, and the alarm sounded around 6:00. By
        different accounts the battle lasted four hours, little more than two, or under an hour. Losses of 8,000 to
        15,000 French and 1,000 to 1,500 Imperial have no named authority; Guicciardini gave 8,000 French and 700
        Imperial, and Knecht, after Russell, around 1,200 killed, many more drowned in the Ticino, 10,000 prisoners and
        over 1,500 Imperial casualties. The garrison was about 9,000 when the siege began, or 5,000 landsknechts, 500
        arquebusiers, 300 men-at-arms and 200 light horse, and 5,000 Germans and 1,000 Spaniards when the relief was
        sent. Alençon withdrew toward Milan, or in another account fled with 400 lances across a Ticino bridge he then
        destroyed. The river the Swiss tried to cross is taken to be the Ticino.""",
        sources=[{"title": "Battle of Pavia - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Pavia", "kind": "web"}],
        sides=[
            {"id": "fr", "name": "Kingdom of France", "color": "#1d4ed8",
             "polity": {"name": "Kingdom of France", "wikidata": "Q70972"},
             "commanders": [{"name": "Francis I of France", "wikidata": "Q129857", "role": "king, captured"},
                            {"name": "Richard de la Pole", "wikidata": "Q922704", "role": "killed"},
                            {"name": "François de Lorraine", "wikidata": "Q3750872", "role": "Black Band, killed"},
                            {"name": "Anne de Montmorency", "wikidata": "Q356952", "role": "siege lines, captured"},
                            {"name": "Charles IV, Duke of Alençon", "wikidata": "Q1347446", "role": "rearguard"}],
             "strength": "c. 26,200", "losses": "8,000 to 15,000"},
            {"id": "imp", "name": "Empire of Charles V", "color": "#b91c1c",
             "polity": {"name": "Empire of Charles V", "wikidata": "Q107723325"},
             "commanders": [{"name": "Charles de Lannoy", "wikidata": "Q695489", "role": "viceroy of Naples"},
                            {"name": "Fernando d'Avalos", "wikidata": "Q699488", "role": "marquis of Pescara"},
                            {"name": "Charles III, Duke of Bourbon", "wikidata": "Q506466", "role": "commander"},
                            {"name": "Georg von Frundsberg", "wikidata": "Q44990", "role": "landsknecht colonel"},
                            {"name": "Alfonso d'Avalos", "wikidata": "Q670504", "role": "marquis of Vasto"},
                            {"name": "Antonio de Leyva", "wikidata": "Q606015", "role": "Pavia garrison"}],
             "strength": "c. 28,300", "losses": "1,000 to 1,500"},
        ],
        units=[
            {"id": "fr-gendarmes", "side": "fr", "kind": "heavy_cavalry", "label": "French gendarmes", "strength": "c. 2,000", "strength_n": 2000},
            {"id": "fr-swiss", "side": "fr", "kind": "pikemen", "label": "Swiss of la Marck", "strength": "thousands"},
            {"id": "fr-blackband", "side": "fr", "kind": "pikemen", "label": "Black Band landsknechts", "strength": "4,000 to 5,000", "strength_n": 4500},
            {"id": "fr-guns", "side": "fr", "kind": "artillery", "label": "French artillery"},
            {"id": "fr-rear", "side": "fr", "kind": "infantry", "label": "Alençon's rearguard"},
            {"id": "fr-siege-swiss", "side": "fr", "kind": "pikemen", "label": "Montmorency's Swiss", "strength": "c. 3,000", "strength_n": 3000},
            {"id": "fr-francis", "side": "fr", "kind": "commander", "label": "Francis I"},
            {"id": "imp-garrison", "side": "imp", "kind": "infantry", "label": "Pavia garrison", "strength": "c. 6,000"},
            {"id": "imp-leyva", "side": "imp", "kind": "commander", "label": "Leyva"},
            {"id": "imp-vasto", "side": "imp", "kind": "musketeers", "label": "Vasto's arquebusiers", "strength": "c. 3,000", "strength_n": 3000},
            {"id": "imp-frundsberg", "side": "imp", "kind": "pikemen", "label": "Frundsberg's landsknechts", "strength": "c. 6,000", "strength_n": 6000},
            {"id": "imp-pescara", "side": "imp", "kind": "infantry", "label": "Pescara's Spanish foot"},
            {"id": "imp-lannoy", "side": "imp", "kind": "heavy_cavalry", "label": "Lannoy's heavy horse"},
        ],
        terrain=[
            {"id": "park-wall", "kind": "wall", "label": "Visconti Park wall", "line": PARK_WALL, "conjectural": True},
            {"id": "park-woods", "kind": "woods", "label": "Visconti Park woods", "area": PARK_WOODS, "conjectural": True},
            {"id": "pavia", "kind": "town", "label": "Pavia", "at": list(PAVIA)},
            {"id": "mirabello", "kind": "building", "label": "Mirabello castle", "at": list(MIRABELLO)},
            {"id": "san-genesio", "kind": "village", "label": "San Genesio", "at": list(SAN_GENESIO)},
            {"id": "repentita", "kind": "farm", "label": "Cascina Repentita", "at": list(REPENTITA)},
            {"id": "vernavola", "kind": "stream", "label": "Roggia Vernavola", "line": VERNAVOLA},
        ],
    )
