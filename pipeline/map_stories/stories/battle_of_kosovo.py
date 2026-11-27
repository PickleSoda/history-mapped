"""Battle of Kosovo, 15 June 1389 (Old Style; 28 June Gregorian) — map story builder.

Anchors: Gazimestan monument (OSM, 21.12375 42.69056) as the traditional centre of the Kosovo Field;
Sitnica river from OSM (west edge of the plain); Pristina, Mitrovica and Obilic from OSM.
Orientation (Wikipedia, "Troop deployment"): Serbs came from the north and stood facing south, Lazar in the
centre, Brankovic on their right (west), Vukovic with the Bosnians and foreign contingents on their left (east),
heavy cavalry in front, horse archers on the flanks. Ottomans faced north: Yakub with the Anatolians on their
left (west), Bayezid with the Rumelians on their right (east), ~1,000 archers on the wings, Janissaries in the
centre with Murad and his guard behind, camels in front. Exact ground positions, distances and timings are
reconstructed (conjectural): the sources are late, partisan and contradictory.
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (21.12375, 42.69056)
P = local_frame(ANCHOR)

SITNICA = [[21.04223, 42.69761], [21.04081, 42.69093], [21.07312, 42.67272], [21.07781, 42.66558], [21.07452, 42.64771],
           [21.06637, 42.64281], [21.06799, 42.63693], [21.07209, 42.63432], [21.07257, 42.62665]]


def build() -> dict:
    st = Story()

    # ---------------- 1 deployment
    st.step("deployment", "Two armies on the Kosovo Field", "Morning, 15 June",
        """The Serbian coalition has come down from the north and the Ottoman host up from the south, and they meet on
        the open plain a few kilometres north-west of Pristina. Lazar holds the centre, Vuk Brankovic the right and
        the Bosnian Vlatko Vukovic the left, with the heavy horse massed in front. Murad faces them with the
        Anatolian troops under Yakub on his left, the Rumelian troops under Bayezid on his right, archers on both
        wings and the Janissaries in the middle. The numbers are uncertain: the leading estimate is 15,000 to 20,000
        for Lazar and 27,000 to 30,000 for Murad.""")
    st.put("sr-right", at=P(-750, 650), facing=180, width=800, depth=45, state="ready")
    st.put("sr-centre", at=P(50, 650), facing=180, width=700, depth=50, state="ready")
    st.put("sr-left", at=P(800, 650), facing=180, width=800, depth=45, state="ready")
    st.put("sr-knights", at=P(-100, 430), facing=180, width=800, depth=30, state="ready")
    st.put("sr-horse-w", at=P(-1350, 650), facing=180, width=350, depth=30, state="ready")
    st.put("sr-horse-e", at=P(1350, 650), facing=180, width=350, depth=30, state="ready")
    st.put("ot-left", at=P(-750, -650), facing=0, width=800, depth=45, state="ready")
    st.put("ot-janissaries", at=P(50, -650), facing=0, width=450, depth=45, state="ready")
    st.put("ot-right", at=P(800, -650), facing=0, width=800, depth=45, state="ready")
    st.put("ot-archers-w", at=P(-750, -500), facing=0, width=500, depth=15, state="ready", conjectural=True)
    st.put("ot-archers-e", at=P(800, -500), facing=0, width=500, depth=15, state="ready", conjectural=True)
    st.put("ot-camels", at=P(50, -480), facing=0, width=350, depth=15, state="ready", conjectural=True)
    st.put("ot-guard", at=P(50, -950), facing=0, width=450, depth=30, state="ready", conjectural=True)
    st.put("ot-cav-w", at=P(-1250, -800), facing=0, width=450, depth=30, state="ready", conjectural=True)
    st.put("ot-cav-e", at=P(1350, -800), facing=0, width=450, depth=30, state="ready", conjectural=True)
    st.put("lazar", at=P(50, 760), facing=180)
    st.pin("lazar", "sr-centre")
    st.put("vuk", at=P(-750, 750), facing=180)
    st.pin("vuk", "sr-right")
    st.put("vlatko", at=P(800, 750), facing=180)
    st.pin("vlatko", "sr-left")
    st.put("murad", at=P(50, -1050), facing=0)
    st.pin("murad", "ot-guard")
    st.put("yakub", at=P(-750, -750), facing=0)
    st.pin("yakub", "ot-left")
    st.put("bayezid", at=P(800, -750), facing=0)
    st.pin("bayezid", "ot-right")
    st.note(P(50, 0), "Ground between the lines", "label", conjectural=True)

    # ---------------- 2 archers and camels
    st.step("archers", "Archers open the fight", "Early morning",
        """The fighting opens with Ottoman archers shooting at the Serbian horse, whose knights then make ready to
        charge. In the Ottoman account Murad has set camels in front of his line to frighten the enemy horses, and a
        Florentine letter later speaks of a circle of chained camels around the sultan's tent. The detail is
        reported, not proven, so the camel screen here is a reconstruction. The Serbian knights form up in a wedge
        and aim at the Ottoman left, where Yakub's Anatolians stand.""")
    st.put("ot-archers-w", at=P(-750, -300), move="advance", state="engaged")
    st.put("ot-archers-e", at=P(800, -300), move="advance")
    st.put("sr-knights", at=P(-250, 330), shape="wedge", width=700, depth=60)
    st.note(P(-750, -150), "Arrow volleys on the knights", "event", conjectural=True)

    # ---------------- 3 the charge
    st.step("charge", "The knights' charge", "Mid-morning",
        """The Serbian heavy horse drives into the Ottoman left and breaks through it. This is the best moment of the
        day for the coalition: the wing commanded by Yakub Celebi is badly hurt. Against the centre and the
        right the charge does less, because the Janissaries and Bayezid's Rumelians stand firm. The knights, deep in
        the enemy position, have spent their momentum and are now exposed.""")
    st.put("ot-archers-w", at=P(-800, -520), move="retreat", state="wavering")
    st.put("sr-knights", at=P(-700, -480), facing=180 + 180, shape="wedge", width=600, depth=60,
           move="charge", state="engaged")
    st.put("ot-left", at=P(-750, -750), state="wavering")
    st.note(P(-720, -620), "Yakub's wing broken", "clash")

    # ---------------- 4 ottoman counter
    st.step("counter", "Light horse hit back", "Late morning",
        """When the charge runs out of strength, light Ottoman cavalry and light infantry counterattack the knights.
        What was an advantage a few minutes earlier, heavy armour and heavy horses, now works against the Serbs in
        the churning melee. The knights are worn down and pushed back, and the Ottoman left closes up again. The
        Serbian charge has hurt the enemy without ending the battle.""")
    st.put("ot-cav-w", at=P(-1250, -420), move="charge", state="engaged", width=400)
    st.put("ot-left", at=P(-750, -650), state="engaged")
    st.put("sr-knights", at=P(-650, -350), facing=180, state="wavering", move="retreat")
    st.put("sr-right", at=P(-750, 400), move="advance", state="engaged")

    # ---------------- 5 centre and Bosnians
    st.step("centre", "The centre and the Bosnians", "Midday",
        """In the centre the Serbian foot under Lazar drives the Ottoman line back. On the other wing Vlatko
        Vukovic's Bosnians meet Bayezid's wing and barely let it advance, inflicting losses far heavier than their
        own. Murad stands behind the Janissaries with his cavalry guard while the issue hangs. Both flanks still
        hold, and the Bosnians begin to drift toward the centre to cover the losses of the Serbian infantry.""")
    st.put("sr-centre", at=P(50, 100), facing=180, move="advance", state="engaged")
    st.put("ot-janissaries", at=P(50, -150), facing=0, move="retreat", state="engaged")
    st.put("sr-left", at=P(800, 0), move="advance", state="engaged")
    st.put("ot-right", at=P(800, -150), state="engaged", move="retreat")
    st.put("ot-cav-w", at=P(-950, -300), state="engaged")
    st.put("sr-horse-e", at=P(1350, 100), move="advance", state="engaged")
    st.put("ot-cav-e", at=P(1500, -150), move="advance", state="engaged")

    # ---------------- 6 murad
    st.step("murad", "The sultan is killed", "Time disputed",
        """Murad dies on the field, the only Ottoman sultan ever killed in battle. Serbian tradition names Milos
        Obilic, who pretended to desert and stabbed Murad when brought before him. A Florentine letter of 1389
        speaks of twelve lords cutting their way to the tent. Accounts disagree on who did it and even when: early,
        mid-battle or after the fight turned. The marker shows only the area; the sequence of events is uncertain.""")
    st.put("murad", at=P(50, -800), state="killed", conjectural=True)
    st.note(P(50, -850), "Murad I killed", "death", conjectural=True)
    st.put("ot-guard", at=P(50, -800), state="engaged", conjectural=True)

    # ---------------- 7 bayezid counter
    st.step("bayezid", "Bayezid turns the day", "Afternoon",
        """With his father dead, Bayezid leads a fierce counterattack on the Ottoman right. The Serbs, already thinned
        by hours of hand-to-hand fighting, are pushed back, and later in the day the Ottoman line prevails and breaks
        the Serbian infantry. The Bosnians, drawn toward the middle, keep the flanks from collapsing, but
        the centre is lost.""")
    st.put("ot-right", at=P(800, 150), move="charge", state="engaged")
    st.put("ot-janissaries", at=P(50, 200), move="advance", state="engaged")
    st.put("sr-centre", at=P(50, 350), state="wavering", move="retreat")
    st.put("sr-left", at=P(550, 250), state="engaged", move="retreat")
    st.put("ot-cav-e", at=P(1250, 300), move="flank", state="engaged")

    # ---------------- 8 vuk
    st.step("vuk", "Brankovic leaves the field", "Late afternoon",
        """Vuk Brankovic sees the day is lost once Lazar is taken, and withdraws with as many men as he can save. A
        later Serbian tradition, first written down by Mavro Orbini in 1601, makes this a betrayal of Lazar, but
        the claim is largely rejected as unfounded. His departure uncovers the Serbian right, and the remaining
        Bosnian and Serbian forces conclude that victory is out of reach.""")
    st.put("sr-right", at=P(-1000, 900), move="retreat", state="ready", facing=180)
    st.put("sr-horse-w", at=P(-1350, 950), move="retreat")
    st.put("ot-left", at=P(-750, 100), move="advance", state="engaged")
    st.put("lazar", at=P(50, 500), state="captured", by="ottoman")
    st.note(P(50, 560), "Lazar captured", "capture", conjectural=True)

    # ---------------- 9 rout
    st.step("rout", "The coalition yields the field", "Evening",
        """The remnants of Lazar's army give up the ground. Most of the Serbian infantry is routed, the Bosnian
        contingent withdraws and the Ottomans keep the field. Both armies are shattered. Lazar is dead, Murad is
        dead and the casualty figures are described only as very heavy, with no reliable count. Neither side's
        report is neutral, so the sense of who won is itself disputed.""")
    st.put("sr-centre", at=P(50, 800), move="rout", state="routed")
    st.put("sr-left", at=P(700, 800), move="retreat", state="wavering")
    st.put("sr-knights", at=P(-650, 700), move="rout", state="routed")
    st.put("sr-horse-e", at=P(1350, 800), move="retreat", state="wavering")
    st.put("ot-janissaries", at=P(50, 400), state="ready")
    st.put("ot-right", at=P(800, 350), state="ready")
    st.put("ot-left", at=P(-750, 300), state="ready")
    st.put("ot-cav-w", at=P(-950, 450), move="pursuit")
    st.put("ot-cav-e", at=P(1250, 550), move="pursuit")
    st.put("lazar", state="killed")

    # ---------------- 10 aftermath
    st.step("aftermath", "What the field left", "Evening and after",
        """The Ottoman army holds the plain and the Serbian army has gone. Moravian Serbia can never again field a
        large force, while the Ottomans draw new reserves from Anatolia. The Serbian principalities not already
        vassals become so in the following years. In Europe the report that Murad had died was taken as proof of a
        Christian victory: King Tvrtko wrote to Trogir and Florence claiming exactly that. The battle later became
        the centre of the Kosovo Myth, remembered each year on Vidovdan.""")
    st.put("ot-janissaries", at=P(50, 450), facing=0, state="ready")
    st.put("ot-guard", at=P(50, 100), state="ready", move="advance")
    st.note(P(50, 250), "Field held by the Ottomans", "label", conjectural=True)

    return st.doc(
        slug="battle-of-kosovo", kind="battle", schema=2,
        entity={"name": "Battle of Kosovo", "wikidata": "Q179288"},
        title="Battle of Kosovo",
        date_label="15 June (28 June Gregorian) 1389", year=1389,
        intro="""On the Kosovo Field north-west of modern Pristina, the Serbian prince Lazar Hrebeljanovic and an
        invading Ottoman army under Sultan Murad I fought one of the largest battles of the late Middle Ages. Lazar
        led his own Moravian Serbs, a contingent of his son-in-law Vuk Brankovic and a force from King Tvrtko of
        Bosnia under Vlatko Vukovic, with some foreign contingents. Murad led Anatolian and Rumelian troops with his
        sons Yakub and Bayezid and the Janissary core. Sources are scarce, late and partisan, so the reconstruction
        here follows the mainstream sequence: archers, a Serbian knightly charge that breaks the Ottoman left, an
        Ottoman counterattack, and a hard day that ends with the coalition giving up the field.""",
        outcome="Inconclusive in the sources: both Lazar and Murad died, the armies were broken, and Serbia fell under Ottoman vassalage.",
        uncertainty="""The sources are unreliable and disagree on almost everything. Army sizes are estimates (15,000 to
        20,000 Serbs against 27,000 to 30,000 Ottomans; higher guesses 25,000 and 40,000). Every position, distance and
        time on this map is reconstructed, as are the camel screen, the Ottoman reserves and archer placement. The
        timing and manner of Murad's death, Milos Obilic's role, Brankovic's withdrawal and who captured Lazar are all
        disputed. The date is 15 June in the Julian calendar, 28 June Gregorian; the battlefield is placed at the
        traditional Gazimestan site.""",
        sources=[{"title": "Battle of Kosovo — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Kosovo", "kind": "web"}],
        sides=[
            {"id": "serb", "name": "Lazar's coalition", "color": "#b91c1c",
             "polity": {"name": "Moravian Serbia", "wikidata": "Q2273304"},
             "commanders": [{"name": "Lazar Hrebeljanovic", "wikidata": "Q310197", "role": "Prince, centre"},
                            {"name": "Vuk Brankovic", "wikidata": "Q376360", "role": "right wing"},
                            {"name": "Vlatko Vukovic", "wikidata": "Q2790626", "role": "left wing, Bosnians"}],
             "strength": "12,000–20,000 (up to 25,000)", "losses": "Very heavy; Lazar killed"},
            {"id": "ottoman", "name": "Ottoman Empire", "color": "#15803d",
             "polity": {"name": "Ottoman Empire", "wikidata": "Q12560"},
             "commanders": [{"name": "Murad I", "wikidata": "Q96261", "role": "Sultan, centre"},
                            {"name": "Bayezid", "wikidata": "Q128358", "role": "right wing"},
                            {"name": "Yakub Celebi", "wikidata": "Q3571371", "role": "left wing"}],
             "strength": "27,000–30,000 (up to 40,000)", "losses": "Very heavy; Murad killed"},
        ],
        units=[
            {"id": "sr-right", "side": "serb", "kind": "infantry", "label": "Brankovic's right wing"},
            {"id": "sr-centre", "side": "serb", "kind": "heavy_infantry", "label": "Lazar's centre"},
            {"id": "sr-left", "side": "serb", "kind": "infantry", "label": "Bosnians and allies"},
            {"id": "sr-knights", "side": "serb", "kind": "heavy_cavalry", "label": "Serbian knights"},
            {"id": "sr-horse-w", "side": "serb", "kind": "light_cavalry", "label": "Horse archers (west)"},
            {"id": "sr-horse-e", "side": "serb", "kind": "light_cavalry", "label": "Horse archers (east)"},
            {"id": "lazar", "side": "serb", "kind": "commander", "label": "Lazar"},
            {"id": "vuk", "side": "serb", "kind": "commander", "label": "Vuk Brankovic"},
            {"id": "vlatko", "side": "serb", "kind": "commander", "label": "Vlatko Vukovic"},
            {"id": "ot-left", "side": "ottoman", "kind": "infantry", "label": "Anatolians under Yakub"},
            {"id": "ot-janissaries", "side": "ottoman", "kind": "heavy_infantry", "label": "Janissaries",
             "strength": "up to 2,000", "strength_n": 2000},
            {"id": "ot-right", "side": "ottoman", "kind": "infantry", "label": "Rumelians under Bayezid"},
            {"id": "ot-archers-w", "side": "ottoman", "kind": "archers", "label": "Archers (west)", "strength": "c. 500"},
            {"id": "ot-archers-e", "side": "ottoman", "kind": "archers", "label": "Archers (east)", "strength": "c. 500"},
            {"id": "ot-camels", "side": "ottoman", "kind": "camels", "label": "Camel screen"},
            {"id": "ot-guard", "side": "ottoman", "kind": "cavalry", "label": "Sultan's guard"},
            {"id": "ot-cav-w", "side": "ottoman", "kind": "light_cavalry", "label": "Light horse (west)"},
            {"id": "ot-cav-e", "side": "ottoman", "kind": "light_cavalry", "label": "Light horse (east)"},
            {"id": "murad", "side": "ottoman", "kind": "commander", "label": "Murad I"},
            {"id": "yakub", "side": "ottoman", "kind": "commander", "label": "Yakub"},
            {"id": "bayezid", "side": "ottoman", "kind": "commander", "label": "Bayezid"},
        ],
        terrain=[
            {"id": "sitnica", "kind": "river", "label": "Sitnica", "line": SITNICA},
            {"id": "field", "kind": "field", "label": "Kosovo Field",
             "area": ellipse(P(0, 0), 2200, 1400), "conjectural": True},
            {"id": "gazimestan", "kind": "building", "label": "Gazimestan monument", "at": list(ANCHOR)},
            {"id": "pristina", "kind": "town", "label": "Pristina", "at": [21.16408, 42.66388]},
            {"id": "obilic", "kind": "town", "label": "Obilic", "at": [21.06886, 42.68643]},
        ],
    )
