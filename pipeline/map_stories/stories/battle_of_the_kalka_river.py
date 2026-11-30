"""Battle of the Kalka River, 31 May 1223 - map story builder.

Anchors: Wikidata P625 (37.4957, 47.2508) near modern Mariupol; the river drawn is the OSM Kalchik, the
usual (unproven) identification of the Kalka. Orientation per the sources: the Rus' coalition came from the
Dnieper in the west and crossed the river eastward; the Mongols stood on the east bank facing west, and the
Kiev camp stayed on the west bank (the article says on a hill; exact hill unknown, conjectural).
Sources: Wikipedia lead, Prelude, Battle, Aftermath sections; all unit positions are reconstructions.
The rearguard fight took place at the Dnieper, nine days' march west (Kalka 'Initial moves'; Mstislav Mstislavich
article); steps 1-2 place it schematically on the west side of the frame, never on the drawn Kalka.
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (37.4811, 47.25445)
P = local_frame(ANCHOR)

KALCHIK = [[37.4783, 47.27565], [37.46772, 47.26981], [37.4811, 47.25445], [37.49132, 47.25237],
           [37.49152, 47.23028], [37.50332, 47.22358]]
KALCHIK_N = [[37.48966, 47.32281], [37.49874, 47.32012], [37.4949, 47.2994], [37.4783, 47.27565]]
RIVER = KALCHIK_N + KALCHIK[1:]


def build() -> dict:
    st = Story()
    st.step("bait", "The Mongols draw the princes east", "May 1223",
            """Jebe and Subutai, on the east side of the Dnieper, learn that the Rus' princes are marching on them and
            pull back east, the only way open, leaving a rearguard of 1,000 under Hamabek to report the enemy's moves
            and act as bait. The coalition closes in along the Dnieper: the Galicians and Volhynians, the Kievans, the
            Chernigovians, men from Kursk, and the Cumans of Khan Koten. No prince has been appointed
            commander-in-chief, so each can act as he pleases.""")
    st.put("mongol-main", at=P(-1000, 200), facing=90, width=2400, depth=250, state="ready")
    st.put("mongol-rear", at=P(-3000, 0), facing=270, width=300, depth=40, state="ready", conjectural=True)
    st.put("cumans", at=P(-4200, 500), facing=90, width=900, depth=100)
    st.put("galicia", at=P(-5200, -400), facing=90, width=800, depth=90)
    st.put("kiev", at=P(-6200, 900), facing=90, width=900, depth=100, frame=False)
    st.put("chernigov", at=P(-6400, -900), facing=90, width=800, depth=90, frame=False)
    st.put("kursk", at=P(-5600, 200), facing=90, width=500, depth=70, frame=False)

    st.step("rearguard", "Mstislav the Bold crosses and cuts down the rearguard", "May 1223",
            """Mstislav Mstislavich reaches the Dnieper opposite the rearguard and crosses under heavy arrow fire. Once
            the Rus' land on the far bank their numbers are too great, and Hamabek's thousand are killed to the last
            man. The sacrifice works: the coalition sets off after the retreating Mongol army and its contingents
            begin to draw apart.""")
    st.put("galicia", at=P(-3300, -200), move="attack", state="engaged")
    st.put("cumans", at=P(-3500, 400), move="advance")
    st.put("mongol-rear", state="engaged")
    st.note(P(-3000, 0), "Rearguard of 1,000 annihilated (Dnieper, far to the west)", "death")

    st.step("pursuit", "Nine days of feigned retreat", "May 1223",
            """For nine days the Mongol army falls back in a feigned retreat from the Dnieper, drawing the Rus'
            columns after it across the steppe and spreading them out. The Cumans and the Galician-Volhynian host
            lead, while the Kievans and Chernigovians trail behind. Then the Mongols turn about on the east bank of
            the Kalka and take up battle formation.""")
    st.hide("mongol-rear")
    st.put("mongol-main", at=P(2400, 200), facing=270, width=2800, depth=250, move="retreat")
    st.put("cumans", at=P(-800, 400), move="advance")
    st.put("galicia", at=P(-400, -400), move="advance", state="ready")
    st.put("kursk", at=P(-2200, 100), facing=90, width=500, depth=70, move="advance", frame=True)
    st.put("chernigov", at=P(-3800, -800), move="advance", frame=True)
    st.put("kiev", at=P(-3400, 1700), move="advance", frame=True)

    st.step("deploy", "The coalition crosses piecemeal", "31 May 1223",
            """The Rus' army is strung out and partly over the river. The Cumans, Galicians and Volhynians and the men
            of Kursk cross in front; the Chernigov host is still coming up behind them. Mstislav of Kiev and his large
            contingent bring up the rear, near his stockaded camp on a hill. The Mongols wait in battle formation on
            the far bank.""")
    st.put("kiev", at=P(-2600, 1500), facing=90, width=900, depth=100)
    st.put("kiev-camp", at=P(-2900, 1900), shape="circle", width=500, depth=500, conjectural=True)
    st.put("cumans", at=P(900, 700), facing=90, move="advance")
    st.put("galicia", at=P(700, -300), facing=90, move="advance")
    st.put("kursk", at=P(300, 300), facing=90, state="ready", move="advance")
    st.put("chernigov", at=P(-2300, -700), facing=90, move="advance")
    st.put("mongol-archers", at=P(1900, 300), facing=270, width=2600, depth=80, state="ready")
    st.put("mongol-main", at=P(2700, 300), facing=270, width=2800, depth=200)
    st.pin("mstislav-bold", "galicia")
    st.pin("koten", "cumans")

    st.step("volleys", "Arrow storm and sudden charge", "31 May 1223",
            """Once most of the coalition is over the river the Mongols attack. They appear to have caught it by
            surprise with a fast switch from horse-archer fire to massed cavalry charges: the front ranks are
            dissolving before the Rus' forces in the rear have even reached the field. The Cumans, at the front,
            give way.""")
    st.put("mongol-archers", at=P(1100, 600), move="attack", state="engaged")
    st.put("mongol-heavy", at=P(1700, 300), facing=270, width=1400, depth=120, state="ready")
    st.put("mongol-main", at=P(2400, 300))
    st.put("cumans", at=P(750, 700), state="engaged")
    st.note(P(1000, 700), "Cumans give way", "clash")

    st.step("flight", "The Cumans flee through the Rus' lines", "31 May 1223",
            """According to the chronicles the Cumans break without really fighting, and their flight tears through
            the Rus' ranks. The Volhynians and men of Kursk open a gap for them, but the Mongol heavy horse charges
            through that same gap and wraps round them. The Chernigov host, unaware of the battle, marches into
            the fleeing Cumans head-on, and smoke and confusion let the Mongols break it as well.""")
    st.put("cumans", at=P(-400, 500), facing=90, move="rout", state="routed")
    st.put("mongol-heavy", at=P(-100, 100), facing=270, move="charge", state="engaged")
    st.put("galicia", at=P(100, -500), state="engaged")
    st.put("kursk", at=P(-200, 300), state="engaged")
    st.put("chernigov", at=P(-1500, -600), move="advance", state="engaged")
    st.put("mongol-wing-n", at=P(900, 1500), facing=250, width=1200, depth=100, move="flank", start=P(2500, 1900), frame=True)
    st.put("mongol-wing-s", at=P(900, -1500), facing=290, width=1200, depth=100, move="flank", start=P(2500, -1900), frame=True)
    st.note(P(-1500, -400), "Mstislav of Chernigov killed", "death")

    st.step("envelop", "The wings close the ring", "31 May 1223",
            """While the centre collapses, the Mongol wings sweep round both flanks and shut the ring behind the
            Rus' army, with their backs to the river. Volleys fall on the trapped men, and cavalry charges go in
            wherever the formation weakens. Mstislav the Bold, with part of his army, cuts his way through the
            encirclement and escapes, and Daniel of Galicia gets away wounded.""")
    st.put("mongol-wing-n", at=P(-900, 1100), facing=200, move="flank", state="engaged")
    st.put("mongol-wing-s", at=P(-900, -1300), facing=340, move="flank", state="engaged")
    st.put("mongol-heavy", at=P(-700, -100), move="attack")
    st.put("chernigov", state="destroyed")
    st.put("kursk", state="wavering")
    st.put("galicia", at=P(-1900, -600), facing=270, move="retreat", state="wavering")
    st.note(P(-1900, -300), "Mstislav the Bold breaks out", "event")

    st.step("siege", "The camp of Mstislav of Kiev besieged", "From 31 May 1223",
            """Mstislav of Kiev, who had reached the field to find only fugitives, falls back with his men into the
            stockaded camp. The pursuing Mongols catch up and besiege it. After holding out for three days, Mstislav
            surrenders in return for a promise of safe conduct for himself and his men; once they have surrendered,
            the Mongols slaughter his men and seize Mstislav and the Kievan nobles.""")
    st.put("mongol-wing-n", at=P(-2500, 2500), facing=200, move="pursuit")
    st.put("mongol-wing-s", at=P(-3400, 1000), facing=45, move="pursuit")
    st.put("mongol-heavy", at=P(-3500, 2600), facing=300, move="pursuit", state="engaged")
    st.put("kiev", at=P(-2900, 1900), state="engaged")
    st.put("kiev-camp", state="engaged")
    st.put("galicia", at=P(-5000, -600), move="retreat", frame=False)
    st.note(P(-2900, 2400), "Camp under siege", "clash")

    st.step("aftermath", "A raid that ends in the east", "1223",
            """The coalition is wrecked. The Novgorod First Chronicle gives no figures but says only one man in ten
            came home; the Primary Chronicle gives 10,000 killed and the much later, less reliable Nikonian Chronicle
            60,000. Mstislav of Kiev and his nobles are put to death without the shedding
            of blood. Mstislav the Bold reaches the far side of the Dnieper and destroys the boats to stop pursuit.
            The Mongols raid a few southern towns, then ride away east to rejoin Genghis Khan.""")
    st.put("kiev", state="destroyed")
    st.put("kiev-camp", state="captured", by="mongol")
    st.put("mongol-main", at=P(6500, 300), facing=90, move="march", frame=False)
    st.put("mongol-heavy", at=P(5500, 300), facing=90, move="march", state="ready", frame=False)
    st.put("mongol-wing-n", at=P(5000, 1000), facing=90, move="march", state="ready", frame=False)
    st.put("mongol-wing-s", at=P(5000, -400), facing=90, move="march", state="ready", frame=False)
    st.put("mongol-archers", at=P(5600, 600), facing=90, move="march", state="ready", frame=False)
    st.put("cumans", frame=False)
    st.put("chernigov", frame=False)
    st.put("kursk", frame=False)

    side_r = {"id": "rus", "name": "Rus' princes and Cumans", "color": "#b91c1c",
              "polity": {"name": "Principality of Kyiv", "wikidata": "Q1483430"},
              "commanders": [{"name": "Mstislav Mstislavich", "wikidata": "Q2534903", "role": "Galician prince"},
                             {"name": "Mstislav III of Kyiv", "wikidata": "Q497107", "role": "Grand Prince of Kiev"},
                             {"name": "Köten", "wikidata": "Q2995122", "role": "Cuman khan"}],
              "strength": "Rus' army 8,000 (Sverdrup) to 80,000 (Gabriel, Munro)",
              "losses": "most of the army; Novgorod First Chronicle: one in ten returned"}
    side_m = {"id": "mongol", "name": "Mongol Empire", "color": "#1d4ed8",
              "polity": {"name": "Mongol Empire", "wikidata": "Q12557"},
              "commanders": [{"name": "Jebe", "wikidata": "Q1346632", "role": "general"},
                             {"name": "Subutai", "wikidata": "Q162217", "role": "general"}],
              "strength": "20,000 (de Hartog) to c. 23,000 (Gabriel)", "losses": "minor"}
    units = [
        {"id": "mongol-main", "side": "mongol", "kind": "horse_archers", "label": "Mongol main army"},
        {"id": "mongol-rear", "side": "mongol", "kind": "light_cavalry", "label": "Hamabek's rearguard", "strength": "1,000"},
        {"id": "mongol-archers", "side": "mongol", "kind": "horse_archers", "label": "Mongol horse archers"},
        {"id": "mongol-heavy", "side": "mongol", "kind": "heavy_cavalry", "label": "Mongol heavy cavalry"},
        {"id": "mongol-wing-n", "side": "mongol", "kind": "cavalry", "label": "Northern wing"},
        {"id": "mongol-wing-s", "side": "mongol", "kind": "cavalry", "label": "Southern wing"},
        {"id": "cumans", "side": "rus", "kind": "light_cavalry", "label": "Cumans of Koten"},
        {"id": "galicia", "side": "rus", "kind": "cavalry", "label": "Galicia-Volhynia"},
        {"id": "kursk", "side": "rus", "kind": "infantry", "label": "Kursk contingent"},
        {"id": "chernigov", "side": "rus", "kind": "infantry", "label": "Chernigov host"},
        {"id": "kiev", "side": "rus", "kind": "infantry", "label": "Kiev host"},
        {"id": "kiev-camp", "side": "rus", "kind": "camp", "label": "Stockaded camp of Kiev"},
        {"id": "mstislav-bold", "side": "rus", "kind": "commander", "label": "Mstislav the Bold"},
        {"id": "koten", "side": "rus", "kind": "commander", "label": "Khan Koten"},
    ]
    terrain = [
        {"id": "kalka", "kind": "river", "label": "Kalka (Kalchik?)", "line": RIVER, "conjectural": True},
        {"id": "kiev-hill", "kind": "hill", "label": "Hill of the Kiev camp", "area": ellipse(P(-2900, 1900), 500, 400),
         "conjectural": True},
        {"id": "west-steppe", "kind": "field", "label": "Steppe toward the Dnieper",
         "area": ellipse(P(-5200, 0), 1500, 1500), "conjectural": True},
        {"id": "east-steppe", "kind": "field", "label": "Mongol steppe", "area": ellipse(P(4200, 400), 1500, 1500),
         "conjectural": True},
        {"id": "route", "kind": "road", "label": "Line of the pursuit", "line": [P(-6500, 0), P(-2000, 100), P(2500, 200)],
         "conjectural": True},
    ]
    return st.doc(
        slug="battle-of-the-kalka-river", kind="battle", schema=2,
        entity={"name": "Battle of the Kalka River", "wikidata": "Q570204"},
        title="Battle of the Kalka River", date_label="31 May 1223", year=1223,
        intro="""In the spring of 1223 a Mongol reconnaissance army under Jebe and Subutai, which had crossed the
        Caucasus and broken the Cumans, met the combined host of several Rus' princes and their Cuman allies on a
        river in the steppe north of the Sea of Azov. The princes had agreed to fight, but none had been appointed
        commander-in-chief. The Mongols retreated for nine days, drew them out and spread them apart, then turned and
        routed them, taking Mstislav of Kiev prisoner and killing Mstislav of Chernigov. The battle heralded the
        Mongol conquest of Rus': Subutai returned with Batu in 1237, and in the meantime the princes went on
        quarrelling and fighting as before.""",
        outcome="Decisive Mongol victory; most of the Rus' coalition army was lost and the Mongols rode away east.",
        uncertainty="""The river's identity is unknown; it is thought to be the Kalchik, near Mariupol. No primary
        source gives the size of the armies. Estimates of the Rus' army run from 8,000 (Carl Sverdrup) and 30,000
        (Leo de Hartog) to 80,000 (Richard Gabriel and Hector Hugh Munro), and Soviet-era Russian historians gave
        about 80,000-100,000; John Fennell regards the chronicle figures as formulaic or exaggerated. De Hartog puts
        the Mongols at 20,000 and Gabriel at about 23,000. Mstislav of Kiev's contingent is given as 10,000 men, with
        no source named. Accounts differ: the coalition is described both as under the
        joint command of the two Mstislavs and as having no appointed commander-in-chief, and the battle as opened
        both by Mstislav the Bold and the Cumans attacking without waiting for the rest of the army and by the
        Mongols attacking once most of the coalition had crossed. The rearguard of 1,000 is said to have been led by
        an officer, Hamabek, but also, in all likelihood, by Jebe, killed by Kipchaks; Stephen Pow suggests Jebe may
        have been killed by Kipchak allies of the Rus', which D. M. Timokhin and V. V. Tishin dispute. Mstislav of
        Kiev's camp is placed both on a hill by the Dnieper and on a hill near the battlefield. Unit positions, the
        wings and the camp's hill are reconstructions, and the rearguard fight at the Dnieper, nine days' march
        west, is placed only schematically.""",
        sources=[{"title": "Battle of the Kalka River - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Battle_of_the_Kalka_River", "kind": "web"}],
        sides=[side_m, side_r], units=units, terrain=terrain)
