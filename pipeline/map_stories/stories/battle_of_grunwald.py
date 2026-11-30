"""Battle of Grunwald (Tannenberg), 15 July 1410 — map story builder.

Anchors: P625 (20.12472, 53.48611); villages Stebark (E+590,N+1030), Lodwigowo (E-360,N-1835), Grunwald (E-2210,N-90) from `places`.
Sources: Wikipedia "Battle of Grunwald" (Opposing forces, Battle preparations, Course of the battle, Casualties and captives).
Orientation: armies on a NE-SW axis between the three villages. Polish-Lithuanian army on the east side facing west-northwest
(Polish heavy cavalry on its left = south, mercenaries centre, Lithuanian light cavalry on its right = north), in three lines.
Teutons on the west side facing east-southeast, elite heavy cavalry under Wallenrode on their left opposite the Lithuanians.
Exact line positions, unit widths and the camp location are reconstructed (conjectural); no troop counts are reliable.
"""
from pipeline.map_stories.geo import arc, bearing, mid, offset, rel
from pipeline.map_stories.layout import Story, behind, deploy_line, facing_off, local_frame, screen

ANCHOR = (20.12472, 53.48611)
P = local_frame(ANCHOR)
STEBARK = (20.13355, 53.49537)
LODWIGOWO = (20.11929, 53.46961)
GRUNWALD = (20.09153, 53.48527)


def build() -> dict:
    st = Story()
    pl_s, pl_n = P(250, -1500), P(1000, 700)
    tt_n, tt_s = P(335, 915), P(-415, -1285)

    st.step("deploy", "The armies form on the field", "Morning, 15 July", """After days of marching, the Polish-Lithuanian host, which had swung east to avoid the fortified Drewenz crossing, met the Teutonic army in the open ground among Grunwald, Tannenberg and Ludwigsdorf. The Poles and Lithuanians stood in three lines, Polish heavy cavalry on the left, mercenaries in the middle and Vytautas's Lithuanian light horse on the right. The Order had formed first and set its best heavy cavalry under the Grand Marshal against the Lithuanians. The exact line is reconstructed.""")
    st.place(deploy_line(pl_s, pl_n, [("pl-left", 5), ("pl-centre", 4), ("smolensk", 2), ("lt-horse", 5), ("tatars", 2)], depth=70, conjectural=True), strength_n=None) if False else None
    pls = deploy_line(pl_s, pl_n, [("pl-left", 5), ("pl-centre", 4), ("smolensk", 2), ("lt-horse", 5), ("tatars", 2)], depth=70, gap=10)
    st.place(pls, conjectural=True)
    st.put("pl-second", behind(st.pl("pl-centre"), 150, width=1100, depth=60), conjectural=True)
    st.put("pl-third", behind(st.pl("pl-second"), 150, width=700, depth=60), conjectural=True)
    tts = deploy_line(tt_n, tt_s, [("tt-left", 6), ("tt-centre", 5), ("tt-right", 4)], depth=70, gap=10)
    st.place(tts, conjectural=True)
    st.put("tt-guns", screen(st.pl("tt-centre"), gap=60, depth=10, width=400), conjectural=True)
    st.put("tt-mercs", behind(st.pl("tt-centre"), 140, width=900, depth=60), conjectural=True)
    st.put("tt-camp", at=P(-1900, -250), facing=110, width=250, depth=120, conjectural=True)
    st.put("jagiello", at=offset(st.pl("pl-third")["at"], 0, 0), conjectural=True)
    st.pin("jagiello", "pl-third")
    st.put("vytautas", at=st.pl("lt-horse")["at"], conjectural=True)
    st.pin("vytautas", "lt-horse")
    st.put("jungingen", at=st.pl("tt-centre")["at"], conjectural=True)
    st.pin("jungingen", "tt-centre")
    st.note(P(-1150, -300), "Teuton line stands in full armour", "label")

    st.step("wait", "Waiting in the sun", "Late morning", """The Order hoped to provoke its enemies into attacking first, and its armoured men stood for hours in the summer heat. One chronicle says pits were dug in front of them, though this is uncertain. The Teutonic bombards got off only two shots before light rain dampened the powder. While the Polish king delayed, the Grand Master sent heralds with two swords to the Polish and Lithuanian leaders, a taunt that became the famous Grunwald Swords. The gesture, meant as an insult and a provocation, sparked the allied attack.""")
    st.put("tt-guns", state="engaged")
    st.fire("tt-guns", st.pl("pl-centre")["at"], "two shots")
    st.note(P(-300, -250), "Heralds bring the two swords", "event")

    st.step("lt-attack", "Vytautas attacks the Teutonic left", "Midday", """Vytautas, backed by Polish banners, led his horse against the Teutonic left, where Wallenrode's heavy cavalry stood. The heavy fighting there lasted more than an hour.""")
    st.put("lt-horse", facing_off(st.pl("tt-left"), depth=70, gap=4, slide=250), move="attack", state="engaged")
    st.put("tatars", facing_off(st.pl("tt-left"), depth=70, gap=4, slide=-400), move="attack", state="engaged")
    st.put("tt-left", state="engaged")
    st.note(mid(st.pl("lt-horse")["at"], st.pl("tt-left")["at"]), "Lithuanians hit the Order's left", "clash")

    st.step("retreat", "The Lithuanian retreat", "Early afternoon", """The Lithuanian light cavalry broke away in a full retreat. Dlugosz described it as the annihilation of the whole Lithuanian army, but modern historians have proposed a planned manoeuvre borrowed from the Golden Horde, an idea that gained ground after the discovery of a German letter warning a later Grand Master to look out for such feigned retreats. Stephen Turnbull argues that it did not quite fit the pattern of a feigned retreat, since almost the whole army withdrew and it returned only late in the battle. According to Dlugosz, the Order's men broke formation to chase them and gathered much loot before returning to face the Poles. Six of Wallenrode's banners did not pursue but joined the attack on the Polish right flank.""")
    for u, dn in (("lt-horse", 700), ("tatars", 1000)):
        st.put(u, at=offset(st.pl(u)["at"], 1400, dn), move="retreat", state="wavering", facing=70)
    st.put("tt-left", at=offset(st.pl("tt-left")["at"], 1100, 700), move="pursuit", state="ready", facing=70, width=700)
    st.put("tt-right", at=offset(st.pl("tt-right")["at"], 0, 0), conjectural=True)
    st.note(P(1800, 1500), "Pursuit of the retreating horse", "event")

    st.step("poles-clash", "Teutons hit the Polish right", "Afternoon", """Under Grand Komtur Kuno von Lichtenstein the Teutonic forces concentrated on the Polish right flank. The Order seemed to gain ground, and the royal banner of Krakow was lost, though it was soon recaptured. Jagiello committed his second line.""")
    st.put("jungingen", at=offset(st.pl("tt-centre")["at"], -200, 0), conjectural=True)
    st.put("tt-centre", facing_off(st.pl("pl-centre"), depth=70, gap=4, slide=200, width=550), move="attack", state="engaged")
    st.put("pl-centre", state="engaged")
    st.put("pl-second", facing_off(st.pl("tt-centre"), depth=60, gap=250, width=700), move="advance")
    st.note(st.pl("pl-centre")["at"], "Krakow banner lost, then retaken", "clash")

    st.step("jungingen", "The Grand Master commits his reserve", "Mid-afternoon", """Ulrich von Jungingen himself led sixteen banners, nearly a third of the Teutonic strength, against the Polish right. Jagiello answered by committing his last reserve, the third line. The melee reached the royal command, where a knight, identified as Lupold or Diepold of Kokeritz, charged at the king and the king's secretary Zbigniew Olesnicki saved him. Leading in person, the Grand Master lost oversight of the Order's military operations.""")
    st.put("tt-reserve", at=offset(st.pl("tt-centre")["at"], -300, 0), width=600, depth=60, facing=108, conjectural=True)
    st.put("tt-reserve", facing_off(st.pl("smolensk"), depth=60, gap=4, slide=300, width=600), move="attack", state="engaged")
    st.pin("jungingen", "tt-reserve")
    st.put("pl-third", facing_off(st.pl("tt-reserve"), depth=60, gap=4, slide=-150, width=450), move="attack", state="engaged", via=[P(1100, -300)])
    st.put("pl-second", state="engaged")
    st.note(st.pl("pl-third")["at"], "Knight charges the king", "clash")

    st.step("return", "The Lithuanians return", "Late afternoon", """The reorganised Lithuanians came back to the battle and struck Jungingen from the rear. The Teutonic forces were by then becoming outnumbered by the mass of Polish knights and the advancing Lithuanian cavalry. Jungingen tried to break through the Lithuanian lines.""")
    st.put("lt-horse", behind(st.pl("tt-reserve"), 4, width=450, depth=70), move="charge", state="engaged", via=[P(1350, 650), P(650, 600)])
    st.put("tatars", behind(st.pl("lt-horse"), 20, width=250, depth=70), move="charge", state="engaged", via=[P(1000, 1750), P(550, 750)])
    st.put("smolensk", state="engaged")
    st.note(offset(st.pl("lt-horse")["at"], -150, 150), "Lithuanian horse in the rear", "clash")

    st.step("fall", "Death of the Grand Master", "Late afternoon", """Von Jungingen was killed. According to the Cronica conflictus, Dobieslaw of Olesnica thrust a lance through his neck, while Dlugosz names Mszczuj of Skrzynno as the killer. Wallenrode and Lichtenstein fell too. Surrounded and leaderless, the Teutonic army began to retreat.""")
    st.put("tt-reserve", state="destroyed")
    st.put("jungingen", state="killed")
    st.put("tt-centre", at=offset(st.pl("tt-centre")["at"], -400, -150), move="rout", state="routed", facing=250)
    st.put("tt-right", at=offset(st.pl("tt-right")["at"], -400, -150), move="rout", state="routed", facing=250)
    st.put("tt-mercs", state="routed", move="rout", at=offset(st.pl("tt-mercs")["at"], -600, -100))
    st.note(st.pl("tt-reserve")["at"], "Ulrich von Jungingen is killed", "death")

    st.step("camp", "The wagon fort falls", "Evening", """Part of the routed units fell back to their camp. The camp followers turned on their masters and joined the hunt. The knights tried a wagon fort, but it was broken quickly, and according to the Cronica conflictus more knights died there than on the field. In all the battle lasted about ten hours.""")
    st.put("tt-camp", state="burning", conjectural=True)
    st.put("pl-second", at=offset(st.pl("tt-camp")["at"], 600, 150), move="pursuit", facing=250, state="engaged")
    st.put("pl-left", at=offset(st.pl("tt-camp")["at"], 600, -350), move="pursuit", facing=250, state="engaged")
    st.put("tt-centre", at=offset(st.pl("tt-camp")["at"], 150, 150), state="destroyed", move="rout")
    st.put("tt-right", at=offset(st.pl("tt-camp")["at"], 200, -250), state="destroyed", move="rout")
    st.put("tt-mercs", state="destroyed")
    st.note(st.pl("tt-camp")["at"], "Wagon fort overrun", "capture")

    st.step("after", "The field after the battle", "16 July onward", """Of about 270 brothers of the Order who fought, 203 to 211 died, including the Grand Master, Grand Marshal and Grand Komtur. Several thousand captives were taken; most commoners and mercenaries were released on condition of reporting to Krakow on 11 November. According to the Order's payroll records, only 1,427 men reported back to Marienburg to claim their pay. The bodies of Jungingen and other senior officials were taken to Marienburg Castle for burial on 19 July; lower-ranking officials were buried at the church in Tannenberg and the rest of the dead in mass graves. In two letters written just after the battle Jagiello called the Polish losses small, and Dlugosz listed only 12 Polish knights killed.""")
    st.note(P(150, 100), "Jungingen's body to Marienburg for burial, 19 July", "event")
    for u in ("tt-left",):
        st.put(u, state="destroyed")

    sides = [
        {"id": "pl", "name": "Poland and Lithuania", "color": "#dc2626", "polity": {"name": "Crown of the Kingdom of Poland", "wikidata": "Q171348"},
         "commanders": [{"name": "Wladyslaw II Jagiello", "wikidata": "Q54049", "role": "King, supreme commander"},
                        {"name": "Vytautas", "wikidata": "Q218186", "role": "Grand Duke of Lithuania"}],
         "strength": "16,000-39,000 (estimates)", "losses": "Unknown; Jagiello wrote that Polish losses were small"},
        {"id": "tt", "name": "Teutonic Order", "color": "#111827", "polity": {"name": "State of the Teutonic Order", "wikidata": "Q156020"},
         "commanders": [{"name": "Ulrich von Jungingen", "wikidata": "Q330895", "role": "Grand Master, killed"}],
         "strength": "11,000-27,000 (estimates)", "losses": "203-211 of 270 brothers killed; thousands captured"},
    ]
    U = lambda i, s, k, l, **e: {"id": i, "side": s, "kind": k, "label": l, **e}
    units = [
        U("pl-left", "pl", "heavy_cavalry", "Polish heavy cavalry"),
        U("pl-centre", "pl", "heavy_cavalry", "Mercenaries and Polish centre"),
        U("smolensk", "pl", "heavy_cavalry", "Smolensk banners"),
        U("lt-horse", "pl", "light_cavalry", "Lithuanian light cavalry"),
        U("tatars", "pl", "horse_archers", "Tatars under Jalal al-Din"),
        U("pl-second", "pl", "heavy_cavalry", "Polish second line"),
        U("pl-third", "pl", "heavy_cavalry", "Polish third line"),
        U("jagiello", "pl", "commander", "Jagiello"),
        U("vytautas", "pl", "commander", "Vytautas"),
        U("tt-left", "tt", "heavy_cavalry", "Wallenrode's left wing"),
        U("tt-centre", "tt", "heavy_cavalry", "Teutonic centre"),
        U("tt-right", "tt", "heavy_cavalry", "Teutonic right"),
        U("tt-reserve", "tt", "heavy_cavalry", "Grand Master's 16 banners"),
        U("tt-mercs", "tt", "heavy_infantry", "Mercenaries and guest crusaders"),
        U("tt-guns", "tt", "artillery", "Bombards"),
        U("tt-camp", "tt", "camp", "Teutonic camp and wagons"),
        U("jungingen", "tt", "commander", "von Jungingen"),
    ]
    terrain = [
        {"id": "grunwald", "kind": "village", "label": "Grunwald", "at": list(GRUNWALD)},
        {"id": "stebark", "kind": "village", "label": "Tannenberg (Stebark)", "at": list(STEBARK)},
        {"id": "lodwigowo", "kind": "village", "label": "Ludwigsdorf (Lodwigowo)", "at": list(LODWIGOWO)},
        {"id": "forest", "kind": "woods", "label": "Forest", "area": __import__("pipeline.map_stories.geo", fromlist=["ellipse"]).ellipse(P(-2300, -900), 500, 350, 20), "conjectural": True},
    ]
    return st.doc(slug="battle-of-grunwald", kind="battle", entity={"name": "Battle of Grunwald", "wikidata": "Q33570"},
        title="Battle of Grunwald", date_label="15 July 1410", year=1410,
        intro="On 15 July 1410 the combined army of the Kingdom of Poland and the Grand Duchy of Lithuania met the army of the Teutonic Order in open country between the villages of Grunwald, Tannenberg and Ludwigsdorf in Prussia. The allies were under the overall command of King Jagiello, who did not fight in person; Grand Duke Vytautas led the Lithuanian units and directed Polish ones in the battle. They had crossed the Vistula and were marching on the Order's capital at Marienburg, swinging east round the Order's fortified Drewenz crossing. Grand Master Ulrich von Jungingen's army moved east in parallel. After about ten hours of fighting most of the Order's leadership had been killed or taken prisoner and its army routed, in one of the largest battles of medieval Europe.",
        outcome="Decisive Polish-Lithuanian victory; the Grand Master and most of the Order's leaders were killed.",
        uncertainty="No contemporary source gives reliable troop counts; Dlugosz gave 51 Teutonic, 50 Polish and 40 Lithuanian banners but not their size. Estimates, often politically or nationally biased, run from 16,000-39,000 for the allies and 11,000-27,000 for the Order; the high-end figures are Stefan Kuczynski's. Other figures, without a named source, give the king about 20,000 mounted nobles, 15,000 armed commoners and 2,000 professional cavalry, Vytautas 11,000 light cavalry, and the Order about 18,000 cavalry and 5,000 infantry. Total dead are unknown: Hungarian envoys wrote of 8,000 'on both sides', which may mean 8,000 or 16,000 in all; a papal bull of 1412 mentioned 18,000 dead Christians; a Teutonic letter from Tapiau said only half the Lithuanians returned, though how many fell in the battle rather than the later siege is unclear; thousands reportedly fell on each side; Jagiello called Polish losses small. The deployment follows the traditional site between Grunwald, Tannenberg and Ludwigsdorf; research by Sven Ekdahl and excavations in 2014-2017 showed that the actual site was south of Grunwald. Line positions, unit widths, the camp site and timings are reconstructed. Whether the Lithuanian retreat was a feint or a real rout is disputed. The woods outline is schematic.",
        sources=[{"title": "Battle of Grunwald - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Grunwald", "kind": "web"}],
        sides=sides, units=units, terrain=terrain)
