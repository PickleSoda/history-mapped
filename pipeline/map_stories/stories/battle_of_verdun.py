"""Battle of Verdun, 21 Feb - 18 Dec 1916 - map story builder.

Anchors: ANCHOR = Wikidata P625 of the battle (5.42194, 49.20806). Forts, villages and Verdun from `places`
(OSM). Mort-Homme from the OSM memorial point; Cote 304, Cote du Poivre, Froide-Terre, Chapelle Sainte-Fine
and the Bois des Caures outline are conjectural. The Meuse is drawn by the base map.
Orientation: Germans (5th Army) attack from the north, facing south (180), on a 10 km front east of the Meuse
(areas A-C) plus XV Corps on the Woevre plain; French face north (0) with Verdun and the Meuse Heights behind
them. Later the Germans also attack on the west bank (Mort-Homme), facing south-east. Sources: Wikipedia
"Battle of Verdun" sections Prelude and Battle.
"""
from pipeline.map_stories.geo import local
from pipeline.map_stories.layout import Story, deploy_line, local_frame

ANCHOR = (5.42194, 49.20806)
P = local_frame(ANCHOR)


def L(lon, lat):
    return P(*local((lon, lat), ANCHOR))


DOUAUMONT = (5.43882, 49.21682)
VAUX = (5.47014, 49.20049)
SOUVILLE = (5.43923, 49.18783)
TAVANNES = (5.46336, 49.18141)
FLEURY = (5.42292, 49.19510)
VERDUN = (5.38673, 49.15893)
CAURES = (5.39427, 49.27100)
BEZONVAUX = (5.46626, 49.22958)
SAMOGNEUX = (5.33782, 49.25438)
ORNES = (5.47183, 49.25281)
MORT_HOMME = (5.28069, 49.23137)


def box(st, uid, ll, facing, w, d, **kw):
    st.put(uid, at=L(*ll), facing=facing, width=w, depth=d, **kw)


def build() -> dict:
    st = Story()

    st.step("prelude", "The Meuse Heights and the thin French line", "Early 1916", """
        Falkenhayn wanted to bleed the French army at a place they could not abandon. The Germans massed the 5th
        Army north of Verdun: VII Reserve, XVIII and III Corps in areas A to C on the east bank, XV Corps on the
        Woevre plain, backed by about 800 guns. Against them stood Herr's thinly held Fortified Region: XXX Corps
        in the northern salient, II Corps on the eastern face of the Heights, and VII Corps on the west bank.
        The forts had been stripped of most guns and garrisons, and Joffre still doubted that the blow was real.
        """)
    st.place(deploy_line(L(5.470, 49.286), L(5.345, 49.289),
                         [("g-iii", 3), ("g-xviii", 4), ("g-vii", 3)], depth=350))
    box(st, "g-xv", (5.525, 49.255), 180, 2500, 300, state="ready")
    box(st, "g-guns", (5.40, 49.305), 180, 7000, 500, state="ready")
    st.place(deploy_line(L(5.340, 49.262), L(5.490, 49.262), [("f-xxx", 3), ("f-ii", 3)], depth=300))
    box(st, "f-vii", (5.325, 49.235), 0, 2500, 300, state="ready")
    box(st, "f-chasseurs", CAURES, 0, 700, 200, state="ready")
    box(st, "f-douaumont", DOUAUMONT, 0, 200, 150, state="ready")
    st.note(L(5.40, 49.30), "808 German guns", "label")
    st.note(L(*DOUAUMONT), "Fort Douaumont: skeleton garrison", "label")

    st.step("bombardment", "Operation Gericht opens", "21 February, 07:15", """
        Bad weather had delayed the attack by nine days. At 7:15 a.m. 808 guns opened a ten-hour bombardment, about
        a million shells on a front of 30 km, mostly on the east bank. Twenty-six super-heavy pieces up to 420 mm
        hit the forts and Verdun itself. At midday the guns paused so that French survivors would show themselves,
        and German aircraft ranged over the field unchallenged. The plan was to let artillery do the killing and
        send the infantry in only afterwards.
        """)
    st.fire("g-guns", L(5.40, 49.268), "Trommelfeuer")
    st.fire("g-guns", L(*VERDUN), "420 mm on Verdun")
    st.note(L(*VERDUN), "Verdun shelled by super-heavy guns", "event")

    st.step("caures", "Bois des Caures and the first advance", "21-24 February", """
        At 4 p.m. the three corps went forward, stormtroopers of Rohr's battalion in front with flamethrowers and
        grenades, and took the first positions at a cost of about 600 men. Colonel Driant's chasseurs held Bois des
        Caures for two days; Driant was killed and only 118 men got out. Haumont fell, Herbebois held for a time,
        and on 24 February XXX Corps was forced out of its second position. Pétain's Second Army was ordered to the
        sector.
        """)
    st.put("g-xviii", at=L(5.405, 49.262), move="attack", state="engaged")
    st.put("g-iii", at=L(5.455, 49.262), move="attack", state="engaged")
    st.put("g-vii", at=L(5.360, 49.272), move="attack", state="engaged")
    st.put("f-chasseurs", state="destroyed", conjectural=True)
    st.put("f-xxx", at=L(5.390, 49.235), move="retreat", state="wavering")
    st.put("f-ii", at=L(5.470, 49.240), move="retreat", state="wavering")
    st.note(L(*CAURES), "Driant killed; 118 escape", "death")

    st.step("douaumont", "Fort Douaumont taken", "25 February", """
        On 25 February Brandenburg Regiment 24 attacked at 3 p.m., took Cote 347 and the woods in under twenty
        minutes, and was outpacing its own artillery. A party of about 100 men found the fort's ditch bunkers
        unmanned, climbed in unopposed and captured Warrant Officer Chenot and some 25 men. The strongest fort of
        the ring fell without a fight. By the 26th the Germans had advanced 3 km on a 10 km front, with about
        25,000 casualties on each side. Pétain forbade further counter-attacks on the fort.
        """)
    st.hide("f-chasseurs")
    box(st, "g-brandenburg", (5.436, 49.236), 180, 700, 200, state="ready")
    st.put("g-brandenburg", at=L(5.437, 49.224), move="attack", state="engaged")
    st.put("f-douaumont", state="captured", by="a")
    st.put("g-xviii", at=L(5.400, 49.245), move="advance", state="ready")
    st.put("f-xxx", at=L(5.385, 49.215), move="retreat")
    st.put("f-ii", at=L(5.495, 49.215), move="retreat")
    st.note(L(*DOUAUMONT), "Douaumont falls, 25 Feb", "capture")

    st.step("stall", "The advance stalls, Pétain takes command", "27 February - 5 March", """
        A thaw turned the ground to swamp and German batteries were left behind in the mud. On 29 February snow and
        the French 33rd Infantry Regiment stopped the advance at Douaumont. The French brought up 90,000 men and
        23,000 tons of ammunition from Bar-le-Duc in a few days. French guns on the west bank fired into the flank
        of the German infantry, causing more losses than before. By 6 March 20 and a half French divisions were in
        the sector, and Pétain ordered that every lost position be counter-attacked.
        """)
    box(st, "f-xx", (5.395, 49.185), 0, 1500, 250, state="ready")
    box(st, "f-art-west", (5.345, 49.205), 90, 2500, 250, state="ready")
    st.fire("f-art-west", L(5.405, 49.24), "French flanking fire")
    st.put("g-xviii", state="wavering")
    st.note(L(5.345, 49.205), "French guns on the west bank", "label")

    st.step("west-bank", "The fight spreads to Mort-Homme", "6 March - April", """
        Falkenhayn had expected French guns on the west bank to be silenced and they were not. Knobelsdorf pried
        two divisions from the reserve and the 5th Army opened an attack on the left bank, aiming at Mort-Homme,
        Cote 265, Cote 304, Cumieres and the line to Avocourt. The Bois des Corbeaux changed hands twice before a
        costly German assault on 9 March. Parts of Mort-Homme, Cote 304, Cumieres and Chattancourt were taken by 14
        March, but the guns were not destroyed and the fighting dragged through April.
        """)
    box(st, "g-west", (5.275, 49.275), 150, 3500, 300, state="ready")
    st.put("g-west", at=L(5.285, 49.248), move="attack", state="engaged")
    st.put("f-vii", at=L(5.285, 49.228), move="back_water", state="engaged")
    for u in ("g-iii", "f-ii", "g-xv", "g-brandenburg"):
        st.put(u, frame=False)
    st.note(L(*MORT_HOMME), "Mort-Homme", "label")
    st.note(L(5.262, 49.245), "Cote 304 (approx.)", "label", conjectural=True)

    st.step("douaumont-counter", "Mangin's attack on Douaumont", "22-24 May", """
        Nivelle, now commanding the Second Army, ordered Mangin to retake the fort. After a heavy bombardment from
        17 May, two battalions of the 129th Infantry Regiment attacked from the south and west and two battalions
        of the 74th along the east side. The plan had been betrayed by prisoners on 13 May. The French reached and
        partly occupied the fort, but German counter-attacks threw them out and took many prisoners.
        """)
    for u in ("g-iii", "f-ii", "g-xv", "g-brandenburg"):
        st.put(u, frame=True)
    for u in ("g-west", "f-vii", "f-art-west"):
        st.put(u, frame=False)
    box(st, "f-5div", (5.435, 49.200), 0, 1150, 250, state="ready")
    st.put("f-5div", at=L(5.437, 49.213), move="attack", state="engaged")
    st.put("g-brandenburg", at=L(5.440, 49.225), state="engaged", facing=180)
    st.put("f-douaumont", state="engaged")
    st.note(L(*DOUAUMONT), "Partly retaken, then lost again", "clash")

    st.step("vaux", "Fort Vaux falls", "1-7 June", """
        The German effort moved back to the right bank, with Fleury Ridge, Thiaumont, Fleury, Fort Souville and Vaux
        as targets. About 10,000 men made a final assault on 1 June and the top of Fort Vaux was in German hands the
        next day. Fighting went on underground until the garrison ran out of water, and the 574 survivors gave up on
        7 June. In Verdun the Line of Panic was manned and trenches were dug at the edge of the city. Two French
        counter-attacks on 8 and 9 June failed at heavy cost.
        """)
    box(st, "g-vaux", (5.462, 49.226), 160, 1200, 250, state="ready")
    st.put("g-vaux", at=L(5.468, 49.208), move="attack", state="engaged")
    box(st, "f-vaux", VAUX, 0, 180, 150, state="engaged")
    st.put("f-vaux", state="captured", by="a")
    st.put("f-5div", at=L(5.437, 49.205), move="retreat", state="wavering")
    st.note(L(*VAUX), "Vaux surrenders, 7 June", "capture")

    st.step("salient", "The high-water mark, 23 June", "22-25 June", """
        On 22 June the German guns fired more than 116,000 diphosgene shells at the French batteries, causing over
        1,600 casualties. At 5 a.m. next day the Germans attacked on 5 km and drove a salient 3 km by 2 km into the
        French lines, taking Thiaumont, Froidterre, Fleury and Chapelle Sainte-Fine. Nivelle's order, Vous ne les
        laisserez pas passer, was issued that day. Chapelle Sainte-Fine was retaken quickly; water ran short for the
        German infantry, the salient was exposed on three sides and Knobelsdorf halted the attack on 25 June.
        """)
    st.hide("f-5div")
    st.hide("g-xv")
    st.fire("g-guns", L(5.42, 49.185), "gas shells")
    box(st, "g-salient", (5.425, 49.215), 180, 2200, 300, state="ready")
    st.put("g-salient", at=L(5.425, 49.192), move="attack", state="engaged")
    st.put("f-xx", at=L(5.410, 49.172), move="back_water", state="wavering")
    st.note(L(5.425, 49.182), "Chapelle Sainte-Fine, furthest point", "event", conjectural=True)
    st.note(L(*FLEURY), "Fleury changes hands 16 times", "clash")

    st.step("somme", "Verdun becomes a sideshow", "July - September", """
        The Somme offensive began on 1 July and drew guns, ammunition and divisions away from Verdun, on both sides.
        The French Tenth Army went north, and a German attack on Fort Souville in July failed. The German offensive
        was cut back, though ruses were used to make the French believe it was continuing, so that they would not
        send more to the Somme. Fleury kept changing hands until 17 August.
        """)
    st.side_move("a", "march", [L(5.40, 49.30), L(5.35, 49.32), L(5.32, 49.34)], "Guns and troops to the Somme")
    st.side_move("b", "march", [L(5.38, 49.15), L(5.33, 49.13), L(5.30, 49.12)], "Tenth Army to the Somme")
    st.hide("g-vaux")
    st.hide("f-vaux")
    st.hide("g-brandenburg")
    st.put("g-salient", state="ready")
    st.put("f-xx", state="ready")
    st.note(L(*SOUVILLE), "German attack on Souville fails", "clash")

    st.step("autumn", "Douaumont and Vaux retaken", "20 October - 5 November", """
        On 20 October the French began the First Offensive Battle of Verdun after a six-day bombardment of 855,264
        shells from over 700 guns; super-heavy shells hit Douaumont and one started a fire beside 7,000 grenades.
        At 11:40 a.m. the 38th, 133rd and 74th Divisions advanced behind a creeping barrage. Douaumont was retaken
        on 24 October by marines and colonial infantry, with over 6,000 prisoners by the 25th. Fort Vaux was
        evacuated on 2 November, and by 5 November the French were back on the line of 24 February.
        """)
    box(st, "f-autumn", (5.435, 49.195), 0, 2400, 250, state="ready")
    st.put("f-autumn", at=L(5.440, 49.212), move="attack", state="engaged")
    st.put("g-salient", at=L(5.425, 49.222), move="retreat", state="wavering")
    st.put("f-douaumont", state="ready")
    box(st, "f-vaux", VAUX, 0, 180, 150, state="ready")
    st.note(L(*DOUAUMONT), "Retaken 24 Oct", "capture")
    st.note(L(*VAUX), "Evacuated 2 Nov", "capture")

    st.step("december", "The second offensive, 15-17 December", "15-17 December", """
        Planned by Pétain and Nivelle and led by Mangin, the second offensive used four divisions with four more in
        reserve and 740 heavy guns after a six-day, 1,169,000-shell bombardment. It began at 10 a.m. on 15
        December. Two German divisions had only about 3,000 men each. The French advanced up to 3 km to
        Louvemont, Hardaumont and Bezonvaux, took 11,387 prisoners and 115 guns, and the closest German point
        to Verdun was pushed back 7.5 km. Lochow was dismissed on 16 December.
        """)
    box(st, "f-dec", (5.430, 49.222), 0, 3200, 250, state="ready")
    st.put("f-dec", at=L(5.425, 49.238), move="attack", state="engaged")
    box(st, "g-defence", (5.43, 49.265), 180, 3500, 250, state="ready")
    st.put("g-defence", state="routed", at=L(5.43, 49.262), move="retreat")
    st.put("g-xviii", at=L(5.40, 49.285), move="retreat", state="routed")
    st.put("g-iii", at=L(5.46, 49.28), move="retreat", state="routed")
    st.put("g-vii", at=L(5.35, 49.29), move="retreat", state="routed")
    st.note(L(*BEZONVAUX), "French line, 16-17 Dec", "event")

    return st.doc(
        slug="battle-of-verdun", kind="battle",
        entity={"name": "Battle of Verdun", "wikidata": "Q130847"},
        title="Battle of Verdun", date_label="21 February - 18 December 1916", year=1916,
        intro=("The Battle of Verdun lasted 302 days in 1916 on the hills around the fortress city on the Meuse. "
               "Erich von Falkenhayn, the German chief of staff, planned to seize the Meuse Heights and let French "
               "counter-attacks wear down the French army against German guns. The German 5th Army began on 21 "
               "February and took Fort Douaumont four days later, but it could not break through, and the fighting "
               "spread to the west bank and then back to the east. In the end the French recovered nearly all the "
               "ground in October and December. Both sides lost more than 700,000 men, and Verdun came to stand "
               "for French endurance and for the cost of modern war."),
        outcome="French victory: the German offensive failed and the French recovered Douaumont and Vaux by December 1916.",
        uncertainty=("Casualty counts vary: Heer and Naumann give 377,231 French and 337,000 German, while the "
                     "infobox ranges are wider. The positions of corps on a front of about 10 km are schematic. "
                     "The Cote 304, Cote du Poivre, Chapelle Sainte-Fine and Bois des Caures placements are "
                     "approximate, and the unit blocks show tactical bodies, not exact frontages. Falkenhayn's "
                     "intent (bleeding the French versus a quick break-through) is still argued."),
        sources=[{"title": "Battle of Verdun - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Verdun", "kind": "web"}],
        sides=[
            {"id": "a", "name": "German Empire", "color": "#6b7280",
             "polity": {"name": "German Empire", "wikidata": "Q43287"},
             "commanders": [{"name": "Erich von Falkenhayn", "wikidata": "Q57153", "role": "Chief of the General Staff"},
                            {"name": "Crown Prince Wilhelm", "wikidata": "Q57621", "role": "5th Army"},
                            {"name": "Konstantin Schmidt von Knobelsdorf", "wikidata": "Q73369", "role": "5th Army chief of staff"}],
             "strength": "c. 50 divisions", "losses": "336,000-355,000 casualties"},
            {"id": "b", "name": "France", "color": "#1d4ed8",
             "polity": {"name": "French Third Republic", "wikidata": "Q70802"},
             "commanders": [{"name": "Joseph Joffre", "wikidata": "Q207958", "role": "Commander-in-chief"},
                            {"name": "Philippe Pétain", "wikidata": "Q5721", "role": "Second Army, to May"},
                            {"name": "Robert Nivelle", "wikidata": "Q49448", "role": "Second Army from May"},
                            {"name": "Charles Mangin", "wikidata": "Q508659", "role": "Counter-offensives"}],
             "strength": "75 divisions", "losses": "379,000-400,000 casualties"},
        ],
        units=[
            {"id": "g-iii", "side": "a", "kind": "infantry", "label": "III Corps", "strength": "area C"},
            {"id": "g-xviii", "side": "a", "kind": "infantry", "label": "XVIII Corps", "strength": "area B"},
            {"id": "g-vii", "side": "a", "kind": "infantry", "label": "VII Reserve Corps", "strength": "area A"},
            {"id": "g-xv", "side": "a", "kind": "infantry", "label": "XV Corps (Woevre)"},
            {"id": "g-guns", "side": "a", "kind": "artillery", "label": "5th Army artillery", "strength": "808 guns"},
            {"id": "g-brandenburg", "side": "a", "kind": "infantry", "label": "Brandenburg Regt 24"},
            {"id": "g-west", "side": "a", "kind": "infantry", "label": "VI and X Reserve Corps"},
            {"id": "g-vaux", "side": "a", "kind": "infantry", "label": "Vaux assault force", "strength": "c. 10,000"},
            {"id": "g-salient", "side": "a", "kind": "infantry", "label": "Fleury salient force"},
            {"id": "g-defence", "side": "a", "kind": "infantry", "label": "Five divisions, December"},
            {"id": "f-xxx", "side": "b", "kind": "infantry", "label": "XXX Corps"},
            {"id": "f-ii", "side": "b", "kind": "infantry", "label": "II Corps"},
            {"id": "f-vii", "side": "b", "kind": "infantry", "label": "VII Corps (west bank)"},
            {"id": "f-chasseurs", "side": "b", "kind": "light_infantry", "label": "Driant's chasseurs", "strength": "56th, 59th BCP"},
            {"id": "f-douaumont", "side": "b", "kind": "group", "label": "Fort Douaumont garrison"},
            {"id": "f-xx", "side": "b", "kind": "infantry", "label": "XX Corps"},
            {"id": "f-art-west", "side": "b", "kind": "artillery", "label": "West-bank guns"},
            {"id": "f-5div", "side": "b", "kind": "infantry", "label": "5th Division (Mangin)"},
            {"id": "f-vaux", "side": "b", "kind": "group", "label": "Fort Vaux garrison", "strength": "574 survivors"},
            {"id": "f-autumn", "side": "b", "kind": "infantry", "label": "38th, 133rd, 74th Divs"},
            {"id": "f-dec", "side": "b", "kind": "infantry", "label": "126th, 38th, 37th, 133rd Divs"},
        ],
        terrain=[
            {"id": "verdun", "kind": "city", "label": "Verdun", "at": L(*VERDUN)},
            {"id": "douaumont", "kind": "building", "label": "Fort Douaumont", "at": L(*DOUAUMONT)},
            {"id": "vaux", "kind": "building", "label": "Fort Vaux", "at": L(*VAUX)},
            {"id": "souville", "kind": "building", "label": "Fort Souville", "at": L(*SOUVILLE)},
            {"id": "tavannes", "kind": "building", "label": "Fort de Tavannes", "at": L(*TAVANNES)},
            {"id": "fleury", "kind": "village", "label": "Fleury", "at": L(*FLEURY)},
            {"id": "bezonvaux", "kind": "village", "label": "Bezonvaux", "at": L(*BEZONVAUX)},
            {"id": "samogneux", "kind": "village", "label": "Samogneux", "at": L(*SAMOGNEUX)},
            {"id": "ornes", "kind": "village", "label": "Ornes", "at": L(*ORNES)},
            {"id": "caures", "kind": "woods", "label": "Bois des Caures", "conjectural": True,
             "area": [list(L(5.380, 49.268)), list(L(5.405, 49.275)), list(L(5.412, 49.264)), list(L(5.388, 49.258))]},
            {"id": "mort-homme", "kind": "hill", "label": "Mort-Homme", "conjectural": True,
             "area": [list(L(5.268, 49.232)), list(L(5.285, 49.238)), list(L(5.295, 49.228)), list(L(5.278, 49.222))]},
            {"id": "heights", "kind": "ridge", "label": "Meuse Heights", "conjectural": True,
             "line": [list(L(*DOUAUMONT)), list(L(*FLEURY)), list(L(*SOUVILLE)), list(L(*TAVANNES))]},
        ],
    )
