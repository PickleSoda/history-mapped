"""Battle of the Somme, 1 July - 18 November 1916 - map story builder.

Anchors: village and wood coordinates from `places` (OSM); the Somme from OSM "La Somme" (the stretch near
Peronne); the Ancre, the ridges and the two front lines are drawn from the named villages and marked conjectural.
Orientation: the Allies stand WEST and attack EAST/NORTH-EAST (facing 40-90); the Germans hold the ridges and
villages to the east and face WSW (230-270). British Fourth Army north of the Albert-Bapaume road (Serre to La
Boisselle), south of it to Maricourt; the French Sixth Army from Maricourt to the Somme and beyond.
Sources: Wikipedia "Battle of the Somme" and its sub-battle sections (via the research tool).
"""
from pipeline.map_stories.geo import dest, ellipse
from pipeline.map_stories.layout import Story, ent, facing_off, when

LA_SOMME = [[2.9207, 49.92227], [2.90098, 49.93752], [2.89073, 49.93899], [2.89398, 49.95377], [2.88533, 49.95439], [2.86902, 49.94864], [2.84727, 49.95209], [2.82157, 49.94919], [2.8179, 49.95243], [2.81825, 49.96026], [2.80313, 49.96698], [2.79341, 49.95879], [2.81037, 49.94349], [2.80587, 49.93672], [2.79525, 49.9365], [2.76681, 49.94561], [2.75762, 49.94136], [2.74834, 49.92535], [2.74005, 49.92448], [2.72545, 49.93471], [2.71587, 49.93744], [2.71175, 49.93192], [2.70954, 49.91629]]

ALBERT = (2.65092, 50.0018)
BAPAUME = (2.84937, 50.1036)
POZIERES = (2.72477, 50.04003)
THIEPVAL = (2.68889, 50.05423)
FRICOURT = (2.71626, 49.99872)
MONTAUBAN = (2.77993, 50.007)
GOMMECOURT = (2.64411, 50.14012)
SERRE = (2.67085, 50.10467)
BEAUMONT = (2.65674, 50.08393)
LONGUEVAL = (2.80399, 50.02622)
DELVILLE = (2.81138, 50.02827)
HIGHWOOD = (2.78514, 50.03987)
FLERS = (2.82257, 50.04926)
COURCELETTE = (2.74766, 50.05873)
COMBLES = (2.8649, 50.00989)
MARICOURT = (2.78499, 49.98104)
GUILLEMONT = (2.8255, 50.01478)
GINCHY = (2.83179, 50.02376)
GRANDCOURT = (2.70848, 50.08018)
BEAUCOURT = (2.69945, 50.08071)
LABOISSELLE = (2.69296, 50.02056)
CONTALMAISON = (2.73071, 50.02352)
BAZENTIN = (2.76217, 50.03112)
MORVAL = (2.873, 50.03014)
LESBOEUFS = (2.86274, 50.04246)
GUEUDECOURT = (2.84323, 50.05944)
LETRANSLOY = (2.88963, 50.05806)
MIRAUMONT = (2.7297, 50.09231)
PERONNE = (2.93, 49.93)  # conjectural: not found by places; read off the Somme line

ANCRE = [[2.651, 50.003], [2.655, 50.03], [2.668, 50.052], [2.676, 50.07], [2.69, 50.079], [2.712, 50.085], [2.73, 50.092]]
ROAD = [list(ALBERT), list(LABOISSELLE), list(POZIERES), [2.78, 50.0725], list(BAPAUME)]
BAZ_RIDGE = [list(POZIERES), list(HIGHWOOD), list(LONGUEVAL), list(GINCHY), list(GUILLEMONT)]
THI_RIDGE = [list(THIEPVAL), [2.708, 50.052], list(COURCELETTE)]


def build() -> dict:
    st = Story()

    # ---------------------------------------------------------------- 1
    st.step("bombardment", "The great bombardment", "24-30 June 1916",
            """For a week British and French guns pound the German lines on the Somme. The Allied plan is a French-led
            attack with the British Fourth Army on its northern flank, but Verdun has drained French strength, so
            the British now carry the main weight. The British will strike from Serre to Maricourt, with a diversion
            at Gommecourt; the French hold the ground from Maricourt to the river and beyond. The Germans wait in deep
            dugouts on a chalk slope, their front trenches plainly visible. Three cavalry divisions stand far behind,
            ready to exploit a breakthrough.""",
            date=when(1916, 6, 24, end=(1916, 6, 30)))
    st.put("a-4n", at=[2.658, 50.062], facing=90, width=8000, depth=300, shape="line", conjectural=True)
    st.put("a-3rd", at=[2.627, 50.137], facing=90, width=2400, depth=300, shape="line", conjectural=True)
    st.put("a-4s", at=[2.712, 49.997], facing=50, width=5200, depth=300, shape="line", conjectural=True)
    st.put("a-fr", at=[2.777, 49.962], facing=60, width=3600, depth=300, shape="line", conjectural=True)
    st.put("a-arty", at=[2.640, 50.062], facing=90, width=6000, depth=200, shape="line", conjectural=True)
    st.put("a-cav", at=[2.585, 50.01], facing=90, width=1800, depth=300, frame=False, conjectural=True)
    st.put("g-n", facing_off(st.pl("a-4n"), depth=400, gap=900, width=8000), conjectural=True)
    st.put("g-gom", facing_off(st.pl("a-3rd"), depth=400, gap=900, width=2400), conjectural=True)
    st.put("g-s", facing_off(st.pl("a-4s"), depth=400, gap=900, width=5200), conjectural=True)
    st.put("g-fr", facing_off(st.pl("a-fr"), depth=400, gap=900, width=3600), conjectural=True)
    st.fire("a-arty", st.at("g-n"), "bombardment")
    st.note(MARICOURT, "Army boundary: British and French meet", "label")
    st.note(ALBERT, "Albert: British jumping-off base", "label")

    # ---------------------------------------------------------------- 2
    st.step("first-day-north", "1 July: disaster north of the road", "7:30 a.m., 1 July",
            """The mines go up and the waves climb out of their trenches. North of the Albert-Bapaume road, from La
            Boisselle to Serre, the Germans on the commanding ground have survived the bombardment and cut the
            advancing lines down. Here the German defence made its principal effort, and the British gain almost
            nothing. At Gommecourt the Third Army's two-division diversion is also stopped. The Fourth Army alone
            suffers 57,470 casualties on the day, 19,240 of them killed, the worst day in the history of the British
            Army.""",
            date=when(1916, 7, 1))
    st.put("a-4n", facing_off(st.pl("g-n"), depth=300, gap=30), move="attack", state="engaged")
    st.put("g-n", state="engaged")
    st.put("a-3rd", facing_off(st.pl("g-gom"), depth=300, gap=30), move="attack", state="engaged")
    st.put("g-gom", state="engaged")
    st.note(SERRE, "Serre: attack fails", "death")
    st.note(THIEPVAL, "Thiepval: strongest German ground", "clash")
    st.note(GOMMECOURT, "Gommecourt diversion", "clash")

    # ---------------------------------------------------------------- 3
    st.step("first-day-south", "1 July: success in the south", "1 July 1916",
            """South of the road the day goes the other way. From Maricourt the French Sixth Army and the British
            right wing break into the German first system with comparatively light loss: the French suffer about
            1,590 casualties on the day. The German defence here largely collapses, and the garrison of Fricourt is
            ordered to abandon the village. The Second Army, under von Below, loses perhaps 10,000 to 12,000 men in
            all. A great opportunity opens in the south, while the main British force lies shattered in the north.""",
            date=when(1916, 7, 1))
    st.put("a-4s", facing_off(st.pl("g-s"), depth=300, gap=30), move="attack", state="engaged")
    st.put("a-fr", facing_off(st.pl("g-fr"), depth=300, gap=30), move="attack", state="engaged")
    st.put("g-s", state="wavering")
    st.put("g-fr", state="wavering")
    st.note(FRICOURT, "Fricourt ordered abandoned", "event")
    st.note(MONTAUBAN, "Montauban taken", "capture")

    # ---------------------------------------------------------------- 4
    st.step("battle-of-albert", "2-13 July: the offensive shifts south", "2-13 July 1916",
            """Against Joffre's wishes Haig gives up the attack north of the road and reinforces the success in the
            south. The Germans fall back from the shattered first position, and the Anglo-French armies press forward
            towards the second line, which runs from Pozieres through Bazentin to Longueval and Guillemont. These
            two weeks of fighting are later called the Battle of Albert. The German defence has been given a
            breathing space, but it is under real strain.""",
            date=when(1916, 7, 2, end=(1916, 7, 13)))
    st.put("a-4n", state="ready")
    st.put("g-n", state="ready")
    st.hide("a-cav")
    st.hide("a-3rd")
    st.hide("g-gom")
    st.put("g-s", at=[2.783, 50.032], facing=225, width=5500, depth=400, state="ready", move="retreat", conjectural=True)
    st.put("g-fr", at=[2.838, 49.985], facing=240, width=3200, depth=400, state="ready", move="retreat", conjectural=True)
    st.put("a-4s", facing_off(st.pl("g-s"), depth=300, gap=500), move="pursuit", state="ready")
    st.put("a-fr", facing_off(st.pl("g-fr"), depth=300, gap=500), move="pursuit", state="ready")
    st.put("a-arty", at=[2.705, 50.012], facing=50, width=4000, depth=200, move="advance")
    st.note(CONTALMAISON, "Contalmaison: bitter fighting", "clash")
    st.note(LABOISSELLE, "North of the road: attack halted", "event")

    # ---------------------------------------------------------------- 5
    st.step("bazentin-ridge", "14 July: the dawn attack on Bazentin Ridge", "3:25 a.m., 14 July",
            """Four British divisions attack the German second position on a front of about 5.5 km, after a five-minute
            hurricane bombardment instead of the usual week of shelling. Field guns lay down a creeping barrage and
            the waves have crept up close behind it in the dark, so they have little ground to cross when it lifts.
            Bazentin le Petit, Bazentin le Grand and Longueval fall, with High Wood on the ridge just beyond. The
            gain is not followed up, because of failed communications, casualties and disorganisation.""",
            date=when(1916, 7, 14, end=(1916, 7, 17)))
    st.put("a-4s", facing_off(st.pl("g-s"), depth=300, gap=30), move="attack", state="engaged")
    st.put("g-s", state="engaged")
    st.put("a-fr", state="engaged")
    st.note(BAZENTIN, "Bazentin villages captured", "capture")
    st.note(LONGUEVAL, "Longueval taken", "capture")
    st.note(HIGHWOOD, "High Wood: not secured", "clash")

    # ---------------------------------------------------------------- 6
    st.step("delville-wood", "15-20 July: the South Africans in Delville Wood", "15-20 July 1916",
            """The offensive becomes a struggle for fortified villages, woods and the high ground that gives artillery
            observation. Delville Wood, beside Longueval, must be held to secure the British right flank while the
            centre goes for High Wood and Pozieres. The South African 1st Infantry Brigade, which includes a
            Southern Rhodesian contingent, makes its Western Front debut here and holds the wood from 15 to 20 July.
            It leaves with 2,536 men lost, as many as some brigades lost on 1 July.""",
            date=when(1916, 7, 15, end=(1916, 9, 15)))
    st.put("a-sa", at=[2.797, 50.027], facing=60, width=500, depth=350, state="engaged", conjectural=True)
    st.put("g-wood", facing_off(st.pl("a-sa"), depth=300, gap=20, width=800), state="engaged", conjectural=True)
    st.put("a-4s", state="ready")
    st.put("g-s", state="ready")
    st.note(DELVILLE, "South Africans hold 15-20 July", "event")

    # ---------------------------------------------------------------- 7
    st.step("pozieres", "23 July - 7 August: Pozieres and the plateau", "23 July - 7 August 1916",
            """On the night of 22/23 July a general attack with the French further south breaks down into separate
            actions, through communication failures, supply troubles and poor weather. The one British success is at
            Pozieres, where the 1st Australian Division of the Reserve Army takes the village on the Albert-Bapaume
            road. German shelling and counter-attacks go on until 7 August. By then the Reserve Army holds the
            plateau north and east of the village, from which it looks down on Thiepval from the rear.""",
            date=when(1916, 7, 23, end=(1916, 8, 7)))
    st.put("a-res", at=[2.694, 50.034], facing=45, width=1800, depth=300, conjectural=True)
    st.put("g-poz", at=[2.742, 50.053], facing=225, width=2200, depth=350, conjectural=True)
    st.put("a-aus", at=[2.705, 50.030], facing=45, width=1200, depth=300, conjectural=True)
    st.put("a-aus", facing_off(st.pl("g-poz"), depth=300, gap=30), move="attack", state="engaged")
    st.put("g-poz", state="engaged")
    st.put("a-gough", at=[2.690, 50.030], facing=45)
    st.pin("a-gough", "a-res")
    st.note(POZIERES, "Pozieres captured 23 July", "capture")
    st.note(THIEPVAL, "Thiepval now overlooked from rear", "event")

    # ---------------------------------------------------------------- 8
    st.step("guillemont-ginchy", "3-9 September: Guillemont and Ginchy", "3-9 September 1916",
            """After weeks of costly local fighting the Fourth Army takes Guillemont on the first day of the battle,
            3 September, at the boundary with the French Sixth Army. The village lay in a chain of mutually
            supporting German strongpoints from Combles to Delville Wood. Ginchy, a junction of six roads on a rise
            overlooking Combles, is taken by the 7th Division the same day, lost to a counter-attack, and finally
            captured by the 16th Division on 9 September. The British now have the observation they need over the
            German third position.""",
            date=when(1916, 9, 3, end=(1916, 9, 9)))
    st.put("g-s", at=[2.852, 50.019], facing=225, width=4200, depth=400, state="engaged", move="advance", conjectural=True)
    st.put("a-4s", facing_off(st.pl("g-s"), depth=300, gap=30), move="attack", state="engaged")
    st.put("a-16", at=[2.8205, 50.0235], facing=60, width=700, depth=300, state="engaged", conjectural=True)
    st.put("g-fr", at=[2.895, 49.99], facing=240, width=3200, depth=400, state="ready", move="retreat", conjectural=True)
    st.put("a-fr", facing_off(st.pl("g-fr"), depth=300, gap=500), move="advance", state="ready")
    st.hide("g-wood")
    st.hide("a-sa")
    st.hide("a-aus")
    st.hide("g-poz")
    st.hide("a-gough")
    st.note(GUILLEMONT, "Guillemont taken 3 September", "capture")
    st.note(GINCHY, "Ginchy captured 9 September", "capture")
    st.note(COMBLES, "Combles still German", "label")

    # ---------------------------------------------------------------- 9
    st.step("flers-courcelette", "15 September: tanks and the third position", "15-22 September 1916",
            """The third and last general British offensive aims to break through the German third position at Flers
            and Courcelette, while the French encircle Combles. Tanks of the Heavy Branch go into action for the
            first time anywhere, and the Canadian Corps and the New Zealand Division make their Somme debut. The
            front moves forward by 2,300 to 3,200 metres and many Germans are killed, but the breakthrough does
            not come.""",
            date=when(1916, 9, 15, end=(1916, 9, 22)))
    st.put("g-3", at=[2.790, 50.060], facing=200, width=6000, depth=400, conjectural=True)
    st.put("a-can", at=[2.744, 50.040], facing=15, width=1300, depth=300, conjectural=True)
    st.put("a-nz", at=[2.8205, 50.0345], facing=15, width=1300, depth=300, conjectural=True)
    st.put("a-tank", at=[2.775, 50.040], facing=15, width=800, depth=100, conjectural=True)
    st.put("a-can", facing_off(dict(st.pl("g-3"), width=1400), depth=300, gap=30, slide=-2200), move="attack", state="engaged")
    st.put("a-nz", facing_off(dict(st.pl("g-3"), width=1400), depth=300, gap=30, slide=1900), move="attack", state="engaged")
    st.put("a-tank", at=[2.795, 50.055], move="advance", state="engaged")
    st.put("g-3", state="engaged")
    st.hide("a-nz") if False else None
    st.note(COURCELETTE, "Courcelette: Canadians", "capture")
    st.note(FLERS, "Flers: New Zealanders, tanks", "capture")

    # ---------------------------------------------------------------- 10
    st.step("morval-thiepval", "25-28 September: Morval, Combles and Thiepval Ridge", "25-28 September 1916",
            """The Fourth Army attacks Morval, Lesboeufs and Gueudecourt, held by the German 1st Army, together with a
            French attack on Combles. All four are taken and a few tanks join in late in the day. It is the army's
            deepest advance since 14 July. Next day Gough's Reserve Army opens its first big offensive, the Battle
            of Thiepval Ridge, against the well fortified ridge, where the Germans fight hard and the British
            infantry and artillery lose touch among the trenches and shell-holes. The last objectives are not
            reached for weeks.""",
            date=when(1916, 9, 25, end=(1916, 9, 28)))
    st.put("g-1a", at=[2.885, 50.045], facing=235, width=4500, depth=400, conjectural=True)
    st.put("a-4s", facing_off(st.pl("g-1a"), depth=300, gap=30), move="attack", state="engaged")
    st.put("a-nz", state="ready")
    st.put("g-1a", state="engaged")
    st.put("g-n", at=[2.686, 50.057], facing=225, width=2600, depth=350, move="retreat", state="ready", conjectural=True)
    st.put("a-res", facing_off(st.pl("g-n"), depth=300, gap=30, width=2200), move="attack", state="engaged")
    st.put("g-n", state="engaged")
    st.put("a-fr", state="engaged")
    st.put("g-3", state="wavering")
    st.note(COMBLES, "Combles falls", "capture")
    st.note(MORVAL, "Morval taken", "capture")
    st.note(THIEPVAL, "Thiepval Ridge battle", "clash")

    # ---------------------------------------------------------------- 11
    st.step("le-transloy-ancre-heights", "October-November: mud and the Ancre Heights", "1 Oct - 11 Nov 1916",
            """The weather breaks and the offensive loses its edge. At Le Transloy Le Sars falls on 7 October, but
            rain halts the attacks on 8-11 October and again for a methodical bombardment on 13-18 October. By then
            the German defence has recovered, helped by fresh divisions and the Marine Brigade from Flanders. On
            17 October Haig scales the plans back. In the north the Reserve Army grinds on towards Regina and Stuff
            Trenches, and the British objectives on the Ancre Heights are not secured until 11 November.""",
            date=when(1916, 10, 1, end=(1916, 11, 11)))
    st.put("g-reinf", at=[2.925, 50.062], facing=250, width=3500, depth=300, frame=False, conjectural=True)
    st.put("g-1a", at=[2.900, 50.060], facing=250, width=4500, state="engaged", move="advance")
    st.put("a-4s", facing_off(st.pl("g-1a"), depth=300, gap=30), move="attack", state="engaged")
    st.put("g-n", at=[2.718, 50.074], facing=225, width=2800, state="engaged", move="retreat")
    st.put("a-res", facing_off(st.pl("g-n"), depth=300, gap=30), move="attack", state="engaged")
    st.put("g-reinf", at=[2.915, 50.062], move="march")
    st.note(LETRANSLOY, "Le Transloy: advance stalls", "clash")
    st.note((2.73, 50.07), "Regina Trench / Stuff Redoubt", "clash")

    # ---------------------------------------------------------------- 12
    st.step("ancre", "13-18 November: the Battle of the Ancre", "13-18 November 1916",
            """The last big British operation of the year is made by the Fifth Army, as the Reserve Army is now called, in
            the Ancre valley. A mine is fired under Hawthorn Ridge Redoubt, and Beaumont-Hamel and Beaucourt are
            captured. At Serre, the village the 31st Division failed to take on the first day, the attack fails
            again. South of the river the Canadian 4th Division takes Regina Trench and then Desire Support Trench.
            The Allies are 10 km forward at most places but have not reached Peronne or Bapaume. Winter closes in.""",
            date=when(1916, 11, 13, end=(1916, 11, 18)))
    st.put("g-anc", at=[2.683, 50.090], facing=270, width=3200, depth=350, conjectural=True)
    st.put("g-n", state="wavering")
    st.put("a-res", facing_off(st.pl("g-anc"), depth=300, gap=30, width=2800), move="attack", state="engaged")
    st.put("g-anc", state="wavering")
    st.put("a-can", at=[2.738, 50.066], facing=20, width=1200, depth=300, move="attack", state="engaged", conjectural=True)
    st.put("a-4n", at=[2.658, 50.100], facing=90, width=1800, depth=300, move="advance", state="engaged")
    st.put("g-n", state="engaged")
    st.note(BEAUMONT, "Beaumont-Hamel captured", "capture")
    st.note(BEAUCOURT, "Beaucourt captured", "capture")
    st.note(SERRE, "Serre: attack fails again", "death")
    st.note(BAPAUME, "Bapaume never reached", "label")

    return st.doc(
        slug="battle-of-the-somme", kind="battle", schema=3,
        entity={"name": "Battle of the Somme", "wikidata": "Q132568"},
        title="Battle of the Somme",
        date_label="1 July - 18 November 1916", year=1916,
        intro="""The Battle of the Somme was the Anglo-French offensive of 1916 on both sides of the upper Somme in
        northern France. It was meant to hasten victory by joint attacks of the Allied armies against the Central
        Powers. The French were to carry most of it, but the German assault on Verdun began in February and the
        British Fourth Army became the main effort. The map follows the principal phases, from the opening
        bombardment and the shattered attacks of 1 July north of the Albert-Bapaume road, through the fighting for
        ridges, villages and woods in July to September, the first tank action at Flers-Courcelette, and the last
        attacks in the mud of the Ancre. More than three million men fought, and over a million were killed or
        wounded.""",
        outcome="Inconclusive: Allies advanced about 10 km but never took Peronne or Bapaume, and the Germans held through the winter.",
        uncertainty="""The front lines and unit blocks are schematic reconstructions: each block stands for many
        divisions and the straight lines only approximate trench systems. All positions of units except the villages
        and woods named by the sources are conjectural, as are the ridge lines, the course of the Ancre, and the
        position of Peronne, which the place lookup did not find. Casualty totals vary widely between British and
        German counts, and historians still dispute whether the battle was necessary or worthwhile.""",
        sources=[{"title": "Battle of the Somme - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Somme", "kind": "web"}],
        sides=[
            {"id": "a", "name": "British Empire and France", "color": "#1d4ed8",
             "polity": {"name": "British Empire", "wikidata": "Q8680"},
             "commanders": [
                 {"name": "Douglas Haig", "wikidata": "Q312564", "role": "British commander-in-chief"},
                 {"name": "Henry Rawlinson", "wikidata": "Q958348", "role": "Fourth Army"},
                 {"name": "Hubert Gough", "wikidata": "Q1364768", "role": "Reserve Army"},
                 {"name": "Joseph Joffre", "wikidata": "Q207958", "role": "French commander-in-chief"}],
             "strength": "1 July: 11 Fourth Army, 2 Third Army and 5 French divisions in the attack",
             "losses": "c. 420,000 British and c. 200,000 French"},
            {"id": "g", "name": "German Empire", "color": "#b91c1c",
             "polity": {"name": "German Empire", "wikidata": "Q43287"},
             "commanders": [
                 {"name": "Erich von Falkenhayn", "wikidata": "Q57153", "role": "Chief of the General Staff"},
                 {"name": "Fritz von Below", "wikidata": "Q77414", "role": "Second Army"},
                 {"name": "Rupprecht of Bavaria", "wikidata": "Q44893", "role": "army group commander"},
                 {"name": "Max von Gallwitz", "wikidata": "Q62428", "role": "army commander"}],
             "strength": "German Second Army; about 50 divisions engaged July-November",
             "losses": "237,159-429,209 by German counts; 440,000-600,000 by British counts"}],
        units=[
            {"id": "a-4n", "side": "a", "kind": "infantry", "label": "Fourth Army, Serre-La Boisselle"},
            {"id": "a-4s", "side": "a", "kind": "infantry", "label": "Fourth Army, right wing"},
            {"id": "a-3rd", "side": "a", "kind": "infantry", "label": "Third Army, Gommecourt", "strength": "2 divisions"},
            {"id": "a-fr", "side": "a", "kind": "infantry", "label": "French Sixth Army", "strength": "5 divisions on 1 July"},
            {"id": "a-arty", "side": "a", "kind": "artillery", "label": "Fourth Army artillery"},
            {"id": "a-cav", "side": "a", "kind": "cavalry", "label": "Cavalry divisions in reserve", "strength": "3 divisions"},
            {"id": "a-sa", "side": "a", "kind": "infantry", "label": "South African Brigade"},
            {"id": "a-res", "side": "a", "kind": "infantry", "label": "Reserve (Fifth) Army"},
            {"id": "a-aus", "side": "a", "kind": "infantry", "label": "1st Australian Division"},
            {"id": "a-16", "side": "a", "kind": "infantry", "label": "16th Division"},
            {"id": "a-can", "side": "a", "kind": "infantry", "label": "Canadian Corps"},
            {"id": "a-nz", "side": "a", "kind": "infantry", "label": "New Zealand Division"},
            {"id": "a-tank", "side": "a", "kind": "group", "label": "Tanks, Heavy Branch"},
            {"id": "a-gough", "side": "a", "kind": "commander", "label": "Gough"},
            {"id": "g-n", "side": "g", "kind": "infantry", "label": "German Second Army, north"},
            {"id": "g-gom", "side": "g", "kind": "infantry", "label": "Gommecourt garrison"},
            {"id": "g-s", "side": "g", "kind": "infantry", "label": "German Second Army, south"},
            {"id": "g-fr", "side": "g", "kind": "infantry", "label": "Germans facing the French"},
            {"id": "g-wood", "side": "g", "kind": "infantry", "label": "Defenders of the woods"},
            {"id": "g-poz", "side": "g", "kind": "infantry", "label": "Pozieres defenders"},
            {"id": "g-3", "side": "g", "kind": "infantry", "label": "German third position"},
            {"id": "g-1a", "side": "g", "kind": "infantry", "label": "German First Army"},
            {"id": "g-reinf", "side": "g", "kind": "infantry", "label": "Fresh divisions, Marine Brigade"},
            {"id": "g-anc", "side": "g", "kind": "infantry", "label": "Ancre valley defenders"},
        ],
        terrain=[
            {"id": "somme", "kind": "river", "label": "River Somme", "line": LA_SOMME},
            {"id": "ancre", "kind": "river", "label": "River Ancre", "line": ANCRE, "conjectural": True},
            {"id": "road", "kind": "road", "label": "Albert-Bapaume road", "line": ROAD, "conjectural": True},
            {"id": "baz-ridge", "kind": "ridge", "label": "Bazentin Ridge", "line": BAZ_RIDGE, "conjectural": True},
            {"id": "thi-ridge", "kind": "ridge", "label": "Thiepval Ridge", "line": THI_RIDGE, "conjectural": True},
            {"id": "delville", "kind": "woods", "label": "Delville Wood", "area": ellipse(DELVILLE, 450, 380)},
            {"id": "highwood", "kind": "woods", "label": "High Wood", "area": ellipse(HIGHWOOD, 450, 350)},
            {"id": "albert", "kind": "town", "label": "Albert", "at": list(ALBERT)},
            {"id": "bapaume", "kind": "town", "label": "Bapaume", "at": list(BAPAUME)},
            {"id": "thiepval", "kind": "village", "label": "Thiepval", "at": list(THIEPVAL)},
            {"id": "pozieres", "kind": "village", "label": "Pozieres", "at": list(POZIERES)},
            {"id": "longueval", "kind": "village", "label": "Longueval", "at": list(LONGUEVAL)},
            {"id": "guillemont", "kind": "village", "label": "Guillemont", "at": list(GUILLEMONT)},
            {"id": "flers", "kind": "village", "label": "Flers", "at": list(FLERS)},
            {"id": "courcelette", "kind": "village", "label": "Courcelette", "at": list(COURCELETTE)},
            {"id": "combles", "kind": "village", "label": "Combles", "at": list(COMBLES)},
            {"id": "serre", "kind": "village", "label": "Serre", "at": list(SERRE)},
            {"id": "beaumont", "kind": "village", "label": "Beaumont-Hamel", "at": list(BEAUMONT)},
            {"id": "fricourt", "kind": "village", "label": "Fricourt", "at": list(FRICOURT)},
        ],
    )
