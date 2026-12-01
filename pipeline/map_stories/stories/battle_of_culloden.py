"""Battle of Culloden, 16 April 1746 - map story builder.

Anchors: Leanach hamlet (places, -4.0826,57.4785); Culwhiniac farmland (places, about 370 m
from the Jacobite right); River Nairn (places --geometry river). Orientation per research:
the Jacobites faced north-east over Drumossie Moor, the line running NNW-SSE, left wing
(Perth) by the Culloden Park walls to the NNW, right wing (Murray) by the Culwhiniac walls to
the SSE, with the River Nairn about 1 km beyond their right. The government army faced back
(west-south-west), left wing (Barrell's 4th, Dejean's 37th) nearest Leanach, right wing
toward the Culloden Park walls. Exact line positions, widths, the road and the park wall
are reconstructed from the prose and marked conjectural.

SUPPORT:
muster: Battle of Culloden > Prelude; Battle of Culloden > Night attack at Nairn; Battle of Culloden > Battle
approach: Battle of Culloden > Battle
form-line: Battle of Culloden > Battle
reshuffle: Battle of Culloden > Battle
guns: Battle of Culloden > Battle > Artillery exchange
advance: Battle of Culloden > Battle > Jacobite advance
right-clash: Battle of Culloden > Battle > Jacobite advance; Battle of Culloden > Battle > Engagement of government left wing
left-stalls: Battle of Culloden > Battle > Jacobite advance; Battle of Culloden > Battle > Engagement of government left wing
counter: Battle of Culloden > Battle > Engagement of government left wing; John Huske > 1745 rebellion
collapse: Battle of Culloden > Battle > Jacobite collapse and rout
pursuit: Battle of Culloden > Battle > Jacobite collapse and rout; Battle of Culloden > Battle > Casualties
aftermath: Battle of Culloden > Aftermath; Battle of Culloden > Culloden battlefield today
"""
from math import sin, cos, radians

from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, behind, deploy_line, local_frame

ANCHOR = (-4.0826, 57.47848)  # Leanach
P = local_frame(ANCHOR)
RIVER_NAIRN = [[-4.15722, 57.40907], [-4.1376, 57.41613], [-4.11565, 57.43195], [-4.11148, 57.45078], [-4.09208, 57.46281],
               [-4.08932, 57.46781], [-4.07775, 57.47437], [-4.0428, 57.4846], [-4.01904, 57.49464], [-4.0041, 57.50684]]


def u(b, d):
    return (d * sin(radians(b)), d * cos(radians(b)))


def sh(pt, b, d):
    e, n = u(b, d)
    return (pt[0] + e, pt[1] + n)


JR = (-700, -350)           # Jacobite right end (south)
JL = sh(JR, 335, 1500)      # Jacobite left end (north)
GL = sh(JR, 65, 650)        # government left end (south)
GR = sh(GL, 335, 1400)      # government right end (north)
C = True


def build() -> dict:
    st = Story()

    # ---------------------------------------------------------------- 1
    st.step("muster", "The Jacobites form on Drumossie Moor", "Morning, 16 April 1746",
            """The night march toward Nairn had been called off before it reached the government camp, and the Jacobite army drifted back to Culloden worn out. Many men had scattered to look for food or gone back to Inverness, and several hundred may have missed the battle altogether. The rest formed up in much the order of the day before: Highland regiments in the first line, facing north-east over open common grazing, with the River Nairn about a kilometre off their right. Perth nominally led the left by the Culloden Park walls, Murray the right by the Culwhiniac enclosure, and the Lowland regiments stood behind in the French style.""")
    st.place(deploy_line(P(*JL), P(*JR), [("jac-macdonalds", 3), ("jac-minor", 2), ("jac-centre", 2), ("jac-appin", 1),
                                           ("jac-lochiel", 1.5), ("jac-atholl", 2)], depth=14), conjectural=C)
    st.put("jac-lowland", behind(st.pl("jac-centre"), 200, width=700, depth=14, conjectural=C))
    st.put("jac-reinforce", behind(st.pl("jac-macdonalds"), 160, width=330, depth=14, conjectural=C))
    st.put("jac-irish", behind(st.pl("jac-minor"), 300, width=260, depth=14, conjectural=C))
    st.put("jac-ecossais", behind(st.pl("jac-lochiel"), 400, width=260, depth=14, conjectural=C))
    st.put("jac-guns", at=P(*sh(sh(JL, 155, 700), 65, 40)), facing=65, width=300, depth=8, conjectural=C)
    st.put("jac-gordon", at=P(*sh(JR, 245, 150)), facing=65, width=200, depth=14, conjectural=C)
    st.put("jac-charles", at=P(*sh(sh(JL, 155, 750), 245, 500)), facing=65, conjectural=C)
    st.put("jac-murray", at=P(*sh(JR, 335, 100)), facing=65, conjectural=C)

    # ---------------------------------------------------------------- 2
    final = deploy_line(P(*GL), P(*GR), [("gov-left-foot", 2), ("gov-centre", 4), ("gov-right", 3)], depth=14)
    for _pl in final.values():
        _pl["conjectural"] = True
    final["gov-second"] = behind(final["gov-right"], 160, width=500, depth=14)
    final["gov-sempill"] = behind(final["gov-centre"], 160, width=300, depth=14, strength_n=1078)
    final["gov-20th"] = behind(final["gov-left-foot"], 160, width=100, depth=14)
    far = 2600

    def far_pl(pl):
        pl = dict(pl)
        pl["at"] = list(offset(pl["at"], *u(65, far)))
        return pl

    st.step("approach", "Cumberland's army marches across country", "By 10 am",
            """Cumberland's army left its camp by 5 am and struck across country, leaving the main Inverness road. By ten the Jacobites could see it at about four kilometres; John Daniel, an Englishman serving with Charles's army, recorded that they shouted insults at the government troops without drawing any answer. At three kilometres from the Jacobite position Cumberland gave the order to form line, and the army came on in battle order.""")
    for uid, pl in final.items():
        st.put(uid, far_pl(pl), frame=False, conjectural=C)
    ex = {
        "gov-guns": dict(at=offset(final["gov-centre"]["at"], *u(245, 25)), facing=245, width=300, depth=8),
        "gov-mortars": dict(at=offset(final["gov-centre"]["at"], *u(65, 90)), facing=245, width=120, depth=8),
        "gov-reserve": dict(at=offset(final["gov-right"]["at"], *u(65, 330)), facing=245, width=200, depth=14),
        "gov-dragoons": dict(at=offset(final["gov-right"]["at"], *u(65, 500)), facing=245, width=150, depth=10),
        "gov-cumberland": dict(at=offset(final["gov-centre"]["at"], *u(65, 250)), facing=245),
    }
    for uid, pl in ex.items():
        pl = dict(pl, conjectural=True)
        st.put(uid, far_pl(pl), frame=False)
    st.side_move("g", "march", [P(*sh(GL, 65, 3600)), P(*sh(GL, 65, 2800))], label="Government advance", conjectural=C)

    # ---------------------------------------------------------------- 3
    st.step("form-line", "The government line forms", "After 10 am",
            """Cumberland's army came into line, with a second line behind the first, and within about 500 metres of the enemy he moved his artillery up through the ranks. On the left stood Barrell's 4th Foot and Dejean's 37th Foot, the two regiments that would take the Jacobite right wing's charge. John Huske commanded the second line. As the regiments formed up, it became clear that the government right flank was exposed.""")
    for uid, pl in final.items():
        st.put(uid, pl, move="advance", frame=True)
    for uid, pl in ex.items():
        st.put(uid, pl, move="advance", frame=True)

    # ---------------------------------------------------------------- 4
    st.step("reshuffle", "Both sides adjust their lines", "Before 1:30 pm",
            """Seeing the government right wing exposed, Cumberland brought more units up to it. On the Jacobite side Sullivan sent two battalions of Lord Lewis Gordon's regiment to cover the Culwhiniac walls against a flank attack, and Murray moved his right wing a little forward. The shifts skewed the Jacobite line and opened gaps, so Sullivan brought the Edinburgh Regiment and those of Perth and Glenbucket from the second line into the first. The Jacobite front rank now substantially outnumbered Cumberland's, but the reserve was depleted and the army relied more heavily on its first attack succeeding.""")
    st.put("gov-reserve", at=P(*sh(GR, 335, 120)), move="advance", conjectural=C)
    st.put("gov-right", width=final["gov-right"]["width"])
    st.put("jac-gordon", at=P(*sh(JR, 215, 50)), facing=65, move="advance", conjectural=C)
    st.put("jac-atholl", at=offset(st.pl("jac-atholl")["at"], *u(65, 50)), move="advance", conjectural=C)
    st.put("jac-reinforce", at=offset(st.pl("jac-macdonalds")["at"], *u(335, 330)), move="advance", conjectural=C)

    # ---------------------------------------------------------------- 5
    st.step("guns", "The artillery opens", "About 1:30 pm",
            """Finlayson's Jacobite batteries opened fire at about half past one, perhaps when Lord Bury rode forward to within 100 metres of their line to see what guns they had. The government artillery answered quickly. Later Jacobite memoirs describe half an hour or more under bombardment while Charles put off the advance, but government witnesses give a far shorter exchange: Campbell of Airds timed it at nine minutes and Cumberland's aide Yorke at two or three. An analysis of the likely rounds fired suggests the guns caused only about 20 to 30 Jacobite casualties by then.""")
    st.fire("jac-guns", st.pl("gov-left-foot")["at"], "Jacobite guns", conjectural=C)
    st.fire("gov-guns", st.pl("jac-centre")["at"], "Government guns", conjectural=C)
    st.note(P(*sh(GL, 335, 450)), "Government guns answer", "event")

    # ---------------------------------------------------------------- 6
    st.step("advance", "The Highlanders charge", "Soon after the guns open",
            """Charles ordered an advance, and the order was carried down the line by Colonel Harry Kerr of Graden, starting at Perth's regiment on the far left, with Sir John MacDonald and Brigadier Stapleton repeating it. The government gunners switched to canister, and Coehorn mortars behind the front line added to the fire. On the right the Atholl Brigade, Lochiel's and the Appin Regiment ran at Barrell's and Munro's regiments. In the centre, Lady Mackintosh's and Lovat's regiments swerved to the right, away from the canister or along the firmer road, and five regiments merged into one mass heading for the government left.""")
    # positions of the contact group at the government left
    def contact(lat, gap=22):
        return P(*sh(sh(GL, 335, lat), 245, gap))

    st.put("jac-atholl", at=contact(-10, 260), facing=65, width=110, move="charge")
    st.put("jac-lochiel", at=contact(100, 260), facing=65, width=110, move="charge")
    st.put("jac-appin", at=contact(190, 260), facing=65, width=90, move="charge")
    st.put("jac-centre", at=contact(310, 260), facing=65, width=140, move="charge")
    for uid in ("jac-macdonalds", "jac-minor"):
        st.put(uid, at=offset(st.pl(uid)["at"], *u(65, 250)), move="advance")
    st.put("jac-reinforce", at=offset(st.pl("jac-reinforce")["at"], *u(65, 250)), move="advance")
    st.put("jac-guns", state="ready")
    st.note(P(*sh(GL, 335, 700)), "Canister on the advancing clans", "event")
    st.step("right-clash", "The charge strikes the government left", "During the charge",
            """The Jacobite right was met by a volley at almost point-blank range, yet many of its men still reached the line. Lochiel's regiment led the impact, and it fell on only two government regiments, Barrell's 4th Foot and Dejean's 37th. Barrell's lost 17 killed and 108 wounded out of 373 officers and men, and briefly lost one of its two colours; Dejean's lost 14 killed and 68 wounded. The Jacobite regiments suffered too: the three largest lost their commanding officers at the front of the advance, and Lochiel had his ankles broken by canister within a few yards of the government line.""")
    st.put("jac-atholl", at=contact(-10), state="engaged", move="charge")
    st.put("jac-lochiel", at=contact(100), state="engaged", move="charge")
    st.put("jac-appin", at=contact(190), state="engaged", move="charge")
    st.put("jac-centre", at=contact(310), state="engaged", move="charge")
    st.put("gov-left-foot", state="engaged")
    st.note(P(*sh(GL, 335, 150)), "Hand-to-hand fighting at the 4th and 37th", "clash")

    st.step("left-stalls", "The Jacobite left stalls in the bog", "During the charge",
            """On the Jacobite left the advance was much slower: the ground was boggy and the men had several hundred yards further to go. The three MacDonald regiments stalled and resorted to ineffective long-range musket fire; Clanranald was wounded and Keppoch killed. The smaller units on their right, Maclachlan's Regiment and the battalions of Chisholm and Monaltrie, walked into artillery fire and fell back after heavy losses. Cumberland ordered two troops of Cobham's 10th Dragoons to ride the stalled left down, but the soft ground slowed them, and they turned on the Irish Picquets that Sullivan and Lord John Drummond had brought up to steady the flank.""")
    st.put("jac-macdonalds", at=offset(st.pl("jac-macdonalds")["at"], *u(65, 80)), move="advance", state="wavering")
    st.put("jac-minor", at=offset(st.pl("jac-minor")["at"], *u(245, 120)), move="retreat", state="wavering")
    st.put("jac-irish", at=offset(st.pl("jac-macdonalds")["at"], *u(335, 330)), facing=65, width=220, move="advance")
    st.put("gov-dragoons", at=offset(st.pl("jac-irish")["at"], *u(65, 120)), facing=245, width=150, move="attack", state="engaged")
    st.put("jac-irish", state="engaged")
    st.note(P(*sh(JL, 155, 420)), "Boggy ground slows the left", "event", conjectural=C)

    st.step("counter", "Huske closes the trap", "Soon after the impact",
            """John Huske, commanding the government second line, quickly organised a counter-attack. He sent forward Lord Sempill's Fourth Brigade, 1,078 men of the 25th, 59th and 8th Regiments of Foot, and told the 20th Foot to take a place between the 25th and the 37th. The Jacobite right, already fighting the 4th and 37th, was now surrounded on three sides by five battalions and exposed to volleys at close range from all three; unable to respond, the Highlanders broke and fled.""")
    st.put("gov-sempill", at=contact(580, 70), facing=155, width=150, depth=30, move="advance", state="engaged", conjectural=C)
    st.put("gov-20th", at=contact(435, 24), facing=245, width=100, move="advance", state="engaged", conjectural=C)
    for uid in ("jac-atholl", "jac-lochiel", "jac-appin", "jac-centre"):
        st.put(uid, state="wavering")

    st.step("collapse", "The first line collapses", "As the line breaks",
            """Murray brought up the Royal Ecossais and Kilmarnock's Footguards to shore up his left wing, but the first line had already collapsed. The Royal Ecossais pulled back, sheltering behind the Culwhiniac enclosure walls from the artillery, while Stapleton's Irish covered the Highlanders' retreat. This French stand gave Charles and the senior officers time to get away. Charles seems to have been rallying Perth's and Glenbucket's regiments when Sullivan told Captain Shea, the commander of his bodyguard, to take the Prince away; Charles reportedly called for a last charge, but Shea led him off the field.""")
    for uid in ("jac-atholl", "jac-lochiel", "jac-appin", "jac-centre"):
        st.put(uid, at=offset(st.pl(uid)["at"], *u(155, 500)), move="rout", state="routed")
    st.put("gov-left-foot", state="ready")
    st.put("gov-20th", state="ready")
    st.put("gov-sempill", state="ready")
    st.put("jac-ecossais", at=P(-1000, -520), facing=65, width=200, move="retreat", state="ready", conjectural=C)
    st.put("jac-reinforce", state="wavering")
    st.put("jac-charles", at=offset(st.pl("jac-charles")["at"], *u(245, 700)), move="retreat", conjectural=C)

    st.step("pursuit", "Rout and pursuit", "Afternoon",
            """From that point the beaten army broke into groups. The Lowland regiments went south, toward Ruthven Barracks, and the remains of the right wing also drew off southward. The MacDonalds and the other Highland units of the left were cut off by government cavalry and had to flee down the road to Inverness, where they were a clear target for government dragoons. Major-General Humphrey Bland led the pursuit, which gave quarter to none except about fifty French officers and soldiers.""")
    st.put("jac-lowland", at=offset(st.pl("jac-lowland")["at"], *u(155, 1100)), move="retreat", state="routed")
    st.put("jac-ecossais", at=P(-1250, -700), move="retreat")
    st.put("jac-macdonalds", at=P(-2250, 166), via=[P(-1450, 215)], move="rout", state="routed")
    st.put("jac-minor", at=P(-1950, 180), via=[P(-1350, 210)], move="rout", state="routed")
    st.put("jac-reinforce", at=offset(st.pl("jac-reinforce")["at"], *u(275, 1000)), move="rout", state="routed")
    st.put("jac-irish", at=offset(st.pl("jac-irish")["at"], *u(275, 600)), move="retreat", state="ready")
    st.put("gov-dragoons", at=offset(st.pl("jac-macdonalds")["at"], *u(75, 150)), facing=275, move="pursuit", state="ready")
    st.put("jac-charles", at=offset(st.pl("jac-charles")["at"], *u(245, 1200)), move="retreat", conjectural=C)
    st.put("gov-centre", at=offset(st.pl("gov-centre")["at"], *u(245, 250)), move="advance")
    st.put("gov-right", at=offset(st.pl("gov-right")["at"], *u(245, 250)), move="advance")
    st.put("gov-guns", at=offset(st.pl("gov-guns")["at"], *u(245, 100)), move="advance")
    st.note(P(-2300, 150), "Road to Inverness", "label", conjectural=C)

    st.step("aftermath", "The field and the campaign's end", "16 April and after",
            """Cumberland reported 50 dead and 259 wounded on the government side, among them Lord Robert Kerr killed and Sir Robert Rich, commanding the 4th Foot, badly wounded. Jacobite losses were between 1,500 and 2,000 killed or wounded, many of them in the pursuit; senior officer casualties included Keppoch, Strathallan and Walter Stapleton, who died of wounds shortly afterwards. About 1,500 men gathered at Ruthven Barracks and were told by Charles to disperse until he returned with French help; by 18 April most of the army had disbanded, and the French units surrendered at Inverness on 19 April. Charles reached Arisaig by 20 April and escaped to France in September. Leanach cottage probably served as the government field hospital.""")
    st.note(P(0, 0), "Leanach: probable field hospital", "label")
    for uid in ("jac-lowland", "jac-reinforce", "jac-minor", "jac-macdonalds"):
        st.put(uid, state="routed")

    return st.doc(
        slug="battle-of-culloden", kind="battle", entity={"name": "Battle of Culloden", "wikidata": "Q651919"},
        title="Battle of Culloden", date_label="16 April 1746 (Old Style)", year=1746,
        intro="""The Battle of Culloden ended the Jacobite rising of 1745. It was fought on Drumossie Moor, near Inverness in the Scottish Highlands, between the Jacobite army of Charles Edward Stuart and a government army under the Duke of Cumberland. The Jacobites had retreated from Derby, and with their supplies running low they chose to stand on open ground east of Inverness rather than abandon the town. A night march to surprise the government camp at Nairn failed, and the exhausted army had to fight soon after it returned. In under an hour the Highland charge broke on the government left, and the rest of the line fell apart. It was the last pitched battle fought on British soil.""",
        outcome="Government victory; the Jacobite army broke and dispersed, and Charles Edward Stuart fled, ending the rising.",
        uncertainty="""Every position on this field is reconstructed from the prose accounts: the exact line, the order of the regiments, their widths and the positions of the road, the Culloden Park walls and the Culwhiniac walls are approximate, and apart from Barrell's, Dejean's and the units of the counter-attack the government regiments are grouped rather than placed one by one. The date is 16 April in the Julian calendar then used in Britain, which is 27 April in the Gregorian calendar. Some later Jacobite memoirs say the army stood under bombardment for half an hour or more, while government witnesses give two to nine minutes; the shorter reckoning is followed. The timings do not agree: the Jacobite guns are said to have opened at 1:30 pm, yet Charles's order to advance is also placed shortly after 1 pm. Strengths are given as ranges (government 6,900 to 7,200; Jacobite 5,000 to 6,000). How many Jacobites missed the battle is uncertain: several hundred may have missed it after the night march, while at least a third of the army is also said to have missed or slept through it. Charles's order to the men at Ruthven to disperse is dated 20 April in one account, while most of the army is said to have disbanded by 18 April. The positions of the Irish Picquets, of the Royal Ecossais and Kilmarnock's, and of the dragoons are inferred.""",
        sources=[{"title": "Battle of Culloden - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Culloden", "kind": "web"},
                 {"title": "John Huske - Wikipedia", "url": "https://en.wikipedia.org/wiki/John_Huske", "kind": "web"},
                 {"title": "George Murray (general) - Wikipedia", "url": "https://en.wikipedia.org/wiki/George_Murray_(general)", "kind": "web"}],
        sides=[
            {"id": "g", "name": "British government", "color": "#b91c1c", "polity": {"name": "Kingdom of Great Britain", "wikidata": "Q161885"},
             "commanders": [{"name": "Prince William, Duke of Cumberland", "wikidata": "Q378088", "role": "commander"},
                            {"name": "John Huske", "wikidata": "Q6240507", "role": "commanded the second line"}],
             "strength": "6,900 to 7,200", "losses": "c. 50 killed, 259 wounded"},
            {"id": "j", "name": "Jacobites", "color": "#1d4ed8", "polity": {"name": "Jacobitism", "wikidata": "Q212983"},
             "commanders": [{"name": "Charles Edward Stuart", "wikidata": "Q312581", "role": "leader of the rising"},
                            {"name": "Lord George Murray", "wikidata": "Q348025", "role": "commanded the right wing"},
                            {"name": "John O'Sullivan", "wikidata": "Q7527974", "role": "adjutant-general"},
                            {"name": "Donald Cameron of Lochiel", "wikidata": "Q5294139", "role": "colonel of Lochiel's regiment"}],
             "strength": "5,000 to 6,000", "losses": "1,500 to 2,000 killed and wounded; 376 captured"},
        ],
        units=[
            {"id": "jac-macdonalds", "side": "j", "kind": "infantry", "label": "Keppoch, Clanranald, Glengarry"},
            {"id": "jac-minor", "side": "j", "kind": "infantry", "label": "Maclachlan, Chisholm, Monaltrie"},
            {"id": "jac-centre", "side": "j", "kind": "infantry", "label": "Lady Mackintosh's and Lovat's"},
            {"id": "jac-appin", "side": "j", "kind": "infantry", "label": "Appin Regiment"},
            {"id": "jac-lochiel", "side": "j", "kind": "infantry", "label": "Lochiel's Regiment"},
            {"id": "jac-atholl", "side": "j", "kind": "infantry", "label": "Atholl Brigade"},
            {"id": "jac-lowland", "side": "j", "kind": "infantry", "label": "Lowland regiments (second line)"},
            {"id": "jac-reinforce", "side": "j", "kind": "infantry", "label": "Edinburgh, Perth's, Glenbucket"},
            {"id": "jac-irish", "side": "j", "kind": "infantry", "label": "Irish Picquets"},
            {"id": "jac-ecossais", "side": "j", "kind": "infantry", "label": "Royal Ecossais, Kilmarnock's"},
            {"id": "jac-guns", "side": "j", "kind": "artillery", "label": "Finlayson's batteries"},
            {"id": "jac-gordon", "side": "j", "kind": "infantry", "label": "Lord Lewis Gordon's (2 bns)"},
            {"id": "jac-charles", "side": "j", "kind": "commander", "label": "Charles Edward Stuart"},
            {"id": "jac-murray", "side": "j", "kind": "commander", "label": "Lord George Murray"},
            {"id": "gov-left-foot", "side": "g", "kind": "infantry", "label": "Barrell's 4th, Dejean's 37th"},
            {"id": "gov-centre", "side": "g", "kind": "infantry", "label": "Government centre"},
            {"id": "gov-right", "side": "g", "kind": "infantry", "label": "Government right"},
            {"id": "gov-second", "side": "g", "kind": "infantry", "label": "Second line, right"},
            {"id": "gov-sempill", "side": "g", "kind": "infantry", "label": "Sempill's Fourth Brigade", "strength": "1,078"},
            {"id": "gov-20th", "side": "g", "kind": "infantry", "label": "20th Foot"},
            {"id": "gov-reserve", "side": "g", "kind": "infantry", "label": "Units moved to the right"},
            {"id": "gov-guns", "side": "g", "kind": "artillery", "label": "Government artillery"},
            {"id": "gov-mortars", "side": "g", "kind": "artillery", "label": "Coehorn mortars"},
            {"id": "gov-dragoons", "side": "g", "kind": "cavalry", "label": "Cobham's 10th Dragoons (2 troops)"},
            {"id": "gov-cumberland", "side": "g", "kind": "commander", "label": "Duke of Cumberland"},
        ],
        terrain=[
            {"id": "nairn", "kind": "river", "label": "River Nairn", "line": RIVER_NAIRN},
            {"id": "leanach", "kind": "village", "label": "Leanach", "at": list(ANCHOR)},
            {"id": "culwhiniac", "kind": "farm", "label": "Culwhiniac", "at": [-4.10047, 57.47466]},
            {"id": "culwhiniac-walls", "kind": "wall", "label": "Culwhiniac enclosure walls", "conjectural": True,
             "line": [list(P(-1130, -520)), list(P(-1020, -420)), list(P(-680, -420))]},
            {"id": "park-walls", "kind": "wall", "label": "Culloden Park walls", "conjectural": True,
             "line": [list(P(*sh(JL, 335, 60))), list(P(*sh(JL, 245, 60))), list(P(*sh(sh(JL, 245, 60), 335, 250)))]},
            {"id": "moor", "kind": "field", "label": "Drumossie Moor", "conjectural": True,
             "area": [list(p) for p in ellipse(P(-300, 300), 1500, 900, rotate=20)]},
            {"id": "bog", "kind": "marsh", "label": "Boggy ground", "conjectural": True,
             "area": [list(p) for p in ellipse(P(*sh(JL, 155, 450)), 280, 170, rotate=335)]},
            {"id": "road", "kind": "road", "label": "Road to Inverness", "conjectural": True,
             "line": [list(P(1000, 700)), list(P(-300, 450)), list(P(-1500, 200)), list(P(-2600, 150))]},
        ],
    )
