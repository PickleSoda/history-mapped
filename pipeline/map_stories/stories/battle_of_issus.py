"""Battle of Issus, 5 November 333 BC — map story builder.

Anchors: ANCHOR sits on the Payas stream (Hammond/Devine identification of the Pinarus) from `places`
(OSM stream line); the gulf lies west, the Amanus foothills east, c. 2.6 km apart.
Orientation: Macedonians stand SOUTH of the river facing north (0); Persians stand NORTH of it facing south (180).
Macedonian right (Alexander, Companions, hypaspists) is EAST by the hills; left (Parmenion, Thessalians) is WEST by the sea.
Persian right (heavy cavalry) is by the sea facing the Macedonian left; Persian left (Cardaces) wraps into the foothills.
Positions inside the lines, the hill detachment and the later manoeuvres are reconstructions.
Sources: Wikipedia "Battle of Issus" (Location, Background, Combatants, Battle, Aftermath).
"""
from pipeline.map_stories.geo import arc, bearing, distance, ellipse, mid, offset, rel
from pipeline.map_stories.layout import Story, behind, deploy_line, facing_off, local_frame, screen, wing

ANCHOR = (36.2025, 36.7525)
P = local_frame(ANCHOR)

# Payas stream (OSM waterway), the Pinarus on the Hammond/Devine reading
PAYAS = [[36.21499, 36.75417], [36.21419, 36.75527], [36.21321, 36.75558], [36.21178, 36.75552], [36.21099, 36.75395],
         [36.20884, 36.7528], [36.20688, 36.75342], [36.20543, 36.7535], [36.20359, 36.75261], [36.20212, 36.75147],
         [36.20014, 36.75128], [36.19777, 36.75176], [36.19634, 36.75268], [36.19357, 36.75282], [36.19178, 36.75422]]


def build() -> dict:
    st = Story()

    st.step("approach", "Darius cuts the road, Alexander turns back", "Early November, 333 BC", """
        Darius brought his army north around the Amanus range and took Issus without a fight, which put it
        behind Alexander and across his supply line while the Macedonians were already south of the Pass of
        Jonah. On learning this, Alexander marched back up the coast in column. Darius, advancing south, got no
        further than the Pinarus before his scouts saw the Macedonians coming, and he drew up on the north bank
        of the narrow coastal plain, where his numbers counted for little.""")
    st.put("p-cav", at=P(-590, 300), facing=180, width=480, depth=90, shape="block")
    st.put("p-greeks", at=P(-30, 330), facing=180, width=620, depth=45, strength_n=10000)
    st.put("p-guard", at=P(-60, 520), facing=180, width=520, depth=45, conjectural=True)
    st.put("p-cardaces", at=P(740, 330), facing=180, width=800, depth=50, conjectural=True)
    st.put("p-darius", at=P(-60, 700), facing=180)
    st.pin("p-darius", "p-guard")
    st.put("a-column", at=P(-250, -1650), facing=0, width=150, depth=1100, shape="column", conjectural=True)
    st.note(P(-300, 250), "Persians hold the north bank", "label")

    st.step("deploy", "Alexander forms line", "5 November, before the fighting", """
        Coming back through the Pass of Jonah, Alexander formed his line facing the river. The Macedonian
        phalanx held the centre and the hypaspists the right of the infantry, with the Companion cavalry and
        Alexander himself on the right wing near the foothills. Parmenion commanded the left by the sea, with the
        Thessalian and allied horse on the left of the phalanx, and Craterus led the infantry of the left wing.
        Facing Persian infantry that reached into the hills, the Agrianians and archers guarded the far right.""")
    st.hide("a-column")
    st.put("a-thess", at=P(-790, -110), facing=0, width=340, depth=50, strength_n=2400)
    st.put("a-phalanx", at=P(-300, -210), facing=0, width=600, depth=36, strength_n=9000)
    st.put("a-hypaspists", at=P(300, -70), facing=0, width=420, depth=30, strength_n=3000)
    st.put("a-companions", at=P(700, -90), facing=0, width=320, depth=60, strength_n=1800)
    st.put("a-agrianians", at=P(1130, 20), facing=30, width=300, depth=30, strength_n=1000, conjectural=True)
    st.put("a-alexander", at=P(700, -180), facing=0)
    st.pin("a-alexander", "a-companions")
    st.put("a-parmenion", at=P(-790, -200), facing=0)
    st.pin("a-parmenion", "a-thess")
    st.put("p-hill", at=P(1330, 380), facing=225, width=200, depth=40, conjectural=True)

    st.step("persian-cav", "Persian horse crosses against the left", "Opening of the battle", """
        Darius's heavy cavalry, massed by the sea on his right, crossed the river and charged Parmenion and the
        allied horse, opening the battle. The Thessalians were outnumbered by the mass of Persian heavy horse,
        and they held it by charging and falling back, again and again, to buy time. As at Gaugamela two years
        later, Parmenion's task was to hold the left long enough for Alexander to strike on the right.""")
    st.put("p-cav", at=P(-660, -20), facing=180, width=560, depth=90, move="charge", state="engaged")
    st.put("a-thess", at=P(-780, -150), facing=0, state="engaged", move="retreat")
    st.note(P(-800, -60), "Thessalians fight a delaying action", "clash")

    st.step("advance", "The Macedonian right goes forward", "Opening of the battle", """
        On the right Alexander went forward on foot at the head of the hypaspists, with the Companion cavalry
        beside them, while the Agrianians and archers on the far right moved against the Persian skirmishers in
        the foothills. In the centre the phalanx had to cross the river and climb a fortified bank to reach the
        Greek mercenaries waiting on the other side.""")
    st.put("a-companions", at=P(700, -10), move="advance")
    st.put("a-hypaspists", at=P(300, -10), move="advance")
    st.put("a-agrianians", at=P(1130, 150), move="advance", state="engaged")
    st.put("p-hill", state="engaged")
    st.put("a-phalanx", at=P(-300, -170), move="advance")
    st.pin("a-alexander", "a-hypaspists")

    st.step("centre", "The phalanx is thrown back", "Early in the battle", """
        Things went badly for the Macedonians at first. The phalanx in the centre, coming up out of the river
        onto the fortified bank, suffered severely against the Greek mercenaries in Darius's pay. Arrian says
        that 120 Macedonians of note, probably meaning officers, were killed here. The phalanx was forced back
        across the river, while on the left the Thessalians were still struggling to hold off the larger mass of
        Persian heavy cavalry.""")
    st.put("a-phalanx", at=P(-300, -250), state="wavering", move="retreat")
    st.put("p-greeks", at=P(-200, 40), facing=180, state="engaged", move="attack")
    st.note(P(-300, -130), "120 Macedonians of note fall", "death")

    st.step("cardaces", "The hypaspists break the Persian left", "Middle of the battle", """
        Then the hypaspists, led by Alexander on foot, struck the Cardaces, the Persian infantry that ran along
        the river into the foothills and wrapped round onto the far bank to threaten Alexander's right. The
        assault punched a hole through the Persian line. The Agrianians drove back the mass of Persian skirmishers
        menacing the far right, securing the flank of the Companion cavalry.""")
    st.put("a-hypaspists", at=P(300, 140), state="engaged", move="attack")
    st.put("p-cardaces", at=P(780, 420), state="wavering", move="retreat")
    st.put("a-companions", at=P(700, 60), move="advance")
    st.note(P(500, 200), "A gap opens in the Persian left", "clash")

    st.step("charge", "Alexander charges at Darius", "Middle of the battle", """
        Alexander then mounted a horse at the head of his Companions and led a direct assault on Darius and his
        bodyguards. The Great King had placed himself in the centre of the Persian line, with the Greek
        mercenaries, his royal cavalry guard and his best infantry. This charge at the Persian centre, led by
        Alexander in person, broke the Persian army.""")
    st.pin("a-alexander", "a-companions")
    st.put("a-companions", at=P(440, 420), facing=0, move="charge", state="engaged", conjectural=True)
    st.put("p-guard", at=P(-60, 520), state="engaged")
    st.put("p-cardaces", at=P(1000, 640), state="routed", move="rout")
    st.note(P(150, 480), "Alexander drives at the royal guard", "clash", conjectural=True)

    st.step("flight", "Darius flees", "Middle of the battle", """
        The charge drove Darius and his bodyguards from the field; one account has the king turning his
        chariot round to flee. Alexander now saw that his left flank and his centre were in
        trouble, so he let Darius go and turned on the Greek mercenaries in the centre, crashing into their
        rear.""")
    st.put("p-guard", state="routed", move="rout", at=P(420, 1150))
    st.put("a-companions", at=P(-50, 220), facing=210, move="flank", state="engaged")
    st.put("a-phalanx", state="engaged")

    st.step("mercenaries", "The Greek mercenaries break", "Late in the battle", """
        Struck in the rear, the Greek mercenaries broke up and began to retreat from the field as well. The
        survivors, some 8,000 men, were later recruited by the Spartan king Agis III for his war against the
        Macedonians. Elsewhere the Persians saw that their Great King had gone and that the battle was being lost,
        and they abandoned their positions, the heavy cavalry by the sea among them.""")
    st.put("p-greeks", state="routed", move="rout", at=P(-300, 480))
    st.put("p-cav", state="routed", move="rout", at=P(-200, 760), width=400)
    st.put("a-thess", state="ready")
    st.put("p-hill", state="routed")

    st.step("pursuit", "Rout and pursuit", "Until nightfall", """
        The Persians fled in full rout, and the Hellenic cavalry pursued them for as long as there was light,
        slaughtering their crowded, disorganised foe. Arrian notes Ptolemy's report that Alexander and his
        bodyguards, chasing Darius, came on a ravine and crossed it easily on the piled-up bodies of dead Persians.
        The king himself escaped.""")
    st.put("a-companions", at=P(400, 1230), facing=0, move="pursuit", state="ready")
    st.put("a-thess", at=P(-250, 650), facing=0, move="pursuit")
    st.put("p-cardaces", at=P(1100, 1100), move="rout")
    st.put("p-greeks", at=P(-100, 900), move="rout")
    st.put("p-cav", at=P(600, 1500), move="rout")
    st.put("p-darius", at=P(650, 1950), move="rout", start=st.at("p-darius"))
    st.put("p-guard", at=P(650, 1750), move="rout")

    st.step("aftermath", "Darius's family captured", "After the battle", """
        Darius's family and treasure fell to Alexander: his mother Sisygambis, his wife Stateira and his
        daughters Stateira and Drypetis, who had all travelled with him on campaign, were captured with the royal
        baggage train, and Alexander treated them with great respect. It was the first time a Persian army had
        been defeated with the king present. Alexander went on to take Syria and the Levantine coast, where the
        Persian fleet was based, while Darius raised another army, which Alexander met at Gaugamela in 331 BC.""")
    st.put("p-darius", at=P(750, 2300), move="rout")
    st.put("a-companions", at=P(-100, 800), facing=180)
    st.note(P(0, 900), "Royal family and baggage captured", "capture", conjectural=True)

    return st.doc(slug="battle-of-issus", kind="battle", entity={"name": "Battle of Issus", "wikidata": "Q201526"},
        title="Battle of Issus", date_label="5 November 333 BC", year=-333,
        intro="""
        In November 333 BC Alexander of Macedon and the Persian Great King Darius III met on a coastal strip beside
        the Gulf of Issus, in what is now southern Turkey. Darius had marched round the Amanus mountains by a
        northern route and cut Alexander's lines of supply, and Alexander turned his army back to fight. The
        plain between the sea and the hills was barely 2.6 km wide, so the larger Persian army could not use its
        weight of numbers. Alexander led the right wing in a strike at the Persian centre while Parmenion held the
        left. Darius fled, his army collapsed, and his family fell into Macedonian hands. It was the first
        Persian defeat in a battle where the king himself was present.""",
        outcome="Macedonian victory: Darius fled, his family and treasure were captured, and Alexander went on to take Syria and the Levantine coast.",
        uncertainty="""The site of the Pinarus is disputed: older historians identified it with the Deli Cay, but N. G. L. Hammond and A. M. Devine argue for the Payas, and the Payas identification is followed here. Persian numbers are very uncertain. Arrian and Plutarch give 600,000, Diodorus and Justin 400,000 and Curtius Rufus 250,000; Hans Delbrück went as low as 25,000, and most modern historians, including Engels and Green, put Darius's army at no more than 100,000, though another, unattributed modern estimate is 108,000-158,000. Devine puts the Greek mercenaries at 12,000 rather than 10,000. Alexander's army is given as about 37,000, or at most 40,000. The casualty figures (about 150 Macedonians killed and 4,500 wounded; 20,000-40,000 Persian casualties) are unattributed. Accounts of the centre differ: in one the Macedonian phalanx was thrown back across the river by the mercenaries, in another the central phalanx pushed through. Pro-Macedonian writers such as Arrian portray Darius's flight as cowardice, while modern historians see it as a calculated step to avoid capture or death. The line-up inside each wing, the hill detachment, the direction of Alexander's turn on the mercenaries and all positions after the break are reconstructions.""",
        sources=[{"title": "Battle of Issus - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Issus", "kind": "web"}],
        sides=[
            {"id": "a", "name": "Macedon and the League of Corinth", "color": "#1d4ed8",
             "polity": {"name": "Macedon", "wikidata": "Q83958"},
             "commanders": [{"name": "Alexander the Great", "wikidata": "Q8409", "role": "king, right wing"},
                            {"name": "Parmenion", "wikidata": "Q296233", "role": "left wing"},
                            {"name": "Craterus", "wikidata": "Q297390", "role": "left infantry"}],
             "strength": "c. 37,000", "losses": "c. 150 killed, 4,500 wounded"},
            {"id": "p", "name": "Achaemenid Empire", "color": "#b91c1c",
             "polity": {"name": "Achaemenid Empire", "wikidata": "Q389688"},
             "commanders": [{"name": "Darius III", "wikidata": "Q102865", "role": "Great King"}],
             "strength": "no more than c. 100,000 (Engels, Green)", "losses": "c. 20,000-40,000"},
        ],
        units=[
            {"id": "a-thess", "side": "a", "kind": "cavalry", "label": "Thessalian and Greek horse", "strength": "c. 2,400"},
            {"id": "a-phalanx", "side": "a", "kind": "pikemen", "label": "Phalanx", "strength": "c. 9,000"},
            {"id": "a-hypaspists", "side": "a", "kind": "heavy_infantry", "label": "Hypaspists", "strength": "c. 3,000"},
            {"id": "a-companions", "side": "a", "kind": "heavy_cavalry", "label": "Companion cavalry", "strength": "c. 1,800"},
            {"id": "a-agrianians", "side": "a", "kind": "light_infantry", "label": "Agrianians and archers", "strength": "c. 1,000"},
            {"id": "a-column", "side": "a", "kind": "army", "label": "Macedonian army marching"},
            {"id": "a-alexander", "side": "a", "kind": "commander", "label": "Alexander"},
            {"id": "a-parmenion", "side": "a", "kind": "commander", "label": "Parmenion"},
            {"id": "p-cav", "side": "p", "kind": "heavy_cavalry", "label": "Persian heavy cavalry"},
            {"id": "p-greeks", "side": "p", "kind": "heavy_infantry", "label": "Greek mercenaries", "strength": "c. 10,000"},
            {"id": "p-guard", "side": "p", "kind": "heavy_infantry", "label": "Royal guard"},
            {"id": "p-cardaces", "side": "p", "kind": "infantry", "label": "Cardaces"},
            {"id": "p-hill", "side": "p", "kind": "light_infantry", "label": "Hill detachment"},
            {"id": "p-darius", "side": "p", "kind": "commander", "label": "Darius III"},
        ],
        terrain=[
            {"id": "payas", "kind": "river", "label": "Pinarus (Payas)", "line": PAYAS},
            {"id": "bank", "kind": "wall", "label": "Fortified bank", "conjectural": True,
             "line": [P(-450, -30), P(-300, -80), P(-210, -105), P(-34, -85), P(97, 42), P(250, 135)]},
            {"id": "foothills", "kind": "hill", "label": "Amanus foothills", "conjectural": True,
             "area": ellipse(P(1550, 200), 450, 700, rotate=0)},
            {"id": "ridge", "kind": "ridge", "label": "Mountain edge", "conjectural": True,
             "line": [P(1250, -900), P(1450, -300), P(1500, 400), P(1400, 1000)]},
            {"id": "road", "kind": "road", "label": "Coast road north to Issus", "conjectural": True,
             "line": [P(-650, -1500), P(-650, -500), P(-560, 500), P(-380, 850), P(100, 960), P(350, 1300),
                      P(450, 2000)]},
        ])
