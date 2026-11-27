"""Battle of the Catalaunian Plains, 20 June 451 - map story builder.

Anchors: Montgueux ridge (3.95752, 48.30533, MacDowall 2015 / Girard "les Maures" proposal, the best-researched
location; the site is disputed); Roman camp at Fontvannes and Attila's camp at Saint-Lye (MacDowall). All unit
positions are reconstructed (conjectural). Orientation (Jordanes): the allies hold the south-western slope facing
north-east, Romans on their left (north-west), Visigoths on their right (south-east), Alans under Sangiban in the
middle; the Huns hold the north-eastern slope, Attila and his own Huns in the centre, the Amali Goths on the Hunnic
left facing the Visigoths, Gepids on the Hunnic right. The crest between is empty at first. Source: Wikipedia
article plus Jordanes as summarised there.
"""
from pipeline.map_stories.geo import dest, bearing, distance, ellipse
from pipeline.map_stories.layout import Story, deploy_line, facing_off, local_frame

ANCHOR = (3.95752, 48.30533)
P = local_frame(ANCHOR)
O = P(0, 0)
FONTVANNES = [3.87242, 48.27845]
SAINT_LYE = [4.00206, 48.36134]
TROYES = [4.07463, 48.29716]
MERY = [4.02969, 48.33926]


def A(b, d, c=O):
    return dest(c, b, d)


def aline(c, width, specs, depth=40):
    """Allied line facing 045 centred on c; left (north-west) to right (south-east)."""
    return deploy_line(A(315, width / 2, c), A(135, width / 2, c), specs, depth=depth)


def hline(c, width, specs, depth=40):
    """Hunnic line facing 225; left (south-east) to right (north-west)."""
    return deploy_line(A(135, width / 2, c), A(315, width / 2, c), specs, depth=depth)


def build() -> dict:
    st = Story()
    CA = A(225, 380)
    CH = A(45, 380)
    HC = A(45, 2600)

    # 1
    st.step("pursuit", "Attila falls back, Aetius follows", "Mid-June 451", """
        Attila had reached Orleans before June, but the coalition Aetius and the Visigothic king Theodoric
        gathered came up to that city on 14 June, and the Hunnic king turned away to the north-east. Aetius
        followed, while Attila set up delaying actions on his route to keep the pursuer from catching him before
        he reached ground he liked. The two hosts finally met near Troyes on about 20 June. The ground here follows
        MacDowall's proposal, a ridge at Montgueux, with the Roman camp at Fontvannes and Attila's camp at Saint-Lye.
        The site is not certain.""")
    st.put("rom-host", at=FONTVANNES, facing=70, conjectural=True)
    st.put("hun-host", at=SAINT_LYE, facing=235, conjectural=True)

    # 2
    st.step("skirmish", "The night skirmish", "Night before the battle", """
        According to Jordanes, the night before the main fight some Franks serving with the Romans ran into a band
        of Gepids loyal to Attila, and the two sides fought a hard small battle in the dark. Jordanes gives 15,000
        dead on both sides together, a figure that cannot be checked and is probably inflated. Its place is not
        known; it is drawn between the two camps.""")
    mp = [3.937, 48.320]
    st.put("franks-skirm", at=A(250, 500, mp), facing=70, width=250, depth=60, state="engaged", conjectural=True)
    st.put("gepid-skirm", at=A(70, 500, mp), facing=250, width=250, depth=60, state="engaged", conjectural=True)
    st.note(mp, "Franks and Gepids clash in the dark", "clash", conjectural=True)

    # 3
    st.step("deployment", "Both sides deploy for the day", "Morning to c. 14:30", """
        Both armies spent the day forming up their patchwork of peoples. Jordanes describes a plain that rose by a
        sharp slope to a ridge dominating the field. The Romans took the left, the Visigoths the right, and
        Sangiban's Alans, whose loyalty was doubtful, were set in the middle where they could be watched. The Huns
        occupied the other side, Attila himself with his own Huns in the centre, Amali Goths under Valamir and his
        brothers facing the Visigoths, and Ardaric's Gepids on the other wing. Attila reportedly delayed until the
        ninth hour so that nightfall would cover a retreat.""")
    st.hide("rom-host")
    st.hide("hun-host")
    st.hide("franks-skirm")
    st.hide("gepid-skirm")
    st.place(aline(CA, 3000, [("rom-army", 7), ("rom-aux", 4), ("alans", 4), ("vis-main", 7), ("vis-thor", 3)]),
             state="ready", conjectural=True)
    st.place(hline(CH, 3000, [("amali", 6), ("hun-allies", 6), ("hun-centre", 7), ("gepids", 5)]),
             state="ready", conjectural=True)
    st.put("aetius", at=A(225, 480), facing=45, conjectural=True)
    st.pin("aetius", "rom-army")
    st.put("theodoric", at=A(225, 480), facing=45, conjectural=True)
    st.pin("theodoric", "vis-main")
    st.put("attila", at=A(45, 480), facing=225, conjectural=True)
    st.pin("attila", "hun-centre")
    st.put("hun-camp", at=SAINT_LYE, facing=225, frame=False, conjectural=True)

    # 4
    st.step("ridge", "The race for the crest", "c. 14:30", """
        The crest between the armies was empty. The Huns tried to take it but were outpaced: the Romans under Aetius
        on the left and the Visigoths under Theodoric's son Thorismund on the right climbed the slope first and
        held the high ground on both sides of the centre. Where each body stood on the hill is reconstruction;
        the sources say only that the ridge became the centre of the fighting.""")
    st.put("rom-army", at=A(315, 900, A(45, 20)), facing=45, move="advance", conjectural=True)
    st.put("vis-thor", at=A(135, 1000, A(45, 20)), facing=45, move="advance", conjectural=True)
    st.put("hun-centre", at=A(45, 250), facing=225, move="advance", conjectural=True)
    st.put("amali", at=A(45, 280, A(135, 1050)), facing=225, move="advance", conjectural=True)

    # 5
    st.step("centre", "Pressure on the Alans", "c. 15:00", """
        With the flanks of the allied line on the heights, the centre lay in the hollow below, held by Sangiban's
        Alans between Romans and Goths. Attila's own horsemen came down on them there. Jordanes places the Alans
        in the middle to keep them from deserting, and the ancient sources do not describe their fight in detail;
        the map shows the Alans pushed back and shaken while the wings keep their ground.""")
    st.put("hun-centre", facing_off(st.pl("alans"), depth=50, gap=4), move="attack", state="engaged", conjectural=True)
    st.put("alans", state="wavering", at=A(225, 480), conjectural=True)
    st.put("hun-allies", at=A(45, 250, A(315, 400)), facing=225, move="advance", conjectural=True)
    st.put("gepids", at=A(45, 250, A(315, 1100)), facing=225, move="advance", conjectural=True)

    # 6
    st.step("theodoric", "Theodoric falls", "c. 16:00", """
        On the right the Visigoths met the Amali Goths, who were Ostrogothic kinsmen serving Attila. Theodoric
        was killed while leading his men forward. Jordanes gives two versions: he was thrown from his horse and
        trampled by his own advancing men, or he was speared by the Amali Andag, which was the story told in
        Andag's family. The Visigoths, according to Jordanes, did not notice at once.""")
    st.put("vis-main", facing_off(st.pl("amali"), depth=50, gap=4), move="attack", state="engaged", conjectural=True)
    st.put("amali", state="engaged")
    st.put("theodoric", state="killed")
    st.note(A(135, 900, A(45, 100)), "Theodoric killed", "death", conjectural=True)

    # 7
    st.step("romans-left", "Romans and Gepids on the left", "c. 16:30", """
        On the left Aetius's Romans and their auxiliaries held the upper slope against the Gepids and the Hunnic
        allies. The sources say little here beyond the fact that the Romans and Goths together beat the Huns to the
        high ground, so this contact is the natural result of both wings holding while the centre bent.""")
    st.put("rom-army", facing_off(st.pl("gepids"), depth=40, gap=4), move="attack", state="engaged", conjectural=True)
    st.put("gepids", state="engaged")
    st.put("rom-aux", facing_off(st.pl("hun-allies"), depth=40, gap=4), move="attack", state="engaged", conjectural=True)
    st.put("hun-allies", state="engaged")

    # 8
    st.step("wheel", "The Goths wheel on Attila", "c. 17:30", """
        The Visigoths, driven by the news of their king's death or ignorant of it, out-ran the Alans beside them
        and turned on Attila's own household troops. The Hunnic king was forced to withdraw into his camp, which
        he had ringed with wagons. The Romano-Gothic pursuit rolled past and beyond that line.""")
    st.put("vis-thor", at=A(0, 250, A(45, 20)), facing=0, move="flank", state="engaged", conjectural=True)
    st.put("vis-main", at=A(45, 500), facing=330, move="flank", conjectural=True)
    st.put("hun-centre", at=A(45, 1500), facing=45, move="retreat", state="routed", conjectural=True)
    st.put("alans", state="ready", at=A(225, 380))
    st.put("hun-camp", at=HC, move="march", frame=True, state="ready", conjectural=True)
    st.put("attila", at=HC, move="retreat", start=st.at("attila"), conjectural=True)

    # 9
    st.step("night", "Night: Thorismund wanders into the Hun camp", "Night", """
        When darkness fell Thorismund, returning toward friendly lines, mistook Attila's wagon circle for his own
        camp and blundered in. He was wounded in the scuffle before his followers got him out. Aetius also lost
        contact with his army and, fearing disaster, spent the night among the Goths.""")
    st.put("vis-thor", at=A(215, 250, HC), facing=45, move="pursuit", conjectural=True)
    st.put("rom-army", at=A(225, 300), facing=45, move="retreat", state="ready", conjectural=True)
    st.put("rom-aux", state="ready")
    st.put("aetius", at=A(135, 1100, A(225, 300)), move="march", start=st.at("aetius"), conjectural=True)
    st.put("amali", at=A(120, 500, HC), facing=45, move="retreat", state="ready", conjectural=True)
    st.put("hun-allies", at=A(250, 450, HC), facing=45, move="retreat", state="ready", conjectural=True)
    st.put("gepids", at=A(330, 500, HC), facing=45, move="retreat", state="ready", conjectural=True)
    st.put("hun-centre", at=A(45, 350, HC), facing=225, move="retreat", state="wavering", conjectural=True)
    st.note(A(225, 250, HC), "Thorismund wounded in Hun camp", "clash", conjectural=True)

    # 10
    st.step("siege", "The morning after", "21 June", """
        At daylight the field was piled with bodies and the Huns did not come out. Short of food and harassed by
        arrows, Attila was shut in his wagon fort. The Goths and Romans discussed what to do and began to besiege
        the camp. Jordanes says that Attila piled up a pyre of saddles, ready to burn himself rather than be taken.""")
    st.put("rom-army", at=A(225, 1300, HC), facing=45, move="march", state="ready", conjectural=True)
    st.put("vis-main", at=A(215, 1700, HC), facing=45, move="march", conjectural=True)
    st.put("vis-thor", at=A(215, 450, HC), facing=45, move="march", conjectural=True)
    st.note(HC, "Attila's wagon fort; saddle pyre", "event", conjectural=True)

    # 11
    st.step("aftermath", "Theodoric's body is found", "21 June onward", """
        The Visigoths searched for Theodoric and found him where the dead lay thickest; they carried his body away
        with songs in sight of the enemy. The Huns were allowed to leave. Thorismund went to claim the Visigothic
        throne. Historians still argue whether to call this a Roman victory or an indecisive result.""")
    st.put("vis-main", at=A(250, 3500), facing=225, move="retreat", conjectural=True)
    st.put("vis-thor", at=A(250, 3200), facing=225, move="retreat", conjectural=True)
    st.put("hun-camp", at=A(45, 4500, HC), facing=45, move="retreat", conjectural=True, frame=False)

    ridge = ellipse(O, 1800, 500, rotate=45)
    crest = [list(A(315, 1700)), list(O), list(A(135, 1700))]
    return st.doc(
        slug="battle-of-the-catalaunian-plains", kind="battle",
        entity={"name": "Battle of the Catalaunian Plains", "wikidata": "Q139808"},
        title="Battle of the Catalaunian Plains", date_label="20 June 451", year=451,
        intro="""In June 451 a coalition of Romans and Germanic federates under the general Flavius Aetius, with the
            Visigothic king Theodoric I, met Attila's Huns and their subject peoples in northern Gaul. The place is
            called the Catalaunian Plains, perhaps near Troyes, and is disputed. The battle began late in the
            afternoon over a ridge and went on into the night. Theodoric died, Attila retreated to a camp of wagons,
            and both sides spent the night in confusion. The next day the Huns did not come out, and then they went
            home. It is remembered as the high-water mark of Attila's western campaign.""",
        outcome="Indecisive but strategically favourable to Rome: Theodoric was killed and Attila left Gaul.",
        uncertainty="""The site is unknown; this map follows the Montgueux proposal near Troyes, with other suggestions
            near Chalons and Mery-sur-Seine. Every formation position, the ridge outline, the timing of phases after
            the ninth hour, the contact on the Roman wing, and the location of the camps (Attila's wagon camp is drawn nearer than Saint-Lye from step 8) are reconstructions from
            Jordanes's brief account as summarised by modern authors. Army sizes are not given as numbers because
            modern estimates differ widely.""",
        sources=[{"title": "Battle of the Catalaunian Plains - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Battle_of_the_Catalaunian_Plains", "kind": "web"}],
        sides=[
            {"id": "rome", "name": "Roman-Visigothic coalition", "color": "#b91c1c",
             "polity": {"name": "Western Roman Empire", "wikidata": "Q42834"},
             "commanders": [{"name": "Flavius Aetius", "wikidata": "Q185476", "role": "Roman commander"},
                            {"name": "Theodoric I", "wikidata": "Q110892", "role": "Visigothic king, killed"},
                            {"name": "Thorismund", "wikidata": "Q313079", "role": "Theodoric's son"},
                            {"name": "Sangiban", "wikidata": "Q2855269", "role": "king of the Alans"}],
             "strength": "uncertain; modern estimates vary", "losses": "Theodoric killed; heavy"},
            {"id": "huns", "name": "Huns and allies", "color": "#1d4ed8",
             "polity": {"name": "Hunnic Empire", "wikidata": "Q10295972"},
             "commanders": [{"name": "Attila", "wikidata": "Q36724", "role": "king of the Huns"},
                            {"name": "Valamir", "wikidata": "Q558533", "role": "Amali Goth leader"},
                            {"name": "Ardaric", "wikidata": "Q377507", "role": "king of the Gepids"}],
             "strength": "uncertain; modern estimates vary", "losses": "heavy"},
        ],
        units=[
            {"id": "rom-army", "side": "rome", "kind": "heavy_infantry", "label": "Roman field army"},
            {"id": "rom-aux", "side": "rome", "kind": "infantry", "label": "Franks, Burgundians, auxiliaries"},
            {"id": "alans", "side": "rome", "kind": "light_cavalry", "label": "Alans of Sangiban"},
            {"id": "vis-main", "side": "rome", "kind": "cavalry", "label": "Visigoths of Theodoric"},
            {"id": "vis-thor", "side": "rome", "kind": "cavalry", "label": "Thorismund's Visigoths"},
            {"id": "aetius", "side": "rome", "kind": "commander", "label": "Aetius"},
            {"id": "theodoric", "side": "rome", "kind": "commander", "label": "Theodoric I"},
            {"id": "rom-host", "side": "rome", "kind": "army", "label": "Coalition army"},
            {"id": "franks-skirm", "side": "rome", "kind": "infantry", "label": "Allied Franks"},
            {"id": "amali", "side": "huns", "kind": "cavalry", "label": "Amali Goths"},
            {"id": "hun-allies", "side": "huns", "kind": "infantry", "label": "Rugii, Sciri, Thuringi"},
            {"id": "hun-centre", "side": "huns", "kind": "horse_archers", "label": "Attila's Huns"},
            {"id": "gepids", "side": "huns", "kind": "infantry", "label": "Gepids of Ardaric"},
            {"id": "attila", "side": "huns", "kind": "commander", "label": "Attila"},
            {"id": "hun-camp", "side": "huns", "kind": "camp", "label": "Wagon camp"},
            {"id": "hun-host", "side": "huns", "kind": "army", "label": "Hunnic host"},
            {"id": "gepid-skirm", "side": "huns", "kind": "infantry", "label": "Loyal Gepids"},
        ],
        terrain=[
            {"id": "montgueux", "kind": "hill", "label": "Montgueux ridge", "area": ridge, "conjectural": True},
            {"id": "crest", "kind": "ridge", "label": "Crest", "line": crest, "conjectural": True},
            {"id": "montgueux-v", "kind": "village", "label": "Montgueux", "at": [3.95752, 48.30533]},
            {"id": "fontvannes", "kind": "village", "label": "Fontvannes (Roman camp)", "at": list(FONTVANNES)},
            {"id": "saint-lye", "kind": "village", "label": "Saint-Lye (Hun camp)", "at": list(SAINT_LYE)},
            {"id": "troyes", "kind": "town", "label": "Troyes", "at": list(TROYES)},
            {"id": "mery", "kind": "village", "label": "Mery-sur-Seine", "at": list(MERY)},
        ],
    )
