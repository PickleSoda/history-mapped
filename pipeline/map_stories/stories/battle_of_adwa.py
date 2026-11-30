"""Battle of Adwa, 1 March 1896 — map story builder.

Anchors: Adwa town and Abba Garima monastery from OSM (places); Sauria camp from the
Wikidata P625 of the battle (38.973, 14.019). Hills Rajo, Belah, Semaiata, Kidane Mehret and the
Mariam Shewito valley are not found by `places` near the real field, so they are placed where
the mainstream reconstruction implies (all conjectural), roughly 4-10 km S/SE of Adwa.
Orientation: Italians marched north (night 28 Feb-1 Mar) from Sauria in three parallel columns,
Albertone left (west), Arimondi centre, Dabormida right (east), Ellena reserve behind Arimondi;
the Ethiopians came down from the Adwa camps facing south/south-east. Dabormida drifted east
into the Mariam Shewito valley; Albertone strayed north-west toward Abba Garima.
Sources: Wikipedia (Battle of Adwa) via research tool.
"""
from pipeline.map_stories.geo import local, offset
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (38.945, 14.110)
P = local_frame(ANCHOR)
ADWA = (38.89116, 14.16707)
GARIMA = (38.95246, 14.16036)
SAURIA = (38.97333, 14.01889)

RIDGE_RAJO_BELAH = [list(p) for p in [P(-900, -300), P(100, -250), P(1100, -450), P(2200, -650)]]
KIDANE_MEHRET_RIDGE = [list(p) for p in [P(-2900, 1900), P(-2200, 1700), P(-1500, 1600)]]
APPROACH_ROAD = [list(p) for p in [SAURIA, P(2800, -6500), P(1800, -3000), P(300, 0), ADWA]]


def ring(c, rx, ry, rot=0):
    from pipeline.map_stories.geo import ellipse
    return ellipse(c, rx, ry, rot)


def build() -> dict:
    st = Story()

    # --- 1 camps
    st.step("camps", "Two armies, one valley", "Late February 1896", """
        The Italian army under Baratieri lay dug in at Sauria, short of food and under pressure from Rome to
        act. Some 26 kilometres away, around Adwa, the Ethiopian host of Menelik II had gathered, tens of
        thousands strong, followed by as many camp followers and living off the land. Italian intelligence
        wrongly reported the Ethiopians scattered across the hills, foraging. Baratieri decided on a night
        march to seize high ground from which to meet the Ethiopians. Unknown to him, Menelik's army had
        exhausted what the local peasants could supply, and the emperor planned to break camp.""")
    st.put("it-albertone", at=P(1700, -9600), facing=0, width=450, depth=80, state="ready")
    st.put("it-arimondi", at=P(2800, -9500), facing=0, width=400, depth=80, state="ready")
    st.put("it-dabormida", at=P(3800, -9300), facing=0, width=500, depth=90, state="ready")
    st.put("it-ellena", at=P(2800, -10300), facing=0, width=350, depth=80, state="ready")
    st.put("it-baratieri", at=P(2800, -9900), facing=0, width=40, depth=40)
    st.put("et-menelik", at=P(-5200, 5300), facing=180, width=900, depth=300, state="ready")
    st.put("et-taytu", at=P(-6400, 6200), facing=180, width=300, depth=120, state="ready")
    st.put("et-makonnen", at=P(-2300, 5500), facing=180, width=700, depth=300, state="ready")
    st.put("et-alula", at=P(-3900, 6800), facing=180, width=600, depth=250, state="ready")
    st.put("et-mikael", at=P(-4500, 4400), facing=180, width=600, depth=250, state="ready")
    st.put("et-tekle", at=P(-6800, 4700), facing=180, width=300, depth=150, state="ready")

    # --- 2 night march
    st.step("night-march", "The night march", "Night of 29 February to 1 March", """
        By night Dabormida, Arimondi and Albertone set off in three columns, with Ellena's reserve
        following behind; according to David Levering Lewis, the plan called for the columns to march in
        parallel to the crests of three mountains. Moonlight helped the march, but
        the maps were based on local accounts and the guides' names for passes did not match the paper. The
        brigades were meant to support each other by crossfire; instead they strung out over broken ground, and
        contact between columns was soon lost.""")
    st.put("it-dabormida", at=P(3300, -4500), move="march")
    st.put("it-arimondi", at=P(1500, -4800), move="march")
    st.put("it-albertone", at=P(-300, -3800), move="march")
    st.put("it-ellena", at=P(1500, -6400), move="march")
    st.put("it-baratieri", at=P(1500, -5400), move="march")

    # --- 3 Albertone strays
    st.step("albertone-strays", "Albertone strays ahead", "2:30 a.m. to dawn", """
        Albertone's brigade took a wrong turn toward the Rebbi Arayeni pass, stopped for half an hour at the
        Kidane Mehret pass around 3:30, then pressed on at a brisk pace, misled by the confusion between the
        pass on the map and the Enda Kidane Mehret of the guides. By dawn he stood far in advance of the
        others, cut off from the army. At the start of the day Awalom of Enticho, an Ethiopian informant
        working as Baratieri's interpreter, reported the Italian movements to Ras Alula, who alerted the
        commanders facing Albertone.""", conjectural=True)
    st.put("it-albertone", at=P(-1500, 2900), move="advance", conjectural=True)
    st.put("it-arimondi", at=P(1000, -1000), move="advance", conjectural=True)
    st.put("it-dabormida", at=P(3300, -1700), move="advance", conjectural=True)
    st.put("it-ellena", at=P(1000, -2800), move="advance", conjectural=True)
    st.put("it-baratieri", at=P(900, -1900), move="advance")
    st.note(P(-1500, 3900), "Albertone ahead and isolated", "label", conjectural=True)

    # --- 4 first clash
    st.step("first-clash", "The Ethiopians strike Albertone", "c. 6 a.m.", """
        Albertone's vanguard, the 1st Native Battalion, met Ethiopian outposts near Enda Mikael and was charged
        by men pouring from the Enda Garima and Gessoso heights. The shock hit the second line too and pushed
        Albertone back to the western slopes of Semaiata. Two mountain batteries stayed forward with orders to
        hold to the last, and were overrun, their commanders killed. Columns under Tekle Haymanot, Mikael,
        Makonnen, Olie and the Wagshum came into action.""", conjectural=True)
    st.put("it-albertone-guns", at=P(-2200, 2600), facing=0, width=120, depth=60, state="engaged")
    st.put("it-albertone", at=P(-1700, 2200), move="retreat", state="engaged", conjectural=True)
    st.put("et-alula", at=P(-3000, 4200), facing=150, width=800, depth=250, move="attack", state="engaged")
    st.put("et-mikael", at=P(-4200, 3200), facing=140, width=700, depth=250, move="advance", state="engaged")
    st.put("et-tekle", at=P(-5200, 3600), facing=150, width=400, depth=150, move="advance")
    st.put("et-makonnen", at=P(-700, 5000), facing=150, width=800, depth=300, move="advance")
    st.put("et-menelik", at=P(-4800, 4500), facing=150, width=900, depth=300, move="advance")
    st.put("et-taytu", at=P(-5600, 5300), facing=150, move="advance")
    st.note(P(-2400, 2700), "Two batteries overrun", "clash")

    # --- 5 Dabormida drifts
    st.step("dabormida-drifts", "Dabormida drifts away", "7 to 9 a.m.", """
        To ease the pressure on Albertone, Baratieri ordered Dabormida to swing south-west and Arimondi to
        turn left toward Mount Rajo. Dabormida instead pushed into the deep Mariam Shewito valley, moving away
        to the right, and a gap of about two miles opened between his brigade and the rest. Ras Makonnen
        lunged into the gap, and the two forces met in the valley, where Dabormida's brigade fought off four
        attacks. Menelik and Taytu arrived on the field at eight, but remained in reserve.""", conjectural=True)
    st.put("it-dabormida", at=P(4600, 1900), facing=20, width=900, depth=250, move="advance", state="engaged", conjectural=True)
    st.put("et-makonnen", at=P(3300, 3600), facing=190, width=900, depth=300, move="attack", state="engaged")
    st.put("it-arimondi", at=P(900, -300), facing=330, width=500, depth=100, move="advance", conjectural=True)
    st.put("et-alula", at=P(-3200, 3600), state="engaged")
    st.put("it-albertone", state="engaged")
    st.note(P(3000, 500), "Gap of about two miles", "label", conjectural=True)
    st.pin("it-baratieri", "it-arimondi")

    # --- 6 Albertone routs
    st.step("albertone-routed", "Menelik releases the reserve", "8 to 8:30 a.m.", """
        Fitawrari Gebeyehu led a frontal charge and was killed by a machine gun; his men fell back, which
        steadied Albertone's men, and Menelik, shaken by the losses, thought of retreat. Empress Taytu and Ras
        Mengesha urged him to throw in his reserve of 25,000 men. His guard struck the Italians head-on, while
        Taytu's troops attacked on the right and Mikael's on the left. At 8:30 Albertone's brigade was outflanked and its fighting retreat became a rout. The covering
        batteries were taken, Major De Rosa fell, and Albertone, his mule hit, was captured.""", conjectural=True)
    st.put("it-albertone", at=P(-300, 300), move="rout", state="routed", conjectural=True)
    st.put("it-albertone-guns", state="destroyed")
    st.put("et-menelik", at=P(-2300, 2200), facing=140, width=1100, depth=300, move="charge", state="engaged")
    st.put("et-taytu", at=P(-3500, 2400), facing=140, width=300, depth=120, move="flank", state="engaged")
    st.put("et-mikael", at=P(-1400, 3500), facing=170, move="flank")
    st.note(P(-1300, 1900), "Albertone captured", "capture", conjectural=True)

    # --- 7 centre attacked
    st.step("arimondi-attacked", "Arimondi's hills under attack", "9 to 11 a.m.", """
        The victorious Ethiopians swept down on Arimondi and split in two. One column attacked Mount Belah,
        held by Stevani's Bersaglieri, while the other struck the junction of Mount Rajo and Kidane Meret held
        by Galliano's 3rd Native Battalion. A force of some 25,000 men, Shewans and part of the guard,
        unexpectedly occupied the rocky spur of Zeban Daaro north-west of Belah and outflanked the Italian
        right. Stevani sent two Bersaglieri companies to retake it, but only 40 men managed to scale the rock
        face, and they were swept away.""", conjectural=True)
    st.put("it-stevani", at=P(1900, -800), facing=330, width=300, depth=60, state="engaged", conjectural=True)
    st.put("it-galliano", at=P(-700, -250), facing=330, width=250, depth=60, state="engaged", conjectural=True)
    st.put("it-arimondi", at=P(900, -600), state="engaged")
    st.put("et-menelik", at=P(500, 800), facing=160, width=1200, depth=350, move="attack", state="engaged")
    st.put("et-mikael", at=P(-1900, 800), facing=140, width=700, depth=250, move="attack", state="engaged")
    st.put("et-taytu", at=P(-2200, 1700), facing=140, move="advance", state="engaged")
    st.put("it-albertone", at=P(300, -1000), move="retreat", state="routed", conjectural=True)
    st.note(P(1000, 900), "Zeban Daaro spur taken", "clash", conjectural=True)

    # --- 8 centre collapses
    st.step("centre-collapses", "The centre collapses", "c. 11 a.m. to noon", """
        On the far left Galliano's battalion collapsed, ten of its twenty-three officers killed and only about
        three hundred men surviving; according to eyewitnesses, Galliano was captured and executed. Baratieri called on Ellena's reserve,
        but only five of its companies were free, and Colonel Nava's 5th Regiment with Menini's Alpini was
        overwhelmed. Pressed in front and outflanked on both sides, Arimondi's brigade gave way about noon, and
        Baratieri ordered a general retreat toward Adi Ugri and Adi Keyh.""", conjectural=True)
    st.put("it-galliano", state="destroyed")
    st.put("it-ellena", at=P(1100, -1900), facing=330, width=450, depth=90, move="advance", state="engaged", conjectural=True)
    st.put("it-arimondi", state="wavering")
    st.put("it-stevani", state="wavering")
    st.put("et-menelik", at=P(400, 100), facing=170, move="attack", state="engaged")
    st.put("et-mikael", at=P(-1000, -300), facing=150, move="attack", state="engaged")
    st.note(P(-600, -700), "Galliano killed after battalion breaks", "death", conjectural=True)

    # --- 9 retreat and pursuit
    st.step("retreat-pursuit", "Retreat and pursuit", "Noon to 3 p.m.", """
        The retreat was poorly coordinated, since orders could not reach the broken line, and only a few units
        kept discipline. As the army dissolved, the Oromo cavalry of Ras Mikael charged forward and rode down
        the fugitives. Barely a hundred Alpini under Captain Cella formed a rearguard and were annihilated,
        buying time for the rest. Between 2:30 and 3 p.m. Colonel Brusati built another rearguard on a height
        between Yeha and Kokma, and the Italian retreat continued through the night until 3 a.m.""", conjectural=True)
    st.put("it-arimondi", at=P(1500, -4400), facing=180, move="retreat", state="routed", conjectural=True)
    st.put("it-stevani", at=P(2400, -3800), facing=180, move="retreat", state="routed", conjectural=True)
    st.put("it-ellena", at=P(500, -4600), facing=180, move="retreat", state="routed", conjectural=True)
    st.put("et-mikael", at=P(900, -2800), facing=180, width=700, depth=250, move="pursuit", state="engaged", conjectural=True)
    st.put("et-menelik", at=P(500, -900), facing=180, move="pursuit", conjectural=True)
    st.note(P(1000, -2000), "Cella's Alpini rearguard destroyed", "death", conjectural=True)

    # --- 10 Dabormida
    st.step("dabormida-falls", "Dabormida's last attack", "10 a.m. to evening", """
        In the valley, De Vito's native battalion ran short of ammunition and broke around ten, and the
        Ethiopian pressure grew from eleven. Dabormida, wounded but reportedly still hopeful, sent a message at
        one o'clock that never reached Baratieri. As the victors from the centre moved into the valley, he led a
        final charge with the cry of Forward Savoy; it was thrown back and Airaghi was mortally wounded. Trying
        to withdraw, the brigade found the plain filled with Ethiopians. Rayneri's company held the pass to the
        Erara heights so that many could escape. Dabormida disappeared in the last stages of the fighting, and
        the battle ended with the fall of his column; in the evening its survivors, now under Colonel Ragni,
        began their final retreat.""", conjectural=True)
    st.put("et-makonnen", at=P(4300, 3000), facing=200, width=1000, depth=300, move="attack", state="engaged")
    st.put("et-menelik2", at=P(3100, 600), start=P(1000, 1500), facing=60, width=700, depth=250, move="flank", state="engaged", conjectural=True)
    st.put("it-dabormida", at=P(4300, 1700), facing=190, move="attack", state="routed", conjectural=True)
    st.note(P(4900, 700), "Rayneri holds the way to Erara", "event", conjectural=True)

    # --- 11 aftermath
    st.step("aftermath", "A victory that held", "Evening, 1 March 1896", """
        In Paul B. Henze's words, Baratieri's army had been completely annihilated, while Menelik's remained
        intact as a fighting force. Some six thousand Italian and colonial troops were killed and around 3,800
        captured, against Ethiopian losses estimated at four to seven thousand killed. Menelik did not pursue
        into Eritrea; Harold Marcus notes that his army was restive after its long service in the field, short
        of rations, and facing the coming rains. He limited his demands to little more than the abrogation of
        the Treaty of Wuchale. Italy signed the Treaty of Addis Ababa,
        recognised Ethiopian independence, and Crispi's government fell.""")
    st.put("it-ellena", at=P(500, -7000), move="retreat", state="routed", conjectural=True)
    st.put("it-arimondi", at=P(1300, -7400), move="retreat", conjectural=True)
    st.put("it-stevani", at=P(2300, -7000), move="retreat", conjectural=True)
    st.hide("it-albertone")
    st.put("et-menelik", at=P(500, -900), state="ready")
    st.put("et-mikael", at=P(900, -2800), state="ready")
    st.put("et-makonnen", at=P(4300, 3000), state="ready")

    return st.doc(
        slug="battle-of-adwa", kind="battle",
        entity={"name": "Battle of Adwa", "wikidata": "Q302519"},
        title="Battle of Adwa", date_label="1 March 1896", year=1896,
        intro="""On 1 March 1896 an Italian colonial army of roughly fifteen to eighteen thousand men marched
        by night toward the Ethiopian camps near Adwa, hoping to seize high ground from which to meet a host
        that outnumbered it several times over. Bad maps, poor reconnaissance and columns that soon lost touch
        with one another turned the march into disaster. Albertone's
        brigade strayed ahead and was crushed, Dabormida's drifted into a side valley, and the centre under
        Arimondi was outflanked and broken by the combined Ethiopian regional armies under Emperor Menelik II,
        Empress Taytu and the great rases. Historians often place it among the most notable military reverses
        suffered by European powers during the Scramble for Africa. Positions of hills and valleys are
        reconstructed.""",
        outcome="Decisive Ethiopian victory; Italy recognised Ethiopian independence in the Treaty of Addis Ababa.",
        uncertainty="""Only Adwa and Abba Garima are fixed points; the Sauria camp, the hills, the Mariam Shewito valley
        and all unit positions are reconstructions. Baratieri's council of war and decision to attack are dated to 28 February in some accounts and to the evening of
        29 February in another. The columns left at about 9 p.m. with Ellena an hour behind, or at
        9:30 p.m. on 29 February with Ellena three hours behind; one account has the troops set out shortly
        after midnight. Albertone's brigade broke at 8:30 a.m. or about 10:30, and the general retreat is put at about noon or at 12:30. One account has
        Dabormida veer right, away from the army; another has him march west into the valley about three miles
        north of Albertone. Galliano's battalion is placed on the Italian left in one account and on
        Arimondi's right flank in another. Harold Marcus puts the Italian combat force at 14,519, David
        Levering Lewis at 17,770; Ethiopian estimates run from 73,000 to over 100,000, the higher figure from
        Pétridè and Pankhurst. George Berkeley records 6,133 killed on the Italian side, about 2,000 ascari
        and 954 permanently missing among them, and 7,000 Ethiopians killed; Richard Caulk gives 5,900 dead,
        1,000 of them askari, and, citing contemporary figures, 3,886 Ethiopians killed. The circumstances of Dabormida's death
        remain unclear; the journalist Augustus Wylde recorded a warrior's account of shooting him.""",
        sources=[{"title": "Battle of Adwa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Adwa", "kind": "web"},
                 {"title": "First Italo-Ethiopian War — Wikipedia", "url": "https://en.wikipedia.org/wiki/First_Italo-Ethiopian_War", "kind": "web"},
                 {"title": "Vittorio Dabormida — Wikipedia", "url": "https://en.wikipedia.org/wiki/Vittorio_Dabormida", "kind": "web"},
                 {"title": "Matteo Albertone — Wikipedia", "url": "https://en.wikipedia.org/wiki/Matteo_Albertone", "kind": "web"},
                 {"title": "Giuseppe Arimondi — Wikipedia", "url": "https://en.wikipedia.org/wiki/Giuseppe_Arimondi", "kind": "web"},
                 {"title": "Oreste Baratieri — Wikipedia", "url": "https://en.wikipedia.org/wiki/Oreste_Baratieri", "kind": "web"}],
        sides=[
            {"id": "a", "name": "Ethiopian Empire", "color": "#15803d",
             "polity": {"name": "Ethiopian Empire", "wikidata": "Q207521"},
             "commanders": [
                 {"name": "Menelik II", "wikidata": "Q244748", "role": "Emperor"},
                 {"name": "Taytu Betul", "wikidata": "Q298216", "role": "Empress"},
                 {"name": "Makonnen Wolde Mikael", "wikidata": "Q2564998", "role": "Ras of Harar"},
                 {"name": "Mikael of Wollo", "wikidata": "Q752011", "role": "Ras"},
                 {"name": "Ras Alula", "wikidata": "Q2625892", "role": "Tigrayan commander"},
                 {"name": "Tekle Haymanot of Gojjam", "wikidata": "Q2898447", "role": "Negus"}],
             "strength": "73,000 to over 100,000", "losses": "3,886-7,000 killed"},
            {"id": "b", "name": "Kingdom of Italy", "color": "#1d4ed8",
             "polity": {"name": "Kingdom of Italy", "wikidata": "Q172579"},
             "commanders": [
                 {"name": "Oreste Baratieri", "wikidata": "Q733360", "role": "Commander"},
                 {"name": "Vittorio Dabormida", "wikidata": "Q4015337", "role": "Right column"},
                 {"name": "Giuseppe Arimondi", "wikidata": "Q3770019", "role": "Centre column"},
                 {"name": "Giuseppe Ellena", "wikidata": "Q63872448", "role": "Reserve"},
                 {"name": "Matteo Albertone", "wikidata": "Q3852053", "role": "Left column"}],
             "strength": "14,519 to 17,770", "losses": "about 6,000 killed; 3,865 captured"},
        ],
        units=[
            {"id": "it-albertone", "side": "b", "kind": "infantry", "label": "Albertone's native brigade", "strength": "4,339 rifles", "strength_n": 4339},
            {"id": "it-albertone-guns", "side": "b", "kind": "artillery", "label": "Native brigade batteries", "strength": "14 guns"},
            {"id": "it-arimondi", "side": "b", "kind": "infantry", "label": "Arimondi's brigade", "strength": "3,324 rifles", "strength_n": 3324},
            {"id": "it-stevani", "side": "b", "kind": "light_infantry", "label": "Bersaglieri at Belah", "strength": "two battalions"},
            {"id": "it-dabormida", "side": "b", "kind": "infantry", "label": "Dabormida's brigade", "strength": "4,833 rifles", "strength_n": 4833},
            {"id": "it-ellena", "side": "b", "kind": "infantry", "label": "Ellena's reserve", "strength": "3,032 rifles", "strength_n": 3032},
            {"id": "it-galliano", "side": "b", "kind": "infantry", "label": "3rd Native Battalion", "strength": "one battalion"},
            {"id": "it-baratieri", "side": "b", "kind": "commander", "label": "Baratieri"},
            {"id": "et-menelik", "side": "a", "kind": "infantry", "label": "Menelik's Shewan army", "strength": "25,000 rifles"},
            {"id": "et-menelik2", "side": "a", "kind": "infantry", "label": "Shewan column in valley", "strength": "part of the Shewan army"},
            {"id": "et-taytu", "side": "a", "kind": "infantry", "label": "Taytu's Semien troops", "strength": "3,000 rifles", "strength_n": 3000},
            {"id": "et-makonnen", "side": "a", "kind": "infantry", "label": "Makonnen's Harar army", "strength": "15,000 rifles", "strength_n": 15000},
            {"id": "et-alula", "side": "a", "kind": "infantry", "label": "Alula and Mengesha (Tigray)", "strength": "12,000 rifles"},
            {"id": "et-mikael", "side": "a", "kind": "cavalry", "label": "Mikael's Wollo and Oromo", "strength": "6,000 rifles, 5,000 horse"},
            {"id": "et-tekle", "side": "a", "kind": "infantry", "label": "Tekle Haymanot (Gojjam)", "strength": "5,000 rifles", "strength_n": 5000},
        ],
        terrain=[
            {"id": "adwa", "kind": "town", "label": "Adwa", "at": list(ADWA)},
            {"id": "garima", "kind": "building", "label": "Abba Garima monastery", "at": list(GARIMA)},
            {"id": "sauria", "kind": "camp", "label": "Italian camp (Sauria)", "area": ring(SAURIA, 500, 400), "conjectural": True},
            {"id": "road", "kind": "road", "label": "Track from Sauria", "line": APPROACH_ROAD, "conjectural": True},
            {"id": "rajo-belah", "kind": "ridge", "label": "Rajo and Belah heights", "line": RIDGE_RAJO_BELAH, "conjectural": True},
            {"id": "kidane", "kind": "ridge", "label": "Kidane Mehret heights", "line": KIDANE_MEHRET_RIDGE, "conjectural": True},
            {"id": "shewito", "kind": "field", "label": "Mariam Shewito valley", "area": ring(P(4400, 2200), 1300, 900, 20), "conjectural": True},
        ],
    )
