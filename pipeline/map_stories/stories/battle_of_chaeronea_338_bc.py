"""Battle of Chaeronea, August 338 BC — map story builder.

Anchors: ANCHOR = the battle's P625 point (22.8475, 38.495). Chaeronea village, the Lion monument,
Elateia, Thourion, Akontion and Kifisos (river line) come from `places` (OSM). The allied line is
conjectural: Wikipedia's tactical section has it across the foothills of Mount Thurion on its left
(blocking the Lebadea side-road) and resting on the Kephisos by a spur of Mount Aktion on its right,
about 2.5 miles long, slanting north-eastwards. Orientation: the allies face west-north-west toward
the Macedonians coming down the Phocis road; Athenians on their left (south), Thebans on their
right (north, nearest the river), the allies of the centre between. Philip commands the Macedonian
right (facing the Athenians), Alexander the left (facing the Thebans); the Macedonians face south-east.

SUPPORT:
approach: Battle of Chaeronea (338 BC) > Prelude
allied-position: Battle of Chaeronea (338 BC) > Strategic and tactical considerations; Opposing forces
macedonian-deployment: Battle of Chaeronea (338 BC) > Opposing forces
long-struggle: Battle of Chaeronea (338 BC) > Battle
philip-withdraws: Battle of Chaeronea (338 BC) > Battle
alexander-breaks-in: Battle of Chaeronea (338 BC) > Battle
athenians-routed: Battle of Chaeronea (338 BC) > Battle
sacred-band: Battle of Chaeronea (338 BC) > Battle; Sacred Band of Thebes > Battle of Chaeronea; Lion of Chaeronea; Theagenes of Thebes > lead
the-dead: Battle of Chaeronea (338 BC) > Battle; Aftermath
settlement: Battle of Chaeronea (338 BC) > Aftermath
"""
from pipeline.map_stories.geo import dest, ellipse, local, offset, rel
from pipeline.map_stories.layout import Story, deploy_line, ent, facing_off, local_frame

ANCHOR = [22.8475, 38.495]
P = local_frame(ANCHOR)

ELATEIA = [22.83042, 38.60599]
CHAIRONEIA = [22.84566, 38.49571]
LION = [22.84833, 38.49490]
THOURION = [22.89008, 38.48600]
AKONTION = [22.88290, 38.50670]

KIFISOS = [[22.81128, 38.53748], [22.83144, 38.52012], [22.8447, 38.51758], [22.85143, 38.51416],
           [22.85975, 38.51539], [22.86153, 38.51077], [22.86924, 38.50608], [22.87814, 38.50382],
           [22.89092, 38.49523], [22.90439, 38.4949]]

# allied line (conjectural): south end on the Thurion foothills, north end by the river
A_LEFT = P(-900, -1500)
A_RIGHT = P(1100, 2200)
MAC_GAP = 450
M_LEFT = dest(A_RIGHT, 298, MAC_GAP)    # Macedonian left (Alexander) faces the Thebans
M_RIGHT = dest(A_LEFT, 298, MAC_GAP)    # Macedonian right (Philip) faces the Athenians


def build() -> dict:
    st = Story()

    st.step("approach", "Philip comes down from Phocis", "Late 339 to August 338 BC", """
        Philip had settled in Phocis from about November 339 BC, restoring the Phocian confederation
        around Elateia and gaining a base in central Greece. Athens, alarmed, turned to Demosthenes,
        who proposed an alliance with Thebes; the Thebans accepted despite old enmity, and the Athenian
        army was already marching toward Boeotia. Of the months of manoeuvre almost nothing is
        recorded beyond hints of a winter fight and a battle on a river. In August 338 BC Philip
        marched straight down the main road from Phocis to meet the allies at Chaeronea.""")
    st.put("mac-army", at=ELATEIA, facing=170, label="Macedonian army", frame=False)
    st.put("allied-army", at=P(-300, 300), facing=300, label="Athenians and Thebans")
    st.side_move("mac", "march", [ELATEIA, KIFISOS[0], offset(CHAIRONEIA, -900, 1500)], label="Down the Phocis road")

    st.step("allied-position", "The allied line at Chaeronea", "August 338 BC", """
        The allies held the road at Chaeronea with a line about two and a half miles long. On their
        left it crossed the foothills of Mount Thurion and shut the side-road to Lebadea; on their right
        it leaned on the Kephisos, near a spur of Mount Aktion. The line seems to have slanted
        north-eastwards across the plain, so it did not face the Macedonian advance squarely. The
        Athenians, under Chares and Lysicles, stood on the left, the Thebans under Theagenes on the right,
        and the smaller contingents between them. No source gives exact allied numbers.""")
    st.hide("allied-army")
    st.place(deploy_line(A_LEFT, A_RIGHT, [("ath", 5), ("allies", 4), ("thebes", 4), ("sacred", 1)], depth=90),
             conjectural=True)
    st.put("ath-cmd", at=rel(st.at("ath"), 118, 0, 0), label="Chares and Lysicles")
    st.put("theb-cmd", at=rel(st.at("thebes"), 118, 0, 0), label="Theagenes")
    st.pin("ath-cmd", "ath")
    st.pin("theb-cmd", "thebes")
    st.note(offset(P(-900, -1500), 0, -250), "Foothills of Mount Thurion", "label")

    st.step("macedonian-deployment", "The Macedonians deploy", "August 338 BC", """
        Philip's army, about 30,000 foot and 2,000 horse by Diodorus, a figure modern historians
        generally accept, formed against the allied line. Philip took the right wing himself. He gave the
        left to his eighteen-year-old son Alexander, who had a group of experienced generals beside him.
        The right therefore faced the Athenians, and the left faced the Thebans with their Sacred Band.
        The numbers of the city-states are held to have been roughly equal to the Macedonians.""")
    st.hide("mac-army")
    st.place(deploy_line(M_LEFT, M_RIGHT, [("mac-left", 5), ("mac-centre", 4), ("mac-right", 5)], depth=90),
             conjectural=True)
    st.put("alexander", at=st.at("mac-left"), label="Alexander")
    st.put("philip", at=st.at("mac-right"), label="Philip II")
    st.pin("alexander", "mac-left")
    st.pin("philip", "mac-right")

    st.step("long-struggle", "A long and even fight", "Early in the battle", """
        The two lines engaged. Diodorus says the contest was fought hotly for a long time, with many
        falling on both sides, so that hope of victory stayed open to each. Polyaenus, and Frontinus
        before him, add that Philip drew the fight out on purpose, since his veterans bore fatigue better
        than the raw Athenian troops, and held back his main stroke until they were exhausted.""")
    for uid, tgt in (("mac-left", "thebes"), ("mac-centre", "allies"), ("mac-right", "ath")):
        st.put(uid, facing_off(st.pl(tgt), depth=90, gap=6), move="attack", state="engaged")
        st.put(tgt, state="engaged")
    st.put("sacred", state="engaged")
    st.note(P(80, 600), "Neither side gives way for a long time", "event")

    st.step("philip-withdraws", "Philip gives ground on the right", "After a long fight", """
        Polyaenus says Philip engaged the Athenians and then pulled his men back, and that the
        Athenians followed him until he held higher ground, when he turned on them. Whether to trust this
        is unclear, but some modern historians use it to reconstruct a wheel in which the Macedonian
        right withdrew while the line pivoted about its centre. On this reading the Athenian line stretched
        and lost order as it followed.""")
    st.put("mac-right", at=rel(st.at("mac-right"), 118, -400), move="retreat", state="ready", conjectural=True)
    st.put("ath", at=rel(st.at("ath"), 298, 330), width=st.pl("ath")["width"] * 1.15, depth=80,
           move="advance", state="ready", conjectural=True)
    st.note(rel(st.at("mac-right"), 118, 0, 300), "Philip falls back (Polyaenus)", "event", conjectural=True)

    st.step("alexander-breaks-in", "Alexander breaks the Theban wing", "At the same time", """
        Meanwhile the Macedonian left pushed forward against the Thebans. Diodorus credits Alexander,
        keen to show his father his worth, with breaking the allied line and eventually driving the
        right wing from the field. Plutarch says he was the first to break the ranks of the Sacred Band, the
        elite Theban infantry on the far right. Many historians put Alexander in command of the Companion
        cavalry, but no ancient account mentions horse in this fight; Gaebel and others think he led part
        of the phalanx.""")
    st.put("mac-left", at=rel(st.at("mac-left"), 118, 70), move="charge", state="engaged")
    st.put("thebes", state="wavering")
    st.put("sacred", state="wavering")
    st.note(rel(st.at("mac-left"), 118, 120, 0), "Gaps open in the Theban line", "clash")

    st.step("athenians-routed", "Philip turns on the Athenians", "Late in the battle", """
        Diodorus says only that Philip advanced in person against the left wing and put it to flight. In
        the reconstruction drawn from Polyaenus, the Athenians on the allied left had followed Philip
        until their line was stretched and disordered; the Macedonians then turned and attacked, and the
        tired, inexperienced Athenians were routed.""")
    st.put("mac-right", facing_off(st.pl("ath"), depth=90, gap=6), move="attack", state="engaged")
    st.put("ath", state="routed", move="rout", via=(), conjectural=True,
           at=rel(st.at("ath"), 298, -600, 0))

    st.step("sacred-band", "The Sacred Band dies where it stood", "End of the battle", """
        With both flanks crushed, the allied line dissolved into a rout. The Sacred Band of Thebes,
        stationed on the extreme right, is said by Plutarch to have been killed to a man, 300 in all,
        falling where they stood beside their commander Theagenes. The Lion of Chaeronea, which Pausanias
        says the Thebans set up over the common tomb of their dead, was believed in the Roman period to
        mark the Sacred Band's grave. Excavations found the remains of 254 men at the monument, and it is
        generally accepted as their grave, since not every member is likely to have been killed.""")
    st.put("thebes", state="routed", move="rout", at=rel(st.at("thebes"), 298, -500, 0), conjectural=True)
    st.put("allies", state="routed", move="rout", at=rel(st.at("allies"), 298, -550, 0), conjectural=True)
    st.put("sacred", state="destroyed")
    st.pin("theb-cmd", "sacred")
    st.put("mac-centre", move="pursuit", at=rel(st.at("mac-centre"), 298, -250, 0), state="ready")
    st.note(LION, "Lion of Chaeronea", "label")

    st.step("the-dead", "The cost", "August 338 BC", """
        Diodorus puts the Athenian dead at more than 1,000, with another 2,000 taken prisoner, and says the
        Thebans fared much the same. The Macedonian losses are only described as low. The Athenian orator
        Lycurgus, a contemporary, said that with the corpses of those who died here the freedom of the Greeks
        was also buried. With no army left to stop Philip's advance, the war was effectively over.""")
    st.put("mac-left", state="ready")
    st.put("mac-right", state="ready")
    st.put("mac-centre", state="ready")

    st.step("settlement", "Philip makes his peace", "After the battle", """
        Philip did not besiege Athens or Corinth, though both made desperate efforts to rebuild their walls. He wanted
        the southern Greeks as allies for his planned campaign against Persia and a quiet Greece behind
        him. He marched first to Thebes, which surrendered. There he exiled the leaders who had opposed him,
        recalled pro-Macedonian exiles, installed a Macedonian garrison and ordered Plataea and Thespiae,
        which Thebes had destroyed, to be refounded.""")
    st.put("mac-army", at=P(200, 100), facing=100, label="Macedonian army")
    st.put("mac-army", at=P(1500, -300), move="march", label="On toward Thebes")
    st.hide("mac-left"); st.hide("mac-centre"); st.hide("mac-right")
    st.hide("alexander"); st.hide("philip"); st.hide("ath"); st.hide("allies"); st.hide("thebes")
    st.hide("ath-cmd"); st.hide("theb-cmd")

    return st.doc(
        slug="battle-of-chaeronea-338-bc", kind="battle",
        entity={"name": "Battle of Chaeronea (338 BC)", "wikidata": "Q200716"},
        title="Battle of Chaeronea (338 BC)", date_label="August 338 BC", year=-338,
        intro="""In August 338 BC Philip II of Macedon met the combined armies of Athens, Thebes and their smaller
            allies on the main road from Phocis into Boeotia, near Chaeronea. Philip had come into central Greece
            under cover of the Fourth Sacred War, and the Athenians and
            Thebans had joined against him at Demosthenes's urging. The Macedonians numbered about 30,000
            infantry and 2,000 cavalry by Diodorus; the allies are thought to have had comparable numbers.
            After a long and even struggle, Alexander's wing broke the Thebans and Philip's wing routed
            the Athenians, and the Greek line collapsed. Macedonian hegemony over most of Greece followed.""",
        outcome="Macedonian victory: the forces of Athens and Thebes were destroyed, and Philip imposed a settlement on southern Greece that every state but Sparta accepted.",
        uncertainty="""Diodorus gives the only formal account, and it is short. Accounts of Philip's entry differ:
            one has him bypass Theban-held Nicaea near Thermopylae by a road over Mount Callidromos into Phocis,
            probably in November 339 BC; another has him and Alexander march through Thermopylae in 338 BC,
            taking it after stubborn resistance from its Theban garrison. The withdrawal on Philip's wing rests
            on Polyaenus, whose Stratagems mix reliable and demonstrably false material, and the historians who
            use it propose the resulting reconstruction only tentatively. The trace of both lines and the
            directions of flight are reconstructed from the terrain. Many historians put Alexander with cavalry;
            Gaebel and others think he led phalanx troops. No source gives exact allied numbers: Justin calls
            the Greeks far superior in number, and the modern view is that the armies were about equal. Some
            accounts have Diodorus give each army about 30,000 men and 2,000 cavalry; an unsourced estimate puts
            the allies at 35,000. The 254 skeletons at the Lion of Chaeronea are generally taken for the Sacred
            Band, though Plutarch says all 300 died. Hammond, Beloch and Costanzi doubt that the Lion marks
            their grave; Hammond takes it for the place where Philip turned his army, holding the dead of the
            Macedonian right, reasoning that Pritchett calls subjective.""",
        sources=[{"title": "Battle of Chaeronea (338 BC) — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Battle_of_Chaeronea_(338_BC)", "kind": "web"},
                 {"title": "Sacred Band of Thebes — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Sacred_Band_of_Thebes", "kind": "web"}],
        sides=[
            {"id": "mac", "name": "Macedon and allies", "color": "#b91c1c",
             "polity": {"name": "Macedonia", "wikidata": "Q83958"},
             "commanders": [{"name": "Philip II of Macedon", "wikidata": "Q130650", "role": "King, right wing"},
                            {"name": "Alexander the Great", "wikidata": "Q8409", "role": "left wing"}],
             "strength": "c. 30,000 infantry and 2,000 cavalry (Diodorus)", "losses": "Low"},
            {"id": "allies", "name": "Athens, Thebes and allies", "color": "#1d4ed8",
             "polity": {"name": "Classical Athens", "wikidata": "Q844930"},
             "commanders": [{"name": "Chares of Athens", "wikidata": "Q953858", "role": "Athenian general"},
                            {"name": "Lysicles", "wikidata": "Q2778552", "role": "Athenian general"},
                            {"name": "Theagenes of Thebes", "wikidata": "Q3558554", "role": "Theban commander"}],
             "strength": "No source gives exact numbers; thought roughly equal to the Macedonians", "losses": "Over 1,000 Athenians killed and 2,000 captured (Diodorus)"},
        ],
        units=[
            {"id": "mac-army", "side": "mac", "kind": "army", "label": "Macedonian army"},
            {"id": "allied-army", "side": "allies", "kind": "army", "label": "Athenians and Thebans"},
            {"id": "ath", "side": "allies", "kind": "heavy_infantry", "label": "Athenians (left)"},
            {"id": "allies", "side": "allies", "kind": "heavy_infantry", "label": "Allied contingents"},
            {"id": "thebes", "side": "allies", "kind": "heavy_infantry", "label": "Thebans"},
            {"id": "sacred", "side": "allies", "kind": "heavy_infantry", "label": "Sacred Band", "strength": "300"},
            {"id": "ath-cmd", "side": "allies", "kind": "commander", "label": "Chares and Lysicles"},
            {"id": "theb-cmd", "side": "allies", "kind": "commander", "label": "Theagenes"},
            {"id": "mac-left", "side": "mac", "kind": "heavy_infantry", "label": "Macedonian left (Alexander)"},
            {"id": "mac-centre", "side": "mac", "kind": "heavy_infantry", "label": "Macedonian centre"},
            {"id": "mac-right", "side": "mac", "kind": "heavy_infantry", "label": "Macedonian right (Philip)"},
            {"id": "alexander", "side": "mac", "kind": "commander", "label": "Alexander"},
            {"id": "philip", "side": "mac", "kind": "commander", "label": "Philip II"},
        ],
        terrain=[
            {"id": "kifisos", "kind": "river", "label": "Kephisos", "line": KIFISOS},
            {"id": "chaeronea", "kind": "village", "label": "Chaeronea", "at": CHAIRONEIA},
            {"id": "lion", "kind": "site", "label": "Lion of Chaeronea", "at": LION},
            {"id": "thourion", "kind": "village", "label": "Thourion", "at": THOURION},
            {"id": "akontion", "kind": "village", "label": "Akontion", "at": AKONTION},
            {"id": "thurion", "kind": "hill", "label": "Mount Thurion (approx.)",
             "area": ellipse(P(500, -1900), 1300, 700), "conjectural": True},
        ],
    )
