"""Battle of Wagram, 5-6 July 1809 - map story builder.

Anchor: Deutsch-Wagram (places: 16.55685, 48.29599; infobox P625 16.55778, 48.29556). Other villages from `places`
(Aderklaa, Markgrafneusiedl, Grosshofen, Glinzendorf, Raasdorf, Aspern, Essling, Gross-Enzersdorf, Suessenbrunn,
Breitenlee). The Russbach line is OSM waterway data (only its eastern run along the plateau is used).
Orientation: the Austrians stood on the Wagram plateau NORTH of the Russbach, facing south; the French came from the
Danube and Lobau island in the south and faced north. Austrian left (IV Korps) at Markgrafneusiedl in the east, right
(III and VI Korps) swinging in from the west toward Aspern and Breitenlee. Baumersdorf's spot, the 'Grand Battery',
Bernadotte's night position and the Austrian refused flank are placed from the prose only (conjectural).
Sources: Wikipedia, Battle of Wagram (sections on the plans, the crossing, the evening attacks, both days).
"""
from pipeline.map_stories.geo import local
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (16.55685, 48.29599)
P = local_frame(ANCHOR)


def K(e, n):
    """Point in km east / north of Deutsch-Wagram."""
    return P(e * 1000, n * 1000)


RUSSBACH = [[16.55036, 48.30259], [16.55259, 48.29615], [16.57291, 48.28316], [16.58293, 48.28184], [16.60012, 48.27621],
            [16.61099, 48.27626], [16.62096, 48.26573], [16.62652, 48.26836], [16.62895, 48.26773], [16.63243, 48.26404],
            [16.63258, 48.25953], [16.63721, 48.25835], [16.6419, 48.26034], [16.65112, 48.25979], [16.65003, 48.25249],
            [16.65769, 48.25178], [16.66355, 48.24537], [16.67807, 48.25083]]
# the plateau edge, about 350 m north of the stream (hand-drawn)
PLATEAU = [[lon, lat + 0.0032] for lon, lat in RUSSBACH[1:12]]

VILLAGES = {
    "aderklaa": ("Aderklaa", (16.53586, 48.28466), False),
    "markgrafneusiedl": ("Markgrafneusiedl", (16.63333, 48.26667), False),
    "grosshofen": ("Grosshofen", (16.62001, 48.25874), False),
    "glinzendorf": ("Glinzendorf", (16.64055, 48.24647), False),
    "raasdorf": ("Raasdorf", (16.56987, 48.24317), False),
    "aspern": ("Aspern", (16.48475, 48.21819), False),
    "essling": ("Essling", (16.52298, 48.21469), False),
    "gross-enzersdorf": ("Gross-Enzersdorf", (16.55196, 48.20180), False),
    "susenbrunn": ("Süßenbrunn", (16.49496, 48.27779), False),
    "breitenlee": ("Breitenlee", (16.49758, 48.25128), False),
    "deutsch-wagram": ("Deutsch-Wagram", (16.55685, 48.29599), False),
    "baumersdorf": ("Baumersdorf", (16.5729, 48.2832), True),
}


def build() -> dict:
    st = Story()

    # ---------------------------------------------------------------- 1
    st.step("crossing", "Across the Danube under the storm", "Night 4-5 July, to about 10:00",
            """Under cover of a violent thunderstorm, Napoleon's army left Lobau island and crossed the Danube east of it,
            not at Aspern and Essling as in May. Oudinot's II Corps went first, then Masséna, then Davout from about 02:00,
            while the heavy guns on Lobau suppressed the northern bank. Nordmann's Austrian advance guard could only turn
            north, leaving detachments behind; Gross-Enzersdorf burned under about a thousand shells and was stormed.
            By 10:00 the bridgehead was secure, and Archduke Charles's main army stood to the north, on the Wagram plateau.""",
            light="night")
    st.put("fr-guns-lobau", at=K(0, -13.0), facing=0, width=1400, depth=60, shape="line", frame=True)
    st.put("fr-oudinot", at=K(1.9, -11.8), facing=0, width=900, depth=250)
    st.put("fr-massena", at=K(-0.9, -11.3), facing=0, width=900, depth=250)
    st.put("fr-gudin", at=K(3.0, -12.1), facing=0, width=700, depth=250)
    st.put("fr-friant", at=K(4.2, -12.0), facing=0, width=700, depth=250)
    st.put("au-nordmann", at=K(-0.3, -10.0), facing=180, width=700, depth=200, state="engaged")
    st.put("au-vi", at=K(-4.0, -8.8), facing=180, width=900, depth=250)
    # the Austrian main body, far north on the plateau (off the frame)
    st.put("au-i", at=K(-0.2, 0.7), facing=180, width=1500, depth=200, frame=False)
    st.put("au-ii", at=K(2.3, -1.0), facing=180, width=1500, depth=200, frame=False)
    st.put("au-iv", at=K(5.2, -2.8), facing=180, width=1500, depth=200, frame=False)
    st.put("au-res", at=K(-2.6, 0.6), facing=180, width=1200, depth=250, frame=False)
    st.put("au-iii", at=K(-6.4, 0.3), facing=180, width=1000, depth=200, frame=False)
    st.put("au-charles", at=K(0.6, 1.4), frame=False)
    st.note(K(-0.3, -10.9), "Gross-Enzersdorf shelled and stormed", "event")

    # ---------------------------------------------------------------- 2
    st.step("marchfeld", "Onto the Marchfeld", "5 July, 10:00 to evening",
            """With the bridgehead secure, the French advanced in battalion columns: Masséna on the left, Oudinot in the
            centre, Davout on the right, each corps with its cavalry on the flanks. Charles had no wish to fight on the flat
            Marchfeld, where French cavalry counted for most, and told Nordmann and Klenau to withdraw. Nordmann's compact
            infantry masses suffered badly from French guns on the way back, and a cavalry sortie by Liechtenstein came to
            nothing. By evening Napoleon had deployed his army and faced the Austrians on the plateau across the
            Russbach.""",
            light="day")
    for uid, e, n in (("fr-oudinot", 1.2, -6.3), ("fr-massena", -2.8, -6.6), ("fr-gudin", 4.4, -5.2), ("fr-friant", 5.6, -5.6)):
        st.put(uid, at=K(e, n), move="advance")
    st.put("fr-grouchy", at=K(7.4, -6.0), facing=0, width=800, depth=100, move=None, frame=True)
    st.put("fr-nansouty", at=K(2.6, -7.8), facing=0, width=900, depth=100)
    st.put("au-nordmann", at=K(3.8, -3.6), move="retreat", state="wavering")
    st.put("au-vi", at=K(-6.3, -3.8), move="retreat")
    for uid in ("au-i", "au-ii", "au-iv", "au-res", "au-iii", "au-charles"):
        st.put(uid, frame=True)
    st.put("fr-napoleon", at=K(0.8, -6.8), frame=True)

    # ---------------------------------------------------------------- 3
    st.step("evening", "The evening assaults", "5 July, about 19:00 to 23:00",
            """Napoleon wanted the Austrian centre broken before Charles could slip away or reinforce it, and ordered an
            immediate attack. Oudinot crossed the Russbach and ran into Hohenzollern's II Korps at Baumersdorf, where
            Hardegg's brigade held the burning village, backed by the Korps' 68 guns; the 10th Light broke under artillery
            and musket fire and a cavalry charge Hohenzollern led in person. MacDonald and
            Dupas pushed into the gap between I and II Korps, but smoke hid friend from foe and Saxon troops, in white
            coats, were fired on by the French; Charles came in person to restore order, and a counterattack drove the French
            back across the Russbach. Bernadotte's Saxons entered Deutsch-Wagram around 21:00 and were stopped at the
            church; in the smoke Saxons fired on Saxons, and they broke and fell back. Davout's late attack on
            Markgrafneusiedl was called off at 22:00, and the fighting faded out towards 23:00.""",
            light="dusk")
    st.put("fr-oudinot", at=K(1.3, -2.2), facing=0, width=1100, depth=250, move="attack", state="engaged")
    st.put("au-ii", state="engaged")
    st.put("fr-macdonald", at=K(0.2, -4.6), facing=0, width=900, depth=250, frame=True)
    st.put("fr-macdonald", at=K(0.6, -1.6), move="attack", state="engaged")
    st.put("au-i", state="engaged")
    st.put("fr-bernadotte", at=K(-1.7, -4.8), facing=0, width=800, depth=250, frame=True)
    st.put("fr-bernadotte", at=K(-1.0, -1.0), move="attack", state="engaged")
    st.put("fr-gudin", at=K(4.8, -4.8), move=None)
    st.put("fr-friant", at=K(5.9, -5.3), move=None)
    st.put("au-charles", at=K(1.0, -1.1), move="march")
    st.note(K(1.3, -1.45), "Baumersdorf in flames", "clash")
    st.note(K(-0.3, -0.5), "Saxons stopped at the church", "clash")

    # ---------------------------------------------------------------- 4
    st.step("night", "The night: Aderklaa given up", "Night 5-6 July",
            """The French attacks failed with heavy losses, and both armies spent an extremely cold night close together.
            Bernadotte judged his battered Saxons, now about 6,000 infantry, too exposed and without permission pulled back
            almost a kilometre from Aderklaa, leaving the French left uncovered. Bellegarde's I Korps found the village
            empty after 03:00 and occupied it. Charles ordered a double envelopment: Rosenberg on his left was to attack
            Davout, with Archduke John expected from Pressburg in support, while Klenau and Kollowrat, whose orders reached
            them two hours late, marched to fall on the French left.""",
            light="night")
    st.put("fr-oudinot", at=K(1.0, -5.0), move="retreat", state="wavering")
    st.put("fr-macdonald", at=K(0.3, -4.5), move="retreat", state="wavering")
    st.put("au-ii", state="ready")
    st.put("au-i", at=K(-1.4, -0.9), move="advance", state="ready")
    st.put("fr-bernadotte", at=K(-0.9, -2.0), move="retreat", state="wavering", strength_n=6000, conjectural=True)
    st.put("au-res", at=K(-3.0, -0.6), move="advance")
    st.put("fr-napoleon", at=K(0.9, -5.9), move="march")
    st.note(K(-1.6, -1.25), "Aderklaa taken by Bellegarde", "event")

    # ---------------------------------------------------------------- 5
    st.step("rosenberg", "Rosenberg strikes at Davout", "6 July, 04:00 to 06:00",
            """Towards 04:00 Rosenberg's IV Korps set out from Markgrafneusiedl in three columns, toward Grosshofen, toward
            Glinzendorf and, with the cavalry, round the French flank, with Radetzky's advance guard leading. His men moved
            in some disorder and with much noise, but Davout did not know they were coming, and the attack about 05:00
            took the French by surprise. Davout's III
            Corps held, with Puthod, Gudin and Friant in the villages and the cavalry on the right. Hearing the guns,
            Napoleon thought Archduke John had arrived and sent Nansouty and the Guard that way. Charles, seeing no support
            on either side, called Rosenberg back; by 06:00 he was home again at a cost of no fewer than 1,100
            casualties.""",
            light="dawn")
    st.put("au-iv", at=K(5.3, -4.2), facing=165, width=1700, depth=250, move="attack", state="engaged", strength_n=18140)
    st.put("au-nordmann", at=K(4.2, -3.5), facing=180, width=600, depth=200, state="ready", move=None)
    st.put("fr-gudin", at=K(4.7, -4.9), facing=0, width=900, depth=250, state="engaged")
    st.put("fr-friant", at=K(6.0, -5.2), facing=0, width=900, depth=250, state="engaged")
    st.put("fr-grouchy", at=K(7.4, -5.6), facing=330, width=800, depth=100, move="advance", state="engaged")
    st.put("fr-nansouty", at=K(4.8, -6.5), move="advance")
    st.put("fr-napoleon", at=K(4.6, -6.4), move="march")
    st.note(K(5.0, -4.5), "Radetzky pushes into Grosshofen", "clash")

    # ---------------------------------------------------------------- 6
    st.step("aderklaa", "The fight for Aderklaa", "6 July, 04:00 to about 09:00",
            """On the western side Bernadotte's Saxon guns opened on Aderklaa and lost 15 pieces to the Austrian batteries at
            Deutsch-Wagram. Masséna, injured in a fall from his horse days before and leading from a white phaeton, brought
            two divisions to the spot about 07:30, and Napoleon ordered the village retaken. Carra Saint-Cyr's men, with the
            Hessian Guard, did take it, but could not go on beyond it. Bellegarde, bound by orders to wait for III Korps,
            did not exploit the moment; Charles then led a counterattack of grenadiers and Erbach's regiment that drove
            Carra Saint-Cyr's men out of the village and into the retreat of the routed Saxons.""",
            light="day")
    st.put("au-i", at=K(-1.3, -0.8), facing=180, width=1400, depth=200, state="engaged", move=None)
    st.put("fr-massena", at=K(-1.6, -2.2), facing=0, width=1000, depth=250, move="attack", state="engaged")
    st.put("fr-bernadotte", at=K(-0.4, -2.3), facing=0, width=800, depth=250, state="engaged")
    st.put("au-res", at=K(-2.9, -0.6), state="engaged")
    st.put("au-charles", at=K(-0.7, -0.7), move="march")
    st.put("fr-napoleon", at=K(-1.0, -3.0), move="march")
    st.put("au-iv", at=K(5.5, -3.1), facing=180, state="ready", move="retreat")
    st.put("fr-gudin", state="ready")
    st.put("fr-friant", state="ready")
    st.put("fr-grouchy", state="ready", facing=0)
    st.put("fr-nansouty", at=K(3.4, -6.4), move="march")
    st.note(K(-1.56, -1.5), "Aderklaa changes hands", "clash")

    # ---------------------------------------------------------------- 7
    st.step("flank", "Klenau's flank march", "6 July, 07:30 to 10:00",
            """The night march had cost the Austrian right three hours. Klenau's VI Korps, about 14,000 men, drove at last
            on Aspern, where Boudet's lone division of 4,600 held the French rear. Austrian hussars took ten French guns,
            Aspern fell, and Boudet gave up Essling about 10:00 and fell back toward the bridges. A probe at the bridgehead
            was repulsed, and Klenau, part of his force under the fire of the heavy batteries on Lobau, chose caution.
            Kollowrat, slow and cautious, deployed only between Süßenbrunn and Breitenlee and, for lack of orders, did not
            attack the weak French left.""",
            light="day")
    st.put("au-vi", at=K(-4.2, -8.6), facing=150, width=1100, depth=250, move="advance", state="engaged", strength_n=14000)
    st.put("fr-boudet", at=K(-5.2, -8.9), facing=0, width=700, depth=200, strength_n=4600, frame=True)
    st.put("fr-boudet", at=K(-2.1, -10.1), move="retreat", state="wavering")
    st.put("au-iii", at=K(-4.7, -3.8), facing=135, width=1300, depth=250, move="advance", frame=True)
    st.put("fr-massena", state="engaged", move=None)
    st.put("au-i", state="ready")
    st.put("au-res", state="ready")
    st.put("fr-bernadotte", state="ready")
    st.note(K(-5.3, -8.4), "Austrian hussars capture ten guns at Aspern", "capture")

    # ---------------------------------------------------------------- 8
    st.step("davout", "Davout turns the Austrian left", "6 July, 09:30 to about 13:00",
            """Napoleon, having studied Markgrafneusiedl himself, replaced a frontal assault with a flank blow. Gudin and
            Puthod would pin Rosenberg from Grosshofen while Friant and Morand, with Grouchy and Montbrun, bridged the
            Russbach to the east and climbed the gentle slope on the Austrian left. After two hours the French guns,
            firing in a crossfire with II Corps, had beaten the Austrian batteries and fired the village. Rosenberg
            redeployed his reserves, drawn from Nordmann's battered Advance Guard, into a new flank facing east, but by 13:00
            Napoleon saw through his glass that Davout's smoke had moved beyond the village tower.""",
            light="day")
    st.put("au-iv", at=K(5.5, -3.0), facing=180, width=1500, depth=250, state="engaged", move=None)
    st.put("au-nordmann", at=K(6.4, -2.4), facing=90, width=700, depth=200, state="engaged", conjectural=True, move="flank")
    st.put("fr-gudin", at=K(4.9, -4.1), facing=0, width=900, depth=250, move="attack", state="engaged")
    st.put("fr-friant", at=K(7.1, -3.3), facing=300, width=1000, depth=250, move="flank", state="engaged")
    st.put("fr-grouchy", at=K(8.8, -3.7), facing=310, width=900, depth=100, move="flank", state="engaged")
    st.put("fr-napoleon", at=K(4.8, -5.8), move="march")
    st.put("fr-massena", state="engaged")
    st.note(K(5.7, -3.3), "Markgrafneusiedl burning; tower in sight", "event")

    # ---------------------------------------------------------------- 9
    st.step("macdonald", "MacDonald's column", "6 July, about 13:00 to 14:00",
            """With his left steadied by Masséna, who had broken off at Aderklaa and marched south against Klenau, Napoleon
            ordered a general attack. In the centre MacDonald, with about 8,000 men left, formed an unusual mass some 800
            metres long and 550 wide, eight battalions in line in front and the other fifteen in column, to drive at
            Süßenbrunn and split Charles's Grenadiers from III Korps. Austrian guns disabled 15
            of his supporting cannon, and flanking fire raked the column. Nansouty's cuirassiers came too late and the Guard
            cavalry stood still for lack of orders. The attack stalled, but it kept Charles from helping his left.""",
            light="day")
    st.put("fr-macdonald", at=K(-2.3, -1.9), facing=300, width=800, depth=550, move="attack", state="engaged", shape="block",
           strength_n=8000)
    st.put("fr-grandbattery", at=K(-0.9, -2.7), facing=300, width=500, depth=60, shape="line", frame=True, conjectural=True)
    st.put("fr-guardcav", at=K(-2.0, -1.0), facing=300, width=700, depth=150, frame=True)
    st.put("fr-nansouty", at=K(-3.2, -3.0), facing=300, width=900, depth=100, move="charge", state="engaged")
    st.put("au-res", at=K(-3.6, -1.4), facing=120, width=1000, depth=250, state="engaged", move="advance")
    st.put("au-iii", at=K(-4.8, -3.2), facing=100, width=1100, depth=250, state="engaged", move=None)
    st.put("au-i", at=K(-0.5, -0.6), state="ready", move="march")
    st.put("fr-massena", at=K(-2.2, -8.3), facing=210, move="march", state="engaged", conjectural=True)
    st.put("fr-napoleon", at=K(-0.6, -3.4), move="march")
    st.note(K(-4.0, -0.6), "Austrian refused flanks fire into column", "clash")
    st.note(K(-1.3, -1.9), "Guard cavalry stays still", "event")

    # ---------------------------------------------------------------- 10
    st.step("breakthrough", "The plateau falls and Charles orders retreat", "6 July, about 13:00 to 17:00",
            """Charles had already decided on an orderly retreat after about ten hours of combat on the plateau. Marmont's
            fresh XI Corps filled the gap against I Korps. Oudinot, tired of waiting for orders, advanced against
            Hohenzollern about 13:00; with Davout looming on his flank, Hohenzollern fell back to a new line to the north.
            Markgrafneusiedl and the Austrian left were lost. Archduke John, with some 13,000 men, could arrive only towards
            17:00, much too late; after a scouting party of his appeared near Glinzendorf, John learned the battle was over
            and turned back.""",
            light="day")
    st.put("fr-oudinot", at=K(1.9, -0.3), facing=0, width=1200, depth=250, move="attack", state="engaged")
    st.put("au-ii", at=K(2.4, 1.0), facing=180, width=1300, depth=200, move="retreat", state="wavering")
    st.put("fr-marmont", at=K(0.4, -1.1), facing=0, width=900, depth=250, state="engaged", frame=True)
    st.put("au-i", at=K(-0.6, 0.6), move="retreat", state="wavering")
    st.put("fr-gudin", at=K(5.5, -3.0), move="attack")
    st.put("au-iv", at=K(5.0, -1.0), facing=0, move="retreat", state="wavering")
    st.put("fr-friant", at=K(6.4, -2.3), facing=310, move="advance")
    st.put("fr-grouchy", at=K(8.2, -2.0), move="pursuit")
    st.put("au-john", at=K(13.0, -3.0), facing=270, width=700, depth=200, strength_n=13000, frame=False, conjectural=True)
    st.put("fr-massena", at=K(-4.4, -7.4), facing=315, move="attack")
    st.put("au-vi", at=K(-5.8, -5.8), facing=135, move="retreat", state="wavering")
    st.put("fr-macdonald", state="ready")
    st.put("au-res", state="wavering")
    st.put("au-iii", state="wavering")
    st.put("au-nordmann", state="wavering", facing=90)
    st.note(K(0.8, -0.7), "Oudinot advances without orders", "event")

    # ---------------------------------------------------------------- 11
    st.step("retreat", "The Austrian army marches north", "6 July, afternoon, and after",
            """Charles's corps left the field in good order, each on its own road, and the exhausted French followed only
            slowly; by nightfall contact was broken. On the French left Masséna retook Essling and Aspern and pressed
            Klenau back until the loss of his cavalry commanders, Lasalle killed and Marulaz wounded, and fire from the Austrian V
            Korps on the Bisamberg heights made him halt. Napoleon's army had taken the field but not
            destroyed its enemy, and both armies had suffered heavy losses. The French took up the pursuit toward Znaim,
            where the armies fought again and Charles asked for the armistice that effectively ended the war days
            later. On the Austrian side Nordmann was killed, and Charles was
            wounded.""",
            light="dusk")
    for uid, e, n in (("au-i", -0.8, 3.2), ("au-ii", 2.2, 3.4), ("au-iv", 4.5, 2.3), ("au-iii", -4.8, 0.0), ("au-res", -3.2, 1.8)):
        st.put(uid, at=K(e, n), facing=0, move="retreat")
    st.put("au-charles", at=K(0.5, 2.4), move="march")
    st.put("au-vi", at=K(-8.4, -2.4), move="retreat", state="wavering", facing=315)
    st.put("fr-massena", at=K(-7.0, -3.8), facing=315, move="pursuit", state="ready")
    st.put("au-john", at=K(15.5, -3.5), move="retreat", facing=90, frame=False)
    st.put("fr-oudinot", at=K(1.8, 1.2), move="pursuit", state="ready")
    st.put("fr-marmont", at=K(0.1, 0.4), move="pursuit", state="ready")
    st.put("fr-gudin", at=K(5.2, -0.8), move="pursuit")
    st.put("fr-friant", at=K(6.8, -0.3), move="pursuit")
    st.put("fr-grouchy", at=K(8.4, 0.1), move="pursuit")
    st.put("fr-napoleon", at=K(1.6, -1.0), move="march")
    st.note(K(1.0, 5.5), "Retreat toward Znaim", "label")

    sides = [
        {"id": "fr", "name": "French Empire and allies", "color": "#1d4ed8",
         "polity": {"name": "First French Empire", "wikidata": "Q71084"} if False else {"name": "First French Empire"},
         "commanders": [
             {"name": "Napoleon", "wikidata": "Q517", "role": "Emperor and commander"},
             {"name": "Louis-Nicolas Davout", "wikidata": "Q158778", "role": "III Corps"},
             {"name": "André Masséna", "wikidata": "Q242609", "role": "IV Corps"},
             {"name": "Nicolas Oudinot", "wikidata": "Q156373", "role": "II Corps"},
             {"name": "Jacques MacDonald", "wikidata": "Q298784", "role": "V Corps"},
             {"name": "Jean Bernadotte", "wikidata": "Q52927", "role": "Saxon IX Corps"}],
         "strength": "171,939; 584-617 guns", "losses": "35,060; 21 guns"},
        {"id": "au", "name": "Austrian Empire", "color": "#b45309",
         "polity": {"name": "Austrian Empire"},
         "commanders": [
             {"name": "Archduke Charles", "wikidata": "Q84201", "role": "commander in chief"},
             {"name": "Franz Seraph of Orsini-Rosenberg", "wikidata": "Q85376", "role": "IV Korps"},
             {"name": "Heinrich von Bellegarde", "wikidata": "Q698430", "role": "I Korps"},
             {"name": "Friedrich Franz Xaver of Hohenzollern-Hechingen", "wikidata": "Q474448", "role": "II Korps"},
             {"name": "Johann Kollowrat", "wikidata": "Q2142581", "role": "III Korps"},
             {"name": "Johann von Klenau", "wikidata": "Q695306", "role": "VI Korps"},
             {"name": "Armand von Nordmann", "wikidata": "Q343502", "role": "Advance Guard"}],
         "strength": "136,000; 388-414 guns", "losses": "38,870; 20 guns"},
    ]
    sides[0]["polity"] = {"name": "First French Empire"}

    units = [
        {"id": "fr-oudinot", "side": "fr", "kind": "infantry", "label": "II Corps (Oudinot)"},
        {"id": "fr-massena", "side": "fr", "kind": "infantry", "label": "IV Corps (Masséna)"},
        {"id": "fr-gudin", "side": "fr", "kind": "infantry", "label": "III Corps: Gudin, Puthod"},
        {"id": "fr-friant", "side": "fr", "kind": "infantry", "label": "III Corps: Friant, Morand"},
        {"id": "fr-grouchy", "side": "fr", "kind": "cavalry", "label": "Grouchy, Montbrun"},
        {"id": "fr-nansouty", "side": "fr", "kind": "heavy_cavalry", "label": "Nansouty, heavy cavalry"},
        {"id": "fr-macdonald", "side": "fr", "kind": "infantry", "label": "V Corps (MacDonald)", "strength": "c. 8,000 on 6 July"},
        {"id": "fr-bernadotte", "side": "fr", "kind": "infantry", "label": "Saxon IX Corps", "strength": "c. 6,000 infantry on 6 July"},
        {"id": "fr-marmont", "side": "fr", "kind": "infantry", "label": "XI Corps (Marmont)"},
        {"id": "fr-boudet", "side": "fr", "kind": "infantry", "label": "Boudet's division", "strength": "c. 4,600"},
        {"id": "fr-guns-lobau", "side": "fr", "kind": "artillery", "label": "Batteries on Lobau"},
        {"id": "fr-grandbattery", "side": "fr", "kind": "artillery", "label": "Grand Battery (remnant)"},
        {"id": "fr-guardcav", "side": "fr", "kind": "heavy_cavalry", "label": "Guard cavalry (Walther)"},
        {"id": "fr-napoleon", "side": "fr", "kind": "commander", "label": "Napoleon"},
        {"id": "au-nordmann", "side": "au", "kind": "infantry", "label": "Advance Guard (Nordmann)", "strength": "12,000 at first"},
        {"id": "au-vi", "side": "au", "kind": "infantry", "label": "VI Korps (Klenau)", "strength": "c. 14,000"},
        {"id": "au-i", "side": "au", "kind": "infantry", "label": "I Korps (Bellegarde)", "strength": "c. 22,000"},
        {"id": "au-ii", "side": "au", "kind": "infantry", "label": "II Korps (Hohenzollern)"},
        {"id": "au-iv", "side": "au", "kind": "infantry", "label": "IV Korps (Rosenberg)", "strength": "18,140"},
        {"id": "au-iii", "side": "au", "kind": "infantry", "label": "III Korps (Kollowrat)"},
        {"id": "au-res", "side": "au", "kind": "heavy_infantry", "label": "Grenadiers, Liechtenstein"},
        {"id": "au-john", "side": "au", "kind": "infantry", "label": "Archduke John's army", "strength": "c. 13,000"},
        {"id": "au-charles", "side": "au", "kind": "commander", "label": "Archduke Charles"},
    ]

    terrain = [{"id": "russbach", "kind": "stream", "label": "Russbach", "line": RUSSBACH},
               {"id": "plateau", "kind": "ridge", "label": "Wagram plateau", "line": PLATEAU, "conjectural": True}]
    for vid, (label, (lon, lat), conj) in VILLAGES.items():
        t = {"id": vid, "kind": "village", "label": label, "at": [lon, lat]}
        if conj:
            t["conjectural"] = True
        terrain.append(t)

    return st.doc(
        slug="battle-of-wagram", kind="battle", schema=2,
        entity={"name": "Battle of Wagram", "wikidata": "Q467777"},
        title="Battle of Wagram", date_label="5-6 July 1809", year=1809,
        intro="""In the summer of 1809 Napoleon, who had failed to cross the Danube at Aspern and Essling in May, tried again
        at a different spot. On the night of 4 July he took the bulk of an army of over 150,000 men from Lobau island
        across the river, bypassing the Austrian defences at Aspern, Essling and Enzersdorf, and into the Marchfeld, the
        broad plain east of Vienna. Archduke Charles, with over 130,000 men, held the Wagram plateau above the
        Russbach stream and the Bisamberg heights to the west, and meant to let the French come to him, then fall on
        their flank from whichever height they did not attack. The first day
        ended with failed French evening attacks. On the second, an Austrian dawn attack on Davout failed, while the fight
        for Aderklaa and a late Austrian flank march nearly broke Napoleon's left. Napoleon won by turning the Austrian
        left with Davout, while MacDonald's stalled column pinned the Austrians in the centre.""",
        outcome="French victory; Charles retreated north in good order and, while the armies fought again at Znaim, "
                "asked for an armistice days later.",
        uncertainty="""Start positions of corps are placed from the narrative and the named villages; most frontages and
        depths are estimates from the strengths given. The places marked conjectural are Baumersdorf's exact spot, the
        plateau edge, Bernadotte's night position, the Grand Battery, Masséna's route south, the Austrian refused flank
        and Archduke John's position. Losses are uncertain. One tally gives 35,060 French and allied casualties and 21
        guns, and 38,870 Austrian casualties and 20 guns. Napoleon's official figure was 6,901 dead and 26,757 wounded;
        others put the French losses at 17,000 killed and 25,000 wounded, and another estimate gives 34,000 French
        casualties. An official Austrian tabulation counted 51,626 officers and men missing on 11 July, a figure that
        also covers the skirmishes after the battle and the Battle of Znaim. The hour of Charles's retreat order is also
        uncertain: one account has him ordering it by mid-morning, another has him admitting defeat towards
        mid-afternoon.""",
        sources=[{"title": "Battle of Wagram - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Wagram", "kind": "web"}],
        sides=sides, units=units, terrain=terrain)
