"""Battle of Sekigahara, 21 October 1600 — map story builder.

Anchors: Sekigahara village (places), Mount Matsuo (Wikidata Q11529615), Mount Nangu (Q27972356),
Ogaki Castle 14 km east. Orientation: the Western Army stood in the western hills of the basin
facing east; the Eastern Army came along the Nakasendo from Ogaki in the east and faced west.
Kobayakawa on Matsuo (south) overlooked both Otani (south-west) and the Eastern right.
Exact block positions are the mainstream reconstruction and mostly conjectural.
Source: Wikipedia, Battle of Sekigahara (research tool).
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, local_frame, ent

ANCHOR = (136.46803, 35.36240)
P = local_frame(ANCHOR)

MATSUO = ellipse(P(-1308, -1749), 650, 500, 0)
NANGU = ellipse(P(3789, -1731), 800, 600, 0)
SASAO = ellipse(P(-1700, 1400), 500, 450, 0)
FUJIKAWA = ellipse(P(-2100, -700), 600, 400, 0)
NAKASENDO = [P(4000, 150), P(2000, 80), P(0, 0), P(-1500, 100), P(-3500, 300)]


def blk(st, uid, x, y, facing, w, d, **kw):
    st.put(uid, at=P(x, y), facing=facing, width=w, depth=d, **kw)


def build() -> dict:
    st = Story()
    st.step("west-deploy", "The Western Army takes the hills", "20 to 21 October",
        """After the Eastern Army took Gifu Castle and his plan to hold Gifu and Ogaki as choke points failed, Ishida Mitsunari led his coalition from Ogaki Castle to Sekigahara and set it in a defensive formation. Yuichi Goza reports the view of Jun Shiramine and Takahashi Yosuke that Mitsunari, knowing of Kobayakawa's betrayal, went to rescue Otani Yoshitsugu, already there, not to meet the Eastern Army. Ishida and his commander Shima Sakon stood to the north, Ukita Hideie held the right centre, and Otani Yoshitsugu was to the south, on the right flank. Kobayakawa Hideaki was posted on Mount Matsuo, and the Mori army of Mori Hidemoto, with Kikkawa Hiroie leading its vanguard, had camped near Mount Nangu, on the flank of the Tokugawa forces. On paper the Western Army held the advantage: the Prussian general Jakob Meckel later judged from a map of the dispositions that its greater numbers and higher ground should have won. In practice Kobayakawa had been corresponding with Kuroda Nagamasa, and the day before the battle Kikkawa had made a secret pact with the Eastern side through the Kuroda.""")
    blk(st, "w-ishida", -1700, 1250, 90, 450, 60, state="ready", conjectural=True)
    blk(st, "w-shimazu", -1350, 650, 90, 350, 50, conjectural=True)
    blk(st, "w-konishi", -1250, 250, 90, 350, 50, conjectural=True)
    blk(st, "w-ukita", -1000, -250, 90, 600, 60, conjectural=True)
    blk(st, "w-otani", -1900, -750, 90, 300, 50, conjectural=True)
    blk(st, "w-kobayakawa", -1308, -1700, 90, 500, 70, conjectural=True)
    blk(st, "w-wakisaka", -1750, -1150, 90, 400, 40, conjectural=True)
    blk(st, "w-mori", 3600, -1500, 270, 500, 60, conjectural=True)

    st.step("east-deploy", "The Eastern Army arrives in fog", "20 October to dawn, 21 October",
        """Tokugawa Ieyasu moved up to Akasaka, near Ogaki, on 20 October, and both armies then headed for Sekigahara. At dawn on 21 October the Tokugawa advance guard stumbled into Ishida's army: dense fog from the earlier rains had hidden each side from the other. Both panicked and drew back, but each now knew where the enemy stood. Ieyasu deployed his forces opposite the Western line, with Ii Naomasa at the centre of the formation, Fukushima Masanori on the left flank facing Ukita Hideie, and Todo Takatora facing Otani Yoshitsugu.""")
    blk(st, "e-fukushima", -100, -300, 270, 600, 60, state="ready")
    blk(st, "e-ii", 100, 150, 270, 400, 50)
    blk(st, "e-kuroda", -250, 700, 270, 500, 50, conjectural=True)
    blk(st, "e-todo", -600, -900, 270, 450, 50, conjectural=True)
    blk(st, "e-honda", 600, 50, 270, 300, 50, conjectural=True)
    st.put("e-ieyasu", at=P(2300, 0), facing=270, conjectural=True)

    st.step("ii-opens", "Ii Naomasa begins the fight", "Morning, c. 08:00 or 10:00",
        """The Ii no Akazonae, the 3,600 crimson-armoured men of Ii Naomasa, opened the battle by striking at the Western centre, with Naomasa charging at the head of 30 spearmen. Fukushima Masanori followed and engaged Ukita Hideie's troops. Older accounts date the start to about 08:00, while recent Japanese research prefers nearer 10:00. Ieyasu had appointed Naomasa supreme field commander, and the historian Watanabe Daimon reads the battle records as showing that his place as the first unit to engage had been settled beforehand.""")
    blk(st, "e-ii", -750, 250, 270, 400, 50, state="engaged", move="attack")
    blk(st, "w-konishi", -1250, 250, 90, 350, 50, state="engaged")

    st.step("fukushima-ukita", "Deadlock in the centre", "Morning",
        """Fukushima Masanori's men and Ukita Hideie's met head-on while gunfire and arrows filled the air. Ota Gyuichi, who was present, wrote that friend and foe pushed against each other. By some accounts Ukita, who outnumbered Fukushima, at first had the upper hand and pushed him back. But an insurrection in the Ukita clan had driven many senior vassals over to the Tokugawa, and Ukita had filled the gap with newly recruited ronin. Spanish accounts record that 19 cannons from the Dutch trading ship De Liefde were used by the Tokugawa army as field artillery.""")
    blk(st, "e-fukushima", -600, -250, 270, 600, 60, state="engaged", move="attack")
    blk(st, "w-ukita", -1000, -250, 90, 600, 60, state="engaged")
    st.note(P(-800, -250), "Deadlock; Ukita at first pushes Fukushima back", "clash")

    st.step("otani-front", "Otani on the southern flank", "Morning",
        """On the southern flank, Otani Yoshitsugu's troops faced Todo Takatora's. Under Otani, Hiratsuka Tamehiro and Oda Nobunaga's sons Oda Nobuyoshi and Oda Nagatsugu led a 360-man vanguard on the Fujikawa plateau. By some accounts Otani was getting the better of Todo before Kobayakawa moved. The historians Jun Shiramine and Junji Mitsunari read Otani's position at the start of the battle as a sign that the Western Army already knew Kobayakawa would betray it.""")
    blk(st, "e-todo", -1500, -800, 270, 450, 50, state="engaged", move="attack")
    blk(st, "w-otani", -1900, -750, 90, 300, 50, state="engaged")

    st.step("kobayakawa", "Kobayakawa Hideaki changes sides", "Around noon (disputed)",
        """Kobayakawa Hideaki's troops came down from Mount Matsuo and fell on Otani Yoshitsugu's position. The Nakatomi Yuhan-ki records that the Western Army had the upper hand until Kobayakawa betrayed it and attacked from behind with over 15,000 men. Otani's men beat back the first attack and held for a while. In the conventional account Kobayakawa, though already pledged to Ieyasu, hesitated until about noon, and later accounts add that Ieyasu had his arquebuses fire on Mount Matsuo to force a choice. Stephen Turnbull judges that story very unlikely, since the hill was far out of range, Masayuki Fujimoto finds no reliable contemporary source for it, and Yuichi Goza traces it to Edo-period secondary sources. Jun Shiramine and Junji Mitsunari argue that Kobayakawa had already gone over to the Tokugawa by the start of the battle.""")
    blk(st, "w-kobayakawa", -1650, -1330, 90, 500, 70, state="engaged", move="attack")

    st.step("otani-falls", "Otani's wing is destroyed", "After the defection",
        """Pressed by Kobayakawa, Wakisaka Yasuharu and other pre-arranged defectors, together with Todo and Kyogoku, the Otani force gave way. Hiratsuka Tamehiro was killed and Otani Yoshitsugu took his own life. The Western right flank now stood open.""")
    blk(st, "w-wakisaka", -1850, -950, 90, 400, 40, state="engaged", move="attack")
    blk(st, "w-otani", -1900, -750, 90, 300, 50, state="destroyed")
    blk(st, "w-konishi", -1250, 250, 90, 350, 50, state="wavering")

    st.step("mori-held", "The Mori hold back", "During the battle",
        """Near Mount Nangu, Mori Hidemoto ordered an assault and tried to relieve Mitsunari, but Kikkawa Hiroie, claiming to be busy eating his meal, kept his vanguard in front of Hidemoto's troops and blocked their way. Kikkawa also stopped Chosokabe Morichika from marching against the Tokugawa. Mori Terumoto, the nominal commander-in-chief of the Western Army, stayed in Osaka Castle. The bulk of the Mori army never took part in the battle, though Yoshiji Yamasaki notes that some Mori troops did fight for the Western Army.""")
    st.put("w-mori", state="hidden")
    blk(st, "w-mori", 3600, -1500, 270, 500, 60, state="ready")

    st.step("collapse", "The Western line collapses", "Late in the battle",
        """With Otani gone, Fukushima and Kobayakawa rolled up the Western flank. Ukita's troops, worn down by Fukushima's better-trained men, broke at last, and Ishida Mitsunari, seeing the situation was desperate, began to pull his men back. Honda Tadakatsu and Oda Nagamasu had meanwhile intercepted Toda's flanking attack on Fukushima. The Shimazu, who had held their ground without fighting, found themselves surrounded and broke out with only 200 men left. The Western Army dissolved into flight.""")
    blk(st, "w-ukita", -1400, -250, 90, 600, 60, state="routed", move="rout")
    blk(st, "w-ishida", -2400, 1500, 90, 450, 60, state="routed", move="retreat")
    blk(st, "e-fukushima", -1000, -250, 270, 600, 60, state="engaged", move="pursuit")
    blk(st, "w-shimazu", -1350, 650, 90, 350, 50, state="wavering")

    st.step("aftermath", "Tokugawa victory", "After the battle",
        """The Western Army had been broken. Accounts of its dead differ widely: the Sekigahara Gunki Taisei gives 8,000 to 32,000 killed and the Tokugawa Jikki 35,270, while the Choyakyubun Hokou counts 30,000 to 35,270 heads collected by the Eastern Army. Ishida Mitsunari fled but was caught by villagers and beheaded in Kyoto. Ieyasu, citing letters seized after the battle that implicated Mori Terumoto, cut the Mori lands from eight provinces to two. The authority to assign ranks and redistribute lands passed from the Toyotomi to Ieyasu, who was appointed shogun in 1603, and the Tokugawa shogunate would rule for two and a half centuries.""")
    blk(st, "e-ieyasu", -800, 100, 270, 100, 100, conjectural=True, move="advance")

    return st.doc(slug="battle-of-sekigahara", kind="battle",
        entity={"name": "Battle of Sekigahara", "wikidata": "Q234188"},
        title="Battle of Sekigahara", date_label="21 October 1600", year=1600,
        intro="""On 21 October 1600, in a mountain valley in what is now Gifu Prefecture, two coalitions fought for control of Japan after the death of Toyotomi Hideyoshi. Tokugawa Ieyasu led the Eastern Army, while Ishida Mitsunari led a Western coalition loyal to the Toyotomi clan, acting on behalf of Hideyoshi's young son Hideyori. The Western side had planned to hold Gifu and Ogaki, but those plans collapsed and Ishida chose to fight at Sekigahara instead. Secret deals and the defection of Kobayakawa Hideaki and other Western commanders, before or during the battle, decided the day. Large parts of both armies never reached the field, among them the army of Tokugawa Hidetada and Sakakibara Yasumasa, as many as 38,000 men, delayed by the Siege of Ueda.""",
        outcome="Eastern Army victory; the Tokugawa clan gained nominal control of all Japan, Ieyasu was appointed shogun in 1603, and the Tokugawa shogunate ruled until 1868.",
        uncertainty="""Timing: the traditional account starts the battle about 08:00, recent Japanese research nearer 10:00, and Ando Yuichiro, citing Ieyasu's letter to Date Masamune written on the day, puts the whole battle between 10:00 and 12:00, half the accepted Edo-period length. Watanabe Daimon holds that Ii Naomasa's opening charge was settled beforehand; some modern historians think it was an accident in the fog that broke Ieyasu's order for Fukushima Masanori to open, and Fukushima is also credited with starting the battle. Whether Kobayakawa defected around noon or by the start is disputed, as is the story of Ieyasu firing on Mount Matsuo. Kikkawa Hiroie's pact is described both as a promise that the Mori would change sides in return for a pardon and as a promise of Mori neutrality in return for their domains. Tokugawa Hidetada's army is said both to have been tied up at Ueda at the time of the battle and to have left that siege on 16 October for Mino. Ieyasu is said to have deployed south of the Western position, while Otani at the southern end was the Western right flank and Fukushima stood on the Eastern left. Army sizes have no named source: 120,000 Western and 75,000 Eastern at first, 81,890 and 88,888 at the battle. Dead: Western 8,000 to 32,000 (Sekigahara Gunki Taisei) or 35,270 (Tokugawa Jikki); Eastern 4,000 to 10,000 or 8,000 in the same two chronicles.""",
        sources=[{"title": "Battle of Sekigahara — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Sekigahara", "kind": "web"}],
        sides=[
            {"id": "w", "name": "Western Army", "color": "#1d4ed8",
             "commanders": [{"name": "Ishida Mitsunari", "wikidata": "Q334107", "role": "Coalition leader"},
                            {"name": "Ukita Hideie", "wikidata": "Q1329792"},
                            {"name": "Otani Yoshitsugu", "wikidata": "Q386265"},
                            {"name": "Shimazu Yoshihiro", "wikidata": "Q1156288"}],
             "strength": "81,890 at the battle; 120,000 at first", "losses": "8,000 to 32,000 killed (Sekigahara Gunki Taisei) or 35,270 (Tokugawa Jikki)"},
            {"id": "e", "name": "Eastern Army", "color": "#b91c1c",
             "commanders": [{"name": "Tokugawa Ieyasu", "wikidata": "Q171977", "role": "Overall commander"},
                            {"name": "Ii Naomasa", "wikidata": "Q1334437", "role": "Field commander"},
                            {"name": "Fukushima Masanori", "wikidata": "Q1194995"}],
             "strength": "88,888 at the battle; 75,000 at first", "losses": "4,000 to 10,000 killed (Sekigahara Gunki Taisei) or 8,000 (Tokugawa Jikki)"}],
        units=[
            {"id": "w-ishida", "side": "w", "kind": "infantry", "label": "Ishida Mitsunari"},
            {"id": "w-shimazu", "side": "w", "kind": "infantry", "label": "Shimazu"},
            {"id": "w-konishi", "side": "w", "kind": "infantry", "label": "Konishi"},
            {"id": "w-ukita", "side": "w", "kind": "infantry", "label": "Ukita Hideie"},
            {"id": "w-otani", "side": "w", "kind": "infantry", "label": "Otani Yoshitsugu"},
            {"id": "w-kobayakawa", "side": "w", "kind": "infantry", "label": "Kobayakawa Hideaki"},
            {"id": "w-wakisaka", "side": "w", "kind": "infantry", "label": "Wakisaka and defectors"},
            {"id": "w-mori", "side": "w", "kind": "infantry", "label": "Mori, Kikkawa (held back)"},
            {"id": "e-fukushima", "side": "e", "kind": "infantry", "label": "Fukushima Masanori"},
            {"id": "e-ii", "side": "e", "kind": "infantry", "label": "Ii Naomasa", "strength": "3,600", "strength_n": 3600},
            {"id": "e-kuroda", "side": "e", "kind": "infantry", "label": "Kuroda, Hosokawa"},
            {"id": "e-todo", "side": "e", "kind": "infantry", "label": "Todo, Kyogoku"},
            {"id": "e-honda", "side": "e", "kind": "infantry", "label": "Honda Tadakatsu"},
            {"id": "e-ieyasu", "side": "e", "kind": "commander", "label": "Tokugawa Ieyasu"}],
        terrain=[
            {"id": "matsuo", "kind": "hill", "label": "Mount Matsuo", "area": MATSUO},
            {"id": "nangu", "kind": "hill", "label": "Mount Nangu", "area": NANGU},
            {"id": "fujikawa", "kind": "hill", "label": "Fujikawa plateau", "area": FUJIKAWA, "conjectural": True},
            {"id": "nakasendo", "kind": "road", "label": "Nakasendo", "line": NAKASENDO, "conjectural": True},
            {"id": "sekigahara", "kind": "village", "label": "Sekigahara", "at": P(0, 0)}])
