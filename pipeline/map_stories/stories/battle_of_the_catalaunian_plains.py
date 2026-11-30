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
    HC = SAINT_LYE

    # 1
    st.step("pursuit", "Attila falls back, Aetius follows", "Mid-June 451", """
        Attila had reached Orleans before June and besieged it, but the coalition Aetius and the Visigothic king
        Theodoric gathered came up to that city on 14 June, and Attila broke off his final assault and drew away.
        Aetius followed, while Attila set up delaying actions along his route to keep the pursuer from catching him
        before he reached a suitable battlefield. The two hosts finally met on the Catalaunian Plains on about
        20 June. Simon MacDowall places the battle on a ridge at Montgueux, just west of Troyes, with the Roman camp
        at Fontvannes and Attila's camp at Saint-Lye. The site is not certain.""")
    st.put("rom-host", at=FONTVANNES, facing=70, conjectural=True)
    st.put("hun-host", at=SAINT_LYE, facing=235, conjectural=True)

    # 2
    st.step("skirmish", "The night skirmish", "Night before the battle", """
        According to Jordanes, the night before the main fight some Franks serving with the Romans ran into a band
        of Gepids loyal to Attila and fought a skirmish with them. Jordanes records 15,000 dead on either side, a
        number that cannot be verified.""")
    mp = [3.937, 48.320]
    st.put("franks-skirm", at=A(250, 500, mp), facing=70, width=250, depth=60, state="engaged", conjectural=True)
    st.put("gepid-skirm", at=A(70, 500, mp), facing=250, width=250, depth=60, state="engaged", conjectural=True)
    st.note(mp, "Franks and Gepids clash in the dark", "clash", conjectural=True)

    # 3
    st.step("deployment", "Both sides deploy for the day", "Morning to c. 14:30", """
        Ian Hughes argues that both armies spent the day carefully deploying their coalitions. Jordanes describes
        a plain that rose by a sharp slope to a ridge dominating the field. In his account the Romans took the
        left, the Visigoths the right, and Sangiban's Alans, whose loyalty he doubted, were placed in the middle
        where they could not desert. Facing them, in Hughes's reading, Attila held the centre with his own Huns,
        with his subject peoples on the wings: Amali Goths under Valamir and his brothers opposite the Visigoths,
        and Ardaric's Gepids opposite the Romans. Tradition has Attila wait until the ninth hour, about 2:30 pm,
        so that nightfall would help his men escape if they were beaten; Hughes puts the late start down to the
        long deployment.""")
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
        Jordanes says the Huns first seized the right side of the ridge and the Romans the left, with the crest
        between them still unoccupied. Attila's forces then tried to take the ridge but were beaten to it by the
        Romans under Aetius and the Goths under Theodoric's son Thorismund. In one account Thorismund's contingent
        captured a summit that seems to have stretched along the whole left flank of the Ostrogoths and Huns. The
        ridge became the centre of the battle.""")
    st.put("rom-army", at=A(315, 900, A(45, 20)), facing=45, move="advance", conjectural=True)
    st.put("vis-thor", at=A(135, 450, A(45, 20)), facing=45, move="advance", conjectural=True)
    st.put("hun-centre", at=A(45, 250), facing=225, move="advance", conjectural=True)
    st.put("amali", at=A(135, 1100, A(45, 20)), facing=225, move="advance", conjectural=True)

    # 5
    st.step("romans-left", "Romans and Gepids on the left", "Afternoon", """
        In Ian Hughes's reading of Jordanes, Attila's forces reached the far right of the ridge first, before the
        Visigoths could take it. Aetius's Romans then arrived on the left side of the ridge and threw back the
        Gepids as they came up.""")
    st.put("gepids", at=A(45, 250, A(315, 1100)), facing=225, move="advance", conjectural=True)
    st.put("rom-army", facing_off(st.pl("gepids"), depth=40, gap=4), move="attack", state="engaged", conjectural=True)
    st.put("gepids", state="engaged")

    # 6
    st.step("centre", "Pressure on the Alans", "Afternoon", """
        In the middle Sangiban's Alans faced Attila and his own Huns. Accounts of this fight differ. In one, the
        Alans bore the main brunt of the Hunnic assault and the Huns prevailed over them, while the Goths were able
        to outflank the Huns. Ian Hughes argues instead that the Alans, skilled horsemen who knew how to fight
        alongside Romans, were put in the centre on purpose, and that with Thorismund's Visigoths they fought their
        way up and held the centre of the ridge against Attila.""")
    st.put("hun-centre", facing_off(st.pl("alans"), depth=50, gap=4), move="attack", state="engaged", conjectural=True)
    st.put("alans", state="engaged", conjectural=True)
    st.put("hun-allies", at=A(45, 250, A(315, 400)), facing=225, move="advance", conjectural=True)

    # 7
    st.step("theodoric", "Theodoric falls", "Afternoon", """
        On the right the Visigoths attacked the Amali Goths serving Attila; Hughes describes this final phase as a
        Gothic attempt to take the right side of the ridge. Theodoric was killed while leading his men against
        them. Jordanes gives two versions: he was thrown from his horse and trampled to death by his own advancing
        men, or he was speared by the Amali Andag. Jordanes was notary to Andag's son, so even if untrue, the
        second version was certainly a proud family tradition. According to Jordanes, the Visigoths did not notice
        that their king had fallen.""")
    st.put("vis-main", facing_off(st.pl("amali"), depth=50, gap=4), move="attack", state="engaged", conjectural=True)
    st.put("amali", state="engaged")
    st.put("theodoric", state="killed")
    st.note(A(225, 120, A(135, 1100, A(45, 20))), "Theodoric killed", "death", conjectural=True)

    # 8
    st.step("wheel", "The Goths wheel on Attila", "Before nightfall", """
        Jordanes claims the Visigoths then outstripped the Alans beside them and fell on Attila's own Hunnic
        household troops. Hughes has Thorismund find Attila's place in the Hunnic line and attack the centre,
        nearly killing Attila himself. Attila was forced to take refuge in his camp, which he had fortified with
        wagons, and the Romano-Gothic charge apparently swept on past it in pursuit. Schultheis reads Jordanes as
        saying that the Hunnic centre was already falling back before Thorismund charged.""")
    attila_from = st.at("attila")
    st.put("vis-thor", at=A(0, 250, A(45, 20)), facing=0, move="flank", state="engaged", conjectural=True)
    st.put("vis-main", at=A(45, 500), facing=330, move="flank", conjectural=True)
    st.put("hun-centre", at=A(bearing(O, HC), 1500), facing=bearing(O, HC), move="retreat", state="routed",
           conjectural=True)
    st.put("alans", state="ready", at=A(225, 380))
    st.put("hun-camp", frame=True, state="ready", conjectural=True)
    st.put("attila", at=HC, move="retreat", start=attila_from, conjectural=True)

    # 9
    st.step("night", "Night: Thorismund wanders into the Hun camp", "Night", """
        When night fell Thorismund, returning toward friendly lines, entered Attila's wagon camp by mistake. He was
        wounded in the melee that followed before his followers could rescue him. Darkness also separated Aetius
        from his own men; fearing that disaster had befallen them, he spent the rest of the night with his Gothic
        allies.""")
    aetius_from = st.at("aetius")
    st.put("vis-thor", at=A(215, 250, HC), facing=45, move="pursuit", conjectural=True)
    st.put("rom-army", at=A(225, 300), facing=45, move="march", state="ready", conjectural=True)
    st.put("rom-aux", state="ready")
    st.put("aetius", at=A(225, 200, A(45, 500)), move="march", start=aetius_from, conjectural=True)
    st.put("amali", at=A(120, 500, HC), facing=45, move="retreat", state="ready", conjectural=True)
    st.put("hun-allies", at=A(250, 450, HC), facing=45, move="retreat", state="ready", conjectural=True)
    st.put("gepids", at=A(330, 500, HC), facing=45, move="retreat", state="ready", conjectural=True)
    st.put("hun-centre", at=A(45, 350, HC), facing=225, move="retreat", state="wavering", conjectural=True)
    st.note(A(225, 250, HC), "Thorismund wounded in Hun camp", "clash", conjectural=True)

    # 10
    st.step("siege", "The morning after", "The next day", """
        At daylight the field was "piled high with bodies and the Huns did not venture forth". The Goths and
        Romans met to decide their next move. Knowing that Attila was low on provisions and, in Jordanes's words,
        "hindered from approaching by a shower of arrows", they began to besiege his camp. Jordanes says that
        Attila heaped up a funeral pyre of horse saddles, ready to throw himself into the flames rather than fall
        into the hands of his foes.""")
    st.put("rom-army", at=A(225, 1300, HC), facing=45, move="march", state="ready", conjectural=True)
    st.put("aetius", at=A(225, 1500, HC), move="march", conjectural=True)
    st.put("vis-main", at=A(215, 1700, HC), facing=45, move="march", conjectural=True)
    st.put("vis-thor", at=A(215, 450, HC), facing=45, move="march", conjectural=True)
    st.note(HC, "Attila's wagon fort; saddle pyre", "event", conjectural=True)

    # 11
    st.step("aftermath", "Theodoric's body is found", "The next day and after", """
        While Attila was besieged, the Visigoths searched for Theodoric and after a long search found him where
        the dead lay thickest; they carried his body away with heroic songs in sight of the enemy. Thorismund
        wanted to storm Attila's camp, but Aetius dissuaded him and, according to Jordanes, persuaded him to hurry
        home and secure the throne before his brothers could. Thorismund returned to Toulouse and became king
        without resistance, and the Huns were allowed to go. Historians still argue whether to call this a Roman
        victory or an indecisive result.""")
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
            Visigothic king Theodoric I, met Attila's Huns and their subject peoples in Gaul. The place is called
            the Catalaunian Plains, perhaps near Troyes, and is disputed. The battle began in the afternoon over a
            ridge and went on into the dark. Theodoric died, Attila retreated to a camp of wagons, and both sides
            spent the night in confusion. The next day the Huns did not come out, and then they went home.
            Historians generally see the siege of Orleans, which Attila broke off as the coalition approached, as
            the decisive moment of the campaign; the battle was fought as he was already leaving Gaul.""",
        outcome="Inconclusive: Theodoric was killed and Attila, already retreating, went home. Historians still "
                "dispute whether it was a Roman victory or an indecisive result.",
        uncertainty="""The site is unknown. Scholars place it near Chalons-en-Champagne or Troyes; Hodgkin
            proposed Mery-sur-Seine and Richardot La Cheppe, north of Chalons. Positions follow Simon
            MacDowall's proposal of the Montgueux ridge, with camps at Fontvannes and Saint-Lye. The date of about
            20 June was first proposed by J. B. Bury and since accepted by many; some authors have proposed
            the first week of July or 27 September. Formation positions, the ridge outline and the order and timing of
            phases after the ninth hour are reconstructions. One account has the coalition reach Orleans ahead of
            Attila rather than relieve a siege.
            Thorismund's place is disputed: MacDowall puts him on the far right, Ian Hughes between the Alans and
            the main Visigothic body, and another account has a smaller Visigothic force under him on the left.
            Jordanes says the Alans were put in the middle because their loyalty was in doubt; Bernard Bachrach
            calls this bias, Hughes argues they were placed there as skilled cavalry, and Schultheis for their
            effectiveness against the Huns. Mainstream scholarship regards Jordanes's account as distorted; Hyun
            Jin Kim reads it as modelled on Marathon. Army sizes are uncertain and modern
            estimates differ widely. The ancient death tolls, 165,000 in Jordanes and almost 300,000 in Hydatius, are
            implausibly high.""",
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
        ],
    )
