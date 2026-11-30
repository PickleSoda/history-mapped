"""Battle of Dien Bien Phu, 13 March - 7 May 1954 - map story builder.

Anchors: Muong Thanh valley centre (places, OSM) and the Nam Rom river line (places --geometry).
Strongpoint positions are reconstructed from the usual mainstream layout: Beatrice (Him Lam hill, found by
places) NE, Gabrielle (Doc Lap hill) N, Anne-Marie NW, Dominique and Eliane east of the river, Huguette west,
Claudine south, headquarters on the west bank, Isabelle about 6 km south. All are conjectural to a few hundred m.
Orientation: the French garrison sits in the valley floor facing outward; the Viet Minh hold the hills all
round, the main assaults coming from east and north-east. Nam Rom flows north to south through the valley.
Sources: Wikipedia, Battle of Dien Bien Phu (Prelude, Battle sections).
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (103.0125, 21.39)
P = local_frame(ANCHOR)

NAM_ROM = [[103.01458, 21.4171], [103.01258, 21.41491], [103.01414, 21.41289], [103.01404, 21.40726], [103.01096, 21.40443], [103.01351, 21.39802], [103.01163, 21.38707], [103.01183, 21.38269], [103.01341, 21.38142], [103.01095, 21.37341], [103.00546, 21.36915], [103.00488, 21.36245], [103.00159, 21.36109], [103.00091, 21.35826], [103.00317, 21.35381], [102.99973, 21.35298], [103.0031, 21.34944], [103.00548, 21.34976], [103.00435, 21.34716], [103.00714, 21.34715], [103.00465, 21.34381], [103.00538, 21.33624]]

POS = {
    "beatrice": P(1700, 1700), "gabrielle": P(-400, 3500), "anne": P(-1800, 1900),
    "dominique": P(1300, 500), "eliane": P(550, -700), "huguette": P(-1300, 300),
    "hq": P(-450, -500), "claudine": P(-600, -1900), "isabelle": P(-800, -5600),
}


def build() -> dict:
    st = Story()

    st.step("fortress", "The hedgehog in the valley", "Dec 1953 - Mar 1954", """
        After the November 1953 parachute drop, de Castries' garrison turned the valley into a ring of fortified
        strongpoints named for women: Beatrice, Gabrielle and Anne-Marie on the north, Dominique and Eliane east
        of the Nam Yum, Huguette and Claudine west and south, and Isabelle six kilometres away at the reserve strip.
        The French relied on air supply and artillery to beat any assault. The Viet Minh, however, moved their guns
        through difficult terrain up the rear slopes of the wooded hills and dug them in around the valley.""")
    st.put("fr-hq", at=POS["hq"], facing=0, width=500, depth=300, shape="block", label="HQ and airstrip (de Castries)")
    st.put("fr-beatrice", at=POS["beatrice"], facing=45, width=300, depth=250, label="Beatrice (Legion)")
    st.put("fr-gabrielle", at=POS["gabrielle"], facing=0, width=300, depth=250, label="Gabrielle (Algerians)")
    st.put("fr-anne", at=POS["anne"], facing=315, width=250, depth=200, label="Anne-Marie (Tai)")
    st.put("fr-east", at=P(900, -100), facing=90, width=600, depth=250, label="Dominique and Eliane")
    st.put("fr-west", at=P(-1300, -300), facing=270, width=500, depth=250, label="Huguette and Claudine")
    st.put("fr-isabelle", at=POS["isabelle"], facing=180, width=500, depth=300, label="Isabelle", strength_n=1800)
    st.put("vm-312", at=P(3300, 2400), facing=225, width=700, depth=400, label="312th Division", frame=False)
    st.put("vm-308", at=P(-600, 5500), facing=180, width=700, depth=400, label="308th Division", frame=False)
    st.put("vm-316", at=P(3200, -600), facing=270, width=700, depth=400, label="316th Division", frame=False)
    st.put("vm-guns", at=P(3500, 900), facing=270, width=500, depth=300, label="Artillery in the hills", frame=False)


    st.step("beatrice", "Beatrice falls", "13 March 1954", """
        On the evening of 13 March the Viet Minh guns opened a fierce bombardment. At 18:30 a shell struck the
        Beatrice command post and killed the Legion battalion commander, Major Pégot, and most of his staff, and
        Lieutenant Colonel Gaucher, who commanded the central subsector, died a few minutes later. The 312th Division
        then sent in the 141st and 209th Regiments, and sappers breached the wire. Soon after 01:00 on 14 March the
        Foreign Legion had lost the hill, and the French learned that their counter-battery fire could not find the
        enemy guns.""")
    st.put("vm-312", at=P(2000, 1900), facing=225, move="attack", state="engaged", frame=True)
    st.put("fr-beatrice", state="engaged")
    st.note(POS["beatrice"], "Gaucher and Pegot killed by shellfire", "death")

    st.step("gabrielle", "Gabrielle and the guns", "14-15 March", """
        The next night the 308th Division attacked Gabrielle, held by an Algerian battalion. A barrage from 17:00
        stunned the defenders before two regiments attacked at 20:00, and at 04:00 the following morning a shell
        severely wounded the battalion commander. A relief force built on an exhausted Vietnamese paratroop battalion
        was mostly pinned down by artillery, and at 08:00 the Algerians fell back. The bombardment had put the airstrip
        out of commission, so all supplies now had to come down by parachute. Two days after the opening barrage, the
        French artillery commander, Colonel Piroth, unable to silence the hidden batteries, killed himself.""")
    st.put("vm-308", at=P(-500, 4300), facing=180, move="attack", state="engaged", frame=True)
    st.put("fr-gabrielle", state="engaged")
    st.put("fr-beatrice", state="destroyed")
    st.note(POS["gabrielle"], "Algerians fall back at 08:00", "clash")

    st.step("anne-marie", "Anne-Marie dissolves", "17 March", """
        Anne-Marie in the north-west was held by Tai troops. For weeks Giap had distributed leaflets telling them
        that this was not their fight, and the fall of Beatrice and Gabrielle demoralised them. Under morning fog on
        17 March most of them left or defected, and the French and the few remaining Tai were forced to withdraw.
        The garrison was now confined to the central ring and to distant Isabelle.""")
    st.put("fr-anne", state="routed", move="retreat", at=P(-1300, 1100))
    st.put("fr-gabrielle", state="destroyed")
    st.put("vm-308", at=P(-900, 3000), move="advance", state="ready")

    st.step("lull", "Two weeks of quiet", "17-30 March", """
        The Viet Minh used the lull to tighten the ring and cut Isabelle off. Inside the camp the command cracked:
        de Castries isolated himself in his bunker. The historian Bernard Fall, drawing on Langlais' memoirs, records
        that on 24 March Colonel Langlais and his fellow paratroop commanders confronted de Castries and took over
        effective command, though Martin Windrow doubts that the confrontation ever happened. On 27 March supply drops were ordered from 2,000 m or higher, and the next day a French
        attack on the anti-aircraft machine guns 3 km west of the camp destroyed seventeen of them, by French count.""")
    st.put("vm-312", at=P(2200, 1000), facing=270, state="ready", move="advance")
    st.put("vm-316", at=P(2000, -400), facing=270, move="advance")
    st.put("fr-isabelle", state="ready")
    st.note(P(-700, -3500), "Isabelle cut off from the centre", "label")

    st.step("eastern-assaults", "Dominique and Eliane", "30 March - 5 April", """
        On 30 March the Viet Minh went for the two hill groups east of the river. At 19:00 the 312th took Dominique 1
        and 2, and by midnight the 316th had captured Eliane 1 and half of Eliane 2. French 105 mm howitzers fired at
        zero elevation into the attackers. A counterattack just after midnight retook Eliane 2, and counterattacks
        ordered by Langlais briefly won back Dominique 2 and Eliane 1 before the exhausted French fell back. For
        several nights the Viet Minh attacked Eliane 2 again and again; French tanks helped beat them back, and Bigeard
        refused to give up Eliane 4. Some reinforcements came in by parachute, but not enough to replace the losses.""")
    st.put("vm-312", at=P(1700, 700), facing=270, move="attack", state="engaged")
    st.put("vm-316", at=P(1100, -400), facing=270, move="attack", state="engaged")
    st.put("fr-east", state="engaged", at=P(700, -100))
    st.note(P(600, -700), "Bigeard: not giving up Eliane 4", "clash")

    st.step("trench-war", "Trenches and shrinking supplies", "5-22 April", """
        After French aircraft and artillery caught a Viet Minh regiment in the open on 5 April, Giap changed tactics
        and turned to entrenchment and sapping. On 10 April the French attacked Eliane 1 and by the next morning held
        it. On the other side of the camp, trenches almost surrounded Huguette 1 and 6; costly sorties got some water
        and ammunition to Huguette 6 until Langlais decided to abandon it, and after a failed link-up its defenders
        broke out on 18 April, only a few reaching French lines. Huguette 1 was overrun on 22 April, and with more than
        90 percent of the airfield in Viet Minh hands the landing zone became perilously small and accurate parachute
        drops impossible.""")
    st.put("vm-312", at=P(1500, 600), state="ready")
    st.put("vm-308", at=P(-1500, 700), move="advance", state="engaged")
    st.put("fr-west", state="wavering", at=P(-1000, -250), move="retreat")
    st.note(P(-1500, 500), "Huguette 1 falls on 22 April", "capture")

    st.step("final", "The last offensive", "1-6 May", """
        On the night of 1 May the Viet Minh overran Eliane 1, Dominique 3 and Huguette 5 in a massed assault, though
        attacks on Eliane 2 were beaten back. By the end of April Isabelle had run out of water and was nearly out of
        ammunition. On 6 May the Viet Minh attacked Eliane 2 again, using Katyusha rockets for the first time; a French
        time-on-target barrage broke the first wave, but later that night a mine exploded under the hill. Within a few
        hours the defenders of Eliane 2 were overrun.""")
    st.put("vm-312", at=P(900, 300), facing=270, move="attack", state="engaged")
    st.put("vm-316", at=P(500, -500), facing=270, move="attack", state="engaged")
    st.put("fr-east", state="destroyed")
    st.put("vm-308", at=P(-900, 100), move="attack")
    st.put("fr-west", state="engaged")
    st.note(P(550, -700), "Mine under Eliane 2, 6 May", "death")

    st.step("surrender", "The fall of the camp", "7 May 1954", """
        Giap ordered an all-out attack on 7 May with more than 25,000 men. At 17:00 de Castries radioed Cogny in Hanoi
        that the end was approaching but the garrison would fight to the finish, and Cogny ruled out running up the
        white flag. The last radio message from the headquarters reported the enemy right outside the bunker. By
        about 18:20 only strongpoint Lily, held by Moroccans under Major Nicolas, had not been overrun, and it
        surrendered that night. A break-out from the main camp got no one out of the valley, while at Isabelle about
        70 of 1,700 men escaped to Laos. On 8 May the Viet Minh counted 11,721 prisoners.""")
    st.put("vm-308", at=P(-1000, -100), move="attack", state="engaged")
    st.put("fr-west", state="destroyed")
    st.put("vm-312", at=P(700, 500), move="attack")
    st.put("vm-316", at=P(300, -1300), move="attack")
    st.put("fr-hq", state="captured", by="vm")
    st.put("fr-isabelle", state="destroyed", at=POS["isabelle"])
    st.note(POS["hq"], "Headquarters bunker overrun", "capture")
    st.note(POS["isabelle"], "About 70 of 1,700 escape", "event")

    return st.doc(
        slug="battle-of-dien-bien-phu", kind="siege",
        entity={"name": "Battle of Dien Bien Phu", "wikidata": "Q604897"},
        title="Battle of Dien Bien Phu", date_label="13 March - 7 May 1954", year=1954,
        intro="""In November 1953 French commander Navarre parachuted troops into the remote valley of Dien Bien Phu
            in north-west Vietnam, planning a fortified base that would lure the Viet Minh into a pitched battle and
            shield Laos. The garrison grew to roughly 10,800 men and was supplied only by air. General Vo Nguyen Giap
            encircled it with about 50,000 troops and moved artillery, including anti-aircraft guns and howitzers,
            up the rear slopes of the forested hills. After abandoning an early quick-strike plan, he opened the
            assault on 13 March 1954 and, step by step, took the outlying strongpoints, then closed in with trenches
            until the last positions fell on 7 May. The defeat led to a gradual French withdrawal from Indochina,
            agreed in the Geneva Accords ten weeks later.""",
        outcome="Viet Minh victory: the French garrison surrendered, 11,721 were taken prisoner, and the defeat led to France's withdrawal from Indochina under the Geneva Accords.",
        uncertainty="""Exact strongpoint and headquarters positions, the artillery sites, and the paths of the Viet Minh divisions are conjectural reconstructions. Viet Minh casualty figures vary widely: the Vietnamese government reported 4,020 dead, 9,118 wounded and 792 missing; the French estimated 8,000 dead and 15,000 wounded, figures some Western and East Asian historians accept; Mark Moyar gives 22,900 casualties. French losses are counted as 1,142 killed and 429 dead of wounds up to 5 May, or about 2,293 killed in another count. Bernard Fall, drawing on Langlais' memoirs, records that Langlais and his paratroop commanders confronted de Castries on 24 March and took over effective command, and Phillip Davidson accepts this; Jules Roy does not mention it, and Martin Windrow thinks the "paratrooper putsch" unlikely to have happened. Unit sizes are schematic.""",
        sources=[{"title": "Battle of Dien Bien Phu - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Dien_Bien_Phu", "kind": "web"}],
        sides=[
            {"id": "fr", "name": "French Union", "color": "#1d4ed8",
             "polity": {"name": "French Union", "wikidata": "Q848478"},
             "commanders": [{"name": "Henri Navarre", "wikidata": "Q1354290", "role": "Commander in Indochina"},
                            {"name": "Christian de Castries", "wikidata": "Q710667", "role": "Garrison commander"},
                            {"name": "Pierre Langlais", "wikidata": "Q3385771", "role": "Paratroop commander"}],
             "strength": "c. 10,800 at start, c. 14,000 by 7 May",
             "losses": "1,142-2,293 killed, 11,721 captured"},
            {"id": "vm", "name": "Viet Minh", "color": "#b91c1c",
             "polity": {"name": "Viet Minh", "wikidata": "Q190949"},
             "commanders": [{"name": "Vo Nguyen Giap", "wikidata": "Q179910", "role": "Commander"}],
             "strength": "c. 49,500 combat troops at start",
             "losses": "Vietnamese government: 4,020 dead, 9,118 wounded, 792 missing; French estimate: 8,000 dead, 15,000 wounded"},
        ],
        units=[
            {"id": "fr-hq", "side": "fr", "kind": "camp", "label": "HQ and airstrip"},
            {"id": "fr-beatrice", "side": "fr", "kind": "heavy_infantry", "label": "Beatrice (Legion)"},
            {"id": "fr-gabrielle", "side": "fr", "kind": "infantry", "label": "Gabrielle (Algerians)"},
            {"id": "fr-anne", "side": "fr", "kind": "light_infantry", "label": "Anne-Marie (Tai)"},
            {"id": "fr-east", "side": "fr", "kind": "infantry", "label": "Dominique and Eliane"},
            {"id": "fr-west", "side": "fr", "kind": "infantry", "label": "Huguette and Claudine"},
            {"id": "fr-isabelle", "side": "fr", "kind": "infantry", "label": "Isabelle", "strength": "1,809"},
            {"id": "vm-312", "side": "vm", "kind": "infantry", "label": "312th Division"},
            {"id": "vm-308", "side": "vm", "kind": "infantry", "label": "308th Division"},
            {"id": "vm-316", "side": "vm", "kind": "infantry", "label": "316th Division"},
            {"id": "vm-guns", "side": "vm", "kind": "artillery", "label": "Artillery in the hills"},
        ],
        terrain=[
            {"id": "nam-rom", "kind": "river", "label": "Nam Yum", "line": NAM_ROM},
            {"id": "strip", "kind": "road", "label": "Airstrip", "line": [list(P(-500, -1200)), list(P(-450, 600))], "conjectural": True},
            {"id": "muong-thanh", "kind": "village", "label": "Muong Thanh", "at": [103.01687, 21.38728]},
            {"id": "him-lam", "kind": "hill", "label": "Him Lam hill", "area": ellipse(POS["beatrice"], 350, 300), "conjectural": True},
            {"id": "doc-lap", "kind": "hill", "label": "Doc Lap hill", "area": ellipse(POS["gabrielle"], 350, 300), "conjectural": True},
            {"id": "eliane-hills", "kind": "hill", "label": "Eliane hills", "area": ellipse(POS["eliane"], 400, 250), "conjectural": True},
            {"id": "east-woods", "kind": "woods", "label": "Forested hills", "area": ellipse(P(3300, 800), 1100, 2400), "conjectural": True},
        ],
    )
