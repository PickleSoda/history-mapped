"""Siege of Baghdad, 29 Jan - 10 Feb 1258 - map story builder.

Anchor (44.392, 33.335) sits on the OSM Tigris line between the Shuhada and Ahrar bridges, so the conjectural wall ring is split
by the river: east bank (Rusafa) east of it, west bank (Karkh side) west of it. Karkh 44.3659,33.3164; Adhamiyah 44.3652,33.37.
Orientation (Wikipedia, Baghdad campaign): Hulegu's main force invested the EASTERN side and camped near the SE Ajami tower (breach
1 Feb); Baiju came down the west bank from Mosul via the Nahr Isa and Dujayl canals (NW); Kitbuqa crossed the Tigris to the south and
neared Karkh; pontoon bridges closed the river N and S. Tigris is drawn by the base map. Walls, palisade, canals, camps and all unit
positions are reconstructed (conjectural): sources give no coordinates.
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, ent, local_frame

ANCHOR = (44.392, 33.335)
P = local_frame(ANCHOR)


def ring(cx, cy, rx, ry, rot=0.0, n=28):
    return [P(0, 0) and p for p in [offset(ANCHOR, *e) for e in _loc(cx, cy, rx, ry, n)]]


def _loc(cx, cy, rx, ry, n):
    import math
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]


def line(*pts):
    return [list(P(x, y)) for x, y in pts]


def build() -> dict:
    st = Story()
    st.step("approach", "The Mongol columns converge on the capital", "Dec 1257 - mid Jan 1258",
        """Hulegu led the main army and sacked Kermanshah on 6 December 1257, with Kitbuqa on his left wing in Khuzistan. After a council of
        war in mid-December his commanders dispersed. Baiju, who had brought Seljuk, Georgian and Armenian vassals to the army that summer,
        returned to the vanguard at Irbil, crossed the Tigris at Mosul with the help of its emir Badr al-Din Lu'lu', who also gave him
        supplies, and headed south towards Baghdad. Invading Mesopotamia from all sides, the Mongol army closed on the city.""")
    st.put("hulegu-main", at=P(7500, 3000), facing=250, width=1200, depth=70, state="ready")
    st.put("hulegu-aux", at=P(7800, 4800), facing=250, width=800, depth=60, state="ready")
    st.put("baiju", at=P(-6500, 7600), facing=150, width=1000, depth=60, state="ready")
    st.put("kitbuqa", at=P(-5500, -7500), facing=30, width=900, depth=60, state="ready")
    st.put("garrison-e", at=P(1900, 0), facing=90, width=2600, depth=40, state="ready")
    st.put("garrison-w", at=P(-1900, 0), facing=270, width=2600, depth=40, state="ready")
    st.put("dawatdar", at=P(-1500, 400), facing=300, width=500, depth=40, state="ready")
    st.put("caliph", at=P(200, 300), facing=90, state="ready")
    st.put("hulegu", at=P(7300, 2900), facing=250, state="ready")
    st.pin("hulegu", "hulegu-main")

    st.step("flood", "The Dujayl dykes are broken", "16-17 Jan 1258",
        """On 16 January the caliph's dawatdar sallied out with some 20,000 foot and drove back Sughunchaq, Baiju's deputy, whose advance party
        stood about 40 km from the city. The Abbasid army pursued and camped, celebrating. That night Baiju's men broke the dykes of the Dujayl
        canal and the water poured into the camp. Many drowned, and in the morning the Mongols fell on the survivors. Only a few, among them
        the dawatdar, got back inside Baghdad.""")
    st.put("baiju", at=P(-6000, 6200), facing=150, move="advance", state="engaged", conjectural=True)
    st.put("dawatdar", at=P(-5400, 5000), facing=320, move="attack", state="routed", width=900, depth=60, conjectural=True)
    st.note(P(-6300, 5600), "Dykes broken, camp flooded", "event", conjectural=True)

    st.step("investment", "The city is walled in", "22-28 Jan 1258",
        """Kitbuqa crossed to the south and neared the Karkh suburbs, while Hulegu reached the eastern suburbs on 22 January and was welcomed by
        local Shi'ites. The Mongols then raised a palisade around the whole city and dug a moat inside it, finishing the work in about a day.
        Pontoon bridges were thrown across the Tigris above and below the town to stop any escape by water. Mounds were built for the stone
        throwers, and ammunition gathered: first palm trees and building stones from the suburbs, then rocks from the Jebel Hamrin, three
        days' haul away.""")
    st.put("hulegu-main", at=P(3600, -600), facing=270, move="advance", width=1500, depth=80)
    st.put("hulegu-aux", at=P(3600, 1800), facing=270, move="advance", width=1100, depth=60)
    st.put("baiju", at=P(-3500, 1800), facing=90, move="advance", state="ready", width=1500, depth=80)
    st.put("kitbuqa", at=P(-1200, -3800), facing=0, move="advance", width=1400, depth=70)
    st.put("dawatdar", at=P(-1000, 600), facing=270, move="retreat", width=300, depth=30, state="routed",
           label="Dawatdar and a few survivors", strength="a few")
    st.put("engines", at=P(3000, -1000), facing=270, width=800, depth=60, state="ready", conjectural=True)
    st.note(P(3900, -1700), "Hulegu's camp", "label", conjectural=True)

    st.step("assault", "Bombardment begins", "29-30 Jan 1258",
        """The assault on the walls opened on 29 or 30 January. Mangonels and ballistae on their brick mounds, helped by burning naphtha,
        battered the flood-weakened walls, which were in disrepair, while arrows carried guarantees of safety into the city for Christians,
        certain Muslim figures, and those who had not fought or who surrendered. The garrison was untrained and largely incapable.""")
    st.put("engines", at=P(2800, -1000), facing=270, state="engaged")
    st.put("garrison-e", state="engaged")
    st.fire("engines", P(2300, -1000), "Mangonels and ballistae")
    st.note(P(2200, -1900), "Ajami tower", "label", conjectural=True)

    st.step("breach", "First breach at the Ajami tower", "1-3 Feb 1258",
        """On 1 February the Mongols made the first breach, in the south-eastern Ajami tower near Hulegu's own camp, but were driven back.
        Further breaches over the next two days gave them access to the east battlements.""")
    st.put("hulegu-main", at=P(2500, -1000), facing=270, move="attack", state="engaged")
    st.put("garrison-e", at=P(2000, -900), facing=90, width=1200, depth=40, move="retreat", state="wavering")
    st.note(P(2300, -1250), "Breach repulsed, then renewed", "clash", conjectural=True)

    st.step("east-wall", "The eastern wall falls", "4 Feb 1258",
        """By 4 February the Mongols held the east battlements. Sensing defeat, the dawatdar tried to escape by sailing down the Tigris, but
        Hulegu's preparations held and forced him back into the city with the loss of three ships.""")
    st.put("hulegu-main", at=P(1900, -400), facing=270, move="attack", state="engaged")
    st.put("hulegu-aux", at=P(1900, 1500), facing=270, move="attack", state="engaged")
    st.put("garrison-e", at=P(1300, -500), facing=90, width=2000, depth=40, move="rout", state="routed")
    st.put("ships", at=P(1300, -1400), facing=150, width=300, depth=60, state="ready", conjectural=True)
    st.put("ships", at=P(1900, -2300), facing=150, move="sail", state="sunk", conjectural=True)
    st.put("dawatdar", at=P(-300, -900), facing=180, move="retreat")
    st.note(P(2200, -2600), "Dawatdar's three ships lost", "death", conjectural=True)

    st.step("parley", "Envoys and executions", "5-9 Feb 1258",
        """The caliph sent out numerous envoys, among them the vizier al-Alqami and Makkikha II, patriarch of the Church of the East, but
        Hulegu would take nothing short of unconditional surrender, the more so after an arrow wounded one of his commanders during a parley.
        The dawatdar and the commander of the garrison, both surrendered to the Mongols during the talks, were put to death. On 7 February a
        large number of unarmed soldiers and inhabitants came out of the city, apparently hoping to be spared and allowed to settle in Syria.
        Instead they were divided into groups and executed.""")
    st.put("caliph", at=P(300, 700), facing=90, state="ready")
    st.put("hulegu-main", state="ready")
    st.put("garrison-w", at=P(-1200, 0), facing=270, move="retreat", state="wavering", width=2000)
    st.put("dawatdar", state="destroyed")
    st.note(P(3000, 600), "Unarmed crowd killed, 7 Feb", "death", conjectural=True)

    st.step("surrender", "The caliph gives himself up", "10 Feb 1258",
        """After an embassy led by his son and heir Ahmed had won guarantees of safety for his family, al-Musta'sim surrendered on 10 February,
        bringing his family and 3,000 dignitaries. Hulegu told him to order the people to lay down their arms and leave the city, and those
        who obeyed were slaughtered. The caliph and his family were housed near Kitbuqa's forces by the southern gate.""")
    st.put("caliph", at=P(-700, -2900), facing=180, move="march", state="captured", by="m")
    st.put("kitbuqa", at=P(-1000, -3100), facing=0, move="advance", state="ready")
    st.put("garrison-w", state="destroyed")
    st.hide("dawatdar")
    st.note(P(-700, -2600), "Caliph held near southern gate", "capture")

    st.step("sack", "A week of looting", "13-20 Feb 1258",
        """The sack began on 13 February. It was not wanton destruction, as it has commonly been presented, but a calculated show of the cost
        of defying the Mongol Empire. Sayyids, scholars, merchants who traded with the Mongols, and the Christians on whose behalf Hulegu's
        Christian wife Doquz Khatun had interceded were told to mark their doors so that their houses would be spared. The rest of the city
        was given over to pillage and killing for a full week. How many died is unknown: later Muslim writers estimated 800,000 to two
        million, and Hulegu, in a letter to Louis IX of France, claimed two million, a count described as obviously inflated, since the
        Mongols liked to exaggerate death tolls to intimidate other powers.""")
    st.put("hulegu-main", at=P(-200, 600), facing=270, move="advance", state="engaged")
    st.put("hulegu-aux", at=P(900, 1100), facing=270, move="advance", state="engaged")
    st.put("baiju", at=P(-2300, 500), facing=90, move="advance", state="engaged")
    st.note(P(0, 1600), "Sack, 13-20 Feb", "event")

    st.step("fate", "The treasure and the caliph's death", "15-20 Feb 1258",
        """On 15 February Hulegu visited the caliphal palace and forced al-Musta'sim to reveal his treasures. Some was shared among commanders
        such as Guo Kan, but most went by wagon to Möngke Khan in Karakorum or to Shahi Island in Azerbaijan. The palace was given to Makkikha to become a
        church. After an amnesty ended the looting on 20 February, the caliph was put to death. The story of him starving among his gold
        is later legend. Hulegu ordered Baghdad rebuilt and its bazaars reopened; under his Ilkhanate it declined beside the new capital, Tabriz.""")
    st.put("caliph", state="killed")
    st.put("hulegu", at=P(300, 500), facing=0, move="march")
    st.note(P(300, 900), "Palace plundered, 15 Feb", "event")

    return st.doc(slug="siege-of-baghdad-1258", kind="siege",
        entity={"name": "Siege of Baghdad (1258)", "wikidata": "Q369560"},
        title="Siege of Baghdad (1258)", date_label="29 January - 10 February 1258", year=1258,
        intro="""In the winter of 1257-58 Hulegu, grandson of Genghis Khan, led a Mongol army, swelled by Georgian, Armenian and other vassals, against Baghdad,
        the seat of the Abbasid caliph al-Musta'sim. Having broken the Assassins in 1256, he demanded submission from a caliph who answered with
        scorn. His army invaded Mesopotamia from all sides, a sortie was drowned by broken canal dykes, and the capital was walled in with
        a palisade, moat and pontoon bridges. Siege engines breached the weakened walls within days, the Mongols held the east wall by
        4 February and the caliph surrendered on 10 February. A week of sack followed. The fall ended the Abbasid caliphate in Iraq.""",
        outcome="Mongol victory: the city fell on 10 February, was sacked from 13 February, and the caliph was executed.",
        uncertainty="""Where camps, walls and units stood is not recorded: all positions, the wall and palisade rings and the canals are
        reconstructions around the recorded approaches (Hulegu to the eastern suburbs, Baiju south from Mosul, Kitbuqa across the Tigris
        towards Karkh), and the Dujayl flood, after a pursuit from about 40 km out, is placed much nearer the city. Accounts differ: the
        assault began on 29 or 30 January; the dykes were broken on the night of 16 January or on 29 January; the Mongols held the east wall
        by 4 February, or a stretch of the walls by 5 February; the 3,000 dignitaries came out with the caliph at his surrender, or were sent
        to negotiate and murdered. Modern scholars put Hulegu's whole expedition at 138,000, nearly 200,000 or 300,000 men; the garrison was
        at most 50,000 before the sortie, around 30,000 after. The dead are uncounted: later Muslim writers gave 800,000 to two million;
        Hulegu's own figure is given as two million (his letter to Louis IX), over two million, or 200,000; other estimates run from about
        90,000 to 200,000-1,000,000, and epidemics added to the toll. Afterwards Baghdad prospered, its large libraries reopening within two
        years (Michal Biran), or lay depopulated for decades. Hulegu led the army for the Great Khan Möngke; the Ilkhanate, also named as
        the attacking side, was founded after the siege (he proclaimed himself ilkhan in 1258) or after Möngke's death in 1259.""",
        sources=[{"title": "Siege of Baghdad - Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Baghdad", "kind": "web"}],
        sides=[
          {"id": "m", "name": "Hulegu's Mongol army and vassals", "color": "#b91c1c", "polity": {"name": "Mongol Empire", "wikidata": "Q12557"},
           "commanders": [{"name": "Hulegu Khan", "wikidata": "Q177320", "role": "supreme commander"},
                          {"name": "Baiju", "wikidata": "Q561440", "role": "northern army"},
                          {"name": "Kitbuqa", "wikidata": "Q602993", "role": "southern army"}],
           "strength": "138,000-300,000 for the whole expedition, incl. auxiliaries", "losses": "not recorded"},
          {"id": "a", "name": "Abbasid Caliphate", "color": "#1d4ed8", "polity": {"name": "Abbasid Caliphate", "wikidata": "Q12536"},
           "commanders": [{"name": "Al-Musta'sim", "wikidata": "Q293454", "role": "caliph"}],
           "strength": "c. 30,000-50,000", "losses": "unknown; estimates of the dead from c. 90,000 to over 2,000,000"}],
        units=[
          {"id": "hulegu-main", "side": "m", "kind": "cavalry", "label": "Hulegu's main army"},
          {"id": "hulegu-aux", "side": "m", "kind": "infantry", "label": "Auxiliaries and vassals"},
          {"id": "engines", "side": "m", "kind": "siege_engine", "label": "Mangonels and ballistae"},
          {"id": "baiju", "side": "m", "kind": "cavalry", "label": "Baiju's army (north-west)"},
          {"id": "kitbuqa", "side": "m", "kind": "cavalry", "label": "Kitbuqa (south)"},
          {"id": "hulegu", "side": "m", "kind": "commander", "label": "Hulegu"},
          {"id": "garrison-e", "side": "a", "kind": "infantry", "label": "Garrison, east wall"},
          {"id": "garrison-w", "side": "a", "kind": "infantry", "label": "Garrison, west bank"},
          {"id": "dawatdar", "side": "a", "kind": "infantry", "label": "Dawatdar's field army", "strength": "c. 20,000"},
          {"id": "ships", "side": "a", "kind": "ship", "label": "Dawatdar's ships"},
          {"id": "caliph", "side": "a", "kind": "commander", "label": "Al-Musta'sim"}],
        terrain=[
          {"id": "walls", "kind": "fortification", "label": "Baghdad's walls", "area": ring(0, 0, 2600, 3200, n=32), "conjectural": True},
          {"id": "palisade", "kind": "wall", "label": "Mongol palisade and moat", "line": ring(0, 0, 3200, 3900, n=36) + [ring(0, 0, 3200, 3900, n=36)[0]], "conjectural": True},
          {"id": "nahr-isa", "kind": "stream", "label": "Nahr Isa canal", "line": line((-10000, 1500), (-6000, 900), (-2600, 200)), "conjectural": True},
          {"id": "dujayl", "kind": "stream", "label": "Dujayl canal", "line": line((-7000, 8300), (-6500, 6900), (-6000, 5300)), "conjectural": True},
          {"id": "pontoon-n", "kind": "route", "route_kind": "road", "label": "Pontoon bridge (north)", "line": line((-2300, 2650), (-1300, 2700)), "conjectural": True},
          {"id": "pontoon-s", "kind": "route", "route_kind": "road", "label": "Pontoon bridge (south)", "line": line((1700, -3450), (2800, -3350)), "conjectural": True},
          {"id": "camp", "kind": "camp", "label": "Hulegu's camp", "area": ring(4000, -1000, 500, 400), "conjectural": True},
          {"id": "karkh", "kind": "town", "label": "Karkh", "at": [44.36589, 33.31638]},
          {"id": "adhamiyah", "kind": "town", "label": "Adhamiyah", "at": [44.3652, 33.37]}],
    )
