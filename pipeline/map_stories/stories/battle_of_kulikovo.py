"""Battle of Kulikovo, 8 September 1380 — map story builder.

Anchors: the field is placed on the open ground between the Nepryadva and Smolka rivers near the Don,
where the 2005 archaeological team of Dvurechensky localised it (research: Battle of Kulikovo > Location).
River lines from OSM via `places --geometry`; the Don crossing near the Nepryadva mouth.
Orientation (conjectural): the Russians stood on the right (south-west) side of the Don with the river
and the Nepryadva behind them to the north-east, facing south-west; Mamai's army came from the south-west
and faced north-east. Left/right of each regiment on the ground is not known; the chronicle names
(Left Hand, Right Hand) need not match positions. The Ambush regiment waited in an oak grove behind the line.
The Horde's internal order and its numbers are not recorded; its blocks are reconstructed.

SUPPORT:
council: Battle of Kulikovo > Campaign; Battle of Kulikovo > Background
crossing: Battle of Kulikovo > Approach; Battle of Kulikovo > Campaign
deployment: Battle of Kulikovo > Beginning; Battle of Kulikovo > Approach; Battle of Kulikovo > Location
ambush-hidden: Battle of Kulikovo > Beginning
champions: Battle of Kulikovo > Beginning; Aleksandr Peresvet > Life
advance: Battle of Kulikovo > Main clash
main-clash: Battle of Kulikovo > Main clash
breakthrough: Battle of Kulikovo > Main clash
ambush-strikes: Battle of Kulikovo > Main clash
pursuit: Battle of Kulikovo > Main clash; Battle of Kulikovo > Background; Mamai > Three final defeats
on-the-bones: Battle of Kulikovo > End; Battle of Kulikovo > Aftermath
uncertainty: Battle of Kulikovo > Forces, Battle, Primary sources; Mamai > Three final defeats, Death; Bobrok > lead
"""
from pipeline.map_stories.geo import distance, offset, rel
from pipeline.map_stories.layout import Story, deploy_line, local_frame, when

ANCHOR = (38.70, 53.652)
P = local_frame(ANCHOR)

DON = [[38.76591, 53.64809], [38.76618, 53.64773], [38.76801, 53.64807]]
NEPRYADVA = [[38.52554, 53.6491], [38.53378, 53.65391], [38.54548, 53.65264], [38.54049, 53.64922], [38.54648, 53.65], [38.54848, 53.65611], [38.55372, 53.65405], [38.55477, 53.65736], [38.55786, 53.65501], [38.56384, 53.66227], [38.56813, 53.66056], [38.57454, 53.66395], [38.58826, 53.66476], [38.59306, 53.67371], [38.6011, 53.67212], [38.60616, 53.67422], [38.62069, 53.66888], [38.63662, 53.6771], [38.64159, 53.67232], [38.65214, 53.67101]]
SMOLKA = [[38.68426, 53.64453], [38.68977, 53.64414], [38.69, 53.64495], [38.69414, 53.6449], [38.6968, 53.64397], [38.69753, 53.64479], [38.70017, 53.64417], [38.70153, 53.64466], [38.70344, 53.64436], [38.70603, 53.64236], [38.7068, 53.64334], [38.71042, 53.64386], [38.717, 53.64219], [38.71762, 53.64276], [38.72255, 53.64167], [38.72347, 53.64217], [38.72696, 53.64152], [38.72739, 53.64075], [38.72866, 53.64162], [38.73226, 53.64081], [38.73788, 53.6418], [38.7405, 53.64088], [38.74059, 53.64203], [38.74215, 53.64129], [38.7455, 53.64242], [38.74713, 53.64121], [38.74988, 53.64225], [38.74902, 53.6431], [38.7505, 53.6427], [38.75176, 53.64368], [38.75281, 53.64324], [38.7535, 53.64393], [38.75569, 53.64401], [38.75545, 53.64483], [38.75645, 53.64454]]

RF = 225   # Russian facing (towards the south-west)
HF = 45    # Horde facing
F = P(0, 0)           # centre of the Russian front line
H = rel(F, RF, ahead=260)  # centre of the Horde line


def line_at(c, facing, half, specs, depth):
    return deploy_line(rel(c, facing, right=-half), rel(c, facing, right=half), specs, depth=depth)


def build() -> dict:
    st = Story()

    # --- 1 council at the Don -------------------------------------------------
    st.step("council", "The army reaches the Don", "6–7 September",
            """In August Dmitry learned that Mamai's army was approaching and quickly assembled an army at Kolomna. There he had
            fresh news of Mamai's route and of Jogaila's approaching forces, and after reviewing the army he led it west along the Oka
            on 20 August, across the river at Lopasnya on 24–25 August, and south towards Mamai. On 6 September it reached the Don and was
            reorganised, with the contingents that had joined on the way. At a council it was decided to cross the river
            before the enemy could unite his forces, although this cut off the line of retreat in case of defeat. On 7 September word came that
            Mamai's army was approaching. The site of the army's camp before the crossing is reconstructed.""")
    col = P(4300, 1500)
    st.put("r-army", at=col, facing=180, width=900, depth=500, shape="block", conjectural=True)
    st.put("r-dmitry", at=offset(col, 0, -150), facing=180, conjectural=True)
    st.put("h-army", at=P(-6500, -5200), facing=HF, width=1500, depth=800, shape="block", conjectural=True, frame=False)

    # --- 2 crossing ----------------------------------------------------------------
    st.step("crossing", "Across the Don in the fog", "Morning, 8 September",
            """On the morning of 8 September, the feast of the Nativity of the Virgin, the Russian army crossed the Don in a thick fog.
            The Nikon Chronicle says the bridges were destroyed after the crossing. The army
            moved on to the clear field near the mouth of the Nepryadva and began to take up battle order. The Tatar army
            came into view later and formed opposite.""")
    st.put("r-army", at=P(1200, 900), facing=RF, move="march", via=[P(3200, 600)], conjectural=True)
    st.put("r-dmitry", at=P(1100, 1000), facing=RF, move="march")
    st.put("h-army", at=P(-3000, -2400), facing=HF, move="advance", conjectural=True, frame=True)

    # --- 3 deployment -----------------------------------------------------------------------
    st.step("deployment", "The six regiments take their places", "Morning, 8 September",
            """The Russian army was organised in six regiments: a Patrol, a Forward, a Large regiment, the Right Hand and Left Hand,
            and an Ambush regiment, divided into about 23 banners. They stood in several lines, probably not where their names suggest:
            there is no evidence that the Left and Right Hand stood in line with the Large Regiment. The narrow ground probably brought
            the units into battle one after another. Ravines with dense thickets covered the flanks. Dmitry went to the front line,
            leaving his trusted boyar Mikhail Brenok at the head of the Large Regiment under the great banner; by one account he exchanged
            horses with Brenok and gave him his coat and helmet, so that he could fight unrecognised as an ordinary boyar.
            The Horde formed against them. How the regiments actually lay is a reconstruction.""")
    st.hide("r-army")
    st.hide("h-army")
    fwd = line_at(rel(F, RF, ahead=60), RF, 450, [("r-forward", 1)], 30)
    st.place(fwd, conjectural=True)
    main = line_at(rel(F, RF, ahead=-60), RF, 700, [("r-left", 2), ("r-large", 3), ("r-right", 2)], 45)
    st.place(main, conjectural=True)
    st.put("r-patrol", at=rel(F, RF, ahead=200, right=-150), facing=RF, width=160, depth=20, shape="block", conjectural=True)
    st.put("r-ambush", at=rel(F, RF, ahead=-420, right=-100), facing=RF, width=360, depth=60, shape="block",
           state="hidden", conjectural=True)
    st.put("r-dmitry", at=rel(F, RF, ahead=50, right=-120), facing=RF, move="advance")
    st.put("r-brenok", at=rel(F, RF, ahead=-60), facing=RF)
    st.place(line_at(H, HF, 800, [("h-left", 1), ("h-centre", 2), ("h-right", 1)], 60), conjectural=True)
    st.put("h-mamai", at=rel(H, HF, ahead=-450), facing=HF, conjectural=True)

    # --- 4 ambush hidden -----------------------------------------------------------------
    st.step("ambush-hidden", "The Ambush regiment in the oak grove", "Before the fighting",
            """Behind the Russian line, in an oak grove, lay the Ambush regiment under Vladimir the Bold and Dmitry Bobrok,
            the Grand Prince's brother-in-law. The ground gave the Horde little chance of an outflanking ride, because the ravines
            and thickets guarded both ends of the line. The regiment's cavalry was held back, unseen, until the Russian army
            seemed close to rout.""")
    st.put("r-ambush", state="hidden", conjectural=True)
    st.note(rel(F, RF, ahead=-420, right=-100), "Oak grove: Ambush regiment", "label", conjectural=True)

    # --- 5 champions ----------------------------------------------------------------------------
    st.step("champions", "Peresvet and Temir-Murza", "Before the main clash",
            """The battle opened with a duel between two champions. Alexander Peresvet rode out for the Russians and the Horde sent
            Temir-Murza, also called Chelubey. On the first pass each drove his spear into the other and both fell dead, so
            that it stayed unclear whose side the omen favoured. The epic Zadonshchina, by contrast, has Peresvet still alive
            when the battle began, long enough to make one last speech.""")
    mid_pt = rel(F, RF, ahead=130)
    st.put("r-peresvet", at=rel(mid_pt, RF, right=-20, ahead=-40), facing=RF, width=14, depth=10, shape="block")
    st.put("h-temir", at=rel(mid_pt, HF, right=20, ahead=-40), facing=HF, width=14, depth=10, shape="block")
    st.note(mid_pt, "Duel of champions", "clash", conjectural=True)

    # --- 6 advance -----------------------------------------------------------------------------
    st.step("advance", "The advanced detachments fight", "Morning, before the main clash",
            """After the champions fell, the advanced detachments of both armies fought first; only after these fights did the main
            forces clash. The narrow field did not allow a broad front, and the units probably entered the battle a little at a time.""")
    st.hide("r-peresvet")
    st.hide("h-temir")
    st.put("r-forward", at=rel(F, RF, ahead=110), move="advance", state="engaged")
    st.put("h-left", at=rel(F, RF, ahead=170, right=600), move="advance", state="engaged", conjectural=True)
    st.put("h-centre", at=rel(F, RF, ahead=170), move="advance", state="engaged")
    st.put("h-right", at=rel(F, RF, ahead=170, right=-600), move="advance", state="engaged")
    st.put("r-patrol", state="engaged")

    # --- 7 main clash -----------------------------------------------------------------------------
    st.step("main-clash", "The main forces collide", "About the sixth hour (c. 10:35)",
            """According to the Expanded Chronicle Tale the main forces met at the sixth hour of the day, which corresponds roughly
            to 10:35. One later source says the Tatars met the first blow of the Russian cavalry on foot, with spears set in two rows,
            which gave rise to stories of hired Genoese infantry. Russian sources, even the earliest, agree that a long, savage melee
            followed in which a vast multitude fell on both sides. Kirpichnikov thought the armies fought in several consolidated units,
            each trying to hold its order; once it broke, the survivors fled and a new unit took its place. The tight field stopped the Tatars from using their mobility to ride round the flanks.""")
    for u in ("r-left", "r-large", "r-right"):
        st.put(u, state="engaged")
    st.put("h-left", at=rel(F, RF, ahead=100, right=700), state="engaged")
    st.put("h-centre", at=rel(F, RF, ahead=100), state="engaged")
    st.put("h-right", at=rel(F, RF, ahead=100, right=-680), state="engaged")
    st.put("r-forward", state="wavering")

    # --- 8 breakthrough ----------------------------------------------------------------------------
    st.step("breakthrough", "The Russian line gives way", "As the melee wore on",
            """As the fighting went on the Tatars slowly gained the upper hand. They broke through to the banner of the Large Regiment,
            threw it down and killed the boyar Brenok. The Left Hand regiment was overturned, and some Moscow recruits
            fell into panic. The Russian army seemed close to rout, and the Tatars put all their forces into action. The Grand Prince
            himself was fighting in the front line.""")
    st.put("r-large", state="wavering")
    st.put("r-left", state="routed", move="retreat", at=rel(F, RF, ahead=-120, right=-700), conjectural=True)
    st.put("h-centre", at=rel(F, RF, ahead=-40), move="attack", state="engaged")
    st.put("h-right", at=rel(F, RF, ahead=-30, right=-700), move="attack", conjectural=True)
    st.hide("r-brenok")
    st.note(rel(F, RF, ahead=-60), "Brenok killed, banner thrown down", "death")

    # --- 9 ambush strikes -------------------------------------------------------------------------------
    st.step("ambush-strikes", "The Ambush regiment charges", "At the crisis of the battle",
            """At that point the cavalry of the Ambush regiment launched a surprise counterstrike on the Horde's flank. Men and horses
            tired from the long battle could not stand against fresh troops, and the Horde's line collapsed. Which flank was hit
            is unknown; the direction of the charge is a reconstruction. Vladimir the Bold and Dmitry Bobrok
            led the regiment.""")
    st.put("r-ambush", state="ready", at=rel(F, RF, ahead=-100, right=500), facing=RF, move="flank", conjectural=True)
    st.put("r-ambush", move="charge", at=rel(F, RF, ahead=-20, right=450), state="engaged", conjectural=True)
    st.put("h-right", state="engaged")
    st.put("h-centre", state="engaged")
    st.put("r-left", state="wavering")
    st.put("r-large", state="engaged")
    st.put("r-forward", state="engaged")

    # --- 10 pursuit -------------------------------------------------------------------------------
    st.step("pursuit", "The Horde breaks and flees", "After the rout",
            """After the Horde was routed, the Russians chased the Tatars for more than 50 kilometres, as far as the Krasivaya Mecha
            River. Mamai's figurehead Khan Muhammad Bolak was killed in the battle. Mamai himself fled the battlefield.
            Mamai's allies, Oleg of Ryazan and Jogaila of Lithuania, were late to the battle; that Oleg took Mamai's side at all
            is sometimes challenged.""")
    flee = [rel(F, RF, ahead=900), rel(F, RF, ahead=2200)]
    st.put("h-left", at=rel(F, RF, ahead=900, right=600), facing=HF, state="routed", move="rout", conjectural=True)
    st.put("h-centre", at=rel(F, RF, ahead=1100), state="routed", move="rout")
    st.put("h-right", at=rel(F, RF, ahead=900, right=-600), state="routed", move="rout")
    st.put("h-mamai", at=rel(F, RF, ahead=1800), move="retreat", conjectural=True)
    st.put("r-ambush", at=rel(F, RF, ahead=700, right=450), state="ready", move="pursuit")
    for u in ("r-large", "r-right", "r-forward", "r-patrol"):
        st.put(u, state="ready")

    # --- 11 on the bones ---------------------------------------------------------------------------------
    st.step("on-the-bones", "Six days on the bones", "After the battle",
            """Losses were heavy. A third of the commanders of the roughly 23 banners were killed. Dmitry survived; in one account
            he was wounded and fainted from exhaustion, and was found among the dead with difficulty after his whole escort had died
            or scattered. The victorious army stood on the field for six days. On learning of Mamai's defeat Jogaila turned his army
            back to Lithuania, and people of the Ryazan land attacked detachments returning from the battlefield, plundered them and
            took prisoners. Mamai's Horde collapsed and Tokhtamysh took full power, but in 1382 he captured and burned Moscow.""")
    st.hide("h-left")
    st.hide("h-centre")
    st.hide("h-right")
    st.hide("h-mamai")
    st.put("r-ambush", at=rel(F, RF, ahead=-300, right=500), state="ready", move="march")
    st.put("r-dmitry", at=rel(F, RF, ahead=20), state="wounded")
    st.note(F, "Army stays six days on the field", "event")

    return st.doc(
        slug="battle-of-kulikovo", kind="battle",
        entity={"name": "Battle of Kulikovo", "wikidata": "Q210354"},
        title="Battle of Kulikovo", date_label="8 September 1380", year=1380, schema=3,
        intro="""On 8 September 1380 Grand Prince Dmitry of Moscow met the army of Mamai, a powerful Mongol commander of the Golden
        Horde, on Kulikovo Field near the Don, in what is now Tula Oblast. Dmitry had assembled his army, with detachments from much of
        north-eastern Rus, at Kolomna, marched west along the Oka to Lopasnya and then south, and crossed the Don on the morning of the battle, with the river behind him.
        The Russians fought in several lines with a hidden reserve, the Ambush regiment, in an oak grove. After a long melee the
        Tatars nearly broke the Russian centre, but a counterstroke by the reserve turned the day. Dmitry became known as Donskoy.
        The victory did not end Mongol overlordship, yet it raised Moscow's standing among the Russian principalities.""",
        outcome="Russian victory: Mamai's army was routed; the Horde still sacked Moscow in 1382.",
        uncertainty="""Early sources give few details; reconstructions of the battle's course rest on the Tale of the Rout of Mamai, dated to the
        16th or the 15th century, and it is unknown whether it draws on an earlier account. All unit positions and facings are reconstructed. Russian numbers
        are disputed: 6,000-7,000 (Dvurechensky, 2014; Penskoy and Bulychev give close figures), at most 36,000 (Kirpichnikov, 1966),
        50,000-60,000 (Razin, 1957), and chronicle figures far higher; a modern range of 15,000-20,000 is also given, without a named
        historian. The Horde is put at up to 30,000 in modern estimates; no source from its side survives. One account has the Tatars
        commit all their forces before the ambush; another says much of Mamai's force failed to engage before the ambush turned the tide.
        On Dmitry, the Narration of the Battle with Mamai has him fight in his own clothes, be wounded, leave the field and be found
        unconscious under a tree; the Chronicle Tale has him switch clothes with a boyar, fight in the front line to the end and come
        away unhurt. Accounts of Mamai's end differ: escape to Caffa, a new army, the defection of his nobles to Tokhtamysh and death at
        Caffa; or defeat by Tokhtamysh on the Kalka, refusal at Caffa and Solkhat, and death outside Solkhat in late 1380 or early 1381.
        Dvurechensky's team placed the field between the Nepryadva and Smolka in 2005; Azbelev (2016) argues for the Nepryadva's source.""",
        sources=[{"title": "Battle of Kulikovo — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Kulikovo", "kind": "web"},
                 {"title": "Mamai — Wikipedia", "url": "https://en.wikipedia.org/wiki/Mamai", "kind": "web"},
                 {"title": "Aleksandr Peresvet — Wikipedia", "url": "https://en.wikipedia.org/wiki/Aleksandr_Peresvet", "kind": "web"}],
        sides=[
            {"id": "moscow", "name": "Moscow and allied Russian princes", "color": "#b91c1c",
             "polity": {"name": "Grand Principality of Moscow", "wikidata": "Q170770"},
             "commanders": [{"name": "Dmitry Donskoy", "wikidata": "Q188995", "role": "Grand Prince of Moscow"},
                            {"name": "Vladimir the Bold", "wikidata": "Q2628439", "role": "Ambush regiment"},
                            {"name": "Bobrok", "wikidata": "Q2033112", "role": "Ambush regiment"}],
             "strength": "15,000-20,000 (modern estimates; disputed)", "losses": "Extremely heavy"},
            {"id": "horde", "name": "Mamai's Horde and allies", "color": "#1d4ed8",
             "polity": {"name": "Golden Horde", "wikidata": "Q79965"},
             "commanders": [{"name": "Mamai", "wikidata": "Q333218", "role": "Commander"}],
             "strength": "Up to 30,000 (modern estimates)", "losses": "Unknown"},
        ],
        units=[
            {"id": "r-army", "side": "moscow", "kind": "army", "label": "Russian army on the march"},
            {"id": "r-dmitry", "side": "moscow", "kind": "commander", "label": "Dmitry"},
            {"id": "r-brenok", "side": "moscow", "kind": "commander", "label": "Brenok (Large Regiment)"},
            {"id": "r-patrol", "side": "moscow", "kind": "light_cavalry", "label": "Patrol regiment"},
            {"id": "r-forward", "side": "moscow", "kind": "cavalry", "label": "Forward regiment"},
            {"id": "r-left", "side": "moscow", "kind": "cavalry", "label": "Left Hand regiment"},
            {"id": "r-large", "side": "moscow", "kind": "cavalry", "label": "Large regiment"},
            {"id": "r-right", "side": "moscow", "kind": "cavalry", "label": "Right Hand regiment"},
            {"id": "r-ambush", "side": "moscow", "kind": "cavalry", "label": "Ambush regiment"},
            {"id": "r-peresvet", "side": "moscow", "kind": "commander", "label": "Peresvet"},
            {"id": "h-army", "side": "horde", "kind": "army", "label": "Mamai's army"},
            {"id": "h-left", "side": "horde", "kind": "horse_archers", "label": "Horde left"},
            {"id": "h-centre", "side": "horde", "kind": "cavalry", "label": "Horde centre"},
            {"id": "h-right", "side": "horde", "kind": "horse_archers", "label": "Horde right"},
            {"id": "h-mamai", "side": "horde", "kind": "commander", "label": "Mamai"},
            {"id": "h-temir", "side": "horde", "kind": "commander", "label": "Temir-Murza"},
        ],
        terrain=[
            {"id": "don", "kind": "river", "label": "Don", "line": DON},
            {"id": "nepryadva", "kind": "river", "label": "Nepryadva", "line": NEPRYADVA},
            {"id": "smolka", "kind": "river", "label": "Smolka", "line": SMOLKA},
            {"id": "oak-grove", "kind": "woods", "label": "Oak grove (reconstructed)",
             "area": [[*rel(F, RF, ahead=-420 + dy, right=-100 + dx)] for dx, dy in ((-200, -150), (200, -150), (200, 150), (-200, 150))],
             "conjectural": True},
            {"id": "left-bank-forest", "kind": "woods", "label": "Forest on the Nepryadva's left bank",
             "area": [list(offset(ANCHOR, dx, dy)) for dx, dy in ((-6000, 2700), (-4600, 3000), (-4400, 3500), (-6000, 3500))],
             "conjectural": True},
            {"id": "ravines-north", "kind": "hill", "label": "Ravine and thickets (flank)",
             "area": [list(P(dx, dy)) for dx, dy in ((-1100, 900), (-500, 1300), (-300, 1000), (-900, 700))],
             "conjectural": True},
            {"id": "ravines-south", "kind": "hill", "label": "Ravine and thickets (flank)",
             "area": [list(P(dx, dy)) for dx, dy in ((500, -900), (1100, -700), (1000, -500), (500, -600))],
             "conjectural": True},
        ],
    )
