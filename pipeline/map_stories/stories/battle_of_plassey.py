"""Battle of Plassey, 23 June 1757 — map story builder.

Anchors: Palashi town / Plassey station (OSM, ~4 km SE of the Wikidata point); Bhagirathi-Hooghly line from OSM
(the modern course, the river has since shifted west). Layout from the Wikipedia account: the Laksha Bagh grove
(730 x 270 m, diagonal to the river) with Clive's hunting lodge just north of it at the bank; the Nawab's earth
entrenchment ran at right angles to the river for 180 m, then north-east for 4.8 km, with a redoubt at the turn,
a wooded hill 270 m east of it, and two tanks about a mile from the grove. Orientation: the British face north
(river on their left/west), the Nawab's host faces south and south-west toward the grove.
Exact tank, redoubt and unit positions are reconstructed (conjectural).
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, deploy_line, local_frame

ANCHOR = (88.2480, 23.7850)
P = local_frame(ANCHOR)

RIVER = [[88.23348, 23.78919], [88.24511, 23.8192], [88.2053, 23.84477]]
RIVER_S = [[88.23381, 23.78564], [88.22099, 23.75566], [88.18958, 23.75975]]


def build() -> dict:
    st = Story()
    G = P(-400, 0)

    # ---------------- step 1: night march into the grove
    st.step("grove", "Into the mango grove", "1:00, 23 June",
            """After crossing the Bhagirathi on 22 June, Clive's little army reached its destination beyond the village of
            Plassey at one in the morning. It took the Laksha Bagh, a walled and ditched mango grove roughly 730 metres long, and
            Clive made his quarters in the hunting lodge on the river bank just north of it. A mile off, behind earthworks
            that ran from the river and then swung north-east, the Nawab's huge army had been camped for more than a day.""")
    st.put("br-army", at=P(-400, -50), facing=0, width=360, depth=90, state="ready")
    st.put("br-clive", at=P(-1320, 480), facing=0)
    st.put("na-durlabh", at=P(-450, 2350), facing=180, width=350, depth=100)
    st.put("na-madan", at=P(-100, 2650), facing=180, width=450, depth=70)
    st.put("na-lutuf", at=P(200, 2950), facing=180, width=400, depth=100)
    st.put("na-jafar", at=P(500, 3250), facing=180, width=400, depth=100)
    st.put("na-french", at=P(-600, 2050), facing=180, width=110, depth=40)
    st.put("na-siraj", at=P(-350, 2800), facing=180)
    st.side_move("a", "march", [P(-1500, -1900), P(-1000, -900), P(-400, -150)], "Clive's march")

    # ---------------- step 2: Nawab sorties
    st.step("sortie", "The Nawab's army comes out", "Dawn",
            """At daybreak the Nawab's army left its camp and advanced toward the grove: some 30,000 foot and 20,000 horse,
            with heavy guns, mostly 32-, 24- and 18-pounders. About fifty French gunners under St. Frais took post at the
            larger tank with four light pieces and two larger ones, within a mile of the grove. Behind them stood the
            Nawab's faithful general Mir Madan and the diwan Mohanlal with 5,000 horse and 7,000 foot. The rest formed an arc
            from the small hill to a point east of the grove's southern end: Rai Durlabh on the right, Yar Lutuf Khan in the
            centre and Mir Jafar, the secret ally of the British, on the left nearest Clive.""")
    st.put("na-french", at=P(-500, 800), facing=180, width=120, depth=40, move="advance")
    st.put("na-madan", at=P(-150, 1000), facing=190, width=650, depth=60, move="advance")
    st.put("na-durlabh", at=P(-800, 1350), facing=210, width=500, depth=100, move="advance", conjectural=True)
    st.put("na-lutuf", at=P(750, 800), facing=240, width=500, depth=100, move="advance", conjectural=True)
    st.put("na-jafar", at=P(300, -150), facing=270, width=500, depth=100, move="advance", conjectural=True)

    # ---------------- step 3: British form line, first shots
    st.step("line", "The British line and the first shots", "8:00",
            """Clive watched from the roof of the lodge and ordered his men out of the grove to face the larger tank. The
            Europeans and topasses stood in the centre in four divisions with three six-pounders on each side, and the
            sepoys held the two wings. Two six-pounders and two howitzers were set behind brick kilns north of the left. At
            eight the French guns fired the first shot, killing a grenadier, and the whole Nawab's artillery opened a heavy
            and steady fire. Siraj ud-Daulah stayed in his tent throughout the cannonade.""")
    st.hide("br-army")
    st.place(deploy_line(P(-800, 320), P(100, 320), [("br-sepoy-l", 1050), ("br-euro", 850), ("br-sepoy-r", 1050)], depth=14),
             move="advance")
    st.put("br-guns", at=P(-350, 345), facing=0, width=160, depth=12)
    st.put("br-kilns", at=P(-780, 520), facing=0, width=70, depth=12)
    for u in ("br-euro", "br-kilns", "na-french"):
        st.put(u, state="engaged")
    st.note(P(-500, 700), "First shot from the French guns", "clash")

    # ---------------- step 4: withdraw
    st.step("withdraw", "Back behind the grove bank", "8:30",
            """The British guns answered, those at the kilns against the French and those with the line against the rest of
            the Nawab's artillery, but their shot did not silence his guns and struck his infantry and cavalry instead. By
            half past eight the British had lost 10 Europeans and 20 sepoys. Clive pulled the main body back into the shelter
            of the grove, whose earth bank cut the casualty rate sharply. Only the advanced guns at the brick kilns stayed
            out to answer the French. For about three hours neither side changed position, and Clive and his staff agreed to
            hold on until after nightfall and attempt an attack on the Nawab's camp at midnight.""")
    st.put("br-sepoy-l", at=P(-620, 120), facing=0, width=240, depth=30, move="retreat", state="ready")
    st.put("br-euro", at=P(-400, 80), facing=0, width=260, depth=20, move="retreat", state="ready")
    st.put("br-sepoy-r", at=P(-130, 80), facing=0, width=240, depth=30, move="retreat", state="ready")
    st.put("br-guns", at=P(-400, 200), facing=0, move="retreat")

    # ---------------- step 5: rain and Mir Madan
    st.step("rain", "Rain and the death of Mir Madan", "Late morning",
            """A heavy rainstorm broke over the field. Clive's gunners covered their powder with tarpaulins, but the Nawab's
            army took no such care and its powder was soaked. Supposing the British guns were dead too, Mir Madan led his
            cavalry in a charge as the rain eased. Grapeshot drove it back and mortally wounded him. The news deeply
            disturbed Siraj ud-Daulah, who flung his turban down before Mir Jafar and begged him to defend it. Mir Jafar
            promised his services, then at once sent word to Clive, urging him to push forward.""")
    st.put("na-madan", at=P(-250, 600), facing=190, width=650, depth=60, move="charge", state="engaged")
    st.put("br-sepoy-l", state="engaged")
    st.put("br-guns", state="engaged")
    st.note(P(-300, 520), "Mir Madan mortally wounded", "death")

    # ---------------- step 6: Siraj leaves
    st.step("siraj-leaves", "Siraj ud-Daulah leaves the field", "Midday to c. 14:00",
            """Rai Durlabh, the commander on the Nawab's right, urged Siraj to pull his army back behind the entrenchment and
            to return to Murshidabad, leaving the fighting to his generals. The Nawab agreed. He ordered Mohanlal's troops
            back behind the entrenchment and then rode a camel toward Murshidabad with 2,000 horsemen. About two o'clock the
            army stopped its cannonade and began to turn north toward its entrenchments, leaving St. Frais and his guns at
            the tank without support.""")
    st.put("na-siraj", at=P(-250, 3400), facing=0, move="retreat")
    st.put("na-madan", at=P(-500, 2150), facing=0, width=400, move="retreat", state="wavering")
    st.put("na-durlabh", at=P(-350, 2450), facing=0, move="retreat")
    st.put("na-lutuf", at=P(100, 2800), facing=0, width=450, move="retreat")
    st.put("br-sepoy-l", state="ready")
    st.put("br-guns", state="ready")
    st.put("br-kilns", state="ready")
    st.put("na-french", state="ready")

    # ---------------- step 7: Kilpatrick
    st.step("kilpatrick", "Kilpatrick moves on the French guns", "c. 14:00",
            """Major Kilpatrick, left in command while Clive rested in the lodge, saw the Nawab's troops going away and saw
            that if St. Frais' position were taken, the retiring enemy could be cannonaded. Sending an officer to tell Clive,
            he took two companies of the 39th Foot and two field pieces toward the tank. Clive hurried up, reprimanded him for
            acting without orders and told him to bring up the rest of the army from the grove. Mir Jafar's division, the
            Nawab's left, lingered behind the rest.""")
    st.put("br-kilpatrick", at=P(-420, 450), facing=0, width=130, depth=14, move="advance", start=P(-420, 150))
    st.put("br-clive", at=P(-450, 420), facing=0, move="advance")
    st.put("br-euro", at=P(-400, 300), facing=0, width=260, depth=20, move="advance")
    st.put("br-sepoy-l", at=P(-680, 280), facing=0, width=240, depth=30, move="advance")
    st.put("br-sepoy-r", at=P(-120, 280), facing=0, width=240, depth=30, move="advance")
    st.put("na-jafar", at=P(450, 500), facing=0, move="retreat", conjectural=True)

    # ---------------- step 8: tank taken, Jafar checked
    st.step("tank", "The larger tank falls", "15:00",
            """Clive himself led the army against St. Frais' position, which was taken at three o'clock when the French
            artillery fell back to the redoubt of the entrenchment. As the British moved up, the Nawab's left division, which
            had lagged behind, turned left and marched toward the grove. Clive, not knowing it was Mir Jafar's, took it for an
            attack on his baggage and stores and sent Captain Grant with three platoons and a field piece under John
            Johnstone to stop it. The gun's fire halted the division, which then stood apart from the rest
            of the Nawab's army.""")
    st.put("br-kilpatrick", at=P(-500, 760), facing=0, state="engaged")
    st.put("na-french", at=P(-820, 1450), facing=180, width=100, depth=40, move="retreat", state="ready")
    st.put("br-euro", at=P(-450, 650), facing=0, move="advance")
    st.put("br-sepoy-l", at=P(-750, 620), facing=0, move="advance")
    st.put("br-sepoy-r", at=P(-170, 620), facing=0, move="advance")
    st.put("br-grant", at=P(0, 330), facing=90, width=100, depth=14, move="flank", start=P(-300, 500), conjectural=True)
    st.put("na-jafar", at=P(300, 320), facing=270, move="advance", state="ready")
    st.put("br-clive", at=P(-450, 650))
    st.pin("br-clive", "br-euro")

    # ---------------- step 9: cannonade of the camp
    st.step("cannonade", "Bombarding the entrenchment", "After 15:00",
            """From the mound of the larger tank the British guns opened on the Nawab's camp, and many of his troops and guns
            began to come out of the entrenchment. Clive sent half his force and guns to the smaller tank and the rest to a
            rise about 200 yards to its left, and their fire on the entrenchment threw the approaching trains into confusion.
            Matchlockmen fired from holes, ditches and bushes on the hill east of the redoubt, St. Frais kept up his fire from
            the redoubt, and charges by the Nawab's horse were driven back by the British field pieces. This phase cost the
            British most of their casualties. Clive now understood that the lingering division was Mir Jafar's.""")
    st.put("br-euro", at=P(-700, 1000), facing=0, width=260, depth=20, move="advance", state="engaged")
    st.put("br-sepoy-l", at=P(-1000, 980), facing=0, width=240, depth=30, move="advance", state="engaged")
    st.put("br-sepoy-r", at=P(-430, 980), facing=0, width=240, depth=30, move="advance", state="engaged")
    st.put("br-kilpatrick", at=P(-800, 1050), facing=0, state="engaged")
    st.put("na-madan", at=P(-450, 1750), facing=200, move="advance", state="engaged", conjectural=True)
    st.put("na-french", at=P(-870, 1500), facing=180, width=90, depth=40, state="engaged")
    st.note(P(-600, 1500), "Wooded hill (conjectural)", "label")

    # ---------------- step 10: three-pronged
    st.step("assault", "Three-pronged assault", "16:30",
            """Clive ordered two detachments to storm the redoubt and the hill east of it while the main force pressed in the
            centre. Major Coote with two grenadier companies of the 39th took the hill at half past four, when the defenders
            fled without firing a shot, and pursued them across the entrenchment. The redoubt was taken after St. Frais was
            forced to retreat. With the Nawab gone and the conspirators' troops standing idle, his army began to disperse.""")
    st.put("br-coote", at=P(-600, 1450), facing=0, width=130, depth=14, move="charge", start=P(-550, 1150), state="engaged", conjectural=True)
    st.put("br-euro", at=P(-730, 1250), facing=0, move="attack", state="engaged")
    st.put("br-sepoy-l", at=P(-850, 1380), facing=0, move="attack", state="engaged")
    st.put("na-french", at=P(-750, 1900), facing=180, move="retreat", state="routed")
    st.put("na-madan", state="wavering")

    # ---------------- step 11: camp taken
    st.step("rout", "The camp is taken", "17:00",
            """By five the British held the entrenchment and the camp the Nawab's army had abandoned as it dispersed. British
            losses were estimated at 22 killed and 50 wounded; Clive estimated that the Nawab lost 500 men, including several
            key officers. His troops marched on and halted at eight that evening, six miles beyond Daudpur. The next morning
            Mir Jafar came to the British camp at Daudpur, where Clive embraced him and saluted him as Nawab of Bengal, Bihar
            and Orissa.""")
    st.put("br-euro", at=P(-450, 2100), facing=45, move="advance", state="ready")
    st.put("br-sepoy-l", at=P(-750, 1800), facing=45, move="advance", state="ready")
    st.put("br-sepoy-r", at=P(-150, 2450), facing=45, move="advance", state="ready")
    st.put("br-coote", at=P(-700, 2100), facing=0, move="pursuit", state="ready")
    for u in ("na-durlabh", "na-lutuf", "na-madan", "na-jafar"):
        st.put(u, state="routed" if u != "na-jafar" else "ready")
    st.put("na-durlabh", at=P(900, 2800), facing=45, move="rout", state="routed")
    st.put("na-lutuf", at=P(1500, 2600), facing=45, move="rout", state="routed")
    st.put("na-madan", at=P(700, 2900), facing=45, move="rout", state="routed")

    return st.doc(
        slug="battle-of-plassey", kind="battle",
        entity={"name": "Battle of Plassey", "wikidata": "Q203233"},
        title="Battle of Plassey", date_label="23 June 1757", year=1757,
        intro="""On 23 June 1757 a small East India Company army under Robert Clive faced the far larger army of Siraj
        ud-Daulah, Nawab of Bengal, at a mango grove near Palashi (Plassey), on the Bhagirathi, another name for the
        Hooghly. Clive had about 3,100 men with eight field guns and two howitzers; the Nawab fielded about 50,000, with
        heavy artillery and some fifty French gunners under St. Frais. The victory was made possible by a conspiracy: Mir
        Jafar, who held a wing of the Nawab's army, Rai Durlabh, Yar Lutuf Khan and others had plotted with the British, and
        their troops stood near the field without joining the battle. After hours of cannonade, a rainstorm, the death of
        the Nawab's faithful general Mir Madan, the Nawab's flight and a British advance in the afternoon, the camp fell.
        Mir Jafar was made Nawab, and the Company gained great wealth and influence over him.""",
        outcome="British victory: Siraj ud-Daulah fled and was killed, Mir Jafar became Nawab, and Bengal came under the de facto control of the Company.",
        uncertainty="""The grove, the hunting lodge, the entrenchment, the redoubt, the hill and the two tanks are known only
        by their distances from one another and from the river, so all positions are reconstructed, as are those of the
        detachments under Kilpatrick, Grant and Coote. No hour is recorded for the rainstorm, Mir Madan's charge or Siraj's
        departure, only that they followed a staff meeting held after three hours without progress and came before the
        Nawab's army stopped firing at about 14:00, nor is it known which of the Nawab's troops came out of the
        entrenchment after 15:00. The Nawab's numbers are round and do not add up: about 50,000 in all, yet 12,000
        under Mir Madan and Mohanlal and 45,000 in the arc, with no figure for each of the divisions under Rai Durlabh, Yar
        Lutuf Khan and Mir Jafar. His artillery is put at 40 cannon, at 53 field pieces and at 300 pieces. Clive's army is
        given as 3,100 and as 3,000 men, and his guns as eight field pieces and two howitzers, or as eight in all, two of
        them howitzers. British losses appear as
        22 killed and 50 wounded and as 27 killed and 50 wounded, and the Nawab's loss of 500 is Clive's estimate.""",
        sources=[{"title": "Battle of Plassey - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Plassey", "kind": "web"}],
        sides=[
            {"id": "a", "name": "East India Company", "color": "#b91c1c",
             "polity": {"name": "East India Company", "wikidata": "Q83164"},
             "commanders": [{"name": "Robert Clive", "wikidata": "Q162296", "role": "commander"},
                            {"name": "Eyre Coote", "wikidata": "Q2613325", "role": "major, 39th Foot"}],
             "strength": "c. 3,100", "losses": "22-27 killed, 50 wounded"},
            {"id": "b", "name": "Nawab of Bengal", "color": "#15803d",
             "polity": {"name": "Bengal Subah", "wikidata": "Q4083684"},
             "commanders": [{"name": "Siraj ud-Daulah", "wikidata": "Q1998495", "role": "Nawab"},
                            {"name": "Mir Jafar", "wikidata": "Q3241725", "role": "left wing, secretly allied to Clive"},
                            {"name": "Mir Madan", "wikidata": "Q28861765", "role": "artillery chief, killed"},
                            {"name": "Diwan Mohanlal", "wikidata": "Q5284739", "role": "diwan"},
                            {"name": "St. Frais", "wikidata": "Q16842433", "role": "French artillery"}],
             "strength": "c. 50,000", "losses": "c. 500 killed and wounded"},
        ],
        units=[
            {"id": "br-army", "side": "a", "kind": "army", "label": "Clive's army", "strength": "c. 3,100"},
            {"id": "br-clive", "side": "a", "kind": "commander", "label": "Clive"},
            {"id": "br-euro", "side": "a", "kind": "infantry", "label": "Europeans and topasses", "strength": "c. 850", "strength_n": 850},
            {"id": "br-sepoy-l", "side": "a", "kind": "infantry", "label": "Sepoys, left", "strength": "c. 1,050", "strength_n": 1050},
            {"id": "br-sepoy-r", "side": "a", "kind": "infantry", "label": "Sepoys, right", "strength": "c. 1,050", "strength_n": 1050},
            {"id": "br-guns", "side": "a", "kind": "artillery", "label": "Six-pounders"},
            {"id": "br-kilns", "side": "a", "kind": "artillery", "label": "Guns at the kilns"},
            {"id": "br-kilpatrick", "side": "a", "kind": "infantry", "label": "Kilpatrick's detachment"},
            {"id": "br-grant", "side": "a", "kind": "infantry", "label": "Grant's platoons"},
            {"id": "br-coote", "side": "a", "kind": "infantry", "label": "Coote's grenadiers"},
            {"id": "na-french", "side": "b", "kind": "artillery", "label": "St. Frais and French guns"},
            {"id": "na-madan", "side": "b", "kind": "cavalry", "label": "Mir Madan and Mohanlal", "strength": "5,000 horse, 7,000 foot"},
            {"id": "na-durlabh", "side": "b", "kind": "infantry", "label": "Rai Durlabh, right"},
            {"id": "na-lutuf", "side": "b", "kind": "infantry", "label": "Yar Lutuf Khan, centre"},
            {"id": "na-jafar", "side": "b", "kind": "infantry", "label": "Mir Jafar, left"},
            {"id": "na-siraj", "side": "b", "kind": "commander", "label": "Siraj ud-Daulah"},
        ],
        terrain=[
            {"id": "river", "kind": "river", "label": "Bhagirathi", "line": RIVER},
            {"id": "river-s", "kind": "river", "label": "Bhagirathi", "line": RIVER_S},
            {"id": "grove", "kind": "woods", "label": "Laksha Bagh grove", "area": ellipse(P(-400, 0), 135, 365, rotate=45), "conjectural": True},
            {"id": "lodge", "kind": "building", "label": "Hunting lodge", "at": P(-1320, 480), "conjectural": True},
            {"id": "entrench", "kind": "wall", "label": "Nawab's entrenchment",
             "line": [P(-1050, 1500), P(-870, 1500), P(300, 2650), P(1200, 3550)], "conjectural": True},
            {"id": "redoubt", "kind": "fortification", "label": "Redoubt", "area": ellipse(P(-870, 1500), 60, 60), "conjectural": True},
            {"id": "tank-l", "kind": "field", "label": "Larger tank", "area": ellipse(P(-500, 780), 60, 45), "conjectural": True},
            {"id": "tank-s", "kind": "field", "label": "Smaller tank", "area": ellipse(P(-500, 960), 50, 40), "conjectural": True},
            {"id": "hill", "kind": "hill", "label": "Wooded hill", "area": ellipse(P(-600, 1500), 80, 80), "conjectural": True},
        ],
    )
