"""Battle of Siffin, 26-28 July 657 (8-10 Safar 37 AH) — map story builder.

Anchors: Siffin on the right bank of the Euphrates near Raqqa (Wikipedia location section; P625 39.0167,35.95;
river line from OSM via `places --geometry river`). The article does not place the lines, so every position is a
reconstruction (conjectural): the Syrians hold the water and stand between the river (north) and the Iraqis, who
arrive from the south-east along the road from al-Mada'in and face north. Ali's right wing is therefore east,
his left west; the Syrian left is east, right west. Day-by-day course from the article's 'Skirmishes', 'Main battle'
and 'Call to arbitration' sections (Lecker and Wellhausen judge the course impossible to fix in detail).
Sources: Wikipedia 'Battle of Siffin'; Wikidata Q735876.
"""
from pipeline.map_stories.geo import ellipse, mid, offset
from pipeline.map_stories.layout import Story, facing_off, local_frame

ANCHOR = (39.0, 35.915)
P = local_frame(ANCHOR)
EUPHRATES = [[39.16394, 35.88684], [39.15395, 35.89184], [39.14124, 35.88714], [39.13893, 35.88516], [39.13712, 35.87819], [39.13177, 35.87275], [39.1233, 35.87252], [39.11845, 35.87752], [39.10793, 35.87823], [39.10202, 35.88284], [39.08457, 35.8887], [39.08293, 35.90024], [39.07321, 35.90328], [39.07101, 35.9059], [39.07653, 35.91373], [39.07582, 35.91794], [39.0634, 35.92156], [39.04875, 35.93392], [39.02265, 35.93543], [39.00731, 35.93314], [38.99401, 35.9284], [38.96881, 35.92885], [38.96043, 35.93149], [38.95289, 35.93952], [38.94626, 35.94046], [38.9426, 35.93943], [38.93821, 35.9333], [38.9267, 35.92518], [38.9181, 35.92216], [38.897, 35.92445], [38.89043, 35.92744], [38.8755, 35.92428], [38.86541, 35.93182], [38.8519, 35.93004]]

W = 800   # width of one wing
D = 160


def build() -> dict:
    st = Story()
    # step 1: arrival
    st.step("arrival", "Ali's army reaches the Euphrates", "Early summer 657",
        """Ali's army marched out of Kufa by way of al-Mada'in and came to Siffin, west of the Euphrates, early in the summer of 657. Mu'awiya's Syrians were already there. They held the watering place and refused the Iraqis access to the river. Both armies were large, and most tribes had men on both sides. All positions are reconstructed, and the field is set opposite Raqqa rather than at Tell Abu Hureyra, with which Siffin has been identified.""")
    st.put("syria-left", at=P(1000, 800), facing=180, width=W, depth=D, conjectural=True)
    st.put("syria-centre", at=P(0, 800), facing=180, width=W, depth=D, conjectural=True)
    st.put("syria-right", at=P(-1000, 800), facing=180, width=W, depth=D, conjectural=True)
    st.put("water-guard", at=P(0, 1250), facing=180, width=1600, depth=70, conjectural=True)
    st.put("muawiya-pavilion", at=P(0, 1050), conjectural=True)
    st.put("iraq-centre", at=P(0, -900), facing=0, width=W, depth=D, conjectural=True, frame=False)
    st.put("iraq-right", at=P(1000, -900), facing=0, width=W, depth=D, conjectural=True, frame=False)
    st.put("iraq-left", at=P(-1000, -900), facing=0, width=W, depth=D, conjectural=True, frame=False)
    st.side_move("iraq", "march", [P(4200, -2200), P(2500, -1400), P(1200, -900)], label="From Kufa via al-Mada'in")
    st.put("iraq-centre", frame=True)
    st.put("iraq-right", frame=True)
    st.put("iraq-left", frame=True)
    st.note(P(0, 1500), "Water held by the Syrians", "label")

    st.step("water", "The Iraqis take the water", "Early summer 657",
        """Ali sent a messenger to say that he did not want to fight without warning. Mu'awiya answered by reinforcing the guard on the water. The Syrians justified this by calling their opponents the murderers of Uthman, and al-Ya'qubi quotes Mu'awiya vowing, on pain of being denied the Prophet's spring, that the enemy would never drink from this water. Soon the Iraqis drove the guards off and took the watering place. Ali nevertheless let the Syrians draw water freely. Ayoub contrasts Mu'awiya's use of religious language for military and political gain with Ali, who held religious imperatives above all.""")
    st.put("iraq-centre", at=P(0, 100), move="advance", state="engaged")
    st.put("iraq-right", at=P(1000, 1550), move="attack", via=(P(2100, 300),), state="engaged", facing=270)
    st.put("iraq-left", at=P(-1000, 100), move="advance")
    st.put("water-guard", at=P(-500, 1450), move="retreat", state="wavering", width=1000)
    st.note(P(0, 1650), "Water seized, then shared", "event")

    st.step("standoff", "Three months of skirmishing", "Summer to July 657",
        """For about three months the armies skirmished and talked, certainly through Muharram, the month in which fighting is forbidden. The long pause reflects the troops' reluctance to fight, possibly because they were averse to shedding Muslim blood or because most tribes had men on both sides. Donner holds that neither leader had strong support in his ranks. The talks failed, possibly on 18 July, and both sides prepared to fight. In keeping with Arab custom, prominent men from each army fought with small retinues in the days before the main clash.""")
    st.put("iraq-centre", at=P(0, -250), state="ready", move="back_water")
    st.put("iraq-right", at=P(1000, -250), move="march", via=(P(2100, 300),), state="ready", facing=0)
    st.put("iraq-left", at=P(-1000, -250), move="back_water")
    st.hide("water-guard")
    st.put("ali", at=P(0, -450))
    st.put("ashtar", at=P(-500, -400))
    st.put("ashath", at=P(1000, -500))
    st.put("amr", at=P(300, 900))
    st.put("elite-guard", at=P(-500, 1000), facing=180, width=500, depth=100, conjectural=True)
    st.put("syria-centre", at=P(0, 750))
    st.note(P(-1500, 300), "Retinue combats between the lines", "clash")

    st.step("day1", "First day: the Iraqi right gives way", "Wednesday 26 July 657",
        """The main battle opened on 26 July. According to al-Tabari, Ali probably held back from starting hostilities. When fighting broke out he stood in the front line, while Mu'awiya directed from his pavilion. The Syrian advance guard was led by Abu al-A'war al-Sulami, who is credited with having cut the Iraqis off from the water. Kennedy suggests that Malik al-Ashtar inspired many of the Iraqis, at one point saving his men from fleeing in panic. By evening the Syrians had pushed back Ali's right wing and had the better of the day.""")
    st.put("iraq-right", at=P(1450, -350), move="retreat", state="wavering")
    st.put("syria-left", facing_off(st.pl("iraq-right"), depth=D, gap=4, width=W), move="attack", state="engaged")
    st.put("syria-centre", facing_off(st.pl("iraq-centre"), depth=D, gap=4, width=W), move="attack", state="engaged")
    st.put("iraq-centre", state="engaged")
    st.put("iraq-left", state="ready")
    st.put("ali", at=P(0, -250))
    st.pin("ali", "iraq-centre")
    st.note(P(1500, -400), "Ali's right wing pushed back", "clash")

    st.step("day2", "Second day: the Syrian assault on the left fails", "Thursday 27 July 657",
        """On the second day Mu'awiya concentrated his attack on Ali's left wing, but the Iraqis threw it back. Mu'awiya had to leave his pavilion and take shelter in an army tent. Two commanders of his elite battalions, Ubayd Allah ibn Umar and Samayfa ibn Nakur, were killed. On Ali's side Ammar ibn Yasir, a companion of Muhammad in his eighties, fell fighting. In Sahih al-Bukhari and Sahih Muslim, a saying of Muhammad predicts that Ammar would be killed by a rebellious, aggressive group.""")
    st.put("iraq-left", at=P(-1000, 350), move="advance", state="engaged")
    st.put("syria-right", facing_off(st.pl("iraq-left"), depth=D, gap=4, width=W), move="attack", state="engaged")
    st.put("muawiya-pavilion", at=P(500, 1300), move="retreat")
    st.put("elite-guard", state="wavering")
    st.note(P(-1000, 450), "Ammar ibn Yasir killed", "death")
    st.note(P(-500, 1000), "Ubayd Allah ibn Umar killed", "death")
    st.put("iraq-right", state="ready", at=P(1000, -250), move="advance")
    st.put("syria-left", at=P(1000, 800), state="ready", move="retreat")
    st.put("syria-centre", at=P(0, 800), state="ready", move="retreat")
    st.put("iraq-centre", at=P(0, 0), state="ready")

    st.step("day3", "Third day: Ali and the offer of a duel", "Friday 28 July 657",
        """On the third day Mu'awiya declined a proposal to settle the matter in single combat with Ali. A Syrian, Urwa ibn Dawud al-Dimashqi, stepped forward in his place and was killed by Ali, who is said to have cut him in two. The day ended without a decision. The armies fought on into the night the sources call laylat al-harir, the night of rumble. In this phase, unlike Ali, Mu'awiya is said to have given his enemy no chance to recover and bury the dead when he advanced.""")
    st.put("ali", at=P(0, 330))
    st.put("elite-guard", state="ready")
    st.put("muawiya-pavilion", at=P(0, 1050), move="advance")
    st.put("duel", at=P(0, 420), conjectural=True)
    st.note(P(0, 420), "Duel offer refused; Urwa killed", "clash")
    st.put("syria-centre", facing_off(st.pl("iraq-centre"), depth=D, gap=4, width=W), move="attack", state="engaged")
    st.put("iraq-centre", state="engaged")

    st.step("night", "The night of rumble", "Night after the third day",
        """Fighting continued through the night. Around this time Mu'awiya is said, in Ibn Muzahim's account, to have repeated an earlier offer of peace in return for rule over Syria, and Ali refused again, saying he would not abandon jihad against the enemies of God. The same source says Mu'awiya sent his brother Utba to al-Ash'ath ibn Qays, a leading Yemenite chief and no close partisan of Ali, to negotiate a separate truce. The dating of these approaches within the battle is uncertain.""", light="night")
    st.hide("duel")
    st.put("utba", at=P(500, 700), conjectural=True)
    st.put("ashath", at=P(1000, -100))
    st.put("utba", at=P(1000, 300), move="march")
    st.note(P(500, 500), "Truce overture to al-Ash'ath", "event")
    st.put("syria-centre", state="engaged")

    st.step("push", "The Iraqis press forward", "The next morning",
        """By the next morning, al-Tabari and al-Baladhuri suggest, the balance was turning towards Ali. Malik al-Ashtar is said to have pushed far towards the Syrian camp, reportedly a horse's gallop from victory. By this point Ali is estimated to have lost about 25,000 men and Mu'awiya perhaps 45,000. The size of the armies is uncertain: Nasr ibn Muzahim gives about 150,000 on each side in one report, and 100,000 for Ali and 130,000 for Mu'awiya in another. Madelung and McHugo, and many modern authors with them, argue that Mu'awiya had sensed he might be defeated.""")
    st.hide("utba")
    st.put("ashtar", at=P(0, 600), move="charge")
    st.put("iraq-centre", at=P(0, 450), move="advance", state="engaged")
    st.put("syria-centre", at=P(0, 950), move="retreat", state="wavering")
    st.put("elite-guard", at=P(-800, 1100))
    st.put("iraq-right", at=P(1000, 300), move="advance", state="engaged")
    st.put("iraq-left", at=P(-1000, 350), move="advance", state="engaged")
    st.put("syria-left", at=P(1000, 800), state="wavering")
    st.put("syria-right", at=P(-1000, 850), state="wavering")
    st.put("muawiya-pavilion", at=P(500, 1300), move="retreat")
    st.note(P(0, 800), "Ashtar a horse's gallop from victory", "event")

    st.step("qurans", "Qurans on the lances", "Before noon, the same day",
        """Before noon some Syrians raised pages of the Quran on their lances, calling for the Book of God to decide between the armies, and the fighting stopped at once. The call has been interpreted as an offer to surrender, and some modern authors add that Amr ibn al-As advised it. Ali is said to have told his men, in vain, that raising the Quran was a deception. Bahramian lists two precedents at the Battle of the Camel, where a copy of the Quran was carried out to summon the rebels to the Book and, later, to plead for the fighting to stop. Al-Kufi, by contrast, has Ali welcoming the call.""")
    st.put("syria-centre", state="ready", at=P(0, 950))
    st.put("syria-left", state="ready")
    st.put("syria-right", state="ready")
    st.put("iraq-centre", state="ready")
    st.put("iraq-right", state="ready")
    st.put("iraq-left", state="ready")
    st.put("quran-standards", at=P(0, 780), conjectural=True)
    st.note(P(0, 780), "Quran pages raised on lances", "event")

    st.step("mutiny", "Ali recalls al-Ashtar", "The same day",
        """Most of the Quran readers, the qurra, and those reluctant for war insisted on accepting. Two of the qurra, Mis'ar ibn Fadaki and Zayd ibn Hisn, later Kharijite leaders, threatened to kill Ali if he did not answer the Syrians. The ridda tribesmen of Kufa and the newcomers from their clans, the largest bloc in the army, followed al-Ash'ath ibn Qays, who told Ali that his clan would not fight for him if he refused. Facing possible mutiny, Ali called Malik al-Ashtar back, and Ashtar at first refused to stop, perhaps sensing that victory was near. Historians differ on the motives of al-Ash'ath and the qurra.""")
    st.hide("quran-standards")
    st.put("ashtar", at=P(0, 100), move="retreat")
    st.put("ashath", at=P(500, 0))
    st.put("ali", at=P(0, 100))
    st.put("iraq-right", at=P(1000, 150), move="back_water")
    st.put("iraq-left", at=P(-1000, 150), move="back_water")
    st.put("iraq-centre", at=P(0, 150), move="back_water")
    st.note(P(-300, 300), "Majority insist on arbitration", "event")

    st.step("agreement", "The arbitration agreement", "2 August 657",
        """The agreement was written and signed on 15 Safar (2 August 657) by both sides. Abu Musa al-Ash'ari, put forward by al-Ash'ath and the qurra over Ali's objection, would represent Ali, and Amr ibn al-As would represent Mu'awiya. The title commander of the faithful was struck from Ali's name at the demand of Mu'awiya or Amr, and the agreement thus treated the two men as equal contenders for the caliphate. The arbitrators had a year, or until the end of Ramadan, to decide, and war would resume if they failed. Two days later both armies left the field.""")
    st.put("amr", at=P(300, 900))
    st.put("ali", at=P(0, 150))
    st.note(P(0, 600), "Signed 15 Safar 37 AH (2 August)", "event")

    st.step("departure", "Both armies leave", "c. 4 August 657",
        """After the agreement both armies left the battlefield. As Ali returned to Kufa, some of his men seceded in protest and gathered outside the city; Bahramian, citing al-Baladhuri and al-Tabari, puts them at 12,000. Many apparently came round to Ali's position, while the rest left for al-Nahrawan and became the Kharijites. The arbitrators met at Dumat al-Jandal and, in the view of Madelung and others, again at Udhruh in 658 or 659; the common view is that the arbitration failed. Mu'awiya was recognized as caliph in Syria, Amr conquered Egypt in July 658, and Ali was assassinated in January 661.""")
    for u, dx, dy in (("iraq-left", 2000, -2300), ("iraq-centre", 2600, -2500), ("iraq-right", 3200, -2700)):
        st.put(u, at=offset(st.pl(u)["at"], dx, dy), move="march", frame=False)
    for u in ("ali", "ashtar", "ashath"):
        st.put(u, frame=False)
    for u in ("syria-left", "syria-centre", "syria-right", "elite-guard"):
        st.put(u, at=offset(st.pl(u)["at"], -2800, -300), move="march", frame=False)
    st.put("iraq-centre", frame=True)
    st.put("syria-centre", frame=True)
    st.put("muawiya-pavilion", frame=False)
    st.put("amr", frame=False)

    return st.doc(slug="battle-of-siffin", kind="battle", schema=2,
        entity={"name": "Battle of Siffin", "wikidata": "Q735876"},
        title="Battle of Siffin", date_label="26-28 July 657", year=657,
        intro="""The Battle of Siffin was fought in 657 between the forces of Ali ibn Abi Talib, fourth Rashidun caliph, and those of Mu'awiya ibn Abi Sufyan, the governor of Syria. It took place at Siffin, a ruined Byzantine-era village on the right bank of the Euphrates near Raqqa, in present-day Syria. It was part of the First Fitna. The sources are rich but describe disconnected episodes, and Lecker and Wellhausen thought the course of the fighting impossible to reconstruct; the steps below follow the main reported episodes, and all positions are reconstructed. Fighting ended when the Syrians called for arbitration at the moment the Iraqis seemed to be gaining. Ali reluctantly agreed under pressure from most of his army.""",
        outcome="Inconclusive: fighting stopped when the Syrians called for arbitration; the arbitration ended without result in 658.",
        uncertainty="""Siffin lay on the right bank of the Euphrates in the vicinity of Raqqa and has been identified with Tell Abu Hureyra in Raqqa Governorate. The field is drawn on the right bank opposite Raqqa, which is about 160 km east of Aleppo. It is not drawn at Tell Abu Hureyra, an ancient mound near the south bank about 120 km east of Aleppo, further up the river and now submerged beneath Lake Assad. Every unit position is conjectural, as are the Syrian position at the water, the Iraqi approach from the south-east and the route by which the Iraqis reach the water. Lecker and Wellhausen consider the course of the battle impossible to establish. The battle began on Wednesday 26 July and continued to Friday or Saturday morning; it is also dated 26 to 28 July (8 to 10 Safar 37 AH). Strengths are reported as 100,000 to 150,000 (Ali) and 130,000 to 150,000 (Mu'awiya) from Nasr ibn Muzahim; the losses of 25,000 (Ali) and 45,000 (Mu'awiya) are estimates for which no authority is named. Historians disagree on whether Ali opposed or welcomed arbitration, on the motives of al-Ash'ath and the qurra, and on whether the arbitrators met once or twice. Madelung and McHugo read the Syrian call as a sign that Mu'awiya sensed defeat, and Hinds and Poonawala see the arbitration as a planned manoeuvre to break up Ali's coalition.""",
        sources=[{"title": "Battle of Siffin — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Siffin", "kind": "web"}],
        sides=[
            {"id": "iraq", "name": "Ali's army (Rashidun Caliphate)", "color": "#2563eb",
             "polity": {"name": "Rashidun Caliphate", "wikidata": "Q12490507"},
             "commanders": [{"name": "Ali ibn Abi Talib", "wikidata": "Q39619", "role": "Caliph"},
                            {"name": "Malik al-Ashtar", "wikidata": "Q1108678", "role": "Commander"},
                            {"name": "Al-Ash'ath ibn Qays", "wikidata": "Q6418302", "role": "Kinda chief"},
                            {"name": "Ammar ibn Yasir", "wikidata": "Q1110653", "role": "Companion, killed"}],
             "strength": "100,000-150,000 (Nasr ibn Muzahim)", "losses": "c. 25,000 killed (estimate)"},
            {"id": "syria", "name": "Syrian army of Mu'awiya", "color": "#b91c1c",
             "polity": {"name": "Bilad al-Sham", "wikidata": "Q3183526"},
             "commanders": [{"name": "Mu'awiya ibn Abi Sufyan", "wikidata": "Q181154", "role": "Governor of Syria"},
                            {"name": "Amr ibn al-As", "wikidata": "Q314781", "role": "Commander"}],
             "strength": "130,000-150,000 (Nasr ibn Muzahim)", "losses": "c. 45,000 killed (estimate)"}],
        units=[
            {"id": "iraq-left", "side": "iraq", "kind": "infantry", "label": "Iraqi left wing", "strength": "part of 100,000-150,000"},
            {"id": "iraq-centre", "side": "iraq", "kind": "infantry", "label": "Iraqi centre"},
            {"id": "iraq-right", "side": "iraq", "kind": "infantry", "label": "Iraqi right wing"},
            {"id": "ali", "side": "iraq", "kind": "commander", "label": "Ali ibn Abi Talib"},
            {"id": "ashtar", "side": "iraq", "kind": "commander", "label": "Malik al-Ashtar"},
            {"id": "ashath", "side": "iraq", "kind": "commander", "label": "Al-Ash'ath ibn Qays"},
            {"id": "syria-left", "side": "syria", "kind": "infantry", "label": "Syrian left wing"},
            {"id": "syria-centre", "side": "syria", "kind": "infantry", "label": "Syrian centre"},
            {"id": "syria-right", "side": "syria", "kind": "infantry", "label": "Syrian right wing"},
            {"id": "elite-guard", "side": "syria", "kind": "heavy_infantry", "label": "Mu'awiya's elite battalions"},
            {"id": "water-guard", "side": "syria", "kind": "light_infantry", "label": "Guard on the watering place"},
            {"id": "muawiya-pavilion", "side": "syria", "kind": "camp", "label": "Mu'awiya's pavilion"},
            {"id": "amr", "side": "syria", "kind": "commander", "label": "Amr ibn al-As"},
            {"id": "utba", "side": "syria", "kind": "commander", "label": "Utba ibn Abi Sufyan"},
            {"id": "duel", "side": "iraq", "kind": "standard", "label": "Ali's duel with Urwa"},
            {"id": "quran-standards", "side": "syria", "kind": "standard", "label": "Qurans on lances"},
        ],
        terrain=[
            {"id": "euphrates", "kind": "river", "label": "Euphrates", "line": EUPHRATES},
            {"id": "siffin", "kind": "village", "label": "Siffin (site uncertain)", "at": P(1700, 1750), "conjectural": True},
            {"id": "water", "kind": "field", "label": "Watering place", "area": ellipse(P(0, 1550), 800, 120), "conjectural": True},
            {"id": "syrian-camp", "kind": "camp", "label": "Syrian camp", "area": ellipse(P(500, 1300), 450, 120), "conjectural": True},
            {"id": "iraqi-camp", "kind": "camp", "label": "Iraqi camp", "area": ellipse(P(0, -1100), 900, 150), "conjectural": True},
            {"id": "road", "kind": "road", "label": "Road from al-Mada'in", "line": [P(4200, -2200), P(2500, -1400), P(1200, -900)], "conjectural": True},
        ])
