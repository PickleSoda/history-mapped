"""Battle of Alesia, September 52 BC — map story builder.

Anchors: Mont Auxois summit (places, 4.50388, 47.53658) = the oppidum; Oze river and Brenne river from
OSM (places --geometry); Mont Rea (places) for the northern hill; Alise-Sainte-Reine, Flavigny, Gresigny
villages from places. Ring radii are sized from the sources' circuits (11 and 14 Roman miles, about 16 and
20.7 km) and are reconstructed. The positions of the relief camp, the plain and the weak northern camp
are the mainstream reconstruction, not fixed by the sources.

Orientation: the Gauls hold the oppidum on Mont Auxois; the inner Roman line (contravallation) faces inward
toward the town; the outer Roman line (circumvallation) faces outward; the relief army comes from the
west and attacks eastward onto the outer line; the 60,000 swing north and strike the camp on the northern
hill facing south-east.

SUPPORT:
approach: Battle of Alesia > Prelude; Battle of Alesia > Siege
contravallation: Battle of Alesia > Siege
cavalry-away: Battle of Alesia > Siege
circumvallation: Battle of Alesia > Siege
relief-arrives: Battle of Alesia > Siege > Battle
first-attack: Battle of Alesia > Siege > Battle
night-attack: Battle of Alesia > Siege > Battle
weak-point: Battle of Alesia > Siege > Battle
noon-assault: Battle of Alesia > Siege > Battle
caesar-arrives: Battle of Alesia > Siege > Battle
surrender: Battle of Alesia > Siege > Battle; Battle of Alesia > Aftermath
aftermath: Battle of Alesia > Aftermath; Battle of Alesia > Numbers involved
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (4.50388, 47.53658)
P = local_frame(ANCHOR)

OZE_FULL = [[4.6217, 47.49332], [4.6097, 47.49654], [4.59908, 47.50186], [4.59117, 47.5107], [4.58723, 47.51189],
            [4.55893, 47.53315], [4.53075, 47.53471], [4.50197, 47.54807], [4.49279, 47.54801], [4.48648, 47.5455],
            [4.4841, 47.54767], [4.48195, 47.54543], [4.48026, 47.54724], [4.47598, 47.54752], [4.46586, 47.54529],
            [4.45915, 47.54597], [4.45088, 47.55009], [4.44243, 47.54996]]
OZE = OZE_FULL[5:]
BRENNE = [[4.4918, 47.49672], [4.48129, 47.50523], [4.47219, 47.50836], [4.45024, 47.54647], [4.44725, 47.54486],
          [4.44277, 47.54826], [4.43818, 47.54772], [4.43884, 47.55222]]


def ring(rx, ry):
    r = [list(p) for p in ellipse(ANCHOR, rx, ry)]
    return r + [r[0]]


def build() -> dict:
    st = Story()

    # Step 1
    st.step("approach", "Vercingetorix falls back on Alesia", "Summer 52 BC",
            """After Caesar's cavalry beat the Gallic horse at the Vingeanne, Vercingetorix withdrew his army to the
            hill town of Alesia, the oppidum of the Mandubii. He meant to hold it as a trap, with a relief army
            gathered from the tribes closing on the Romans from outside. Caesar, who had failed at Gergovia, chose
            not to storm the height and followed to besiege it. The oppidum stood on a high hill with rivers on two
            sides.""")
    st.put("g-garrison", at=P(0, 0), facing=0, width=900, depth=300, state="ready", conjectural=True)
    st.put("g-vercingetorix", at=P(0, 150), conjectural=True)
    st.put("r-army", at=P(-3300, 2800), facing=135, width=500, depth=100, conjectural=True)
    st.put("r-caesar", at=P(-3450, 2950), conjectural=True)
    st.note(P(0, 450), "Alesia: the Mandubii oppidum", "label")

    # Step 2
    st.step("contravallation", "The inner siege line goes up", "Summer 52 BC",
            """To seal the town Caesar began an encircling work, the contravallation. It ran eleven Roman miles,
            about 16 km, with 23 redoubts. While the work went on, Gallic horsemen sallied out to
            disrupt it. Caesar kept the legions drawn up in front of the camp in case the infantry sortied too, and he
            sent his Germanic allies after the Gallic cavalry.""")
    st.put("r-army", at=P(-2850, -100), facing=90, width=900, depth=30, move="march", conjectural=True)
    st.put("r-caesar", at=P(-2900, 300), move="march", conjectural=True)
    st.put("g-cavalry", at=P(-1500, -300), facing=270, width=400, depth=60, conjectural=True)
    st.put("r-germans", at=P(-2300, 700), facing=90, width=350, depth=50, conjectural=True)
    st.put("g-cavalry", at=P(-2400, 500), move="attack", state="engaged", conjectural=True)
    st.put("r-germans", at=P(-2650, 650), move="pursuit", state="engaged", conjectural=True)
    st.note(P(-2650, 1100), "Sallies against the builders", "clash", conjectural=True)

    # Step 3
    st.step("cavalry-away", "The Gallic horse slips out", "Summer 52 BC",
            """Before the encirclement was finished, Vercingetorix sent out all his cavalry at night to rouse the
            tribes and bring them to Alesia. Caesar learned of it from deserters and captives. He then dug a trench
            of twenty Roman feet (about 6 m) with perpendicular sides and built the rest of the works some distance behind it, so that the
            builders could not easily be surprised or hit by missiles.""")
    st.put("g-cavalry", at=P(-9000, -400), move="march", via=[P(-2700, 300), P(-3300, -900)], frame=False,
           state="ready", conjectural=True)
    st.put("r-germans", at=P(-3150, 450), state="ready", conjectural=True)

    # Step 4
    st.step("circumvallation", "A second line faces outward", "Late summer 52 BC",
            """Expecting a relief army, Caesar added an outer work, the circumvallation, built to the same
            pattern but facing the other way and following the best ground. It ran fourteen Roman miles, about
            20.7 km. Inside Alesia grain was collected and rationed. The old, the sick, then the women and
            children of the Mandubii were sent out of the town; Caesar refused to admit them to his works, and they
            were left between the town walls and the Roman lines to starve.""")
    st.put("r-outer", at=P(-3550, -100), facing=270, width=900, depth=30, state="ready", conjectural=True)
    st.put("r-camp2", at=P(-2250, 1900), facing=315, width=300, depth=60, state="ready", conjectural=True)
    st.put("r-caesar", at=P(-3200, 800), move="march", conjectural=True)
    st.put("g-civilians", at=P(-1750, -50), facing=90, width=250, depth=120, state="ready", conjectural=True)
    st.note(P(-1750, 250), "Civilians left outside the walls", "event", conjectural=True)

    # Step 5
    st.step("relief-arrives", "The relief army appears", "September 52 BC",
            """The Gallic relief force arrived and camped on a hill about a mile from the Roman outer works. Next day
            the Gauls camped near the town. Caesar's own figure of a quarter of a million for the relief force is
            probably an exaggeration; modern historians usually think fifty to one hundred thousand more
            credible.""")
    st.put("g-relief", at=P(-5100, 300), facing=90, width=900, depth=500, frame=True, conjectural=True)
    st.put("g-relief-cav", at=P(-5000, 1000), facing=90, width=500, depth=100, frame=True, conjectural=True)
    st.put("g-relief", at=P(-4500, 100), move="advance", conjectural=True)
    st.put("g-relief-cav", at=P(-4300, 1000), move="advance", conjectural=True)
    st.note(P(-5100, -500), "Relief camp on a hill, c. 1 mile out", "label", conjectural=True)

    # Step 6
    st.step("first-attack", "Both Gallic armies attack", "September 52 BC",
            """The relief army then attacked the outer Roman fortification while the besieged Gauls attacked the
            inner one at the same time. The combined attack failed.""")
    st.put("g-relief", at=P(-3900, 100), facing=90, width=900, depth=60, move="attack", state="engaged",
           conjectural=True)
    st.put("r-outer", state="engaged")
    st.put("g-garrison", at=P(-2350, -100), facing=270, width=900, depth=60, move="attack", state="engaged",
           conjectural=True)
    st.put("r-army", state="engaged")
    st.put("g-vercingetorix", at=P(-2250, 150), move="march", conjectural=True)
    st.note(P(-2500, -700), "Attack on both lines fails", "clash", conjectural=True)

    # Step 7
    st.step("night-attack", "The night attack", "September 52 BC",
            """The next day the Gauls attacked again, by night. Mark Antony and Gaius Trebonius brought troops from the
            most distant forts to help their comrades. At first light the relief army, fearing it might be
            surrounded by a Roman sortie, withdrew. The besieged under Vercingetorix had been held up filling the
            trenches the Romans had dug, and when they heard of the retreat they returned to the town.""")
    st.put("r-antony", at=P(-3450, -800), move="march", start=P(2800, -1200),
           via=[P(1100, -2150), P(-1100, -2150), P(-2650, -1300)], conjectural=True)
    st.note(P(-2500, -700), "Trenches slow the besieged", "clash", conjectural=True)
    st.put("g-relief", at=P(-5000, 100), move="retreat", state="wavering", conjectural=True)
    st.put("r-outer", state="ready")
    st.put("g-garrison", at=P(0, 0), facing=0, width=900, depth=300, move="retreat", state="ready", conjectural=True)
    st.put("g-vercingetorix", at=P(0, 150), move="march", conjectural=True)
    st.put("r-army", state="ready")

    # Step 8
    st.step("weak-point", "The Gauls find a weak point", "September 52 BC",
            """The Gauls saw a weakness. The north side of a hill could not be included in the Roman works, and the
            Romans had placed a camp of two legions there on steep, unfavourable ground. The Gauls picked 60,000 men
            and gave command to Vercassivellaunos, a near relative of Vercingetorix. They marched there before dawn;
            the attack came at noon.""")
    st.put("g-vercass", at=P(-5200, 800), facing=0, width=600, depth=300, frame=True, conjectural=True)
    st.put("g-vercass", at=P(-3000, 3300), move="march", via=[P(-5000, 2000)], conjectural=True)
    st.put("g-vercass-cmd", at=P(-3000, 3500), conjectural=True)
    st.put("g-relief", at=P(-4500, 100), move="advance", state="ready", conjectural=True)
    st.note(P(-2400, 2600), "Camp of two legions on steep ground", "label", conjectural=True)

    # Step 9
    st.step("noon-assault", "Noon: the assault on the hill camp", "September 52 BC",
            """At noon Vercassivellaunos struck the camp on the hill, while Vercingetorix sallied and tried any part
            of the inner line that looked weak. Caesar sent Labienus to the threatened camp, and sent Brutus and then
            Gaius Fabius with cohorts to the inner works, then went there himself with fresh troops. That assault was
            beaten off. He then marched to help Labienus.""")
    st.put("g-vercass", at=P(-2250, 2450), facing=150, width=700, depth=100, move="attack", state="engaged",
           conjectural=True)
    st.put("g-vercass-cmd", at=P(-2350, 2700), move="march", conjectural=True)
    st.put("r-camp2", state="engaged")
    st.put("r-labienus", at=P(-1900, 2050), move="march", start=P(550, 2250), conjectural=True)
    st.put("g-garrison", at=P(-2000, 900), facing=300, width=900, depth=60, move="attack", state="engaged",
           conjectural=True)
    st.put("r-brutus", at=P(-2500, 1150), move="march", start=P(1600, 2000), via=[P(-1100, 2150)],
           state="engaged", conjectural=True)
    st.put("g-vercingetorix", at=P(-1850, 1050), move="march", conjectural=True)
    st.put("r-caesar", at=P(-2750, 1250), move="march", conjectural=True)

    # Step 10
    st.step("caesar-arrives", "Caesar arrives and the cavalry strikes", "September 52 BC",
            """Labienus was close to collapse and had decided to sally. Caesar drafted four cohorts and told some
            cavalry to follow him and the rest to ride out from the outer line and hit the Gauls from behind. His
            arrival heartened the troops, who fought with swords. When the Roman cavalry appeared at the Gauls' rear
            they broke and fled and were cut down by the horsemen. Vercassivellaunos was taken prisoner. The besieged
            were pulled back from the works.""")
    st.put("r-caesar", at=P(-2000, 2150), move="march", conjectural=True)
    st.put("r-camp2", state="engaged")
    st.put("r-cav-out", at=P(-3500, 700), facing=0, width=300, depth=60, frame=True, conjectural=True)
    st.put("r-cav-out", at=P(-2700, 3300), move="flank", state="engaged", conjectural=True)
    st.put("g-vercass", state="routed", move="rout", at=P(-3800, 3900), conjectural=True)
    st.put("g-vercass-cmd", state="captured", by="rome", conjectural=True)
    st.put("g-garrison", at=P(0, 0), facing=0, width=900, depth=300, move="retreat", state="ready", conjectural=True)
    st.put("g-vercingetorix", at=P(0, 150), move="march", conjectural=True)
    st.put("r-brutus", state="ready")
    st.note(P(-2400, 3000), "Cavalry takes the Gauls in the rear", "clash", conjectural=True)

    # Step 11
    st.step("surrender", "Vercingetorix is given up", "September 52 BC",
            """Caesar said that, had his soldiers not been worn out by the day's labour and the constant
            reinforcing, all the enemy might have been destroyed. At midnight Roman cavalry was sent after the
            fugitives, and many were killed. The relief army broke up and dispersed to the tribes. Next day
            Vercingetorix told a council it should kill him or hand him over. Caesar demanded the arms and the chiefs,
            and Vercingetorix was surrendered.""")
    st.put("g-relief", at=P(-7500, 300), move="retreat", state="routed", frame=False, conjectural=True)
    st.put("g-vercass", at=P(-5500, 4200), move="rout", state="routed", frame=False, conjectural=True)
    st.put("g-relief-cav", at=P(-7500, 900), move="rout", state="routed", frame=False, conjectural=True)
    st.put("r-cav-out", at=P(-4200, 3900), move="pursuit", conjectural=True)
    st.put("g-vercingetorix", at=P(-2650, 350), move="march", conjectural=True)
    st.put("r-caesar", at=P(-3000, 350), move="march", conjectural=True)
    st.note(P(-2650, 700), "Vercingetorix surrendered to Caesar", "capture", conjectural=True)

    # Step 12
    st.step("aftermath", "The end of general resistance", "52 BC and after",
            """Caesar shared the captives among his soldiers as booty, except the Aedui and Arverni, whom he hoped to
            win over, and wintered his legions across the lands of the defeated tribes. Alesia ended organised
            Gallic resistance. Vercingetorix was held captive in Rome for years, paraded in Caesar's triumph and
            put to death in 46 BC.""")
    st.put("g-vercingetorix", state="captured", by="rome", conjectural=True)
    st.put("g-garrison", state="captured", by="rome", conjectural=True)

    return st.doc(
        slug="battle-of-alesia", kind="siege",
        entity={"name": "Battle of Alesia", "wikidata": "Q131386"},
        title="Battle of Alesia", date_label="September 52 BC", year=-52,
        intro="""In 52 BC the Gallic chieftain Vercingetorix, after a victory at Gergovia and a defeat in a cavalry
        fight at the Vingeanne, took his army into Alesia, the hill town of the Mandubii. Julius Caesar chose to
        starve it rather than storm it and surrounded the hill with two lines of field works: an inner line facing
        the town and an outer one facing the countryside. Vercingetorix had sent his horse away to call a relief
        army, and when it came the Gauls attacked the Roman lines from both sides. After a failed combined assault
        and a night attack, the Gauls sent a picked force against a weak point: a Roman camp on a hill the works
        could not take in. Caesar brought up
        reserves and cavalry, the force broke, and the relief army dispersed. Vercingetorix surrendered the next
        day.""",
        outcome="Roman victory: Vercingetorix surrendered, the relief army melted away, and organised Gallic resistance to Caesar ended.",
        uncertainty="""Caesar is the main source, and the only records of the events are Roman and presumed biased.
        His figure of a quarter of a million for the relief army is probably an exaggeration; modern historians
        usually think fifty to one hundred thousand more credible. Ancient figures for the besieged run from
        80,000 to 170,000, modern estimates from 20,000 to 80,000. Roman losses are given as 12,800 killed and
        wounded, without a named author. Gallic losses: 290,000, Caesar's figure, thought exaggerated; 250,000
        killed; 40,000 captured. The first of the three assaults is described both as a
        combined attack on the two Roman lines and as a cavalry engagement. Vercingetorix is said to have been
        ritually garrotted in 46 BC, and elsewhere to have been executed that year, possibly by strangulation.
        Archaeological evidence suggests the works were not continuous as Caesar describes and made much use of
        the terrain. The site is most probably Mont Auxois above Alise-Sainte-Reine; other sites have been
        proposed, first Alaise in the Franche-Comté and later Chaux-des-Crotenay, which the vast majority of
        scholars do not accept. The positions of the rings of works, the relief camp, the placing of the hill
        camp on Mont Rea and every unit's exact placement are reconstructions. The month is given as September; the
        separate days of fighting are not dated.""",
        sources=[{"title": "Battle of Alesia — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Alesia",
                  "kind": "web"}],
        sides=[
            {"id": "rome", "name": "Roman Republic", "color": "#b91c1c",
             "polity": {"name": "Roman Republic", "wikidata": "Q17167"},
             "commanders": [{"name": "Julius Caesar", "wikidata": "Q1048", "role": "commander"},
                            {"name": "Titus Labienus", "wikidata": "Q311265", "role": "legate"},
                            {"name": "Mark Antony", "wikidata": "Q51673", "role": "legate"},
                            {"name": "Gaius Trebonius", "wikidata": "Q550560", "role": "legate"},
                            {"name": "Decimus Junius Brutus Albinus", "wikidata": "Q294846", "role": "legate"}],
             "strength": "10-11 legions (30,000-50,000 legionaries) and 10,000 auxiliaries; about 60,000-75,000 Romans and allies in all",
             "losses": "12,800 killed and wounded, by an unattributed estimate"},
            {"id": "gauls", "name": "Gallic confederation", "color": "#1d4ed8",
             "polity": {"name": "Gauls", "wikidata": "Q273854"},
             "commanders": [{"name": "Vercingetorix", "wikidata": "Q178953", "role": "commander of the besieged"},
                            {"name": "Vercassivellaunos", "wikidata": "Q1230243", "role": "commander of the 60,000"},
                            {"name": "Commius", "wikidata": "Q552125", "role": "a leader of the relief army"}],
             "strength": "About 80,000 in Alesia and a relief army Caesar puts at a quarter of a million; modern estimates are 20,000-80,000 besieged and a relief army of 50,000-100,000",
             "losses": "290,000 (Caesar's figure, thought exaggerated); 250,000 killed; 40,000 captured"},
        ],
        units=[
            {"id": "g-garrison", "side": "gauls", "kind": "infantry", "label": "Besieged garrison"},
            {"id": "g-vercingetorix", "side": "gauls", "kind": "commander", "label": "Vercingetorix"},
            {"id": "g-cavalry", "side": "gauls", "kind": "light_cavalry", "label": "Gallic cavalry"},
            {"id": "g-civilians", "side": "gauls", "kind": "group", "label": "Mandubii expelled"},
            {"id": "g-relief", "side": "gauls", "kind": "infantry", "label": "Relief army"},
            {"id": "g-relief-cav", "side": "gauls", "kind": "light_cavalry", "label": "Relief cavalry"},
            {"id": "g-vercass", "side": "gauls", "kind": "infantry", "label": "The 60,000", "strength": "60,000"},
            {"id": "g-vercass-cmd", "side": "gauls", "kind": "commander", "label": "Vercassivellaunos"},
            {"id": "r-army", "side": "rome", "kind": "heavy_infantry", "label": "Legions, inner line"},
            {"id": "r-outer", "side": "rome", "kind": "heavy_infantry", "label": "Legions, outer line"},
            {"id": "r-camp2", "side": "rome", "kind": "heavy_infantry", "label": "Two legions, hill camp"},
            {"id": "r-caesar", "side": "rome", "kind": "commander", "label": "Caesar"},
            {"id": "r-germans", "side": "rome", "kind": "cavalry", "label": "Germanic allies"},
            {"id": "r-cav-out", "side": "rome", "kind": "cavalry", "label": "Cavalry sent round"},
            {"id": "r-antony", "side": "rome", "kind": "commander", "label": "Antony and Trebonius"},
            {"id": "r-brutus", "side": "rome", "kind": "commander", "label": "Brutus and Fabius"},
            {"id": "r-labienus", "side": "rome", "kind": "commander", "label": "Labienus"},
        ],
        terrain=[
            {"id": "mont-auxois", "kind": "hill", "label": "Mont Auxois (Alesia)", "area": ellipse(ANCHOR, 900, 450)},
            {"id": "oze", "kind": "river", "label": "Oze", "line": OZE},
            {"id": "brenne", "kind": "river", "label": "Brenne", "line": BRENNE},
            {"id": "contra", "kind": "wall", "label": "Inner line (contravallation)", "line": ring(2900, 2000),
             "conjectural": True},
            {"id": "circum", "kind": "wall", "label": "Outer line (circumvallation)", "line": ring(3600, 2600),
             "conjectural": True},
            {"id": "mont-rea", "kind": "hill", "label": "Hill of the weak camp (Mont Rea?)",
             "area": ellipse((4.47017, 47.55675), 600, 450), "conjectural": True},
            {"id": "alise", "kind": "village", "label": "Alise-Sainte-Reine", "at": [4.49155, 47.5364]},
            {"id": "flavigny", "kind": "village", "label": "Flavigny-sur-Ozerain", "at": [4.53051, 47.51155]},
            {"id": "gresigny", "kind": "village", "label": "Gresigny-Sainte-Reine", "at": [4.50158, 47.55599]},
        ],
    )
