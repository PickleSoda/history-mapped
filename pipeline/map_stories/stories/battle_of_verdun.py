"""Battle of Verdun, 21 Feb - 18 Dec 1916 - map story builder.

Anchors: ANCHOR = Wikidata P625 of the battle (5.42194, 49.20806). Forts, villages and Verdun from `places`
(OSM). Mort-Homme from the Mort Homme Memorial (Q24068748); Cote 304 near the Hill 304 Memorial (Q55598657);
Chapelle Sainte-Fine from the OSM memorial point; the Bois des Caures outline is conjectural. The Meuse is drawn by the base map.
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
MORT_HOMME = (5.25116, 49.22809)


def box(st, uid, ll, facing, w, d, **kw):
    st.put(uid, at=L(*ll), facing=facing, width=w, depth=d, **kw)


def build() -> dict:
    st = Story()

    st.step("prelude", "The Meuse Heights and the thin French line", "Early 1916", """
        By his own later account, Falkenhayn meant to make the French army bleed at a point it could not give up.
        The Germans massed the 5th Army north of Verdun: VII Reserve, XVIII and III Corps in areas A to C on the
        east bank, XV Corps on the Woevre plain, and 1,201 guns on the Verdun front, two thirds of them heavy or
        super-heavy. Against them stood Herr's Fortified Region: XXX Corps on the north and north-east of the
        salient east of the Meuse, II Corps on the eastern face of the Heights, and VII Corps on the west bank.
        The forts had been stripped of most guns and garrisons, and Joffre thought an attack there would be a
        diversion.
        """)
    st.place(deploy_line(L(5.470, 49.286), L(5.345, 49.289),
                         [("g-iii", 3), ("g-xviii", 4), ("g-vii", 3)], depth=350))
    box(st, "g-xv", (5.525, 49.255), 225, 2500, 300, state="ready")
    box(st, "g-guns", (5.40, 49.305), 180, 7000, 500, state="ready")
    st.place(deploy_line(L(5.345, 49.262), L(5.470, 49.262), [("f-xxx", 3)], depth=300))
    box(st, "f-ii", (5.495, 49.222), 90, 3000, 300, state="ready")
    box(st, "f-vii", (5.265, 49.232), 0, 2500, 300, state="ready")
    box(st, "f-chasseurs", CAURES, 0, 700, 200, state="ready")
    box(st, "f-douaumont", DOUAUMONT, 0, 200, 150, state="ready")
    st.note(L(5.40, 49.30), "1,201 German guns", "label")
    st.note(L(*DOUAUMONT), "Fort Douaumont: skeleton garrison", "label")

    st.step("bombardment", "Operation Gericht opens", "21 February, 07:15", """
        Fog, heavy rain and high winds had delayed the attack, first due on 12 February. At 7:15 a.m. 808 guns opened a ten-hour bombardment, about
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
        grenades; French survivors fought back, but the Germans suffered only about 600 casualties. Colonel
        Driant's chasseurs held Bois des Caures for two days; Driant was killed and only 118 men got out. Haumont
        fell, Herbebois held for a time, and on 24 February XXX Corps was forced out of its second position. That
        evening Castelnau advised Joffre to send Pétain's Second Army to the sector.
        """)
    st.put("g-xviii", at=L(5.405, 49.262), move="attack", state="engaged")
    st.put("g-iii", at=L(5.455, 49.262), move="attack", state="engaged")
    st.put("g-vii", at=L(5.360, 49.272), move="attack", state="engaged")
    st.put("f-chasseurs", state="destroyed", conjectural=True)
    st.put("f-xxx", at=L(5.400, 49.240), move="retreat", state="wavering", width=6000)
    st.note(L(*CAURES), "Driant killed; 118 escape", "death")

    st.step("douaumont", "Fort Douaumont taken", "25 February", """
        On 25 February Brandenburg Regiment 24 attacked at 3 p.m., took Cote 347 and the woods in under twenty
        minutes, then came under fire from its own artillery, whose gunners would not believe the infantry were
        so close to the fort. A party of about 100 men found the fort's ditch bunkers unmanned, climbed in
        unopposed and captured Warrant Officer Chenot and some 25 men. The largest fort of the Fortified Region
        fell without a fight. By the 26th the Germans had advanced 3 km on a 10 km front; French losses were
        24,000 men and German losses about 25,000. Pétain forbade further counter-attacks on the fort.
        """)
    st.hide("f-chasseurs")
    box(st, "g-brandenburg", (5.436, 49.236), 180, 700, 200, state="ready")
    st.put("g-brandenburg", at=L(5.437, 49.224), move="attack", state="engaged")
    st.put("f-douaumont", state="captured", by="a")
    st.put("g-xviii", at=L(5.400, 49.245), move="advance", state="ready")
    st.put("f-xxx", at=L(5.410, 49.214), move="retreat", width=5000)
    st.hide("f-ii")
    st.note(L(*DOUAUMONT), "Douaumont falls, 25 Feb", "capture")

    st.step("stall", "The advance stalls", "27 February - 6 March", """
        A thaw turned the ground to swamp and German batteries were left behind in the mud. On 29 February snow and
        the French 33rd Infantry Regiment stopped the advance at Douaumont. The delays gave the French time to
        bring up 90,000 men and 23,000 short tons of ammunition from the railhead at Bar-le-Duc. French guns on the
        west bank fired into the flank of the German infantry, causing more losses than before. By 6 March 20 and a
        half French divisions were in the sector, and Pétain, in command of the defence since late on 25 February,
        ordered that there be no retreat and that German attacks be counter-attacked.
        """)
    box(st, "f-xx", (5.395, 49.185), 0, 1500, 250, state="ready")
    box(st, "f-art-west", (5.345, 49.205), 90, 2500, 250, state="ready")
    st.fire("f-art-west", L(5.405, 49.24), "French flanking fire")
    st.put("g-xviii", state="wavering")
    st.note(L(5.345, 49.205), "French guns on the west bank", "label")

    st.step("west-bank", "The fight spreads to Mort-Homme", "6 March - April", """
        Falkenhayn had expected French guns on the west bank to be silenced and they were not. Knobelsdorf pried
        two divisions from the reserve and the 5th Army opened an attack on the left bank, aiming at Mort-Homme,
        Cote 265, Cote 304, Cumieres and the line to Avocourt. The Germans stormed the Bois des Corbeaux and lost
        it to a French counter-attack, then attacked Mort-Homme again on 9 March and retook the wood at great cost.
        On 14 March they took Cote 265 at the west end of Mort-Homme, but the French held Cote 295 at its east end.
        By 30 March the Germans had taken the Bois de Malancourt at a cost of 20,000 casualties and were still
        short of Cote 304; the French guns were not destroyed and the fighting dragged through April.
        """)
    box(st, "g-west", (5.245, 49.268), 160, 3500, 300, state="ready")
    st.put("g-west", at=L(5.252, 49.240), move="attack", state="engaged")
    st.put("f-vii", state="engaged")
    for u in ("g-iii", "g-xv", "g-brandenburg"):
        st.put(u, frame=False)
    st.note(L(*MORT_HOMME), "Mort-Homme", "label")
    st.note(L(5.207, 49.225), "Cote 304 (approx.)", "label", conjectural=True)

    st.step("douaumont-counter", "Mangin's attack on Douaumont", "22-24 May", """
        Nivelle, who had taken over the Second Army, ordered Mangin, commander of the 5th Division, to plan a
        counter-attack on the fort. French troops captured on 13 May disclosed the plan. After a heavy bombardment
        from 17 May, two battalions of the 129th Infantry Regiment attacked on 22 May from the south and along the
        west side; of the two battalions of the 74th on the east side, one could not leave its trenches. By
        nightfall about half the fort was back in French hands, but German reserves cut off the troops inside and
        forced them to surrender, taking 1,000 prisoners.
        """)
    for u in ("g-iii", "g-xv"):
        st.put(u, frame=True)
    for u in ("g-west", "f-vii", "f-art-west"):
        st.put(u, frame=False)
    box(st, "f-5div", (5.435, 49.200), 0, 1150, 250, state="ready")
    st.put("f-5div", at=L(5.437, 49.213), move="attack", state="engaged")
    st.hide("g-brandenburg")
    st.hide("f-xxx")
    box(st, "g-de5", (5.439, 49.219), 180, 800, 200, state="engaged")
    st.put("f-douaumont", state="engaged")
    st.note(L(*DOUAUMONT), "Partly retaken, then lost again", "clash")

    st.step("vaux", "Fort Vaux falls", "1-7 June", """
        The German effort moved back to the right bank, with Fleury Ridge, Thiaumont, Fleury, Fort Souville and Vaux
        as targets. About 10,000 men made a final assault on 1 June and the top of Fort Vaux was in German hands the
        next day. Fighting went on underground until the garrison ran out of water, and the 574 survivors gave up on
        7 June. In Verdun the Line of Panic was manned and trenches were dug at the edge of the city. French
        counter-attacks on 8 and 9 June were costly failures.
        """)
    box(st, "g-vaux", (5.462, 49.226), 160, 1200, 250, state="ready")
    st.put("g-vaux", at=L(5.468, 49.208), move="attack", state="engaged")
    box(st, "f-vaux", VAUX, 0, 180, 150, state="engaged")
    st.put("f-vaux", state="captured", by="a")
    st.hide("f-5div")
    st.hide("g-de5")
    st.hide("f-douaumont")
    st.note(L(*VAUX), "Vaux surrenders, 7 June", "capture")

    st.step("salient", "The high-water mark, 23 June", "22-25 June", """
        On 22 June the German guns fired more than 116,000 diphosgene shells at the French batteries, causing over
        1,600 casualties. At 5 a.m. next day the Germans attacked on 5 km and drove a salient 3 km by 2 km into the
        French lines, taking Thiaumont, Froidterre, Fleury and Chapelle Sainte-Fine. Nivelle's order, Vous ne les
        laisserez pas passer, was issued that day. Chapelle Sainte-Fine was retaken quickly; water ran short for the
        German infantry, the salient was exposed on three sides and Knobelsdorf halted the attack on 25 June.
        """)
    st.hide("g-xv")
    st.fire("g-guns", L(5.42, 49.185), "gas shells")
    box(st, "g-salient", (5.425, 49.215), 180, 2200, 300, state="ready")
    st.put("g-salient", at=L(5.430, 49.194), move="attack", state="engaged")
    st.hide("f-xx")
    st.note(L(5.43808, 49.19218), "Chapelle Sainte-Fine, furthest point", "event", conjectural=True)
    st.note(L(*FLEURY), "Fleury changes hands 16 times", "clash")

    st.step("somme", "The Somme draws men away", "July - September", """
        The Battle of the Somme opened on 1 July and forced the Germans to send troops, artillery and ammunition
        there from Verdun. The French Tenth Army was also moved to the Somme front, while four French divisions
        were diverted from the Somme to Verdun. A German attack on Fort Souville in July failed. The German
        offensive was cut back further, though ruses were used to disguise the change and keep French troops away
        from the Somme. Fleury kept changing hands until 17 August.
        """)
    st.side_move("a", "march", [L(5.40, 49.30), L(5.37, 49.31), L(5.35, 49.32)], "Guns and troops to the Somme")
    st.hide("g-vaux")
    st.hide("f-vaux")
    st.put("g-salient", state="ready")
    st.note(L(*SOUVILLE), "German attack on Souville fails", "clash")

    st.step("autumn", "Douaumont and Vaux retaken", "20 October - 5 November", """
        On 20 October the French began the First Offensive Battle of Verdun to retake Fort Douaumont. In a six-day
        preliminary bombardment their artillery fired 855,264 shells from more than 700 guns; super-heavy shells hit
        Douaumont and one started a fire beside 7,000 grenades.
        At 11:40 a.m. the 38th, 133rd and 74th Divisions advanced behind a creeping barrage. Douaumont was retaken
        on 24 October by marines and colonial infantry, with over 6,000 prisoners by the 25th. Fort Vaux was
        evacuated on 2 November, and by 5 November the French were back on the line of 24 February.
        """)
    box(st, "f-autumn", (5.435, 49.195), 0, 2400, 250, state="ready")
    st.put("f-autumn", at=L(5.440, 49.212), move="attack", state="engaged")
    st.put("g-salient", at=L(5.425, 49.222), move="retreat", state="wavering")
    box(st, "f-douaumont", DOUAUMONT, 0, 200, 150, state="ready")
    box(st, "f-vaux", VAUX, 0, 180, 150, state="ready")
    st.note(L(*DOUAUMONT), "Retaken 24 Oct", "capture")
    st.note(L(*VAUX), "Evacuated 2 Nov", "capture")

    st.step("december", "The second offensive, 15-17 December", "15-17 December", """
        Planned by Pétain and Nivelle and led by Mangin, the second offensive used four divisions with four more in
        reserve and 740 heavy guns after a six-day, 1,169,000-shell bombardment. It began at 10 a.m. on 15
        December. Two of the five German divisions holding the line had only about 3,000 infantry each. The
        French reached Vacherauville, Louvemont and Hardaumont, and by the night of 16/17 December held a new line
        from Bezonvaux to Cote du Poivre, 2-3 km beyond Douaumont. They took 11,387 prisoners and 115 guns, and the
        closest German point to Verdun was pushed back 7.5 km. Lochow, the 5th Army commander, was dismissed on
        16 December.
        """)
    box(st, "f-dec", (5.430, 49.222), 0, 3200, 250, state="ready")
    st.put("f-dec", at=L(5.425, 49.238), move="attack", state="engaged")
    box(st, "g-defence", (5.43, 49.243), 180, 3500, 250, state="ready")
    st.put("g-defence", state="routed", at=L(5.43, 49.258), move="retreat")
    for u in ("g-xviii", "g-iii", "g-vii", "g-salient"):
        st.hide(u)
    st.note(L(*BEZONVAUX), "French line, 16-17 Dec", "event")

    return st.doc(
        slug="battle-of-verdun", kind="battle",
        entity={"name": "Battle of Verdun", "wikidata": "Q130847"},
        title="Battle of Verdun", date_label="21 February - 18 December 1916", year=1916,
        intro=("The Battle of Verdun lasted 302 days in 1916 on the hills north of the fortress city on the Meuse. "
               "Under Erich von Falkenhayn, the German chief of staff, the Germans planned to seize the Meuse Heights "
               "and hoped that French efforts to retake them would cost the French army catastrophic losses. The "
               "German 5th Army began on 21 February and took Fort Douaumont four days later, but it could not break "
               "through, and the fighting spread to the west bank and then back to the east. Between October and "
               "December French counter-offensives recovered much of the ground on the east bank, with Forts "
               "Douaumont and Vaux. Heer and Naumann (2000) and Philpott (2014) put the casualties of both sides "
               "together at about 714,000, and in France the battle came to symbolise the determination of the "
               "French army and the destructiveness of the war."),
        outcome="French victory: the German offensive failed and the French recovered Douaumont and Vaux by December 1916.",
        uncertainty=("Casualty estimates differ: Heer and Naumann (2000) give 377,231 French and 337,000 German "
                     "casualties, Grant (2005) 400,000 French and 355,000 German, and Clayton (2003) 351,000 French "
                     "and 330,000 German; ranges of 379,000-400,000 French and 336,000-355,000 German casualties "
                     "are also given without attribution. French strength is put at 75 divisions, and at 85 "
                     "divisions by Afflerbach. One account has the Germans taking parts of Mort-Homme, Cote 304, "
                     "Cumieres and Chattancourt on 14 March; another has them still short of Cote 304 on 30 March, "
                     "taking its north slope on 4 May and Cumieres on 24 May. Nivelle's takeover of the Second Army "
                     "is dated both to the beginning of May and to 1 June. In June the Germans came within 4 km, or "
                     "by another account 5 km, of the Verdun citadel. Foley (2007) holds that Falkenhayn intended a "
                     "battle of attrition from the start, against Foerster (1937), Krumeich (1996) and others; "
                     "Krumeich argues that attrition replaced the capture of Verdun as the aim only after the "
                     "attack failed, and Afflerbach (1994) concluded that Falkenhayn's 'Christmas Memorandum' was "
                     "written after the war, though it reflected his thinking at the end of 1915. The corps "
                     "positions are schematic; the Cote 304, Chapelle Sainte-Fine and Bois des Caures placements "
                     "are approximate, and the unit blocks show tactical bodies, not exact frontages."),
        sources=[{"title": "Battle of Verdun - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Verdun", "kind": "web"}],
        sides=[
            {"id": "a", "name": "German Empire", "color": "#6b7280",
             "polity": {"name": "German Empire", "wikidata": "Q43287"},
             "commanders": [{"name": "Erich von Falkenhayn", "wikidata": "Q57153", "role": "Chief of the General Staff"},
                            {"name": "Crown Prince Wilhelm", "wikidata": "Q57621", "role": "5th Army"},
                            {"name": "Konstantin Schmidt von Knobelsdorf", "wikidata": "Q73369", "role": "5th Army chief of staff"}],
             "strength": "c. 50 divisions", "losses": "337,000 casualties (Heer and Naumann)"},
            {"id": "b", "name": "France", "color": "#1d4ed8",
             "polity": {"name": "French Third Republic", "wikidata": "Q70802"},
             "commanders": [{"name": "Joseph Joffre", "wikidata": "Q207958", "role": "Commander-in-chief"},
                            {"name": "Philippe Pétain", "wikidata": "Q5721", "role": "Second Army, then Army Group Centre"},
                            {"name": "Robert Nivelle", "wikidata": "Q49448", "role": "Second Army after Pétain"},
                            {"name": "Charles Mangin", "wikidata": "Q508659", "role": "Counter-offensives"}],
             "strength": "75 divisions (85 by Afflerbach)", "losses": "377,231 casualties (Heer and Naumann)"},
        ],
        units=[
            {"id": "g-iii", "side": "a", "kind": "infantry", "label": "III Corps", "strength": "area C"},
            {"id": "g-xviii", "side": "a", "kind": "infantry", "label": "XVIII Corps", "strength": "area B"},
            {"id": "g-vii", "side": "a", "kind": "infantry", "label": "VII Reserve Corps", "strength": "area A"},
            {"id": "g-xv", "side": "a", "kind": "infantry", "label": "XV Corps (Woevre)"},
            {"id": "g-guns", "side": "a", "kind": "artillery", "label": "5th Army artillery", "strength": "1,201 guns"},
            {"id": "g-brandenburg", "side": "a", "kind": "infantry", "label": "Brandenburg Regt 24"},
            {"id": "g-de5", "side": "a", "kind": "infantry", "label": "German 5th Division", "strength": "IR 52, GR 12, LGR 8"},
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
             "area": [list(L(5.238, 49.227)), list(L(5.252, 49.235)), list(L(5.266, 49.229)), list(L(5.252, 49.221))]},
            {"id": "heights", "kind": "ridge", "label": "Meuse Heights", "conjectural": True,
             "line": [list(L(*DOUAUMONT)), list(L(*FLEURY)), list(L(*SOUVILLE)), list(L(*TAVANNES))]},
        ],
    )
