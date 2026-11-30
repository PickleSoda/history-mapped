"""Battle of Ain Jalut, 3 September 1260 - map story builder.

Anchors: the spring of Ain Jalut (Ein Harod spring, OSM natural=spring) is the origin; Gidona village, Jezreel
village, Givat HaMoreh peak and the Nahal Harod stream line come from `places`. Mount Gilboa rises SE of the spring.
Orientation: the Mongols camped first at the spring and faced west, toward the Mamluk approach up the Jezreel
valley; the Mamluk main body is drawn in the Gilboa foothills to the south/south-east (positions conjectural: the
sources say only "the highlands"). The Mongols fled toward Beisan (Beit She'an), about 15 km away, and came back.
Source: Wikipedia, Battle of Ain Jalut (Prelude, Battlefield, Battle, Aftermath).
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (35.3559, 32.54959)
P = local_frame(ANCHOR)
NAHAL_HAROD = [[35.3379, 32.56658], [35.3509, 32.55965], [35.36877, 32.55503], [35.37525, 32.55023], [35.38314, 32.54717],
               [35.39372, 32.54581], [35.39872, 32.54373], [35.40486, 32.54285], [35.42256, 32.53221], [35.43129, 32.52999],
               [35.44214, 32.53], [35.45398, 32.5223], [35.46018, 32.51354]]
GIDONA = (35.35925, 32.54875)
JEZREEL = (35.32134, 32.56235)
MOREH = (35.34894, 32.61768)
GILBOA = ellipse(P(2600, -2600), 4200, 1500, rotate=45)
MOREH_HILL = ellipse(MOREH, 1500, 1200)


def build() -> dict:
    st = Story()

    st.step("mongol-camp", "The Mongols hold the spring", "Early September 1260", """
        Hulegu has taken most of his army back east, and Kitbuqa is left in Syria with a single tumen, Georgian and
        Armenian vassals, and the levies of two Ayyubid princes. Learning that the Mamluks are marching north, he gathers
        his scattered men and takes up a position at the spring of Ain Jalut, where Mount Gilboa shelters his flank, the
        stream gives water for the horses and the valley gives pasture. His camp is already pitched when the Mamluk vanguard arrives.""")
    st.put("mongol-left", at=P(-250, -750), facing=270, width=700, depth=50, shape="block")
    st.put("mongol-centre", at=P(-250, 0), facing=270, width=700, depth=50, shape="block")
    st.put("mongol-right", at=P(-250, 750), facing=270, width=700, depth=50, shape="block", conjectural=True)
    st.put("mongol-camp", at=P(700, 150), conjectural=True)
    st.put("kitbuqa", at=P(300, 0), conjectural=True)
    st.pin("kitbuqa", "mongol-centre")
    st.put("mamluk-army", at=P(-9000, 600), frame=False)

    st.step("mamluk-march", "Qutuz marches north", "July - September 1260", """
        Qutuz leaves Cairo on 26 July and pushes Baybars ahead with the vanguard. Baybars takes Gaza, a Mongol outpost, and
        the sultan follows. The Frankish rulers of Acre, who prefer the Muslims to the Mongols, stay neutral but let the Egyptians pass
        and supply them on the plain of Acre. With his rear secure, Qutuz turns inland toward the Jezreel valley.""")
    st.put("mamluk-army", at=P(-6000, 500), frame=False, move="march")
    st.put("baybars-vanguard", at=P(-3800, 200), facing=90, width=400, depth=40, shape="block")
    st.note(P(-3000, 1450), "Jezreel", "label")

    st.step("baybars-height", "Baybars sees the camp", "Early morning, 3 September", """
        Baybars, leading the vanguard, reaches a nearby height and finds the Mongol camp already in place. The Mamluks
        know the terrain: Baybars is said to have spent much time in the region as a fugitive and to have laid out the
        plan of the battle. The sultan keeps the bulk of his army out of sight in the highlands and leaves only a small
        force to bait the Mongols.""")
    st.put("baybars-vanguard", at=P(-3000, 1250), move="advance", conjectural=True)
    st.put("mamluk-army", at=P(-3500, -900), move="march")

    st.step("hidden-force", "The main army hides in the hills", "Early morning", """
        Qutuz hides the greater part of his force in the highlands, concealed among the trees. Where its left, centre and
        right stood is not recorded. The sultan himself waits some distance away with his own guard.""")
    st.hide("mamluk-army")
    st.put("mamluk-left", at=P(-100, -1900), facing=0, width=600, depth=50, shape="block", conjectural=True)
    st.put("mamluk-centre", at=P(800, -2300), facing=0, width=600, depth=50, shape="block", conjectural=True)
    st.put("mamluk-right", at=P(1900, -1900), facing=0, width=600, depth=50, shape="block", conjectural=True)
    st.put("qutuz-guard", at=P(-300, -3200), facing=0, width=300, depth=40, shape="block", conjectural=True)
    st.put("qutuz", at=P(-300, -3350), conjectural=True)
    st.pin("qutuz", "qutuz-guard")

    st.step("first-clash", "Mongols advance on the vanguard", "Morning", """
        The Mongols are the first to advance. With them are troops from the Kingdom of Georgia and about 500 from the
        Armenian Kingdom of Cilicia, both vassals of the Mongols. They meet Baybars' small force in the valley, and the
        two sides begin a fight that will last many hours.""")
    st.put("mongol-centre", at=P(-1050, 0), move="advance", state="engaged")
    st.put("mongol-left", at=P(-1050, -700), move="advance", state="engaged")
    st.put("mongol-right", at=P(-1050, 700), move="advance", state="engaged")
    st.put("baybars-vanguard", at=P(-1700, 100), state="engaged", move="advance")
    st.note(P(-1400, 350), "Vanguard met by Mongol charge", "clash")

    st.step("hit-and-run", "Hours of hit and run", "Late morning to midday", """
        For many hours Baybars strikes, falls back, and strikes again, provoking the Mongols while keeping most of his
        own troops intact. Kitbuqa grows ever more provoked by the constant flight of Baybars and his men.""")
    st.put("baybars-vanguard", at=P(-300, -700), move="retreat", via=[P(-1350, -1000)], state="engaged")
    st.put("mongol-centre", at=P(-700, -100), facing=146, move="advance")
    st.put("mongol-left", at=P(-1100, -450), facing=107)
    st.put("mongol-right", at=P(-300, 300), facing=180, move="advance")

    st.step("feigned-retreat", "The feigned flight", "Afternoon", """
        When the Mongols make another heavy assault, Baybars and his men feign a final retreat into the highlands. Kitbuqa,
        already provoked by their constant flight, does not suspect a trick and marches forward with all his troops on
        the trail of the fleeing Mamluks, up toward the wooded hills.""")
    st.put("baybars-vanguard", at=P(500, -1500), move="retreat", state="ready")
    st.put("mongol-centre", at=P(100, -1000), facing=160, move="pursuit")
    st.put("mongol-left", at=P(-500, -1500), facing=160, move="pursuit")
    st.put("mongol-right", at=P(500, -300), facing=160, move="pursuit")

    st.step("ambush", "The trap springs", "Afternoon", """
        As the Mongols reach the highlands the hidden Mamluk troops come out of hiding, shoot arrows into the pursuers
        and charge them with their cavalry. The Mongols find themselves surrounded on all sides. Timothy May hypothesizes
        that a key moment of the battle was the defection of the Mongols' Syrian allies.""")
    st.put("mamluk-left", at=P(-700, -1500), facing=45, move="charge", state="engaged", conjectural=True)
    st.put("mamluk-centre", at=P(700, -1800), facing=0, move="charge", state="engaged")
    st.put("mamluk-right", at=P(1900, -1300), facing=315, move="charge", state="engaged")
    st.put("mongol-centre", state="engaged")
    st.put("mongol-left", state="engaged")
    st.put("mongol-right", state="engaged")
    st.put("baybars-vanguard", at=P(-100, -1800), facing=45, state="engaged", move="attack")
    st.put("ayyubid-allies", at=P(1400, -600), facing=270, width=250, depth=40, shape="block", state="wavering", conjectural=True)
    st.note(P(1400, -250), "Allied levies waver (May's view)", "event", conjectural=True)

    st.step("mongol-breakout", "The Mongols fight to break out", "Afternoon", """
        The Mongols fight fiercely to break out of the ring. Desperate for an escape route, they come close to destroying
        the Mamluk left wing. Qutuz has been watching from some distance away with his own guard.""")
    st.put("mongol-left", at=P(-850, -1550), facing=225, move="attack", state="engaged")
    st.put("mamluk-left", at=P(-1100, -1800), facing=45, state="wavering", move="retreat", conjectural=True)

    st.step("qutuz-charge", "Qutuz throws away his helmet", "Afternoon", """
        Seeing his left wing almost destroyed, Qutuz throws away his helmet so that his men can recognise him. He is said
        to have cried out to God three times for victory over the Mongols, and then he rushes into the fight shouting
        wa islamah ("Oh my Islam") and urging his army to hold firm. His guard follows him toward the weakened side.""")
    st.put("qutuz-guard", at=P(-600, -2000), facing=330, move="charge", state="engaged", conjectural=True)
    st.put("mamluk-left", state="engaged", conjectural=True)
    st.note(P(-800, -2400), "Qutuz: \"O Islam!\"", "event")

    st.step("mongol-retreat", "Mongols driven toward Beisan", "Late afternoon", """
        Under the renewed attack led by Qutuz and his guard, the Mongols are pushed back and flee toward Beisan, about
        15 km from the spring, and Qutuz's forces quickly follow them.""")
    st.put("mongol-centre", at=P(4300, -200), facing=90, state="wavering", move="retreat")
    st.put("mongol-left", at=P(3600, -600), facing=90, state="wavering", move="retreat")
    st.put("mongol-right", at=P(4500, 700), facing=90, state="wavering", move="retreat")
    st.put("mamluk-centre", at=P(2200, -1350), facing=70, move="pursuit")
    st.put("mamluk-right", at=P(2900, -1300), facing=70, move="pursuit")
    st.put("mamluk-left", at=P(1200, -1500), facing=70, move="pursuit")
    st.put("baybars-vanguard", at=P(1700, -1150), facing=70, move="pursuit")
    st.put("qutuz-guard", at=P(700, -1700), facing=70, move="pursuit")
    st.hide("ayyubid-allies")
    st.hide("mongol-camp")
    st.note(P(5400, -900), "To Beisan, 15 km from the spring", "label")

    st.step("kitbuqa-falls", "The counterattack fails; Kitbuqa dies", "Evening", """
        The Mongols manage to rally, return to the battlefield and counterattack, at first with success. But the battle
        swings to the Mamluks, who now have the advantage of ground and morale, and some of the Mongols are forced to
        retreat. Kitbuqa dies, with almost all of the Mongol army that had remained in the region. The Mamluks take
        Damascus five days later and Aleppo within a month. On the road back to Cairo, Qutuz is murdered by emirs in a
        plot led by Baybars, who becomes sultan.""")
    st.put("mongol-centre", at=P(3300, -500), facing=250, state="destroyed", move="attack")
    st.put("mongol-left", at=P(2900, -900), facing=250, state="destroyed", move="attack")
    st.put("mongol-right", at=P(5300, 900), state="routed", move="rout", conjectural=True)
    st.put("kitbuqa", state="killed")
    st.put("mamluk-centre", at=P(2500, -1200), facing=50, move="attack", state="engaged")
    st.put("mamluk-right", at=P(3300, -1250), facing=330, move="attack", state="engaged")
    st.put("mamluk-left", at=P(1900, -1000), facing=80, move="attack", state="engaged")
    st.put("baybars-vanguard", at=P(2200, -600), facing=90, move="attack", state="engaged")
    st.put("qutuz-guard", at=P(1300, -1400), facing=70, move="advance")
    st.note(P(3100, -150), "Mongol counterattack", "clash")

    return st.doc(
        slug="battle-of-ain-jalut", kind="battle", entity={"name": "Battle of Ain Jalut", "wikidata": "Q244356"},
        title="Battle of Ain Jalut", date_label="3 September 1260", year=1260,
        intro="""In September 1260 a Mamluk army from Egypt met a Mongol force left in Syria at the spring of Ain Jalut, at
        the foot of Mount Gilboa in the Jezreel valley. Hulegu had taken most of his army away after sacking Baghdad and
        taking Aleppo and Damascus, leaving Kitbuqa with about one tumen and Georgian, Armenian and Ayyubid vassals. Sultan Qutuz of Egypt
        killed Hulegu's envoys, marched north and secured the neutrality of the Franks of Acre. The Mongols took the
        ground first. Qutuz hid most of his men in the foothills and sent Baybars with a small force to draw the enemy in.
        After hours of skirmishing, a feigned retreat brought the Mongols into the hills, where they were surrounded and
        broken. Kitbuqa died, and Syria passed to the Mamluks.""",
        outcome="Mamluk victory: Kitbuqa was killed, the Mongols left Syria, and Damascus and Aleppo fell to the Mamluks.",
        uncertainty="""Where the hidden Mamluk wings, centre and guard stood is not recorded, nor the Mongol order of battle,
        the places of the vassal and Ayyubid contingents, or the exact paths of the feigned retreat and the breakout. No
        hours are recorded either: the fighting is said only to have lasted many hours. Army sizes are uncertain.
        Estimates of the Mongol side run from about 10,000 to 20,000, while the contemporary Mamluk chronicler al-Yunini
        claims 100,000, probably an exaggeration. The Mamluk army is given as 15,000 to 20,000 or as 20,000, and other
        estimates range from 24,000 to 120,000; none of these figures is tied to a named historian. Timothy May's view
        that the Syrian allies defected is a hypothesis. The end is told two ways: in one account the Mongols rallied
        after their flight toward Beisan and counterattacked, in another the Mamluks made the final counterattack. Kitbuqa
        either fell with his army or, in another account, was captured, brought bound before the sultan, defied him and
        was executed by the Mamluk veteran Jamal al-Din Akoush al-Shamsy.""",
        sources=[{"title": "Battle of Ain Jalut - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Ain_Jalut", "kind": "web"}],
        sides=[
            {"id": "mamluk", "name": "Mamluk Sultanate", "color": "#15803d",
             "polity": {"name": "Mamluk Sultanate of Egypt", "wikidata": "Q282428"},
             "commanders": [{"name": "Qutuz", "wikidata": "Q336471", "role": "Sultan"},
                            {"name": "Baibars", "wikidata": "Q192960", "role": "Vanguard commander"}],
             "strength": "15,000-20,000", "losses": "Unknown"},
            {"id": "mongol", "name": "Mongols and vassals", "color": "#b91c1c",
             "polity": {"name": "Ilkhanate", "wikidata": "Q178084"},
             "commanders": [{"name": "Kitbuqa", "wikidata": "Q602993", "role": "Mongol general"}],
             "strength": "10,000-20,000", "losses": "Heavy"},
        ],
        units=[
            {"id": "mamluk-army", "side": "mamluk", "kind": "army", "label": "Mamluk army on the march"},
            {"id": "baybars-vanguard", "side": "mamluk", "kind": "light_cavalry", "label": "Baybars' vanguard"},
            {"id": "mamluk-left", "side": "mamluk", "kind": "cavalry", "label": "Mamluk left"},
            {"id": "mamluk-centre", "side": "mamluk", "kind": "cavalry", "label": "Mamluk centre"},
            {"id": "mamluk-right", "side": "mamluk", "kind": "cavalry", "label": "Mamluk right"},
            {"id": "qutuz-guard", "side": "mamluk", "kind": "heavy_cavalry", "label": "Qutuz's guard"},
            {"id": "qutuz", "side": "mamluk", "kind": "commander", "label": "Qutuz"},
            {"id": "mongol-left", "side": "mongol", "kind": "horse_archers", "label": "Mongol left"},
            {"id": "mongol-centre", "side": "mongol", "kind": "horse_archers", "label": "Mongol centre"},
            {"id": "mongol-right", "side": "mongol", "kind": "cavalry", "label": "Georgians and Armenians"},
            {"id": "ayyubid-allies", "side": "mongol", "kind": "cavalry", "label": "Syrian Ayyubid levies"},
            {"id": "kitbuqa", "side": "mongol", "kind": "commander", "label": "Kitbuqa"},
            {"id": "mongol-camp", "side": "mongol", "kind": "camp", "label": "Mongol camp"},
        ],
        terrain=[
            {"id": "ain-jalut", "kind": "site", "label": "Ain Jalut spring", "at": list(ANCHOR)},
            {"id": "gidona", "kind": "village", "label": "Gidona", "at": list(GIDONA)},
            {"id": "jezreel", "kind": "village", "label": "Jezreel", "at": list(JEZREEL)},
            {"id": "harod", "kind": "stream", "label": "Wadi Jalut (Nahal Harod)", "line": NAHAL_HAROD},
            {"id": "gilboa", "kind": "hill", "label": "Mount Gilboa", "area": GILBOA},
            {"id": "moreh", "kind": "hill", "label": "Hill of Moreh", "area": MOREH_HILL},
        ],
    )
