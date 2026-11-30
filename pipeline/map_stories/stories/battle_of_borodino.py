"""Battle of Borodino, 7 September 1812 — map story builder.

Anchors: Borodino village (places, osm), Semyonovskoye, Shevardino, Gorki (places); Kolocha line from OSM
(local name Колочь). Raevsky redoubt, the three flèches, Utitsa mound and the Old/New Smolensk roads are placed
from the mainstream reconstruction described in the Wikipedia article (conjectural).
Orientation: Russians stand east of the Kolocha/Semyonovka, right (1st Army) at Borodino and the Kurgan
heights in the north, left (2nd Army) at the flèches and Semyonovskoye, far left at Utitsa; they face west.
French attack from the west, facing east; Napoleon watched from near the captured Shevardino redoubt.
Sources: Wikipedia, Battle of Borodino (Position, flèches, redoubt, Cossack raid, Utitsa, Guard sections).
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, local_frame, when

ANCHOR = (35.81989, 55.52803)  # Borodino village
P = local_frame(ANCHOR)
KOLOCHA = [[35.74255, 55.49515], [35.76311, 55.50831], [35.77484, 55.50973], [35.77334, 55.51298], [35.79359, 55.51389], [35.80817, 55.5225], [35.8174, 55.52184], [35.83223, 55.53448], [35.84034, 55.53226], [35.83774, 55.53821], [35.8458, 55.5354], [35.85244, 55.5466], [35.86046, 55.54088], [35.86323, 55.54864], [35.85758, 55.55432], [35.86806, 55.56614]]
SHEV = (35.7953, 55.5047)
SEMY = (35.83278, 55.50833)
GORKI = (35.84807, 55.53103)


def build() -> dict:
    st = Story()
    d = lambda day: when(1812, 9, day)

    st.step("shevardino", "Shevardino redoubt, 5-6 September", "5-6 Sept", """
        Two days before the main battle the French advance guard ran into Russian rearguards on the Moscow road.
        Murat's cavalry pushed Konovnitsyn's men back, and on the 6th Eugene's corps threatened their flank.
        The Russians fell back on the Shevardino redoubt, where Compans's division, Murat's cavalry and
        Poniatowski's Poles stormed it from the west and south. Kutuzov himself had to order the garrison out.
        The redoubt fell at a cost of thousands, but the Russian left was left unanchored and had to be
        redrawn further east, around the village of Utitsa.""", date=d(5))
    st.put("r-rear", at=P(-1550, -2590), facing=270, width=260, depth=40, state="engaged")
    st.put("f-murat", at=P(-2050, -2450), facing=90, width=500, depth=40, state="engaged")
    st.put("f-davout", at=P(-2100, -2850), facing=60, width=350, depth=40, state="engaged")
    st.put("f-pon", at=P(-1500, -3500), facing=20, width=400, depth=40, state="engaged")
    st.note(P(-1550, -2590), "Shevardino redoubt stormed", "clash")

    st.step("dispositions", "The armies take position", "Night 6-7 Sept", """
        Kutuzov drew the army into an arc about eight kilometres long from the Moskva River along the Kolocha,
        with the stronger 1st Army under Barclay on the right by Borodino, and Bagration's 2nd Army on the left
        at the flèches and Semyonovskoye. Further south Tuchkov's corps held the Utitsa mound guarding the
        Old Smolensk road. Napoleon, sick with a cold, set his corps with Eugene on the north, Davout, Ney and
        Junot opposite the flèches, Poniatowski on the south, the Guard behind.""",
        date=d(7), light="night")
    st.hide("r-rear")
    st.put("f-murat", at=P(-800, -2650), facing=90, width=500, depth=40, state="ready", move="march")
    st.put("f-davout", at=P(-1000, -1950), facing=80, width=500, depth=40, state="ready", move="march")
    st.put("f-pon", at=P(-1700, -3900), facing=70, width=450, depth=40, state="ready")
    st.put("f-eugene", at=P(-800, 100), facing=90, width=500, depth=40)
    st.put("f-battery", at=P(-900, -1150), facing=90, width=320, depth=30)
    st.put("f-ney", at=P(-1000, -2300), facing=80, width=400, depth=40)
    st.put("f-junot", at=P(-1450, -2800), facing=80, width=350, depth=40)
    st.put("f-guard", at=P(-2100, -2050), facing=90, width=500, depth=60)
    st.put("f-napoleon", at=P(-1650, -2500), facing=90, width=60, depth=40)
    st.put("r-jagers", at=P(-30, -120), facing=270, width=180, depth=30)
    st.put("r-right", at=P(500, -300), facing=270, width=700, depth=50)
    st.put("r-redoubt", at=P(280, -1050), facing=270, width=120, depth=50, conjectural=True)
    st.put("r-centre", at=P(520, -1050), facing=270, width=350, depth=50)
    st.put("r-fleches", at=P(-120, -1950), facing=270, width=450, depth=40, conjectural=True)
    st.put("r-left", at=P(560, -2200), facing=270, width=550, depth=50)
    st.put("r-tuchkov", at=P(250, -4100), facing=250, width=700, depth=50, conjectural=True)
    st.put("r-guard", at=P(1500, -1300), facing=270, width=500, depth=60, conjectural=True)
    st.put("r-cav", at=P(750, -1750), facing=270, width=350, depth=30, conjectural=True)
    st.put("r-cossacks", at=P(1500, 1400), facing=270, width=500, depth=40, frame=False, conjectural=True)
    st.put("r-kutuzov", at=P(1700, 100), facing=270, width=60, depth=40, conjectural=True)

    st.step("opening", "Cannonade and the fight for Borodino", "From 06:00", """
        The battle opened at six with the fire of the French grand battery of 102 guns against the Russian
        centre. On the northern flank Eugene's corps rushed Borodino village and took it from the Guard Jagers,
        but its columns lost cohesion beyond the village and were thrown back, so Delzons was left to hold
        Borodino. Eugene then pushed Morand's division north of the Semyonovka and the rest across three
        bridges over the Kolocha, putting them on the same bank as the Russians and facing the Raevsky redoubt.""",
        date=d(7), light="day")
    st.put("f-eugene", at=P(-120, -20), facing=90, state="engaged", move="attack")
    st.put("r-jagers", at=P(150, -120), state="engaged", move="retreat")
    st.fire("f-battery", st.pl("r-redoubt")["at"], "102-gun battery")
    st.note(P(0, 0), "Borodino village taken", "clash")

    st.step("fleches", "The flèches change hands", "c. 06:00-09:00", """
        Davout sent Compans's division at the southernmost flèche with Dessaix echeloned to its left, against
        Vorontsov's and Neverovsky's divisions. Compans and Dessaix were wounded, Davout had his horse shot under
        him, and Rapp was hit for the twenty-second time of his career. By about half past seven the three
        flèches were French, but Bagration counterattacked and threw them out, until Ney's 24th Regiment
        retook them. Bagration asked Barclay for help and guard regiments, grenadiers and twenty-four heavy guns
        were rushed to Semyonovskoye.""", light="day")
    st.put("f-davout", at=P(-420, -1960), facing=80, state="engaged", move="attack")
    st.put("r-fleches", state="engaged")
    st.put("f-ney", at=P(-650, -2300), facing=80, state="engaged", move="attack")
    st.put("r-left", state="engaged")
    st.put("r-guard", at=P(850, -2050), facing=270, move="march")
    st.note(P(-120, -1950), "Flèches taken and retaken", "clash")

    st.step("utitsa", "Fighting at Utitsa", "From the morning", """
        In the south, Poniatowski's 10,000 Poles could not drive through the dense, marshy woods that
        Russian jagers held, so they turned back toward Yelnya and then moved east. They
        took Utitsa village and its mound at the first try. Nikolay Tuchkov, who had some 23,000 men, half of
        them untrained militia, threw them out by eight and was mortally wounded in the counterattack. Junot's
        Westphalians joined the attack and retook the village, which the Russians set on fire. Afterwards the fight sank into skirmish and cannonade,
        and Baggovut took over the Russian wing.""", light="day")
    st.put("f-pon", at=P(-400, -4000), facing=70, state="engaged", move="attack")
    st.put("r-tuchkov", at=P(150, -4050), state="engaged")
    st.put("f-junot", at=P(-450, -3650), facing=120, state="engaged", move="attack")
    st.note(P(-150, -4250), "Utitsa mound: Tuchkov mortally wounded", "death")

    st.step("fleches-fall", "Bagration is wounded; the flèches are lost", "09:00-11:30", """
        The French made seven assaults on the flèches and each was beaten back in close fighting through
        thick smoke. Murat's cavalry swung round the flèches and met Duka's cuirassiers backed by Neverovsky,
        and was driven to shelter among the Wurttemberg infantry. About eleven Bagration was hit in the leg
        by splinters, and word of his fall spread through the 2nd Army. Barclay's reinforcements were torn up by
        French guns, and by 11:30 Friant's division held the position. Dokhturov took over the left.""", light="day")
    st.put("f-murat", at=P(-350, -2150), facing=90, state="engaged", move="charge")
    st.put("r-cav", at=P(150, -2300), facing=250, state="engaged", move="charge")
    st.put("r-fleches", state="routed", at=P(350, -1750), move="retreat")
    st.put("f-davout", at=P(-100, -1950), move="advance")
    st.put("r-left", at=P(750, -2300), state="wavering", move="retreat")
    st.note(P(100, -2050), "Bagration wounded c. 11:00", "death")

    st.step("redoubt-first", "Attacks on the Raevsky redoubt", "Before midday", """
        The redoubt, a big open-backed earthwork with nineteen 12-pounders, stood in the centre. Broussier
        and Morand attacked behind heavy fire and Bonnamy's brigade broke in, but Yermolov brought up three horse
        batteries to blast the open-ended work, while the 3rd Battalion of the Ufa Regiment and two jager regiments
        brought up by Barclay went in with the bayonet and returned the redoubt to Russian control.
        Sorbier massed 36 guard guns and 49 horse guns in a huge barrage while Ney and Davout crossed
        fire from the Semyonovskaya heights. Barclay, bringing up troops against an attacking French brigade,
        called it a walk into hell.""", light="day")
    st.put("f-eugene", at=P(-380, -700), facing=90, state="engaged", move="attack")
    st.put("r-redoubt", state="engaged")
    st.put("r-centre", state="engaged")
    st.put("f-battery", at=P(-750, -1250), facing=90, state="engaged", move="advance")
    st.note(P(280, -1050), "Redoubt changes hands", "clash")

    st.step("cossacks", "The Cossack raid on the French left", "07:30-noon", """
        Early on Platov's Cossacks found a ford over the Kolocha on the far Russian right, and on Toll's
        suggestion Uvarov's 1st Cavalry Corps joined the venture. Kutuzov agreed casually: he and Uvarov both
        took it for a feint, and about 8,000 horse and 12 guns went round without infantry. Near midday they came out behind
        Eugene's IV Corps, just as it was ordered to attack the redoubt again. The panic near the baggage and
        the imperial headquarters made Eugene pull his corps back west. The raid achieved little in combat, but
        it bought the Russians about two hours.""", light="day")
    st.put("r-cossacks", at=P(-1200, -250), facing=250, move="flank", via=[P(400, 900), P(-700, 450)], state="engaged", frame=True)
    st.put("f-eugene", at=P(-900, -150), facing=300, move="retreat", state="engaged")
    st.note(P(-1200, -250), "Eugene recalls his corps", "event")

    st.step("redoubt-fall", "The final attack, 14:00-15:30", "14:00-15:30", """
        At two Napoleon renewed the assault with Broussier, Morand and Gerard, with Chastel's light horse on
        the left and the II Reserve Cavalry Corps on the right. Likhachyov's 24th Division fought under his
        motto, "Brothers, behind us is Moscow!" Caulaincourt led Watier's cuirassiers at the open rear of the work
        and was killed as the charge was beaten off; then Thielmann's Saxons and Poles struck the rear and officers
        and sergeants of his command forced their horses through the embrasures. At 15:30
        the redoubt fell and Likhachyov was captured, but the Russian Guard cavalry beat off the breakthrough.""", light="day")
    st.put("f-eugene", at=P(100, -900), facing=90, state="engaged", move="attack")
    st.put("f-cav", at=P(-250, -750), facing=100, width=500, depth=40, state="engaged", conjectural=True)
    st.put("r-cossacks", at=P(1100, -100), facing=270, state="ready", move="retreat", frame=True)
    st.put("r-redoubt", state="destroyed", at=P(280, -1050))
    st.put("r-centre", at=P(640, -1050), state="wavering", move="retreat")
    st.put("r-guardcav", at=P(900, -900), facing=270, width=400, depth=30, state="engaged", conjectural=True)
    st.note(P(280, -1050), "Raevsky redoubt falls, 15:30", "capture")
    st.note(P(560, -1500), "Caulaincourt killed", "death")

    st.step("guard", "Napoleon keeps the Guard back", "c. 15:00-18:00", """
        By three the French were spent and the Russian line was in grave trouble. Murat's staff chief Belliard
        rode to the Emperor and, as Segur tells it, urged that one push would settle the war, and Berthier and Daru
        agreed. Bessieres was one of the very few who strongly advised against it. Napoleon refused Rapp and then Ney: he would not risk the last
        reserve so far from France. He ordered Mortier to hold his ground and had about 400 guns keep up the
        cannonade. The Russians had fallen back to the next ridge-line, where Kutuzov ordered the Russian
        Guard to hold, and it stood under artillery fire from four to six.""", light="dusk")
    st.put("f-guard", at=P(-1800, -2000), state="ready")
    st.put("f-napoleon", at=P(-1650, -2300))
    st.put("r-guard", at=P(950, -1500), state="ready")
    st.put("r-right", at=P(900, -300), move="retreat", state="ready")
    st.put("r-left", at=P(1000, -2300), move="retreat")
    st.note(P(-1800, -2000), "Imperial Guard stays in reserve", "label")

    st.step("aftermath", "The Russians withdraw", "8 September", """
        Both armies stood exhausted. Kutuzov knew his army was too badly mauled to fight on the next day and
        chose to retreat with it intact, and on 8 September the Russians marched off toward Mozhaysk. Both
        sides lost over a third of their armies, and dozens of generals were killed or wounded. French General
        Staff Inspector Denniee counted about 28,000 French losses for the day; some 52,000 Russians were
        reported dead, wounded or missing for 5 and 7 September together, though about 8,000 of them later
        returned to their units. Moscow fell a week later. The French were left in possession of a battlefield and
        an empty Moscow, while the Russian army survived to fight on.""", date=d(8), light="day")
    st.put("r-right", at=P(1900, -300), move="retreat")
    st.put("r-centre", at=P(1900, -1050), move="retreat")
    st.put("r-left", at=P(2000, -2300), move="retreat")
    st.put("r-guard", at=P(2050, -1500), move="retreat")
    st.put("r-tuchkov", at=P(1500, -3600), move="retreat", state="ready")
    st.put("f-davout", at=P(-100, -1950), state="ready")
    st.put("f-pon", at=P(-300, -4000), state="ready")

    S = lambda i, n, c, role, strength, **kw: {"id": i, "name": n, "color": c, **kw}
    return st.doc(
        slug="battle-of-borodino", kind="battle", entity={"name": "Battle of Borodino", "wikidata": "Q184320"},
        title="Battle of Borodino", date_label="7 September 1812", year=1812,
        intro="""Borodino was the bloodiest single day of the Napoleonic Wars. On 7 September 1812, near the village
            of Borodino west of Mozhaysk, Napoleon's Grande Armee met Kutuzov's Russians who had at last turned to
            fight on the road to Moscow. The Russians held an arc behind the Kolocha stream, with earthworks at the
            Raevsky redoubt and the three flèches. Napoleon broke the left and took the centre by afternoon
            but could not destroy the army, and he would not risk his Guard. Both sides lost tens of thousands.""",
        outcome="Tactical French gain of the field at huge cost; Russians retreated intact and Moscow fell a week later.",
        uncertainty="""Strengths and losses are disputed. Overall ranges of 103,000-135,000 French and 125,000-160,000
            Russian troops, and of 30,000-42,000 French and 40,000-53,000 Russian killed, wounded or missing, are
            unattributed. French General Staff Inspector Denniee put French losses at about 28,000 for the day; the
            Russian figures cover 5 and 7 September, and counted the same way French losses come to 34,000-35,000. Some 52,000 Russians were reported dead, wounded or
            missing, 44,000 once some 8,000 men separated from their units returned. Accounts differ between three flèches and seven French
            assaults, and four flèches and an eighth assault at noon. Where Kutuzov stood is disputed: Wolzogen, and
            Riehn and Mikaberidze for the afternoon, put him half an hour behind the front; Chandler keeps him with
            the army. The 8 September retreat is described both as eastward to Mozhaysk and as a move to the south.
            The Shevardino redoubt's purpose is disputed (Kutuzov: a delay; Buturlin: an observation point; Witner
            and Ratch: a threat to the French right; Yermolov: cover for redeploying the Russian left). Most scholars
            call the battle a draw or a French Pyrrhic victory, Kagan a costly Russian victory. Only some times are
            recorded; the rest are approximate. Positions of the earthworks, Utitsa, Kutuzov and the units are
            reconstructed.""",
        sources=[{"title": "Battle of Borodino - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Borodino", "kind": "web"}],
        sides=[
            {"id": "f", "name": "French Empire and allies", "color": "#1d4ed8", "polity": {"name": "First French Empire", "wikidata": "Q71084"},
             "commanders": [{"name": "Napoleon", "wikidata": "Q517", "role": "Emperor"}, {"name": "Louis-Nicolas Davout", "wikidata": "Q158778", "role": "I Corps"},
                            {"name": "Michel Ney", "wikidata": "Q40756", "role": "III Corps"}, {"name": "Joachim Murat", "wikidata": "Q151173", "role": "cavalry"},
                            {"name": "Eugene de Beauharnais", "wikidata": "Q155545", "role": "IV Corps"}, {"name": "Jozef Poniatowski", "wikidata": "Q154382", "role": "V Corps"}],
             "strength": "103,000-135,000", "losses": "30,000-42,000 killed, wounded or missing"},
            {"id": "r", "name": "Russian Empire", "color": "#15803d", "polity": {"name": "Russian Empire", "wikidata": "Q34266"},
             "commanders": [{"name": "Mikhail Kutuzov", "wikidata": "Q185801", "role": "commander-in-chief"}, {"name": "Barclay de Tolly", "wikidata": "Q157632", "role": "1st Army"},
                            {"name": "Pyotr Bagration", "wikidata": "Q239260", "role": "2nd Army"}, {"name": "Matvei Platov", "wikidata": "Q963749", "role": "Cossacks"},
                            {"name": "Nikolay Tuchkov", "wikidata": "Q2634365", "role": "III Corps"}],
             "strength": "125,000-160,000", "losses": "40,000-53,000 killed, wounded or missing"},
        ],
        units=[
            {"id": "r-rear", "side": "r", "kind": "infantry", "label": "Konovnitsyn's rearguard", "strength": "unknown"},
            {"id": "r-jagers", "side": "r", "kind": "light_infantry", "label": "Guard Jagers, Borodino"},
            {"id": "r-right", "side": "r", "kind": "infantry", "label": "1st Army right (Barclay)", "strength": "c. 80,000 (1st Army)"},
            {"id": "r-redoubt", "side": "r", "kind": "artillery", "label": "Raevsky redoubt, 19 guns"},
            {"id": "r-centre", "side": "r", "kind": "infantry", "label": "Raevsky's centre, 24th Div."},
            {"id": "r-fleches", "side": "r", "kind": "infantry", "label": "Flèches: Vorontsov, Neverovsky"},
            {"id": "r-left", "side": "r", "kind": "infantry", "label": "2nd Army (Bagration)", "strength": "c. 34,000"},
            {"id": "r-cav", "side": "r", "kind": "heavy_cavalry", "label": "Duka's cuirassiers"},
            {"id": "r-tuchkov", "side": "r", "kind": "infantry", "label": "Tuchkov, Utitsa", "strength": "c. 23,000"},
            {"id": "r-guard", "side": "r", "kind": "infantry", "label": "Guard and grenadier reserve"},
            {"id": "r-guardcav", "side": "r", "kind": "heavy_cavalry", "label": "Russian Guard cavalry"},
            {"id": "r-cossacks", "side": "r", "kind": "cavalry", "label": "Platov and Uvarov", "strength": "c. 8,000"},
            {"id": "r-kutuzov", "side": "r", "kind": "commander", "label": "Kutuzov"},
            {"id": "f-eugene", "side": "f", "kind": "infantry", "label": "IV Corps (Eugene)"},
            {"id": "f-battery", "side": "f", "kind": "artillery", "label": "Grand battery, 102 guns"},
            {"id": "f-davout", "side": "f", "kind": "infantry", "label": "I Corps (Davout)"},
            {"id": "f-ney", "side": "f", "kind": "infantry", "label": "III Corps (Ney)"},
            {"id": "f-junot", "side": "f", "kind": "infantry", "label": "VIII Corps (Junot)"},
            {"id": "f-murat", "side": "f", "kind": "heavy_cavalry", "label": "Murat's cavalry"},
            {"id": "f-cav", "side": "f", "kind": "heavy_cavalry", "label": "Watier, Thielmann, Chastel"},
            {"id": "f-pon", "side": "f", "kind": "infantry", "label": "V Corps (Poniatowski)", "strength": "c. 10,000"},
            {"id": "f-guard", "side": "f", "kind": "infantry", "label": "Imperial Guard"},
            {"id": "f-napoleon", "side": "f", "kind": "commander", "label": "Napoleon"},
        ],
        terrain=[
            {"id": "kolocha", "kind": "stream", "label": "Kolocha", "line": KOLOCHA},
            {"id": "borodino", "kind": "village", "label": "Borodino", "at": list(ANCHOR)},
            {"id": "semy", "kind": "village", "label": "Semyonovskoye", "at": list(SEMY)},
            {"id": "gorki", "kind": "village", "label": "Gorki", "at": list(GORKI)},
            {"id": "shev", "kind": "fortification", "label": "Shevardino redoubt", "area": ellipse(SHEV, 150, 120)},
            {"id": "raevsky", "kind": "fortification", "label": "Raevsky redoubt", "area": ellipse(P(280, -1050), 90, 70), "conjectural": True},
            {"id": "fleches", "kind": "fortification", "label": "Bagration flèches", "area": ellipse(P(-120, -1950), 250, 130, rotate=20), "conjectural": True},
            {"id": "utitsa", "kind": "village", "label": "Utitsa (mound)", "at": P(-150, -4250), "conjectural": True},
            {"id": "utitsa-wood", "kind": "woods", "label": "Utitsa woods", "area": ellipse(P(-900, -4000), 600, 350), "conjectural": True},
            {"id": "road", "kind": "road", "label": "New Smolensk road", "line": [P(-3000, 200), P(-800, 50), P(1900, -250), P(3500, -400)], "conjectural": True},
        ],
    )
