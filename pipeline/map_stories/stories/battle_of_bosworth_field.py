"""Battle of Bosworth Field, 22 August 1485 — map story builder.

Anchors: Fenn Lane Farm (OSM, -1.44175, 52.57797), the centre of the core battlefield found by the
Battlefields Trust survey (Foard and Curry): Richard's line on a slight ridge east of Fox Covert Lane
behind a postulated marsh, Norfolk on the right (north), Northumberland on the left (south); Henry
came along the Fenn Lanes Roman road from the west (Merevale). Orientation: Yorkists face WEST
(bearing 270), Tudors face EAST (90), Stanleys stand to the south (conjectural). The older
Ambion Hill siting is shown only as a label. Dadlington, Stoke Golding from OSM. All formation
positions, the marsh and the road line are reconstructed (conjectural).
Sources: Wikipedia, Battle of Bosworth Field (Engagement; Battlefield location sections).
"""
from pipeline.map_stories.geo import arc, ellipse, local, offset
from pipeline.map_stories.layout import Story, ent, facing_off, local_frame

ANCHOR = (-1.44175, 52.57797)
P = local_frame(ANCHOR)
DADLINGTON = (-1.40492, 52.57892)
STOKE = (-1.40573, 52.56888)
AMBION = (-1.40835, 52.59786)

ROAD = [P(-2600, -150), P(-1200, -60), P(0, 0), P(1200, 40), P(2300, 60)]
RIDGE = [P(720, -950), P(700, -400), P(690, 0), P(700, 450), P(720, 950)]
MARSH = ellipse(P(200, -300), 260, 450, 0)


def D(pt):
    return P(*local(pt, ANCHOR))


def build() -> dict:
    st = Story()

    st.step("yorkist-line", "Richard draws up on the ridge", "Morning, 22 August 1485", """
        King Richard's army has come out from its camp and taken ground on a low ridge, with a soft,
        reedy marsh lying in front of it to the west. On his right (north) stands the Duke of Norfolk
        with spearmen, about 1,200 archers and the cannon. Richard holds the centre with some 3,000
        foot and a mounted household. On his left (south) is the Earl of Northumberland with about
        4,000 men, many of them mounted. The position here follows the recent survey of the field; the
        older siting on Ambion Hill lies to the north-east.""")
    st.put("y-archers", at=P(640, 500), facing=270, width=500, depth=20, state="ready")
    st.put("y-guns", at=P(620, 700), facing=270, width=80, depth=20)
    st.put("y-norfolk", at=P(720, 500), facing=270, width=500, depth=40)
    st.put("y-centre", at=P(720, 0), facing=270, width=500, depth=50)
    st.put("y-household", at=P(800, 0), facing=270, width=140, depth=40)
    st.put("y-northumberland", at=P(720, -570), facing=270, width=600, depth=50)
    st.pin("y-richard", "y-household")

    st.step("henry-arrives", "Henry's army comes up the Roman road", "The approach",
            """
        Henry Tudor's force marches in from the west along the line of the old Fenn Lanes, having
        come from the Merevale area. It is a mixed body: exiles and mercenaries who landed in Wales
        on 7 August, recruits from Wales and the border counties, and deserters from Richard's army;
        the historian John Mackie puts its French core at 1,800 men under Philibert de Chandee.
        Henry has no battle experience, so he gives command to the Earl of Oxford and stays with his
        bodyguard. Between the two armies lies the marsh. The Stanley brothers hold their men aloof
        from both; older accounts place them on and around Dadlington Hill, and their spot on this
        map is a guess.""")
    st.put("t-main", at=P(-1500, 20), facing=90, width=420, depth=50, frame=False, conjectural=True)
    st.put("t-french", at=P(-1500, 330), facing=90, width=200, depth=40, frame=False, conjectural=True)
    st.put("t-horse-n", at=P(-1500, 650), facing=90, width=140, depth=30, frame=False, conjectural=True)
    st.put("t-horse-s", at=P(-1500, -420), facing=90, width=140, depth=30, frame=False, conjectural=True)
    st.put("t-reserve", at=P(-1750, 0), facing=90, width=100, depth=30, frame=False, conjectural=True)
    st.put("t-henry-guard", at=P(-1900, 0), facing=90, width=80, depth=30, frame=False, conjectural=True)
    st.pin("t-henry", "t-henry-guard")
    st.put("s-thomas", at=P(900, -1350), facing=270, width=600, depth=50, conjectural=True)
    st.put("s-william", at=P(1100, -1650), facing=270, width=400, depth=40, conjectural=True)
    st.side_move("tudor", "march", [P(-2600, -150), P(-1700, -80)], label="Along the Fenn Lanes")

    st.step("stanley-message", "Messages to the Stanleys", "Before the clash",
            """
        Richard and Henry both court the Stanleys. Richard, holding Lord Strange as a hostage, orders Lord
        Stanley to join the attack or see his son beheaded; the reply is that Stanley has other
        sons. Richard's officers put off the execution because battle is about to begin. Henry's
        messengers get an evasive answer: the Stanleys will come once Henry has arrayed his men. He
        is left to face Richard alone. Oxford keeps the Tudor troops in one large mass, no more
        than about three metres from their banners, with horsemen on both wings.""")
    st.put("t-main", at=P(-1050, 20), move="advance", frame=True)
    st.put("t-french", at=P(-1050, 330), move="advance")
    st.put("t-horse-n", at=P(-1050, 650), move="advance")
    st.put("t-horse-s", at=P(-1050, -420), move="advance")
    st.put("t-reserve", at=P(-1250, 20), move="advance")
    st.put("t-henry-guard", at=P(-1400, 20), move="advance")
    st.note(P(900, -1000), "Stanleys hold back; Strange held hostage", "event", conjectural=True)

    st.step("skirt-the-marsh", "Oxford edges round the marsh", "The Tudor advance",
            """
        The Tudor mass moves forward but cannot cross the boggy ground directly. It works round the
        edge of the marsh, seeking firmer footing, while Richard's cannon fire on it as it goes.
        Henry, his guard and a small reserve of pikemen stay some way behind the advancing mass.
        The exact shape of the marsh is inferred from field names and the survey, so the route
        drawn here round its northern end is a reconstruction.""")
    st.put("t-main", at=P(-250, 330), move="advance", via=[P(-700, 120)], conjectural=True)
    st.put("t-french", at=P(-250, 660), move="advance")
    st.put("t-horse-n", at=P(-250, 960), move="advance")
    st.put("t-horse-s", at=P(-320, -230), move="advance")
    st.put("t-reserve", at=P(-430, 70), move="advance")
    st.put("t-henry-guard", at=P(-500, 70), move="advance")
    st.fire("y-guns", P(-200, 600), "Cannon fire")

    st.step("norfolk-clash", "Norfolk's battle meets Oxford", "The first clash",
            """
        Once Oxford's men are clear of the marsh, Norfolk's battle and part of Richard's centre
        under Sir Robert Brackenbury come forward. Arrows fly in both directions as the lines close,
        and then the fight becomes hand to hand. Oxford's men prove the steadier: they hold their
        ground and some of Norfolk's men break and run. Norfolk loses one of his senior officers,
        Walter Devereux, in this early fight.""")
    st.put("y-archers", at=P(280, 640), move="advance", state="engaged")
    st.put("y-norfolk", facing_off(st.pl("t-french"), depth=40, gap=4, width=500), move="attack", state="engaged")
    st.put("t-french", state="engaged")
    st.put("t-main", state="engaged")
    st.put("y-centre", at=P(420, 200), move="advance", state="engaged", width=420)
    st.note(P(-50, 500), "Walter Devereux killed", "death")

    st.step("northumberland-idle", "Northumberland does not move", "The fight turns",
            """
        Richard signals Northumberland to join the fight, but the earl's large force on the left
        stays where it is. Historians such as Horrox and Pugh think he held back for his own
        reasons. Ross doubts the charge of disloyalty: on the narrow ridge of Ambion Hill, where
        older accounts set the battle, the earl could not reach Oxford's men without passing through
        his own side or making a wide flanking move that the drill of the day could hardly manage.
        Richard's own troops are meanwhile losing ground.""")
    st.put("y-northumberland", state="ready")
    st.note(P(720, -700), "Northumberland ignores Richard's signal", "event")
    st.put("y-norfolk", state="wavering")

    st.step("richard-charges", "Richard sees Henry and charges", "Richard's charge",
            """
        Richard spots Henry some way behind the main Tudor force and decides to end the battle by
        killing him. He leads a mounted charge round the edge of the melee and into Henry's group.
        Several accounts speak of 800 to 1,000 knights, though Ross thinks the king had only his
        household men and closest friends with him. He cuts down Henry's standard-bearer, Sir William
        Brandon, and unhorses John Cheyne. By the account of the French mercenaries around him,
        Henry dismounts and hides among them, and he makes no attempt to fight.""")
    st.put("y-household", at=P(-390, 70), move="charge", via=[P(500, 40), P(250, 180), P(50, 120)],
           state="engaged", width=140)
    st.put("t-reserve", state="engaged")
    st.put("t-henry-guard", state="engaged")
    st.note(P(-560, 240), "Brandon killed; Cheyne unhorsed", "death")

    st.step("pikes-and-stanley", "Pikemen hold; William Stanley arrives", "Richard's charge",
            """
        Oxford had left a small reserve of pikemen with Henry. They slow the charge and win him
        precious time while his guard closes round him. Seeing Richard cut off from his army, Sir
        William Stanley at last commits his men and rides to Henry's aid. With Stanley's men on the
        field the king's party is outnumbered, surrounded and slowly pressed back from Henry
        towards the edge of the marsh.""")
    st.put("s-william", at=P(-200, -40), move="charge", via=[P(500, -1050), P(-250, -700)], state="engaged",
           facing=0, width=200, conjectural=True)
    st.put("y-household", at=P(-150, 60), move="retreat", state="wavering")

    st.step("richard-killed", "Richard dies at the marsh edge", "The king's death",
            """
        Richard's horse is trapped in the soft ground. He fights on foot and, reputedly, refuses to
        flee. His banner-bearer Sir Percival Thirlwall keeps the standard raised until he is killed,
        and Sir Richard Ratcliffe also dies. Polydore Vergil says the king was struck down fighting in
        the thickest press. Jean Molinet credits a Welshman with a halberd; the skeleton found in
        Leicester carries eleven wounds, nine to the head. A boar badge found in the survey may mark
        the place.""")
    st.put("y-household", at=P(40, 60), move="retreat", state="destroyed", facing=270)
    st.put("s-william", at=P(-10, 50), state="engaged", facing=90)
    st.note(P(80, 20), "Richard III killed", "death")

    st.step("rout", "The Yorkist army dissolves", "After Richard's death",
            """
        As news of the king's death spreads, Richard's forces fall apart. Northumberland and his men
        ride off to the north. Norfolk is dead; the Ballad of Lady Bessy says Sir John Savage killed
        him in single combat. Polydore Vergil counts about 100 Tudor dead against 1,000 of Richard's,
        a ratio the historian Chrimes thinks exaggerated. Stanley losses are not recorded.""")
    st.put("y-norfolk", at=P(900, 650), move="rout", state="routed", facing=90)
    st.put("y-archers", at=P(1000, 1000), move="rout", state="routed", facing=90)
    st.put("y-centre", at=P(1100, 150), move="rout", state="routed", facing=90)
    st.put("y-northumberland", at=P(1450, 1100), move="rout", state="routed", facing=0)
    st.put("y-guns", state="routed")
    st.put("s-thomas", at=P(500, -700), move="advance", facing=270)
    st.put("t-main", state="ready")
    st.put("t-french", state="ready")

    st.step("crown-hill", "Henry is proclaimed king", "After the battle",
            """
        Henry is proclaimed king at the top of Crown Hill, near the village of Stoke Golding.
        Richard's circlet is said to have been brought to him there, and Vergil says Lord Stanley
        found it; the tale that it lay in a hawthorn bush appears in no contemporary source, and
        historians such as Chrimes and Anglo reject it. The dead are carried to St James's church at
        Dadlington. Richard's naked body is taken on horseback to Leicester and displayed, then
        buried at Greyfriars; it was rediscovered under a car park in 2012.""")
    st.put("t-henry-guard", at=P(2300, -1000), move="march", state="ready", frame=True,
           via=[P(-150, 120), P(250, 200), P(1000, -150)])
    st.put("s-thomas", at=P(2200, -900), move="march", facing=180)
    st.note(D(STOKE), "Crown Hill, Stoke Golding", "event")

    return st.doc(
        slug="battle-of-bosworth-field", kind="battle",
        schema=2,
        entity={"name": "Battle of Bosworth Field", "wikidata": "Q222013"},
        title="Battle of Bosworth Field",
        date_label="22 August 1485", year=1485,
        intro="""On 22 August 1485 Richard III, the last Yorkist king, faced Henry Tudor in Leicestershire in
            the last significant battle of the Wars of the Roses. Henry had landed in Wales on 7 August with exiles and
            French mercenaries, gathered Welsh and border recruits, and marched east. Richard met him with a
            larger army, but the Stanleys held their men apart and Northumberland's large force never joined
            the fight.
            This story follows the site found by the Battlefields Trust survey near Fenn Lane Farm, which
            replaced the older Ambion Hill siting. It follows Richard's ridge line, Oxford's advance round the
            marsh, the king's desperate charge at Henry and the decision of William Stanley.""",
        outcome="Tudor victory: Richard III killed, Yorkist rule ended and Henry Tudor became king.",
        uncertainty="""The location of the battle was long disputed and the core site found by the 2005-2009
            survey is still an interpretation. Every formation, the marsh, the ridge line and the road line
            on this map are reconstructed, and the phase-by-phase account comes from historians who set the
            fight at Ambion Hill; the sources give no times of day for the phases. Troop numbers vary
            widely between sources, and Yorkist losses are known only from Vergil's figure of 1,000. The
            Stanleys' exact position, Northumberland's motives, the number in Richard's charge and who
            struck the fatal blow are all debated.""",
        sources=[{"title": "Battle of Bosworth Field - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Battle_of_Bosworth_Field", "kind": "web"}],
        sides=[
            {"id": "york", "name": "House of York", "color": "#be123c",
             "polity": {"name": "House of York"},
             "commanders": [{"name": "Richard III", "wikidata": "Q133028", "role": "King of England"},
                            {"name": "John Howard, Duke of Norfolk", "wikidata": "Q953120", "role": "right wing"},
                            {"name": "Henry Percy, Earl of Northumberland", "wikidata": "Q2705658", "role": "left wing"}],
             "strength": "7,500-12,000", "losses": "unknown (Vergil: 1,000); Richard III and Norfolk killed"},
            {"id": "tudor", "name": "Henry Tudor's army", "color": "#15803d",
             "polity": {"name": "House of Lancaster"},
             "commanders": [{"name": "Henry Tudor", "wikidata": "Q675493", "role": "claimant"},
                            {"name": "John de Vere, Earl of Oxford", "wikidata": "Q1332495", "role": "field commander"},
                            {"name": "Rhys ap Thomas", "wikidata": "Q7321859", "role": "Welsh captain"}],
             "strength": "5,000-8,000, including c. 1,800 French (Mackie)", "losses": "c. 100 (Vergil)"},
            {"id": "stanley", "name": "The Stanleys", "color": "#b45309",
             "polity": {"name": "House of Stanley"},
             "commanders": [{"name": "Thomas, Lord Stanley", "wikidata": "Q335295", "role": "held back"},
                            {"name": "Sir William Stanley", "wikidata": "Q2580640", "role": "joined Henry"}],
             "strength": "4,000-6,000", "losses": "unknown"},
        ],
        units=[
            {"id": "y-archers", "side": "york", "kind": "archers", "label": "Norfolk's archers", "strength": "c. 1,200", "strength_n": 1200},
            {"id": "y-guns", "side": "york", "kind": "artillery", "label": "Yorkist cannon"},
            {"id": "y-norfolk", "side": "york", "kind": "infantry", "label": "Norfolk's spearmen"},
            {"id": "y-centre", "side": "york", "kind": "infantry", "label": "Richard's battle", "strength": "c. 3,000", "strength_n": 3000},
            {"id": "y-household", "side": "york", "kind": "heavy_cavalry", "label": "Richard's household"},
            {"id": "y-richard", "side": "york", "kind": "commander", "label": "Richard III"},
            {"id": "y-northumberland", "side": "york", "kind": "infantry", "label": "Northumberland", "strength": "c. 4,000", "strength_n": 4000},
            {"id": "t-main", "side": "tudor", "kind": "infantry", "label": "Oxford's mass"},
            {"id": "t-french", "side": "tudor", "kind": "pikemen", "label": "French mercenaries", "strength": "c. 1,800", "strength_n": 1800},
            {"id": "t-horse-n", "side": "tudor", "kind": "cavalry", "label": "Tudor horse (north)"},
            {"id": "t-horse-s", "side": "tudor", "kind": "cavalry", "label": "Tudor horse (south)"},
            {"id": "t-reserve", "side": "tudor", "kind": "pikemen", "label": "Pike reserve"},
            {"id": "t-henry-guard", "side": "tudor", "kind": "infantry", "label": "Henry's bodyguard"},
            {"id": "t-henry", "side": "tudor", "kind": "commander", "label": "Henry Tudor"},
            {"id": "s-thomas", "side": "stanley", "kind": "infantry", "label": "Lord Stanley's men"},
            {"id": "s-william", "side": "stanley", "kind": "heavy_cavalry", "label": "Sir William Stanley"},
        ],
        terrain=[
            {"id": "road", "kind": "road", "label": "Fenn Lanes (Roman road)", "line": ROAD, "conjectural": True},
            {"id": "ridge", "kind": "ridge", "label": "Yorkist ridge", "line": RIDGE, "conjectural": True},
            {"id": "marsh", "kind": "marsh", "label": "Marsh (postulated)", "area": MARSH, "conjectural": True},
            {"id": "farm", "kind": "farm", "label": "Fenn Lane Farm", "at": list(ANCHOR)},
            {"id": "dadlington", "kind": "village", "label": "Dadlington", "at": list(DADLINGTON)},
            {"id": "stoke", "kind": "village", "label": "Stoke Golding", "at": list(STOKE)},
            {"id": "ambion", "kind": "hill", "label": "Ambion Hill (older siting)", "area": ellipse(AMBION, 350, 250, 0)},
        ],
    )
