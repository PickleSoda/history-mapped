"""Battle of Nicopolis, 25 September 1396 - map story builder.

Anchors: Nikopol town (places, OSM) as origin; Danube lies just north of it (OSM waterway, drawn by the base map).
Orientation (research, Battle section): crusader French rode out "with their backs to Nicopolis" southward, so
they face south (180); the Ottomans descended from the hills to the south and face north (0). The Hungarians,
Hospitallers and Germans stayed with Sigismund nearer the camp. Venetian ships lay on the Danube.
All positions on the field are reconstructed: the sources give no map-grade placements ("a tossing kaleidoscope").
Sources: Wikipedia, Battle of Nicopolis (sections Battle, Siege, Strength of forces, Aftermath).
"""
from pipeline.map_stories.geo import arc, ellipse, offset
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (24.89966, 43.70708)
P = local_frame(ANCHOR)

PLATEAU = [list(p) for p in ellipse(offset(ANCHOR, 0, -3500), 1900, 700, 0, 24)]
SLOPE = [list(p) for p in ellipse(offset(ANCHOR, 0, -2900), 2300, 600, 0, 24)]
CAMP = [list(p) for p in ellipse(offset(ANCHOR, 100, -900), 1700, 450, 0, 24)]
STAKES = [P(-1100, -2450), P(-500, -2420), P(0, -2400), P(500, -2420), P(1100, -2450)]
ROAD = [P(2200, -6500), P(1200, -4500), P(500, -3000), P(150, -1500), P(0, -200)]
FORT = [list(p) for p in ellipse(offset(ANCHOR, 0, 150), 450, 220, 0, 16)]


def build() -> dict:
    st = Story()
    st.step("siege", "The crusaders besiege Nicopolis", "Early-mid September 1396", """
        The crusader army reached Nicopolis, a fortress of two walled towns, one high on the cliff and one below it
        beside the Danube. With no siege engines they could not storm it, so they ringed the town and used the Venetian
        and Hospitaller ships to close the river, meaning to starve the garrison of Doğan Bey. For about two weeks they
        feasted and played games, posted no sentries and believed the sultan would never come. The camp positions here
        are reconstructed from the sources' general description.""")
    st.put("cru-hung", at=P(-600, -700), facing=180, width=800, depth=90, shape="block", state="ready")
    st.put("cru-orders", at=P(400, -650), facing=180, width=500, depth=60, shape="block", state="ready")
    st.put("cru-french", at=P(1300, -750), facing=180, width=900, depth=100, shape="block", state="ready")
    st.put("cru-wall", at=P(-1600, -1100), facing=180, width=700, depth=70, shape="block", state="ready", conjectural=True)
    st.put("cru-fleet", at=P(200, 500), facing=90, width=500, depth=60, shape="block", state="ready")
    st.note(P(0, 350), "Nicopolis: garrison of Doğan Bey", "label")

    st.step("scouting", "Coucy's ambush and word of the Turks", "Mid-late September", """
        Bayezid had marched through Adrianople and the Shipka Pass to Tirnovo, joined on the road by his Serbian vassal
        Stefan Lazarević. Sigismund's 500 horsemen scouting near Tirnovo confirmed the approach. Enguerrand de Coucy took
        500 knights and 500 mounted archers south, sent 200 riders in a feigned retreat and ambushed the Turks who chased
        them, then returned to camp. Boucicaut dismissed the rumours and threatened to cut off the ears of anyone who
        repeated them. The march route drawn here is schematic.""")
    st.put("ott-main", at=P(2500, -7500), facing=330, width=900, depth=120, shape="block", state="ready", frame=False)
    st.put("ott-serbs", at=P(3800, -7200), facing=330, width=300, depth=50, shape="block", state="ready", frame=False)
    st.put("cru-coucy", at=P(500, -1900), facing=180, width=250, depth=40, shape="block", state="ready")
    st.put("cru-coucy", at=P(250, -3000), move="advance", conjectural=True)
    st.put("ott-main", at=P(1500, -5200), move="march", conjectural=True)
    st.put("ott-serbs", at=P(2300, -5100), move="march", conjectural=True)

    st.step("council", "The council of 24 September", "24 September", """
        Sigismund and Mircea of Wallachia proposed that Wallachian foot, who knew the Turks, should meet the Turkish
        vanguard of poorly armed militia, after which the French would charge and the Hungarians and allies would follow
        to keep the sipahis from the flanks. The Count of Eu declared that following peasants was a dishonour and
        claimed the front as Constable; Boucicaut backed him and Nevers gave way. Word came within hours that Bayezid was
        about six hours off. The prisoners taken at Rachowa were massacred that night.""")
    st.put("cru-coucy", at=P(500, -1300), facing=180, move="retreat")
    st.put("ott-main", at=P(900, -4200), move="march", conjectural=True)
    st.put("ott-serbs", at=P(1700, -4300), move="march", conjectural=True)
    st.note(P(0, -1000), "Eu: 'to take up the rear is to dishonor us'", "event")

    st.step("dawn", "Dawn on 25 September", "Dawn, 25 September", """
        As the armies formed under their banners, Sigismund sent his Grand Marshal to Nevers asking for a two-hour delay
        until his scouts had returned with the enemy's numbers. Coucy and Jean de Vienne agreed, but Eu said the king only
        wanted the glory, and the council turned into a bitter quarrel between old and young knights. Eu settled it by
        deciding to advance. Eu took the French vanguard, Nevers and Coucy the main body, and the Hungarians, Hospitallers
        and Germans stayed with Sigismund. The Turks were coming down from the hills to the south.""")
    st.put("cru-french", at=P(300, -1350), facing=180, width=1000, depth=100, state="ready", move="advance")
    st.put("cru-fr-main", at=P(300, -1000), facing=180, width=900, depth=100, shape="block", state="ready")
    st.put("cru-archers", at=P(-500, -1250), facing=180, width=500, depth=50, shape="block", state="ready", conjectural=True)
    st.put("cru-hung", at=P(-900, -900), width=900, depth=90)
    st.put("cru-orders", at=P(-100, -850), width=500, depth=60)
    st.put("cru-wall", at=P(1500, -1100), facing=180, width=700, depth=70, conjectural=True, move="advance")
    st.put("cru-coucy", state="ready")
    st.hide("cru-coucy")
    st.put("ott-akinji", at=P(0, -3000), facing=0, width=1800, depth=80, shape="block", state="ready", conjectural=True)
    st.put("ott-infantry", at=P(0, -2750), facing=0, width=1500, depth=80, shape="block", state="ready", conjectural=True)
    st.put("ott-main", at=P(0, -3500), facing=0, width=1400, depth=100, state="ready", frame=True, conjectural=True, move="march")
    st.put("ott-sip-w", at=P(-1000, -3800), facing=0, width=500, depth=70, shape="block", state="hidden", conjectural=True)
    st.put("ott-sip-e", at=P(1000, -3800), facing=0, width=500, depth=70, shape="block", state="hidden", conjectural=True)
    st.put("ott-serbs", at=P(2400, -5200), facing=0, width=300, depth=50, state="ready", frame=False, move="march")

    st.step("charge", "The French charge breaks the front line", "Morning, 25 September", """
        The French charge, the knights supported by their mounted archers, struck the untrained conscripts of the Turkish
        front line and swept them away. The charge then ran on into trained infantry, and the knights came under heavy
        archery fire and had to cross rows of sharpened stakes planted to impale the horses. Eyewitness accounts speak
        of horses spitted on stakes and knights dismounting to tear the stakes out. The positions of all bodies here
        are reconstructed, since the chronicles disagree.""")
    st.put("cru-french", at=P(0, -2500), move="charge", state="engaged", width=900)
    st.put("cru-fr-main", at=P(300, -2100), move="advance", state="ready")
    st.put("cru-archers", at=P(-500, -2250), move="advance", conjectural=True)
    st.put("ott-akinji", at=P(0, -2900), state="wavering", facing=0)
    st.put("ott-infantry", at=P(0, -2700), state="engaged")
    st.note(P(0, -2400), "Stakes against the horses", "clash")

    st.step("stakes", "Rout of the Turkish infantry", "Late morning", """
        The Turkish infantry, who had resisted at the stakes, finally broke and fled to the shelter of the sipahis. Coucy
        and Vienne urged the French to halt, re-form and give the Hungarians time to come up in support. The younger
        knights, who knew nothing of the Turkish numbers, thought they had beaten Bayezid's whole army and insisted on a
        pursuit. They were overruled and the advance was made up the slope.""")
    st.put("ott-akinji", state="routed", at=P(-1100, -3300), move="rout")
    st.put("ott-infantry", state="routed", at=P(1000, -3200), move="rout")
    st.put("cru-french", at=P(0, -2800), state="engaged")
    st.note(P(-1500, -2200), "Coucy and Vienne urge a halt", "event")

    st.step("uphill", "Up the slope to the plateau", "Midday", """
        The French pressed up the hill, but by now more than half were on foot, unhorsed by the stakes or dismounted to pull
        them up. Heavy in armour and tired, they struggled on to the plateau at the top, expecting fleeing Turks. They found
        instead the fresh sipahis that Bayezid had held in reserve, set to counterattack with trumpets, kettle drums and the
        Tekbir.""")
    st.put("cru-french", at=P(0, -3300), move="advance", width=800, depth=130, state="engaged")
    st.put("cru-fr-main", at=P(300, -2900), move="advance", state="engaged")
    st.put("cru-archers", at=P(-500, -2800), move="advance", state="engaged")
    st.hide("ott-akinji")
    st.hide("ott-infantry")
    st.put("ott-main", state="ready", at=P(0, -3750), facing=0, width=1400, depth=100)
    st.put("ott-sip-w", state="ready", at=P(-900, -3850))
    st.put("ott-sip-e", state="ready", at=P(900, -3850))

    st.step("sipahis", "The sipahi counterattack", "Early afternoon", """
        The fresh sipahis surged forward and some knights turned and fled down the slope; the rest fought on. Admiral Jean
        de Vienne, bearing the French standard as the eldest knight, was wounded many times and struck down, and Jean de
        Carrouges was among the dead. The Turks closed on Nevers, whose bodyguard threw themselves down to beg for his life.
        The Turks wanted ransoms as much as slaughter, took him prisoner, and the remaining French surrendered.""")
    st.put("ott-main", at=P(0, -3500), move="attack", state="engaged")
    st.put("cru-french", state="destroyed", at=P(0, -3350))
    st.put("cru-fr-main", at=P(100, -3150), state="wavering")
    st.put("cru-archers", at=P(-500, -2900), state="routed")
    st.put("ott-sip-w", at=P(-600, -3300), move="flank", state="engaged")
    st.put("ott-sip-e", at=P(600, -3300), move="flank", state="engaged")
    st.note(P(0, -3300), "Vienne killed; Nevers captured", "death")

    st.step("envelop", "Sipahis sweep the flanks", "Afternoon", """
        As the French climbed, the sipahis swept down both flanks in an envelopment. The accounts are confused, with
        Hungarians and others fighting in disorder on the plain and a stampede of riderless horses that may have broken
        loose. The sight convinced the Transylvanians and Wallachians that the day was lost, and they quit the field.
        Sigismund, the Master of Rhodes and the Germans fought on to hold off the encirclement, at terrible cost on both
        sides.""")
    st.put("ott-sip-w", at=P(-1500, -1700), move="flank", facing=200, state="engaged")
    st.put("ott-sip-e", at=P(1500, -1700), move="flank", facing=160, state="engaged")
    st.put("cru-fr-main", state="captured", by="ott", at=P(100, -3200))
    st.put("cru-wall", at=P(2800, -1100), state="routed", move="retreat", facing=90, conjectural=True)
    st.put("cru-hung", at=P(-700, -1400), facing=180, state="engaged", move="advance")
    st.put("cru-orders", at=P(100, -1350), facing=180, state="engaged", move="advance")
    st.put("ott-main", at=P(0, -3000), move="attack", facing=0)

    st.step("serbs", "Stefan Lazarević's Serbs decide it", "Afternoon", """
        Stefan Lazarević arrived with 1,500 Serbian heavy cavalry, a reinforcement that proved critical, and Sigismund's
        force was overwhelmed. Bayezid and Stefan recognised Nicholas II Garai, Stefan's brother-in-law, fighting among
        the Hungarians, and a deal was made, after which Sigismund's army surrendered. The crusaders had been beaten in
        detail: first the French, then the allies. The Serbs' approach path is reconstructed.""")
    st.put("ott-serbs", at=P(1700, -2200), move="charge", facing=300, state="engaged", frame=True, conjectural=True)
    st.put("cru-hung", at=P(-500, -1200), state="wavering", move="retreat", facing=180)
    st.put("cru-orders", at=P(500, -1200), state="wavering")
    st.put("ott-sip-w", at=P(-1400, -1250), move="flank", facing=130)
    st.put("ott-sip-e", at=P(1300, -1300), move="flank", facing=250)
    st.note(P(-600, -1100), "Hungarians and Germans overwhelmed", "clash")

    st.step("flight", "Sigismund escapes by the river", "Late afternoon", """
        Count Hermann of Cilli led the force that covered the king's escape. Sigismund and the Master of the Hospitallers
        took a fisherman's boat to the Venetian ships on the Danube. Many other fugitives tried to swim to the boats, and
        some boats sank under the load; later arrivals were pushed away. Many who tried to swim the whole river drowned.
        The Wallachians who had left earlier stripped the land of forage, so those who crossed and tried to walk home
        often starved.""")
    st.put("cru-sig", at=P(-100, -700), facing=0, state="ready")
    st.put("cru-sig", at=P(200, 400), move="retreat")
    st.put("cru-hung", at=P(-300, -500), state="destroyed", move="retreat")
    st.put("cru-orders", at=P(100, -500), state="destroyed", move="retreat")
    st.put("cru-fleet", at=P(300, 550))
    st.put("ott-main", at=P(0, -1000), move="pursuit", facing=0, state="ready")
    st.put("ott-sip-w", at=P(-600, -400), move="pursuit", facing=20, state="ready")
    st.put("ott-sip-e", at=P(500, -400), move="pursuit", facing=340, state="ready")
    st.put("ott-serbs", at=P(0, -700), move="pursuit", facing=0, state="ready")
    st.note(P(250, 300), "Sigismund flees in a fisherman's boat", "event")

    st.step("executions", "Captives on 26 September", "26 September 1396", """
        Bayezid toured the field the same day and found the murdered Rachowa prisoners. On the 26th he had his captives
        brought before him. Jacques de Helly identified the great nobles, and Nevers, Coucy, Eu, Bar and Tremoïlle were set
        aside for ransom, together with Boucicaut, and those under twenty were enslaved. The rest, thought to number
        several thousand, were bound in small groups and beheaded or dismembered before the sultan, a killing the sources
        put at 300 to 3,000 that ended only in late afternoon.""")
    st.put("cru-fleet", at=P(500, 700), facing=90, frame=False)
    st.put("cru-sig", at=P(900, 900), frame=False)
    st.put("ott-main", at=P(0, -600), facing=180, state="ready")
    st.put("cru-captives", at=P(0, -250), facing=0, width=500, depth=100, shape="block", state="captured", by="ott", conjectural=True)
    st.note(P(0, -100), "300-3,000 captives executed", "death")

    return st.doc(
        slug="battle-of-nicopolis", kind="battle",
        entity={"name": "Battle of Nicopolis", "wikidata": "Q212220"},
        title="Battle of Nicopolis", date_label="25 September 1396", year=1396, schema=3,
        intro="""In September 1396 a Christian army that had marched down the Danube from Buda to relieve Constantinople
            and drive the Ottomans from the Balkans halted before Nicopolis, a Danube fortress it could not storm. Sultan
            Bayezid I marched fast from Adrianople and arrived while the crusaders feasted without sentries. On 25
            September the French knights, scorning Sigismund of Hungary's plan to let infantry open the battle, charged alone
            up the hill, broke the Turkish front line and ran into the fresh sipahis held in reserve. The Hungarians,
            Hospitallers and Germans were then enveloped and crushed after the Serbs under Stefan Lazarević joined the
            Ottomans. The day ended the last great crusade of the Middle Ages.""",
        outcome="Decisive Ottoman victory; most of the crusader army killed or captured and the siege lifted.",
        uncertainty="""The sources contradict each other, and the historian Tuchman calls the surviving accounts a tossing
            kaleidoscope. All unit positions on the field, the line of stakes, the plateau, the flank sweeps and the route of
            the Serbs and Bayezid are reconstructed and marked conjectural. Troop numbers vary wildly: 15,000-20,000 on each
            side is the usual estimate, while chroniclers give up to 130,000 and 60,000. The English contingent is probably
            a myth. Execution figures range from 300 to 3,000.""",
        sources=[{"title": "Battle of Nicopolis - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Nicopolis", "kind": "web"}],
        sides=[
            {"id": "cru", "name": "Crusaders", "color": "#b91c1c",
             "polity": {"name": "Kingdom of Hungary", "wikidata": "Q16056854"},
             "commanders": [
                 {"name": "Sigismund of Hungary", "wikidata": "Q57124", "role": "King and nominal leader"},
                 {"name": "John of Nevers", "wikidata": "Q298901", "role": "French commander"},
                 {"name": "Philip of Artois, Count of Eu", "wikidata": "Q2007294", "role": "Constable of France"},
                 {"name": "Enguerrand de Coucy", "wikidata": "Q1342999", "role": "French commander"},
                 {"name": "Mircea the Elder", "wikidata": "Q322043", "role": "Prince of Wallachia"}],
             "strength": "c. 17,000-20,000", "losses": "Most killed or captured; 300-3,000 executed"},
            {"id": "ott", "name": "Ottomans and Serbs", "color": "#15803d",
             "polity": {"name": "Ottoman Empire", "wikidata": "Q12560"},
             "commanders": [
                 {"name": "Bayezid I", "wikidata": "Q128358", "role": "Sultan"},
                 {"name": "Stefan Lazarevic", "wikidata": "Q336531", "role": "Serbian vassal prince"}],
             "strength": "c. 10,000-20,000", "losses": "Considerable"},
        ],
        units=[
            {"id": "cru-hung", "side": "cru", "kind": "heavy_cavalry", "label": "Hungarians under Sigismund", "strength": "6,000-12,000 (disputed)"},
            {"id": "cru-orders", "side": "cru", "kind": "heavy_infantry", "label": "Hospitallers and Germans"},
            {"id": "cru-french", "side": "cru", "kind": "heavy_cavalry", "label": "French vanguard (Eu)"},
            {"id": "cru-fr-main", "side": "cru", "kind": "heavy_cavalry", "label": "French main (Nevers, Coucy)"},
            {"id": "cru-archers", "side": "cru", "kind": "archers", "label": "French mounted archers"},
            {"id": "cru-wall", "side": "cru", "kind": "light_infantry", "label": "Wallachians, Transylvanians"},
            {"id": "cru-coucy", "side": "cru", "kind": "cavalry", "label": "Coucy's scouting party", "strength": "500 knights, 500 archers"},
            {"id": "cru-fleet", "side": "cru", "kind": "fleet", "label": "Venetian and Hospitaller ships"},
            {"id": "cru-sig", "side": "cru", "kind": "commander", "label": "Sigismund"},
            {"id": "cru-captives", "side": "cru", "kind": "group", "label": "Captives"},
            {"id": "ott-akinji", "side": "ott", "kind": "light_infantry", "label": "Irregular conscripts"},
            {"id": "ott-infantry", "side": "ott", "kind": "archers", "label": "Trained infantry, archers"},
            {"id": "ott-main", "side": "ott", "kind": "heavy_cavalry", "label": "Bayezid's sipahi reserve"},
            {"id": "ott-sip-w", "side": "ott", "kind": "heavy_cavalry", "label": "Sipahis, west flank"},
            {"id": "ott-sip-e", "side": "ott", "kind": "heavy_cavalry", "label": "Sipahis, east flank"},
            {"id": "ott-serbs", "side": "ott", "kind": "heavy_cavalry", "label": "Serbian knights", "strength": "1,500", "strength_n": 1500},
        ],
        terrain=[
            {"id": "town", "kind": "fortification", "label": "Nicopolis", "area": FORT},
            {"id": "camp", "kind": "camp", "label": "Crusader camp", "area": CAMP, "conjectural": True},
            {"id": "slope", "kind": "hill", "label": "Slope south of the town", "area": SLOPE, "conjectural": True},
            {"id": "plateau", "kind": "hill", "label": "Plateau", "area": PLATEAU, "conjectural": True},
            {"id": "stakes", "kind": "wall", "label": "Line of stakes", "line": STAKES, "conjectural": True},
            {"id": "road", "kind": "road", "label": "Road from Tirnovo", "line": ROAD, "conjectural": True},
        ],
    )
