"""Battle of Friedland, 14 June 1807 — map story builder.

Anchors: Friedland (Pravdinsk) 21.01834,54.4463 and Sortlack wood 21.00968,54.42587 (places/OSM+Wikidata);
Schwonau 20.94464,54.48296; the Alle (Lyna) line from OSM. Heinrichsdorf, Posthenen and the Posthenen
mill-stream are NOT found by places: placed conjecturally from the Wikipedia narrative (Heinrichsdorf
north-west on the road, Posthenen south-west, stream running in towards Friedland).
Orientation: the Russians stand with their backs to the Alle at Friedland, facing south-west/west
(left wing south, in the river bends by Sortlack; right wing north-west toward Heinrichsdorf).
The French face north-east: Ney right (Sortlack wood), Lannes centre, Mortier left (Heinrichsdorf).
Sources: Wikipedia, Battle of Friedland (Background, Battle, Aftermath).
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (21.01834, 54.4463)
P = local_frame(ANCHOR)

ALLE = [[21.0018, 54.43906], [21.02905, 54.44635], [21.01739, 54.46274], [21.02987, 54.47265],
        [21.06068, 54.47269], [21.06476, 54.49086], [21.07536, 54.48826], [21.07472, 54.47586]]
ALLE_S = [[21.01571, 54.33146], [21.02385, 54.33897], [21.01844, 54.3519], [21.03462, 54.36451],
          [21.02364, 54.37151], [21.02811, 54.37943], [21.01508, 54.38303], [21.02303, 54.39896],
          [21.00103, 54.40563], [21.01744, 54.4228], [21.01444, 54.43347], [21.0018, 54.43906]]

RU, FR = 231, 51  # Russian facing (SW), French facing (NE)


def L(s, d):
    """Point s metres along the Russian line (from the Sortlack end toward Heinrichsdorf), d metres out toward the French."""
    return P(-800 - 0.629 * s - 0.777 * d, -1800 + 0.777 * s - 0.629 * d)


def build() -> dict:
    st = Story()
    SW = dict(facing=RU)
    NE = dict(facing=FR)

    # ---- 1 evening 13 June
    st.step("eve", "Lannes meets the Russians", "13 June, evening",
        """Bennigsen's army was marching north toward Wehlau when, on the 13th, Lannes's advance guard reported
        large numbers of Russian troops at Friedland; the two sides fought for the rest of the day without
        result. Bennigsen saw what seemed an isolated French corps and believed he had time to cross the Alle,
        destroy it and withdraw over the river before the main French army came up. General Golitsyn drove off
        the French cavalry outposts, and that night the Russian main body began to occupy the town. Lannes sent
        aides galloping off for help to Napoleon, whose army was still spread over its various march routes.""")
    st.put("ru-advance", at=P(-500, -200), width=500, depth=50, **SW)
    st.put("ru-main", at=P(2200, -600), facing=270, width=1400, depth=300, frame=False)
    st.put("fr-lannes", at=L(1700, 1800), width=1500, depth=60, **NE)
    st.put("fr-lannes-cav", at=L(3600, 1700), width=600, depth=40, **NE)
    st.put("ru-bridges", at=P(250, -250), facing=270, width=200, depth=60)

    # ---- 2 early hours: Sortlack wood
    st.step("sortlack", "Fighting in the Sortlack wood", "14 June, early hours",
        """In the first hours of the 14th the French and Russians clashed in the Sortlack wood and in front of
        Posthenen. Lannes had never more than about 26,000 men, yet he showed a bold front and moved his troops
        to wherever the Russians pressed, forcing Bennigsen to feed more and more men across the Alle to dislodge
        him. A heavy, indecisive skirmish fire raged among the trees.""")
    st.put("fr-lannes-wood", at=P(-1100, -2200), width=500, depth=60, facing=FR, state="engaged")
    st.put("ru-skirm", at=P(-650, -2100), width=500, depth=30, facing=RU, state="engaged")
    st.put("fr-lannes", at=L(1700, 1300), width=1200, depth=60, move="advance", state="engaged")
    st.put("ru-advance", at=L(900, 80), width=900, depth=50, move="advance", state="engaged")
    st.note(P(-900, -2200), "Sortlack wood: skirmish fire", "clash")

    # ---- 3 Russians form up
    st.step("russians-form", "The Russian army forms west of the river", "By 6 am",
        """By six in the morning Bennigsen had close to 50,000 men over the Alle and drawn up west of Friedland.
        His infantry stood in two lines between the Heinrichsdorf road and the upper bends of the river, with
        the guns among them. Cavalry and Cossacks prolonged the right toward the wood north-east of
        Heinrichsdorf, small bodies of Cossacks pushed on as far as Schwonau, and batteries on the far bank
        covered the left. Bennigsen had thrown all his pontoon bridges at or near the bottleneck of Friedland,
        and so had trapped his own army on the west bank.""")
    st.put("ru-left", at=L(450, 0), width=800, depth=90, **SW)
    st.put("ru-centre", at=L(1600, 0), width=1200, depth=90, **SW)
    st.put("ru-right", at=L(2700, 0), width=1000, depth=90, **SW)
    st.put("ru-cav-right", at=L(3950, 150), width=1100, depth=60, **SW)
    st.put("ru-cossacks", at=P(-4650, 3850), width=500, depth=40, **SW)
    st.put("ru-reserve-cav", at=L(1300, -500), width=1000, depth=60, **SW)
    st.put("ru-batteries", at=P(900, -2400), width=600, depth=40, facing=270)
    st.hide("ru-main")
    st.hide("ru-advance")
    st.hide("ru-skirm")
    st.pin("ru-bennigsen", "ru-centre")
    st.put("fr-lannes-wood", state="engaged")

    # ---- 4 cavalry race and Mortier
    st.step("heinrichsdorf", "The race for Heinrichsdorf", "Morning",
        """Both sides used their cavalry freely to cover the forming of their lines. At the north-western end of
        the field the French horse under Grouchy and Nansouty won the race for Heinrichsdorf, and the head of
        Mortier's corps, French and Poles, appeared there and drove the Cossacks out of Schwonau. Lannes held on
        in the centre. Bennigsen, with the river behind him, now had to fight.""")
    st.put("fr-grouchy", at=P(-5300, 1500), width=800, depth=50, facing=FR)
    st.put("fr-mortier", at=P(-5100, 2300), width=1100, depth=60, facing=FR, conjectural=True)
    st.put("ru-cossacks", at=P(-3600, 2500), move="retreat", state="wavering")
    st.note(P(-4770, 4090), "Cossacks cleared from Schwonau", "event")

    # ---- 5 noon, Napoleon arrives
    st.step("noon", "Napoleon arrives and gives his orders", "Noon",
        """About midday Napoleon came up with some 40,000 men. He put Ney between Posthenen and the Sortlack wood,
        Lannes closing up on his left to make the centre, and Mortier at Heinrichsdorf as the left wing. Victor's
        corps and the Imperial Guard waited in reserve behind Posthenen, three cavalry divisions were added to
        the general reserve, and more cavalry was massed at Heinrichsdorf.
        He saw at once that the Russian left was cramped in the narrow tongue between the river and the
        Posthenen mill-stream, and chose it as the point of attack.""")
    st.put("fr-ney", at=L(600, 1450), width=1500, depth=70, facing=FR)
    st.put("fr-lannes", at=L(2500, 1700), width=1400, depth=60, move="advance", state="ready")
    st.put("fr-victor", at=P(-4800, -1000), width=900, depth=80, facing=FR, conjectural=True)
    st.put("fr-guard", at=P(-5200, -400), width=700, depth=70, facing=FR, conjectural=True)
    st.put("fr-cav-reserve", at=P(-4400, -1800), width=900, depth=60, facing=FR, conjectural=True)
    st.pin("fr-napoleon", "fr-victor")
    st.put("fr-lannes-wood", state="ready")
    st.put("fr-grouchy", at=P(-5000, 2100), move="advance")

    # ---- 6 afternoon bombardment
    st.step("afternoon", "A long afternoon of preparation", "Afternoon",
        """Napoleon spent the afternoon forming up the newly arrived columns, with an artillery bombardment
        covering the deployment. By late afternoon about 80,000 French had massed near the field. Bennigsen
        could still have pulled his army back over the river before Napoleon's whole army arrived, but, in poor
        health, he stayed at Friedland and took no measures to protect it. Both armies still had large
        detachments away toward Königsberg.""")
    st.put("fr-guns", at=L(1600, 1050), width=700, depth=30, facing=FR)
    st.fire("fr-guns", st.at("ru-centre"), "bombardment")

    # ---- 7 5pm Ney
    st.step("ney-attack", "Ney storms the Sortlack wood", "c. 17:00",
        """At five o'clock all was ready. Ney, preceded by heavy artillery fire, quickly carried the Sortlack wood
        and pushed on toward the Alle. Marchand's division on the right drove part of the Russian left into the
        river at Sortlack, while Bisson's division advanced on the left.""")
    st.put("fr-marchand", at=L(150, 700), width=700, depth=60, facing=FR, state="engaged")
    st.put("fr-bisson", at=L(1000, 800), width=700, depth=60, facing=FR, state="engaged")
    st.hide("fr-ney")
    st.put("fr-marchand", at=L(100, 100), move="attack")
    st.put("fr-bisson", at=L(900, 100), move="attack")
    st.put("ru-left", state="wavering", at=L(400, -150), move="retreat")
    st.note(P(-300, -2000), "Part of the Russian left driven into the river", "clash")

    # ---- 8 cavalry charge
    st.step("cav-charge", "Russian cavalry charges the gap", "Evening",
        """A furious Russian cavalry charge struck into the gap between Marchand and Bisson. The dragoon division
        of Latour-Maubourg met and repulsed it. The Russians were by now huddled in the bends of the river,
        presenting a dense target for the guns of Ney and of the general reserve.""")
    st.put("ru-cav-charge", at=L(450, -400), width=600, depth=50, **SW)
    st.put("ru-cav-charge", at=L(500, 200), move="charge", state="engaged")
    st.put("fr-dragoons", at=L(550, 1000), width=700, depth=50, facing=FR, state="engaged")
    st.put("fr-dragoons", at=L(550, 350), move="attack")
    st.note(L(600, 300), "Latour-Maubourg's dragoons hold the gap", "clash")

    # ---- 9 Russian counter
    st.step("counter", "Bennigsen's reserve cavalry drives Ney back", "Evening",
        """Ney's attack came to a halt, and Bennigsen's reserve cavalry then charged with great effect and
        drove his tired infantry back in disorder. As at Eylau, the coming of night seemed to rule out a clean
        decision, but on dry ground in June the old mobility of the French army counted for more.""")
    st.hide("ru-cav-charge")
    st.put("ru-reserve-cav", at=L(1000, 600), width=800, move="charge", state="engaged")
    st.put("fr-marchand", at=L(150, 650), move="retreat", state="wavering")
    st.put("fr-bisson", at=L(950, 750), move="retreat", state="wavering")
    st.put("fr-dragoons", at=L(550, 700), move="retreat")
    st.note(L(700, 450), "Ney thrown back in disorder", "event")

    # ---- 10 Dupont, Senarmont
    st.step("senarmont", "Sénarmont's guns at case-shot range", "Evening",
        """Dupont's division advanced rapidly from Posthenen and the French cavalry divisions drove the Russian
        squadrons back into the congested infantry along the bank. Then the artillery general Sénarmont ran a mass
        of guns forward to case-shot range. The canister tore the Russian ranks apart and within minutes the
        defence of the left collapsed.""")
    st.put("fr-dupont", at=P(-3400, -1450), width=800, depth=60, facing=FR)
    st.put("fr-dupont", at=L(1300, 900), move="advance", state="engaged")
    st.put("fr-senarmont", at=L(900, 1300), width=500, depth=30, facing=FR)
    st.put("fr-senarmont", at=L(650, 450), move="advance", state="engaged")
    st.fire("fr-senarmont", st.at("ru-left"), "canister")
    st.put("fr-cav-reserve", at=L(1100, 500), width=900, depth=60, move="charge", state="engaged", conjectural=True)
    st.put("ru-reserve-cav", state="routed", at=L(500, -250), move="rout")
    st.put("ru-left", state="routed", at=L(300, -450), move="rout")
    st.put("fr-marchand", state="engaged", at=L(250, 300), move="advance")
    st.put("fr-bisson", state="engaged", at=L(900, 350), move="advance")

    # ---- 11 Friedland burns
    st.step("friedland", "Friedland burns; the centre is attacked", "Evening",
        """Ney's exhausted infantry chased the broken Russian left into the streets of Friedland. Lannes and
        Mortier, who had held the Russian centre and right in place and mauled them with artillery, attacked as
        soon as the town was seen to be on fire. Dupont forded the mill-stream and struck the left flank of the
        Russian centre. It resisted stubbornly, but the French steadily forced it back.""")
    st.put("fr-marchand", at=P(-250, -350), move="pursuit", via=[P(-1130, -790)], state="engaged")
    st.put("fr-bisson", at=P(-100, -150), move="pursuit", via=[P(-1130, -790)], state="engaged")
    st.put("fr-dupont", at=L(1300, 200), move="flank", state="engaged")
    st.put("fr-lannes", at=L(2300, 700), move="attack", state="engaged")
    st.put("fr-mortier", at=L(4200, 800), move="attack", state="engaged", conjectural=True)
    st.put("ru-centre", state="engaged", at=L(1600, -100), move="retreat")
    st.put("ru-right", state="engaged", at=L(2700, -100), move="retreat")
    st.put("ru-cav-right", state="engaged")
    st.note(P(0, 0), "Friedland on fire", "event")

    # ---- 12 rout
    st.step("rout", "The rout over the Alle", "Night",
        """The Russians were forced against the Alle and fled across it in confusion; many drowned. Farther north
        the unbroken right wing drew off along the Allenburg road, and the French cavalry of the left wing,
        though ordered to pursue, did nothing. The French lost about 10,000 men and the Russians at least
        20,000, with 80 guns; estimates of the Russian losses run as high as 40,000.""")
    st.put("ru-left", state="destroyed", at=P(300, -500), move="rout")
    st.put("ru-centre", state="routed", at=P(1100, 500), move="rout")
    st.put("ru-reserve-cav", state="routed", at=P(500, -1000), move="rout")
    st.put("ru-right", at=P(-1700, 2300), move="retreat", state="wavering", conjectural=True)
    st.put("ru-cav-right", at=P(-2900, 2900), move="retreat", conjectural=True)
    st.put("fr-lannes", at=L(1700, -500), move="pursuit", state="ready")
    st.put("fr-marchand", state="ready")
    st.put("fr-bisson", state="ready")
    st.put("fr-dupont", state="ready")
    st.put("fr-mortier", at=L(4000, -100), move="pursuit", state="ready", conjectural=True)
    st.note(P(500, 0), "Many drown at the crossing", "death")

    ru, fr = "b", "a"
    units = [
        ("ru-advance", ru, "cavalry", "Golitsyn's troops"),
        ("ru-main", ru, "army", "Bennigsen's main body"),
        ("ru-bridges", ru, "baggage", "Pontoon bridges"),
        ("ru-skirm", ru, "light_infantry", "Russian skirmishers"),
        ("ru-left", ru, "infantry", "Russian left wing"),
        ("ru-centre", ru, "infantry", "Russian centre"),
        ("ru-right", ru, "infantry", "Russian right wing"),
        ("ru-cav-right", ru, "cavalry", "Cavalry of the right"),
        ("ru-cossacks", ru, "light_cavalry", "Cossacks"),
        ("ru-reserve-cav", ru, "heavy_cavalry", "Russian reserve cavalry"),
        ("ru-cav-charge", ru, "cavalry", "Russian cavalry"),
        ("ru-batteries", ru, "artillery", "Batteries beyond the Alle"),
        ("ru-bennigsen", ru, "commander", "Bennigsen"),
        ("fr-lannes", fr, "infantry", "Lannes's corps"),
        ("fr-lannes-cav", fr, "cavalry", "Lannes's cavalry"),
        ("fr-lannes-wood", fr, "light_infantry", "Skirmishers in the wood"),
        ("fr-grouchy", fr, "heavy_cavalry", "Grouchy and Nansouty"),
        ("fr-mortier", fr, "infantry", "Mortier's corps"),
        ("fr-ney", fr, "infantry", "Ney's corps"),
        ("fr-marchand", fr, "infantry", "Marchand's division"),
        ("fr-bisson", fr, "infantry", "Bisson's division"),
        ("fr-victor", fr, "infantry", "Victor's I Corps"),
        ("fr-guard", fr, "heavy_infantry", "Imperial Guard"),
        ("fr-cav-reserve", fr, "heavy_cavalry", "Reserve cavalry divisions"),
        ("fr-guns", fr, "artillery", "French artillery"),
        ("fr-dragoons", fr, "cavalry", "Latour-Maubourg's dragoons"),
        ("fr-dupont", fr, "infantry", "Dupont's division"),
        ("fr-senarmont", fr, "artillery", "Sénarmont's guns"),
        ("fr-napoleon", fr, "commander", "Napoleon"),
    ]
    terrain = [
        {"id": "alle", "kind": "river", "label": "Alle", "line": ALLE},
        {"id": "alle-south", "kind": "river", "label": "Alle", "line": ALLE_S},
        {"id": "friedland", "kind": "town", "label": "Friedland", "at": P(0, 0)},
        {"id": "sortlack", "kind": "woods", "label": "Sortlack wood", "area": ellipse(P(-1000, -2200), 600, 800)},
        {"id": "schwonau", "kind": "village", "label": "Schwonau", "at": P(-4770, 4090)},
        {"id": "heinrichsdorf", "kind": "village", "label": "Heinrichsdorf", "at": P(-5000, 2000), "conjectural": True},
        {"id": "posthenen", "kind": "village", "label": "Posthenen", "at": P(-3500, -1200), "conjectural": True},
        {"id": "millstream", "kind": "stream", "label": "Posthenen mill-stream",
         "line": [P(-3500, -1200), P(-2400, -1150), P(-1400, -1050), P(-1000, -620), P(-300, -250)], "conjectural": True},
        {"id": "hr-road", "kind": "road", "label": "Heinrichsdorf road",
         "line": [P(-5000, 2000), P(-3000, 900), P(-1200, 250), P(0, 0)], "conjectural": True},
    ]
    sides = [
        {"id": "a", "name": "French Empire and allies", "color": "#1d4ed8",
         "polity": {"name": "First French Empire", "wikidata": "Q71084"},
         "contingents": [{"id": "saxony", "name": "Kingdom of Saxony", "wikidata": "Q153015"}],
         "commanders": [{"name": "Napoleon", "wikidata": "Q517", "role": "Emperor"},
                        {"name": "Jean Lannes", "wikidata": "Q273032", "role": "Marshal"},
                        {"name": "Michel Ney", "wikidata": "Q40756", "role": "Marshal"},
                        {"name": "Édouard Mortier", "wikidata": "Q273883", "role": "Marshal"},
                        {"name": "Claude Victor-Perrin", "wikidata": "Q372750", "role": "general, I Corps"},
                        {"name": "Emmanuel de Grouchy", "wikidata": "Q333821", "role": "cavalry general"},
                        {"name": "Alexandre-Antoine Hureau de Sénarmont", "wikidata": "Q2833336", "role": "artillery general"}],
         "strength": "80,000 (65,000 engaged); 118 guns", "losses": "8,000 to 10,000"},
        {"id": "b", "name": "Russian Empire", "color": "#b91c1c",
         "polity": {"name": "Russian Empire", "wikidata": "Q34266"},
         "commanders": [{"name": "Levin August von Bennigsen", "wikidata": "Q57777", "role": "commander"},
                        {"name": "Pyotr Bagration", "wikidata": "Q239260", "role": "general"},
                        {"name": "Andrei Gorchakov", "wikidata": "Q1976235", "role": "general"},
                        {"name": "Dmitry Golitsyn", "wikidata": "Q606448", "role": "cavalry general"}],
         "strength": "46,000 to 60,000; 120 guns", "losses": "20,000 to 40,000 killed, wounded and captured; 80 guns"},
    ]
    us = []
    for uid, side, kind, label in units:
        us.append({"id": uid, "side": side, "kind": kind, "label": label})
    return st.doc(
        slug="battle-of-friedland", kind="battle", schema=3,
        entity={"name": "Battle of Friedland", "wikidata": "Q241108"},
        title="Battle of Friedland", date_label="14 June 1807", year=1807,
        intro="""On 14 June 1807, near the Prussian town of Friedland on the Alle (now Pravdinsk in the Kaliningrad
        Oblast), Napoleon's army broke Bennigsen's Russians. Bennigsen thought Lannes's corps stood alone and sent
        his army over the river to destroy it. Lannes held on all morning until Napoleon came up with the main
        army. By late afternoon some 80,000 French had massed near the field against a Russian army of about
        50,000 to 60,000 men on the west bank, all of whose bridges stood at or near the bottleneck of the town. At five
        o'clock Ney attacked the Russian left in the river bends, Sénarmont's massed guns shattered the Russian
        defence at case-shot range, and much of the Russian army fled across the Alle in disorder. The defeat
        drove Tsar Alexander to the talks at Tilsit.""",
        outcome="Decisive French victory. Much of the Russian army was routed over the Alle, and the Tilsit settlements ended the War of the Fourth Coalition.",
        uncertainty="""The positions of Heinrichsdorf and Posthenen and the course of the Posthenen mill-stream are
        not precisely known; they are reconstructed from the course of the battle and marked conjectural. Unit
        frontages, the depths of the lines and the routes of the French reserve and of the retreating Russian
        right are schematic. Russian strength is given as 46,000 to 60,000: nearly 50,000 had crossed the Alle
        by 6 am, and about 50,000 to 60,000 stood on the west bank before Napoleon's main army arrived. French
        losses are given as about 10,000, or as 8,000 to 10,000. Russian losses are put at no fewer than 20,000,
        or at 20,000 to 40,000 killed, wounded and captured, and the army is said to have lost over 40 percent
        of its soldiers on the field; how many drowned in the Alle is unknown. Clock times are given only for
        the Russian deployment (by 6 am), Napoleon's arrival (noon) and Ney's attack (five o'clock); the other
        phases are placed in order, not by the hour.""",
        sources=[{"title": "Battle of Friedland — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Friedland", "kind": "web"}],
        sides=sides, units=us, terrain=terrain)
