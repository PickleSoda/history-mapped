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
    st.step("deployment", "Two armies on the Kosovo Field", "15 June, before the fighting",
        """The Serbian coalition has come into Kosovo by way of Prokuplje and the Ottoman host by way of Pristina,
        which Murad reached on 14 June, and they meet on the open plain a few kilometres north-west of the town.
        Lazar holds the centre, Vuk Brankovic the right and the Bosnian Vlatko Vukovic the left with the foreign
        contingents, with the heavy horse massed in front. Murad faces them with the Anatolian troops under Yakub on
        his left, the Rumelian troops under Bayezid on his right, archers on both wings and the Janissaries in the
        middle. The numbers are uncertain: the leading estimate among Western scholars is 15,000 to 20,000 for Lazar
        and 27,000 to 30,000 for Murad.""")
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
    st.step("archers", "Archers open the fight", "The opening",
        """The fighting is believed to open with Ottoman archers shooting at the Serbian horse, whose knights then
        make ready to charge. Ottoman sources claim that Murad set camels in front of his line to scare the Serbian
        cavalry, and a Florentine letter of 1389 speaks of attackers breaking through the enemy lines and a circle of
        chained camels to reach the sultan's tent. The Serbian knights form up in a wedge and aim at the Ottoman
        left, where Yakub's Anatolians stand.""")
    st.put("ot-archers-w", at=P(-750, -300), move="advance", state="engaged")
    st.put("ot-archers-e", at=P(800, -300), move="advance")
    st.put("sr-knights", at=P(-250, 330), shape="wedge", width=700, depth=60)
    st.note(P(-750, -150), "Arrow volleys on the knights", "event", conjectural=True)

    # ---------------- 3 the charge
    st.step("charge", "The knights' charge", "After the archery",
        """The Serbian heavy horse drives into the Ottoman left and breaks through it. The Serbs have the early
        advantage: the wing commanded by Yakub Celebi is badly damaged. Against the centre and the right wing the
        charge is less successful.""")
    st.put("ot-archers-w", at=P(-800, -520), move="retreat", state="wavering")
    st.put("sr-knights", at=P(-700, -480), facing=180, shape="wedge", width=600, depth=60,
           move="charge", state="engaged")
    st.put("ot-left", at=P(-750, -750), state="wavering")
    st.note(P(-720, -620), "Yakub's wing breached", "clash")

    # ---------------- 4 ottoman counter
    st.step("counter", "Light horse hit back", "When the charge is spent",
        """When the knights' charge is over, light Ottoman cavalry and light infantry counterattack, and the Serbs'
        heavy armour becomes a disadvantage. The Serbian charge has hurt the enemy without ending the battle.""")
    st.put("ot-cav-w", at=P(-1250, -420), move="charge", state="engaged", width=400)
    st.put("ot-left", at=P(-750, -650), state="engaged", conjectural=True)
    st.put("sr-knights", at=P(-650, -350), facing=180, state="wavering", move="retreat", conjectural=True)
    st.put("sr-right", at=P(-750, 400), move="advance", state="engaged", conjectural=True)

    # ---------------- 5 centre and Bosnians
    st.step("centre", "The centre and the Bosnians", "Meanwhile",
        """In the centre the Serbian foot under Lazar pushes the Ottoman line back. On the other wing Bayezid's
        troops barely hold off Vlatko Vukovic's Bosnians, who inflict disproportionately heavy losses on them. Murad
        stands behind the Janissaries with his cavalry guard while the issue hangs.""")
    st.put("sr-centre", at=P(50, -560), facing=180, move="advance", state="engaged")
    st.put("ot-camels", at=P(50, -630), state="wavering", move="retreat", conjectural=True)
    st.put("ot-janissaries", at=P(50, -700), facing=0, move="retreat", state="engaged")
    st.put("sr-left", at=P(800, -590), move="advance", state="engaged")
    st.put("ot-archers-e", at=P(800, -760), move="retreat", state="wavering", conjectural=True)
    st.put("ot-right", state="engaged")
    st.put("ot-cav-w", at=P(-950, -300), state="engaged")

    # ---------------- 6 murad
    st.step("murad", "The sultan is killed", "Time disputed",
        """Murad is killed, the only Ottoman sultan ever killed in battle. The killing is attributed to the Serbian
        knight Milos Obilic, who in one early account pretended to desert and, when brought before Murad, killed him
        with a hidden dagger. A Florentine letter of 1389 speaks of twelve lords cutting their way to the sultan's
        tent but does not name the killer. Accounts disagree on who did it and when: early on, once the battle had
        turned against the Serbs, or just after it ended.""")
    st.put("murad", at=P(50, -800), state="killed", conjectural=True)
    st.note(P(50, -850), "Murad I killed", "death", conjectural=True)
    st.put("ot-guard", at=P(50, -800), state="engaged", conjectural=True)

    # ---------------- 7 bayezid counter
    st.step("bayezid", "Bayezid turns the day", "The turn",
        """Bayezid leads a ferocious Ottoman counterattack that pushes the Serbian forces back. Both flanks still
        hold, and Vukovic's Bosnians drift toward the centre to make up for the heavy losses of the Serbian
        infantry.""")
    st.put("ot-right", at=P(800, 150), move="charge", state="engaged")
    st.put("ot-janissaries", at=P(50, 200), move="advance", state="engaged")
    st.put("sr-centre", at=P(50, 350), state="wavering", move="retreat")
    st.put("sr-left", at=P(550, 250), state="engaged", move="retreat")
    st.put("sr-knights", at=P(-350, 520), move="retreat", state="wavering", conjectural=True)

    # ---------------- 8 vuk
    st.step("vuk", "Brankovic leaves the field", "Later in the day",
        """Vuk Brankovic sees there is no hope of victory once Lazar is taken, and withdraws to save as many men as
        he can. Popular tradition later made this a betrayal of Lazar, a charge largely seen as unfounded. Some time
        after his withdrawal, the remaining Bosnian and Serbian forces conclude that victory is out of reach.""")
    st.put("sr-right", at=P(-1000, 900), move="retreat", state="ready", facing=180)
    st.put("sr-horse-w", at=P(-1350, 950), move="retreat")
    st.put("ot-left", at=P(-750, 100), move="advance", state="engaged")
    st.put("lazar", at=P(50, 500), state="captured", by="ottoman")
    st.note(P(50, 560), "Lazar captured", "capture", conjectural=True)

    # ---------------- 9 rout
    st.step("rout", "The coalition yields the field", "Later in the day",
        """The Ottomans prevail and rout the Serbian infantry, and the remaining Bosnian and Serbian forces yield the
        field. Both armies are destroyed. Lazar is dead, Murad is dead and the casualties are known only to have
        been very heavy. Neither side's reports are neutral, so who won is itself disputed.""")
    st.put("sr-centre", at=P(50, 800), move="rout", state="routed")
    st.put("sr-left", at=P(700, 800), move="retreat", state="wavering")
    st.put("sr-knights", at=P(-650, 700), move="rout", state="routed")
    st.put("sr-horse-e", at=P(1350, 800), move="retreat", state="wavering")
    st.put("ot-janissaries", at=P(50, 400), state="ready")
    st.put("ot-right", at=P(800, 350), state="ready")
    st.put("ot-left", at=P(-750, 300), state="ready")
    st.put("ot-cav-w", at=P(-950, 450), move="pursuit", conjectural=True)
    st.put("ot-cav-e", at=P(1250, 550), move="pursuit", conjectural=True)
    st.put("lazar", state="killed")

    # ---------------- 10 aftermath
    st.step("aftermath", "What the field left", "After the battle",
        """Both armies have been destroyed and both leaders are dead. Serbian manpower is depleted, and Serbia can
        no longer field large armies against later Ottoman campaigns, which draw on new reserves from Anatolia. The
        Serbian principalities not already vassals become so in the following years. Early reports in Europe dwelt
        on the sultan's death, and King Tvrtko wrote to Trogir and to Florence claiming that he had defeated the
        Ottomans. The battle later became the centre of the Kosovo Myth, remembered each year on Vidovdan.""")
    st.put("ot-janissaries", at=P(50, 450), facing=0, state="ready", conjectural=True)
    st.put("ot-guard", at=P(50, 100), state="ready", move="advance", conjectural=True)
    st.note(P(50, 250), "Both armies destroyed", "label", conjectural=True)

    return st.doc(
        slug="battle-of-kosovo", kind="battle", schema=2,
        entity={"name": "Battle of Kosovo", "wikidata": "Q179288"},
        title="Battle of Kosovo",
        date_label="15 June 1389", year=1389,
        intro="""On the Kosovo Field north-west of modern Pristina, the Serbian prince Lazar Hrebeljanovic and an
        invading Ottoman army under Sultan Murad I fought one of the largest battles of the late Middle Ages. Lazar
        led his own Moravian Serbs, a contingent of his son-in-law Vuk Brankovic and a force from King Tvrtko of
        Bosnia under Vlatko Vukovic, with some foreign contingents. Murad led Anatolian and Rumelian troops with his
        sons Yakub and Bayezid and the Janissary core. Reliable accounts are scarce and partisan, and the course of
        the battle is known only in outline: archers, a Serbian knightly charge that breaks through the Ottoman left,
        an Ottoman counterattack, and a hard day that ends with the coalition giving up the field.""",
        outcome="Inconclusive: Lazar and Murad were both killed, both armies were destroyed, and in the following years the Serbian principalities not already Ottoman vassals became so.",
        uncertainty="""The leading estimate among Western scholars gives
        Lazar 15,000 to 20,000 men and Murad 27,000 to 30,000, a higher one 25,000 and 40,000; other figures for
        Lazar run from 12,000 to 30,000. The coalition's make-up is disputed: Albanian historiography, on Ottoman
        sources, says Albanians may have been a quarter of it, Serbian historiography minimises them, and Dejan
        Djokic came to doubt a broad multi-ethnic coalition. Positions and distances are reconstructed, as are the
        camel screen, the Ottoman reserves and archer positions (around 1,000 on the wings); one
        account puts Bayezid on the left wing. Who killed Murad (Milos Obilic, Lazar in Mignanelli's 1416 account, or a Hungarian knight) and
        when (early, once the battle turned, or after it) are disputed. One account has Lazar captured, another
        killed in the fighting. The betrayal charge against Brankovic is traced both to Mavro Orbini (1601) and to
        Kosovo-myth narratives first created by Lazar's son Stefan Lazarevic; it is largely seen as unfounded,
        though Momcilo Spremic held it possible. One account has the Serbian and Bosnian forces yielding the field,
        another has the remnants of both armies retreating. The battle is dated 15 June 1389, but the Florentine
        reply of 20 October 1389 is read as placing it on 28 June, St Vitus's day; Vidovdan, kept by the Julian
        calendar, falls on 28 June Gregorian in the 20th and 21st centuries.""",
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
            {"id": "ot-archers-w", "side": "ottoman", "kind": "archers", "label": "Archers (west)"},
            {"id": "ot-archers-e", "side": "ottoman", "kind": "archers", "label": "Archers (east)"},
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
