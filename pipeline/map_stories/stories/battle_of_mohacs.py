"""Battle of Mohács, 29 August 1526 — map story builder.

Anchors: P625 of the battle (18.64722, 45.94139) for the Hungarian line; Sátorhely, Nagynyárád, Majs and Mohács
from `places`; Csele-patak and Borza from OSM stream geometry. The Danube is left to the base map.
Orientation (reconstruction, conjectural): Hungarians face SSW (200 deg) with the Danube behind them to the east;
the Ottomans, arriving from the south after crossing the Drava, face NNE (20 deg). Hungarian first line: heavy
cavalry on both wings, mercenary infantry and guns in the centre; second line: levy infantry and reserve cavalry.
Ottoman: irregulars in front, Janissaries and guns behind, cavalry on both wings, Sultan in the rear.
King Louis drowned in the Csele stream marsh to the north (a flight of many kilometres).

SUPPORT:
approach: Battle of Mohács > Preparation for Mohács; Battle of Mohács > Background; Pargalı Ibrahim Pasha > Victory at Mohács and the Anatolian Revolts
council: Battle of Mohács > Preparation for Mohács
deployment: Battle of Mohács > Battle; Battle of Mohács > Preparation for Mohács
ottoman-line: Battle of Mohács > Battle
charge: Battle of Mohács > Battle
crescent: Battle of Mohács > Battle
counter: Battle of Mohács > Battle
collapse: Battle of Mohács > Battle; Pál Tomori > Life; George Zápolya > Background
flight: Battle of Mohács > Battle; Louis II of Hungary > War with the Ottomans; Louis II of Hungary > Legacy
aftermath: Battle of Mohács > Battle; Battle of Mohács > Aftermath: Military operations after the Battle of Mohács; Pargalı Ibrahim Pasha > Victory at Mohács and the Anatolian Revolts
legacy: Battle of Mohács > Aftermath 1526; Battle of Mohács > lead; Louis II of Hungary > Jagiellon bloodline
"""
from pipeline.map_stories.geo import arc, ellipse, rel
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (18.64722, 45.94139)
P = local_frame(ANCHOR)
HF = 200
OF = 20
H0 = P(0, 0)


def h(a, r):
    return rel(H0, HF, ahead=a, right=r)


CSELE = [[18.67996, 46.0403], [18.67915, 46.04105], [18.67782, 46.04456], [18.67203, 46.04603], [18.669, 46.04722], [18.66157, 46.05151], [18.65868, 46.0566], [18.65726, 46.05819], [18.65529, 46.05899], [18.64955, 46.06007], [18.6428, 46.06466], [18.63513, 46.06829], [18.63005, 46.06992], [18.62675, 46.07258], [18.62444, 46.07535]]
BORZA = [[18.55272, 45.998], [18.55262, 45.99555], [18.55147, 45.99265], [18.5515, 45.99018], [18.55183, 45.98878], [18.55245, 45.98796], [18.55206, 45.98606], [18.55311, 45.98219], [18.55365, 45.98134], [18.55454, 45.98075], [18.5556, 45.97883], [18.55589, 45.97542], [18.55471, 45.97173], [18.55554, 45.9703], [18.55661, 45.96451], [18.55836, 45.96009]]


def build() -> dict:
    st = Story()
    far = P(-4500, -7000)
    st.step("approach", "The Ottoman army advances", "Summer 1526",
            """Sultan Suleiman left Constantinople in April 1526 and advanced up the Danube. His army took Pétervárad and Újlak, besieged Eszék, and crossed the Sava and Drava rivers almost unopposed. King Louis waited at Buda while the Hungarian nobles were slow to answer his call for troops, and the Transylvanian and Croatian forces were farther from Buda than the Ottomans were.""")
    st.put("o-army", at=far, facing=20, frame=True, conjectural=True)
    st.note(P(0, 0), "Plain near Mohács, where the armies later met", "label", conjectural=True)
    st.step("council", "The Hungarians choose to fight", "26 August",
            """At a council in the king's camp at Báta on 26 August, the chancellor Stephen Brodarics urged waiting for reinforcements from Austria and Bohemia, but a group of impatient nobles persuaded Louis to give battle at once. The war council picked the plain near Mohács, open but uneven and in places marshy, without waiting for Zápolya's Transylvanians or the Croatian force of Christoph Frankopan. The Hungarian troops were rested, while the Ottomans had just finished a hard march in summer heat.""")
    st.put("o-army", at=P(-3600, -4800), move="march", frame=True, conjectural=True)
    st.put("h-army", at=P(2600, 5800), facing=200, frame=True, conjectural=True)
    st.put("h-army", at=P(-300, 400), move="march", conjectural=True)
    st.step("deployment", "The Hungarian line forms", "29 August",
            """The Hungarians, perhaps 25,000 to 30,000 men, drew up in two lines on the plain by Sátorhely. The first held mercenary infantry and artillery in the centre with heavy cavalry on both wings; the second consisted largely of levy infantry and reserve cavalry. The army had 85 guns, though only some 50 arrived in time. Both sides' firepower was hard to move, so each hoped the other would attack its prepared position. The exact placing of each body is a reconstruction.""")
    st.hide("o-army"); st.hide("h-army")
    st.put("h-left", at=h(0, -750), facing=HF, width=550, depth=60, shape="block", conjectural=True)
    st.put("h-centre", at=h(0, 0), facing=HF, width=800, depth=40, conjectural=True)
    st.put("h-guns", at=h(80, 0), facing=HF, width=600, depth=15, conjectural=True)
    st.put("h-right", at=h(0, 750), facing=HF, width=550, depth=60, conjectural=True)
    st.put("h-levy", at=h(-350, -300), facing=HF, width=900, depth=40, conjectural=True)
    st.put("h-reserve", at=h(-350, 520), facing=HF, width=420, depth=50, conjectural=True)
    st.put("h-tomori", at=h(60, -250), facing=HF, conjectural=True)
    st.put("h-king", at=h(-420, 450), facing=HF, conjectural=True)
    st.step("ottoman-line", "The Ottomans take position", "29 August",
            """The Ottoman force deployed opposite, perhaps 45,000 fighting troops including Janissaries, Timarli cavalry, conscripted Balkan levies and artillery. Suleiman held overall command with his grand vizier Ibrahim Pasha, who commanded the centre. Irregulars formed the front line, the Janissaries and artillery held prepared positions, and cavalry and light infantry stood on both wings. Ottoman strength is disputed: the army is put at perhaps 50,000, while some contemporary and modern historians give 100,000.""")
    st.put("o-levy", at=h(1250, 0), facing=OF, width=1100, depth=30, conjectural=True)
    st.put("o-guns", at=h(1550, 0), facing=OF, width=500, depth=15, conjectural=True)
    st.put("o-janissaries", at=h(1650, 0), facing=OF, width=400, depth=25, conjectural=True)
    st.put("o-cav-west", at=h(1500, 900), facing=OF, width=550, depth=50, conjectural=True)
    st.put("o-cav-east", at=h(1500, -900), facing=OF, width=550, depth=50, conjectural=True)
    st.put("o-ibrahim", at=h(1800, 0), facing=OF, conjectural=True)
    st.put("o-sultan", at=h(2200, 0), facing=OF, conjectural=True)
    st.step("charge", "Tomori's charge", "Early afternoon",
            """Confident in the strength of their heavy cavalry, the Hungarian commanders hoped to break the Ottoman line with a direct assault. In the early afternoon Archbishop Pál Tomori led a charge that at first drove back the Ottoman front line, causing disorder among the irregulars. Some accounts say Hungarian bullets struck the Sultan's cuirass during the charge.""")
    st.put("h-left", at=h(700, -750), move="charge", state="engaged")
    st.put("h-right", at=h(700, 750), move="charge", state="engaged")
    st.put("h-centre", at=h(450, 0), move="advance", state="engaged")
    st.put("h-tomori", at=h(750, -250), move="charge")
    st.put("o-levy", at=h(1450, 0), move="retreat", state="wavering")
    st.step("crescent", "The centre falls back", "Early afternoon",
            """Ibrahim Pasha's centre fell back in a controlled manoeuvre, forming a crescent that exposed the flanks of the advancing Hungarian cavalry. Contemporaries credited the vizier with orchestrating this feigned retreat, which drew the Hungarians into an encirclement. King Louis and the reserves moved forward in support.""")
    st.put("o-janissaries", shape="crescent")
    st.put("o-levy", at=h(1750, 0), move="retreat", state="wavering")
    st.put("h-left", at=h(1000, -700), move="charge")
    st.put("h-right", at=h(1000, 700), move="charge")
    st.put("h-levy", at=h(150, -200), move="advance")
    st.put("h-reserve", at=h(150, 650), move="advance")
    st.put("h-king", at=h(130, 650), move="advance")
    st.step("counter", "The Ottoman counterattack", "Afternoon",
            """With the Hungarians committed, Ottoman cavalry and light infantry counterattacked from both wings while the Janissaries and artillery opened concentrated fire from their prepared positions. The Hungarian army had advanced too far and too fast; it found itself encircled and under concentrated musket and cannon fire.""")
    st.put("o-cav-west", at=h(850, 1000), move="flank", state="engaged")
    st.put("o-cav-east", at=h(850, -1000), move="flank", state="engaged")
    st.put("o-janissaries", state="engaged")
    st.put("o-guns", state="engaged")
    st.put("h-left", state="engaged")
    st.put("h-right", state="engaged")
    st.put("h-levy", state="engaged")
    st.put("h-reserve", state="engaged")
    st.note(h(900, 0), "Hungarians enveloped", "clash", conjectural=True)
    st.step("collapse", "The army collapses", "Within two hours",
            """Within two hours the Hungarian lines collapsed. Over 14,000 Hungarian troops are estimated to have died, among them 4,000 cavalry and 10,000 infantry. Over 1,000 nobles were among the dead, including seven bishops and twenty-eight barons. Tomori was killed in action, and György Zápolya, who had commanded the royal army with him, disappeared on the field and presumably died.""")
    st.put("h-left", state="destroyed")
    st.put("h-right", state="destroyed")
    st.put("h-centre", state="destroyed")
    st.put("h-levy", state="routed")
    st.put("h-tomori", state="killed")
    st.note(h(750, -250), "Tomori killed", "death", conjectural=True)
    st.step("flight", "The king's flight", "During the retreat",
            """King Louis tried to escape from the field. Weighed down by his armour, he drowned in the marshy ground near the Csele stream, and his body was found weeks later buried in the mud. By another account the twenty-year-old king fell backwards off his horse while trying to ride up a steep ravine of the Csele, fell into the stream and, unable to stand up under the weight of his armour, drowned.""")
    for u in ("h-left","h-right","h-centre","h-guns","h-levy","h-reserve","h-tomori","o-levy","o-guns","o-janissaries","o-cav-west","o-cav-east","o-ibrahim"):
        st.hide(u)
    st.put("h-king", at=P(1800, 11500), move="rout", state="killed", conjectural=True)
    st.put("o-sultan", at=h(2200, 0))
    st.note(P(1800, 11700), "King Louis drowns near the Csele", "death", conjectural=True)
    st.step("aftermath", "Suleiman moves on Buda", "Late August to September 1526",
            """Suleiman stayed on the field for some days, during which about 2,000 prisoners were executed. In early September, after burning Mohács, his army set out for Buda, where it arrived on 11 September. Buda surrendered without a fight, but his troops looted and burned both Buda and Pest despite his orders. When the king's body was found, Suleiman is reported to have expressed regret at his death. Ottoman dead are estimated at 1,500 to 2,000, though the Ottoman chronicler Celâlzâde Mustafa put them at only 150.""")
    st.put("o-sultan", at=h(2200, 0))
    st.step("legacy", "The end of an independent Hungary", "1526 to 1541",
            """The royal army was destroyed and much of the aristocracy killed. Louis's marriage had been childless, and his death ended Jagiellonian rule in Hungary and Bohemia. The nobility elected two kings, John Zápolya and Ferdinand of Austria, and the Ottomans only occupied Buda itself in 1541. The kingdom was then divided between the Ottomans, the Habsburgs and an eastern kingdom. In Hungarian memory Mohács remains a national tragedy.""")
    return st.doc(
        slug="battle-of-mohacs", kind="battle",
        entity={"name": "Battle of Mohács", "wikidata": "Q178510"},
        title="Battle of Mohács", date_label="29 August 1526", year=1526,
        intro="""On the afternoon of 29 August 1526, on a waterlogged plain near the village of Mohács on the Danube, the Ottoman army of Sultan Suleiman destroyed the royal army of Hungary. The Hungarians, roughly 25,000 to 30,000 men, had been pushed by impatient nobles to fight at once instead of waiting for reinforcements. Their heavy cavalry charged and at first drove back the Ottoman front line, but the Ottoman centre fell back in a crescent, and the Hungarians found themselves encircled by cavalry and light infantry from both wings and under concentrated musket and cannon fire. King Louis II drowned while fleeing, and much of the Hungarian aristocracy was killed.""",
        outcome="Decisive Ottoman victory; King Louis II was killed and the independent Kingdom of Hungary effectively ended.",
        uncertainty="""Only the main arms of the Hungarian army are known, and available data do not allow a detailed reconstruction of the rest; the position of every unit on both sides, their facings and the line of the Ottoman approach are reconstructions. Ottoman strength is disputed: the army is put at perhaps 50,000, some contemporary and modern historians give 100,000, Suleiman and Ibrahim are said to have left Constantinople with 100,000 men and 300 guns, and about 45,000 fighting troops are said to have faced the Hungarians. The Hungarians numbered 25,000 to 30,000 on the field, with up to 40,000 mobilised. Hungarian dead are put at over 14,000, at 14,000 to 24,000 with 10,000 captured, and at up to 20,000 killed on the field. Ottoman dead are given as 1,500 to 2,000, and as only 150 by the chronicler Celâlzâde Mustafa. One account has Louis drown in the marshy ground near the Csele stream, another has him fall from his horse in a steep ravine of the Csele and drown in the stream; his route and the point where he drowned are reconstructions. He is said to have waited in Buda while the Ottomans besieged the border towns, but also to have left Buda in mid-July. The battle is seen both as the end, for all intents and purposes, of an independent, unified Hungarian kingdom and as a decisive loss after which the long wars that followed truly ended Hungary's full independence.""",
        sources=[{"title": "Battle of Mohács — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Moh%C3%A1cs", "kind": "web"},
                 {"title": "Louis II of Hungary — Wikipedia", "url": "https://en.wikipedia.org/wiki/Louis_II_of_Hungary", "kind": "web"},
                 {"title": "Pargalı Ibrahim Pasha — Wikipedia", "url": "https://en.wikipedia.org/wiki/Pargal%C4%B1_Ibrahim_Pasha", "kind": "web"},
                 {"title": "George Zápolya — Wikipedia", "url": "https://en.wikipedia.org/wiki/George_Z%C3%A1polya", "kind": "web"},
                 {"title": "Kingdom of Hungary (1301–1526) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Kingdom_of_Hungary_(1301%E2%80%931526)", "kind": "web"}],
        sides=[
            {"id": "o", "name": "Ottoman Empire", "color": "#b91c1c", "polity": {"name": "Ottoman Empire", "wikidata": "Q12560"},
             "commanders": [{"name": "Suleiman the Magnificent", "wikidata": "Q8474", "role": "Sultan"},
                            {"name": "Pargalı Ibrahim Pasha", "wikidata": "Q511943", "role": "Grand vizier, commanded the centre"}],
             "strength": "perhaps 45,000 fighting troops; 300 guns marched", "losses": "1,500 to 2,000 killed"},
            {"id": "h", "name": "Kingdom of Hungary", "color": "#1d4ed8", "polity": {"name": "Kingdom of Hungary", "wikidata": "Q16056854"},
             "commanders": [{"name": "Louis II of Hungary and Bohemia", "wikidata": "Q157092", "role": "King"},
                            {"name": "Pál Tomori", "wikidata": "Q925595", "role": "Archbishop, led the charge"},
                            {"name": "György Zápolya", "wikidata": "Q220447", "role": "Noble commander"}],
             "strength": "25,000 to 30,000; 85 guns, about 50 arrived in time", "losses": "over 14,000 killed; 2,000 prisoners executed"},
        ],
        units=[
            {"id": "o-army", "side": "o", "kind": "army", "label": "Ottoman army"},
            {"id": "h-army", "side": "h", "kind": "army", "label": "Hungarian army"},
            {"id": "h-left", "side": "h", "kind": "heavy_cavalry", "label": "Heavy cavalry, left"},
            {"id": "h-centre", "side": "h", "kind": "infantry", "label": "Mercenary infantry"},
            {"id": "h-guns", "side": "h", "kind": "artillery", "label": "Hungarian artillery"},
            {"id": "h-right", "side": "h", "kind": "heavy_cavalry", "label": "Heavy cavalry, right"},
            {"id": "h-levy", "side": "h", "kind": "infantry", "label": "Levy infantry"},
            {"id": "h-reserve", "side": "h", "kind": "cavalry", "label": "Reserve cavalry"},
            {"id": "h-tomori", "side": "h", "kind": "commander", "label": "Pál Tomori"},
            {"id": "h-king", "side": "h", "kind": "commander", "label": "King Louis II"},
            {"id": "o-levy", "side": "o", "kind": "light_infantry", "label": "Balkan levies"},
            {"id": "o-guns", "side": "o", "kind": "artillery", "label": "Ottoman artillery"},
            {"id": "o-janissaries", "side": "o", "kind": "musketeers", "label": "Janissaries"},
            {"id": "o-cav-west", "side": "o", "kind": "cavalry", "label": "Cavalry, left wing"},
            {"id": "o-cav-east", "side": "o", "kind": "cavalry", "label": "Cavalry, right wing"},
            {"id": "o-ibrahim", "side": "o", "kind": "commander", "label": "Ibrahim Pasha"},
            {"id": "o-sultan", "side": "o", "kind": "commander", "label": "Suleiman"},
        ],
        terrain=[
            {"id": "csele", "kind": "stream", "label": "Csele stream", "line": CSELE},
            {"id": "borza", "kind": "stream", "label": "Borza stream", "line": BORZA},
            {"id": "mohacs", "kind": "town", "label": "Mohács", "at": [18.68211, 45.99338]},
            {"id": "satorhely", "kind": "village", "label": "Sátorhely", "at": [18.63178, 45.94147]},
            {"id": "nagynyarad", "kind": "village", "label": "Nagynyárád", "at": [18.57843, 45.94494]},
            {"id": "majs", "kind": "village", "label": "Majs", "at": [18.6003, 45.90873]},
            {"id": "marsh", "kind": "marsh", "label": "Marshy ground", "area": ellipse(P(1800, 11500), 1200, 900), "conjectural": True},
        ],
    )
