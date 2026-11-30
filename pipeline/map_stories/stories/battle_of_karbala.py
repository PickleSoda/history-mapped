"""Battle of Karbala, 10 October 680 — map story builder.

Anchors: P625 of the battle (44.03139, 32.61528) and the modern Imam Husayn shrine (OSM, 44.03322, 32.61629),
which tradition links to the camp; the camp is placed there (conjectural). Sources: Wikipedia, "Battle of Karbala"
(Prelude, Journey towards Kufa, Battle, Aftermath), citing al-Tabari, al-Baladhuri, al-Mufid, Madelung.
Orientation (reconstruction): Husayn's camp in the west with tents behind his line and the ditch behind the tents;
his line faces east. The Kufan army stands east of him (the Euphrates lies further east) and faces west. The article says
the Kufans could approach from the front only. Seen facing west, the Kufan right wing (Amr ibn al-Hajjaj) is north
and left wing (Shimr) is south. Husayn's right (Zuhayr) is south, left (Habib) is north. Kufa lies far to the south-east.
"""
from pipeline.map_stories.geo import distance, offset
from pipeline.map_stories.layout import Story, ent, local_frame

SHRINE = (44.03322, 32.61629)
P = local_frame(SHRINE)
KARBALA = [44.01579, 32.59841]


def build() -> dict:
    st = Story()

    # 1
    st.step("arrival", "Husayn's party halts at Karbala", "2 October 680 (2 Muharram)",
            """Husayn left Mecca on 9 September with about fifty men and his family and took the northern desert road toward Kufa.
            South of Kufa his caravan was stopped by al-Hurr ibn Yazid al-Tamimi with a vanguard of about 1,000 men sent by Ibn Ziyad.
            Al-Hurr would not let him enter Kufa or turn back to Medina, and shadowed the caravan northward. On 2 October the
            party set up camp on the plain of Karbala, about 70 km north of Kufa. The position of the camp is a reconstruction
            from the traditional site.""")
    st.put("h-camp", at=P(-60, 0), facing=90, width=140, depth=40, conjectural=True)
    st.put("h-centre", at=P(0, 0), facing=90, width=40, depth=10, conjectural=True)
    st.put("u-hurr", at=P(420, -180), facing=270, width=120, depth=25, strength_n=1000, conjectural=True)

    # 2
    st.step("ibn-saad", "Umar ibn Sa'd arrives", "3 October 680",
            """The next day another Kufan army of about 4,000 men arrived under Umar ibn Sa'd, governor of Ray, who had been sent
            to put down a local rebellion and was then recalled to deal with Husayn. At first he was unwilling to
            fight, but gave way when Ibn Ziyad threatened to take his governorship away. Talks with Husayn followed, and Ibn Sa'd
            reported that Husayn was ready to go back. Shi'a sources say the Kufan army later grew to 30,000.""")
    st.put("u-centre", at=P(420, 0), facing=270, width=220, depth=30, conjectural=True)
    st.put("u-right", at=P(420, 230), facing=270, width=200, depth=30, conjectural=True)
    st.put("u-left", at=P(420, -330), facing=270, width=200, depth=30, conjectural=True)
    st.put("u-hurr", at=P(420, -180), facing=270, width=120, depth=25)
    st.put("u-ibnsaad", at=P(440, 0), conjectural=True)
    st.pin("u-ibnsaad", "u-centre")

    # 3
    st.step("water", "Water is cut off", "After 3 October 680",
            """Ibn Ziyad answered that Husayn must submit or be forced to, and that he and his companions should be kept from the
            Euphrates. Ibn Sa'd placed 500 horsemen on the road to the river. After three days without water, a group of fifty men
            under Husayn's half-brother Abbas reached the river and could fill only twenty water-skins. The direction of the river
            from the camp, and the course of the Euphrates in 680, are not fixed by the sources.""")
    st.put("u-river", at=P(900, 40), facing=270, width=100, depth=20, strength_n=500, conjectural=True)
    st.put("h-water", at=P(40, 0), facing=90, width=40, depth=10, conjectural=True)
    st.put("h-water", at=P(850, -30), move="advance", via=(P(150, 400), P(650, 400)), conjectural=True)
    st.note(P(1000, 120), "Road to the river held by 500 horsemen", "label", conjectural=True)

    # 4
    st.step("night", "Failed talks and the last night", "Up to the evening of 9 October 680",
            """Husayn and Ibn Sa'd met by night, but accounts differ on what Husayn offered; Madelung doubts the reports that he
            offered to submit to Yazid. Ibn Ziyad is reported to have accepted at first and then, persuaded by Shimr, sent him with
            orders to demand Husayn's allegiance once more and to attack if he refused, with command passing to Shimr if Ibn Sa'd
            would not carry out the attack. On the evening of 9 October the Kufans moved
            forward, and Abbas obtained a delay until morning. Husayn told his men they could leave under cover of night; few did.
            Tents were tied together and a ditch behind them was filled with wood.""",
            light="night")
    st.put("h-water", at=P(40, 0), facing=90, state="ready")
    st.put("u-centre", at=P(330, 0), move="advance")
    st.put("u-right", at=P(330, 230), move="advance")
    st.put("u-left", at=P(330, -330), move="advance")
    st.put("u-hurr", at=P(330, -180), move="advance")
    st.put("u-river", at=P(900, 40))
    st.note(P(-150, 0), "Ditch filled with wood", "label", conjectural=True)

    # 5
    st.step("deploy", "Battle positions on the morning of 10 October", "Morning, 10 October 680",
            """After the morning prayer both sides formed up. Husayn gave Zuhayr ibn al-Qayn the right flank, Habib ibn Muzahir the
            left, and his half-brother Abbas the standard. Most accounts give him thirty-two horsemen and forty foot soldiers; some
            sources report forty-five horsemen and a hundred foot soldiers, or a few hundred men in all. Ibn Sa'd had 4,000, or
            30,000 in the Shi'a sources. The wood in the ditch behind the tents was set alight. The line positions are
            reconstructed.""",
            light="dawn")
    st.put("h-water", at=P(0, 0), facing=90, state="ready", width=40, depth=10)
    st.hide("h-water")
    st.put("h-centre", at=P(0, 0), facing=90, width=40, depth=10)
    st.put("h-right", at=P(0, -50), facing=90, width=40, depth=10, label="Right flank (Zuhayr)", conjectural=True)
    st.put("h-left", at=P(0, 50), facing=90, width=40, depth=10, label="Left flank (Habib)", conjectural=True)
    st.put("h-abbas", at=P(-12, 0), conjectural=True)
    st.pin("h-abbas", "h-centre")
    st.put("h-husayn", at=P(-10, 12), conjectural=True)
    st.pin("h-husayn", "h-centre")
    st.put("u-centre", at=P(300, 0), facing=270, width=220, depth=30)
    st.put("u-right", at=P(300, 230), facing=270)
    st.put("u-left", at=P(300, -330), facing=270)
    st.put("u-hurr", at=P(300, -180), facing=270)
    st.put("u-archers", at=P(350, 0), facing=270, width=100, depth=10, strength_n=500, conjectural=True)
    st.put("u-cav", at=P(380, 130), facing=270, width=150, depth=20, conjectural=True)
    st.put("u-shimr", at=P(300, -330), conjectural=True)
    st.pin("u-shimr", "u-left")
    st.put("u-amr", at=P(300, 230), conjectural=True)
    st.pin("u-amr", "u-right")

    # 6
    st.step("defection", "Husayn's speech and al-Hurr's defection", "Morning, 10 October",
            """Husayn addressed the Kufans, recalling that he was Muhammad's grandson and reproaching those who had invited and then
            abandoned him. He asked to be allowed to leave and was told he must first submit to Yazid, which he refused. His speech
            moved al-Hurr ibn Yazid al-Tamimi, who had intercepted him near Qadisiyyah, to cross to his side. Zuhayr ibn al-Qayn
            then tried in vain to dissuade Ibn Sa'd's soldiers from killing Husayn.""")
    st.put("hurr", at=P(300, -140), label="Al-Hurr", conjectural=True)
    st.put("hurr", at=P(25, -95), move="advance", conjectural=True)

    # 7
    st.step("arrows", "Arrow volleys and duels", "Morning, 10 October",
            """Ibn Sa'd's army shot several volleys of arrows, which were followed by duels in which several of Husayn's companions
            were killed. Al-Hurr is reported to have killed two men in single combat and to have been one of the first on Husayn's
            side to fall. The line of the Kufan advance and the length of the exchange are not stated in the sources; the
            positions shown are a reconstruction.""")
    st.put("u-centre", at=P(180, 0), move="advance")
    st.fire("u-centre", P(25, 0), "volleys")
    st.put("hurr", state="killed", conjectural=True)
    st.put("u-right", at=P(180, 230), move="advance")
    st.put("u-left", at=P(180, -330), move="advance")
    st.put("u-hurr", at=P(250, -180), move="advance")
    st.put("u-cav", at=P(260, 130), move="advance")
    st.note(P(80, 40), "Duels between the lines", "clash", conjectural=True)

    # 8
    st.step("wings", "The two Kufan wings are repulsed", "Morning, 10 October",
            """The Kufan right wing under Amr ibn al-Hajjaj attacked Husayn's force and was repulsed. After a pause with more arrow
            fire, Shimr, who led the Umayyad left, attacked as well, and after losses on both sides he too was driven back.
            The size of these actions is not recorded; the small body of Husayn's men held its ground.""")
    st.put("u-right", at=P(70, 130), facing=250, width=120, depth=25, move="attack", state="engaged", conjectural=True)
    st.put("h-left", state="engaged")
    st.put("u-left", at=P(70, -150), facing=290, width=120, depth=25, move="attack", state="engaged", conjectural=True)
    st.put("h-right", state="engaged")
    st.note(P(60, 0), "Both attacks repulsed", "clash", conjectural=True)

    # 9
    st.step("cavalry", "Cavalry attacks and the fight on foot", "Before noon, 10 October",
            """Cavalry attacks followed. Husayn's horsemen resisted hard, and Ibn Sa'd sent in armoured cavalry together with five
            hundred archers. After their horses were hit by arrows, Husayn's cavalrymen dismounted and fought on foot.""")
    st.put("u-right", at=P(200, 130), move="retreat", state="ready")
    st.put("u-left", at=P(200, -150), move="retreat", state="ready")
    st.put("u-cav", at=P(60, 60), facing=270, width=100, depth=20, move="charge", state="engaged", conjectural=True)
    st.put("u-archers", at=P(120, 0), move="advance", state="engaged")
    st.fire("u-archers", P(5, -45), "arrows")
    st.put("h-centre", state="engaged")
    st.put("h-left", state="engaged")
    st.put("h-right", state="engaged")

    # 10
    st.step("tents", "The tents are burned and Husayn's companions are surrounded", "Around noon, 10 October",
            """The Kufans could come at Husayn's force only from the front, so Ibn Sa'd had every tent burned except the one Husayn and
            his family used. The plan backfired, because the flames held up the Umayyad advance for a time.
            After the noon prayer Husayn's companions were surrounded and almost all were killed. His relatives, who had not yet
            fought, then went in: his son Ali al-Akbar, his half-brothers including Abbas, and sons of Aqil, Ja'far and Hasan
            were killed.""")
    st.put("h-camp", state="burning")
    st.put("u-centre", at=P(90, 0), move="advance", state="engaged")
    st.put("u-right", at=P(80, 150), facing=250, move="attack", state="engaged")
    st.put("u-left", at=P(80, -150), facing=290, move="attack", state="engaged")
    st.put("u-hurr", at=P(120, -120), facing=290, state="engaged", move="advance")
    st.put("h-left", state="wavering")
    st.put("h-right", state="wavering")
    st.put("h-abbas", state="killed")
    st.note(P(-60, 0), "Tents set on fire", "event")

    # 11
    st.step("husayn", "The death of Husayn", "Afternoon, 10 October",
            """The Umayyad soldiers hesitated to attack Husayn directly, but as he went toward the river to drink an arrow struck him
            in the mouth. Shimr advanced with foot soldiers and urged the hesitant men on; Husayn was wounded on the hand and
            shoulder, fell, and was stabbed and decapitated; some accounts name Sinan ibn Anas as the one who did it, others
            Shimr. Al-Tabari and al-Baladhuri give no account of
            Abbas's death; al-Mufid says he went to the river with Husayn, became separated, and was surrounded and killed.
            Seventy or seventy-two died on Husayn's side and eighty-eight in Ibn Sa'd's army.""")
    st.put("h-centre", at=P(-20, 0), state="destroyed")
    st.put("h-left", state="destroyed")
    st.put("h-right", state="destroyed")
    st.put("h-husayn", state="killed")
    st.put("u-centre", at=P(20, 0), move="advance", state="engaged")
    st.put("u-shimr", at=P(0, -20), move="advance")
    st.note(P(-5, 0), "Husayn killed", "death")

    # 12
    st.step("aftermath", "Captives sent to Kufa and Damascus", "After the battle, 680",
            """After the battle Husayn's possessions were taken, his body was trampled by horses as Ibn Ziyad had ordered, and the
            bodies of his companions were decapitated. Ibn Sa'd buried his own dead and left. Members of the Banu Asad of Ghadiriya buried the
            headless bodies of Husayn's companions. The women and Ali Zayn al-Abidin, Husayn's surviving son, were taken to
            Ibn Ziyad in Kufa with the heads and then on to Yazid in Damascus.""")
    st.put("captives", at=P(-60, 0), label="Captives and heads", conjectural=True)
    st.put("captives", at=P(1800, -4200), move="march", via=(P(300, -1500),), state="captured", by="umayyad", conjectural=True)
    st.put("u-centre", at=P(300, 0), move="retreat", state="ready", facing=90)
    st.put("u-right", at=P(300, 300), state="ready")
    st.put("u-left", at=P(300, -300), state="ready")
    st.put("u-hurr", at=P(300, -480), state="ready")
    st.put("u-cav", at=P(300, 170), state="ready", width=100)
    st.put("u-archers", at=P(420, 0), state="ready")
    st.note(P(1800, -4000), "Toward Kufa, then Damascus", "label", conjectural=True)

    return st.doc(
        slug="battle-of-karbala", kind="battle",
        entity={"name": "Battle of Karbala", "wikidata": "Q626058"},
        title="Battle of Karbala",
        date_label="10 October 680 (10 Muharram 61 AH)", year=680,
        intro="""On 10 October 680, at Karbala in what is now southern Iraq, the forces of the Umayyad caliph Yazid I fought a small
        army led by Husayn ibn Ali, a grandson of Muhammad. Husayn had refused to pledge allegiance to Yazid and had set out
        from Mecca toward Kufa after its pro-Alid residents wrote inviting him to lead a revolt. Ubayd Allah ibn Ziyad, the new
        governor of Kufa, had crushed the rising there before he arrived. A vanguard of about 1,000 stopped Husayn near
        Qadisiyyah and forced him north to Karbala, where a further force of about 4,000 under Umar ibn Sa'd arrived.
        Negotiations failed, water was denied to his camp, and the fighting on 10 October ended with the death of Husayn and
        most of his family members and close companions. The battle gave the early pro-Alid party a distinct religious identity
        and helped turn it into a separate sect.""",
        outcome="Umayyad victory: Husayn and most of his family members and close companions were killed; the surviving members of his family were taken captive.",
        uncertainty="""The numbers are disputed. Most accounts give Husayn thirty-two horsemen and forty foot soldiers; some
        give forty-five horsemen and a hundred foot, or a few hundred men. Ibn Sa'd's army is given as 4,000, and as 30,000 in
        Shi'a sources. Deaths are given as seventy or seventy-two on Husayn's side and eighty-eight (or 100 or more) on the
        Kufan side. From a brief official report to Yazid, Lammens concluded the fight was a massacre over in an
        hour and the detailed accounts Iraqi fabrications; Vaglieri, Madelung and Wellhausen hold that it lasted from sunrise
        to sunset and that the overall account is reliable. Most eyewitnesses were from Ibn Sa'd's army, and Wellhausen held
        that most embellished their accounts in Husayn's favour. Madelung doubts the reported offers Husayn made in the night
        talks; Abbas's death is told by al-Mufid, not al-Tabari or al-Baladhuri. Accounts differ on who killed and
        decapitated Husayn: some name Sinan ibn Anas, others Shimr. Lammens suggests the story of Yazid poking
        Husayn's mouth duplicates one about Ibn Ziyad. Wellhausen and Madelung hold Yazid rather than Ibn Ziyad responsible.
        Historians differ on Husayn's motives: a premature political bid (Wellhausen, Lammens), religious conviction
        (Vaglieri, Madelung) or a search for martyrdom (Jafri, Momen). The camp site, the Euphrates' course in 680, the water
        road and all formations shown are reconstructions.""",
        sources=[{"title": "Battle of Karbala - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Karbala", "kind": "web"},
                 {"title": "Al-Hurr ibn Yazid al-Tamimi - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Al-Hurr_ibn_Yazid_al-Tamimi", "kind": "web"}],
        sides=[
            {"id": "umayyad", "name": "Umayyad forces", "color": "#b91c1c",
             "polity": {"name": "Umayyad Caliphate", "wikidata": "Q8575586"},
             "commanders": [{"name": "Ubayd Allah ibn Ziyad", "wikidata": "Q2617539", "role": "governor of Kufa"},
                            {"name": "Umar ibn Sa'd", "wikidata": "Q618360", "role": "field commander"},
                            {"name": "Shimr ibn Dhi al-Jawshan", "wikidata": "Q4165720", "role": "commander of the left wing"}],
             "strength": "4,000 (Shi'a sources: 30,000)", "losses": "88 dead (also given as 100+)"},
            {"id": "alid", "name": "Husayn's party", "color": "#15803d",
             "polity": {"name": "Alids", "wikidata": "Q1263379"},
             "commanders": [{"name": "Husayn ibn Ali", "wikidata": "Q112128", "role": "leader"},
                            {"name": "Abbas ibn Ali", "wikidata": "Q293538", "role": "standard bearer"},
                            {"name": "Habib ibn Muzahir", "wikidata": "Q4118309", "role": "commander of the left flank"},
                            {"name": "Zuhayr ibn al-Qayn", "wikidata": "Q5722046", "role": "commander of the right flank"}],
             "strength": "72 to 145 (a few hundred in some sources)", "losses": "70 or 72 killed"},
        ],
        units=[
            {"id": "h-camp", "side": "alid", "kind": "camp", "label": "Husayn's camp and tents"},
            {"id": "h-centre", "side": "alid", "kind": "infantry", "label": "Husayn and companions"},
            {"id": "h-right", "side": "alid", "kind": "cavalry", "label": "Right flank (Zuhayr)"},
            {"id": "h-left", "side": "alid", "kind": "infantry", "label": "Left flank (Habib)"},
            {"id": "h-abbas", "side": "alid", "kind": "standard", "label": "Abbas, standard bearer"},
            {"id": "h-husayn", "side": "alid", "kind": "commander", "label": "Husayn ibn Ali"},
            {"id": "h-water", "side": "alid", "kind": "infantry", "label": "Abbas's water party", "strength": "50"},
            {"id": "hurr", "side": "alid", "kind": "commander", "label": "Al-Hurr"},
            {"id": "captives", "side": "alid", "kind": "group", "label": "Captives and heads"},
            {"id": "u-hurr", "side": "umayyad", "kind": "cavalry", "label": "Al-Hurr's vanguard", "strength": "c. 1,000"},
            {"id": "u-centre", "side": "umayyad", "kind": "infantry", "label": "Kufan centre (Ibn Sa'd)"},
            {"id": "u-right", "side": "umayyad", "kind": "infantry", "label": "Right wing (Amr)"},
            {"id": "u-left", "side": "umayyad", "kind": "infantry", "label": "Left wing"},
            {"id": "u-ibnsaad", "side": "umayyad", "kind": "commander", "label": "Umar ibn Sa'd"},
            {"id": "u-shimr", "side": "umayyad", "kind": "commander", "label": "Shimr"},
            {"id": "u-amr", "side": "umayyad", "kind": "commander", "label": "Amr ibn al-Hajjaj"},
            {"id": "u-archers", "side": "umayyad", "kind": "archers", "label": "Archers", "strength": "500"},
            {"id": "u-cav", "side": "umayyad", "kind": "heavy_cavalry", "label": "Armoured cavalry"},
            {"id": "u-river", "side": "umayyad", "kind": "light_cavalry", "label": "Guard on the river road", "strength": "500"},
        ],
        terrain=[
            {"id": "shrine", "kind": "building", "label": "Imam Husayn Shrine (modern)", "at": list(SHRINE)},
            {"id": "camp-area", "kind": "camp", "label": "Camp of Husayn (traditional site)",
             "area": [list(P(-130, -90)), list(P(40, -90)), list(P(40, 90)), list(P(-130, 90))], "conjectural": True},
            {"id": "ditch", "kind": "wall", "label": "Ditch filled with wood",
             "line": [list(P(-150, -80)), list(P(-150, 80))], "conjectural": True},
            {"id": "river-road", "kind": "road", "label": "Road to the Euphrates (direction)",
             "line": [list(P(100, 40)), list(P(900, 40)), list(P(3000, 200))], "conjectural": True},
            {"id": "kufa-road", "kind": "road", "label": "Road toward Kufa (direction)",
             "line": [list(P(100, -150)), list(P(600, -1500)), list(P(2000, -6000))], "conjectural": True},
        ],
    )
