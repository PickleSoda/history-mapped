"""Siege of Baghdad, 29 Jan - 10 Feb 1258 - map story builder.

Anchors: Baghdad centre (44.37, 33.33) from places (Baghdad 44.387,33.306; Karkh 44.3659,33.3164; Adhamiyah 44.3652,33.37).
Orientation (Wikipedia, Baghdad campaign): Hulegu's main force invested the EASTERN side and camped near the SE Ajami tower (breach
1 Feb); Baiju came down the west bank from Mosul via the Nahr Isa and Dujayl canals (NW); Kitbuqa crossed the Tigris to the south and
neared Karkh; pontoon bridges closed the river N and S. Tigris is drawn by the base map. Walls, palisade, canals, camps and all unit
positions are reconstructed (conjectural): sources give no coordinates.
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, ent, local_frame

ANCHOR = (44.37, 33.33)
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
    st.step("approach", "Three columns converge on the capital", "Dec 1257 - mid Jan 1258",
        """After the council of war in mid-December 1257 Hulegu's commanders split up. Hulegu led the main army down from Kermanshah, Kitbuqa came
        up on the left through Khuzistan, and Baiju, reinforced by Georgian and Armenian vassals, crossed the Tigris at Mosul with the help of
        its emir and marched south. The three columns closed on Baghdad from different sides, so that the caliph could neither gather
        allies nor escape. Positions on the map are schematic: only the directions of approach are recorded.""")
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
        the dawatdar, got back inside Baghdad. The exact site of the flood is not known, so it is shown here conjecturally nearer the city.""")
    st.put("baiju", at=P(-6000, 6200), facing=150, move="advance", state="engaged", conjectural=True)
    st.put("dawatdar", at=P(-5400, 5000), facing=320, move="attack", state="wavering", width=900, depth=60, conjectural=True)
    st.note(P(-6300, 5600), "Dykes broken, camp flooded", "event", conjectural=True)

    st.step("investment", "The city is walled in", "22-28 Jan 1258",
        """Kitbuqa crossed to the south and neared the Karkh suburbs, while Hulegu reached the eastern suburbs on 22 January and was welcomed by
        local Shi'ites. The Mongols then raised a palisade around the whole city and dug a moat inside it, finishing the work in about a day.
        Pontoon bridges were thrown across the Tigris above and below the town to stop any escape by water. Mounds were built for the stone
        throwers, and ammunition was hauled in, first from the ruined suburbs and later from the Jebel Hamrin, three days away.""")
    st.put("hulegu-main", at=P(3600, -600), facing=270, move="advance", width=1500, depth=80)
    st.put("hulegu-aux", at=P(3600, 1800), facing=270, move="advance", width=1100, depth=60)
    st.put("baiju", at=P(-3500, 1800), facing=90, move="advance", state="ready", width=1500, depth=80)
    st.put("kitbuqa", at=P(-1200, -3800), facing=0, move="advance", width=1400, depth=70)
    st.put("dawatdar", at=P(-1000, 600), facing=270, move="retreat", width=500, depth=40, state="ready")
    st.put("engines", at=P(3000, -1000), facing=270, width=800, depth=60, state="ready", conjectural=True)
    st.note(P(3900, -1700), "Hulegu's camp", "label", conjectural=True)

    st.step("assault", "Bombardment begins", "29-30 Jan 1258",
        """The assault on the walls opened on 29 or 30 January, the sources differ. Mangonels and ballistae on their brick mounds, helped by
        naphtha, hammered the flood-weakened walls, which had never been properly repaired, while arrows carried promises of safety to
        Christians, learned men and anyone who did not fight. The defenders, partly untrained, could not answer the siege machines
        in kind and the east wall began to crumble.""")
    st.put("engines", at=P(2800, -1000), facing=270, state="engaged")
    st.put("garrison-e", state="engaged")
    st.fire("engines", P(2300, -1000), "Mangonels and ballistae")
    st.note(P(2200, -1900), "Ajami tower", "label", conjectural=True)

    st.step("breach", "First breach at the Ajami tower", "1-3 Feb 1258",
        """On 1 February the Mongols broke a gap in the south-eastern Ajami tower, near Hulegu's own camp. The defenders threw them back that
        day, but further breaches opened in the next two days and the attackers got a footing on the walls. The Abbasid garrison was
        stretched round a long circuit, and each reverse made the next harder to bear.""")
    st.put("hulegu-main", at=P(2500, -1000), facing=270, move="attack", state="engaged")
    st.put("garrison-e", at=P(2000, -900), facing=90, width=1200, depth=40, move="retreat", state="wavering")
    st.note(P(2300, -1250), "Breach repulsed, then renewed", "clash", conjectural=True)

    st.step("east-wall", "The eastern wall falls", "4 Feb 1258",
        """By 4 February the Mongols held the east battlements. Sensing defeat, the dawatdar tried to slip away down the Tigris with a few
        ships, but the pontoon barrier and the Mongol detachments forced him back, and three of his vessels were lost. The eastern half
        was now cut off from the rest of the city and the fight was in effect over.""")
    st.put("hulegu-main", at=P(1900, -400), facing=270, move="attack", state="engaged")
    st.put("hulegu-aux", at=P(1900, 1500), facing=270, move="attack", state="engaged")
    st.put("garrison-e", at=P(1300, -500), facing=90, width=2000, depth=40, move="rout", state="routed")
    st.put("ships", at=P(0, -1400), facing=180, width=300, depth=60, state="ready", conjectural=True)
    st.put("ships", at=P(-200, -2300), facing=180, move="sail", state="sunk", conjectural=True)
    st.put("dawatdar", at=P(-300, -900), facing=180, move="retreat", state="wavering")
    st.note(P(-300, -2400), "Dawatdar's three ships lost", "death", conjectural=True)

    st.step("parley", "Envoys and massacre", "5-9 Feb 1258",
        """The caliph sent out a stream of envoys, including the vizier al-Alqami and the Nestorian patriarch Makkikha II, but Hulegu would
        take nothing short of unconditional surrender, the more so after an arrow wounded one of his commanders during a parley. The
        dawatdar and the garrison commander were handed over and put to death. On 7 February a crowd of unarmed soldiers and townspeople
        came out hoping to be allowed to settle in Syria. They were split into groups and killed.""")
    st.put("caliph", at=P(-300, 300), facing=90, move="march", state="ready")
    st.put("hulegu-main", at=P(900, -300), facing=270, move="advance", state="ready")
    st.put("garrison-w", at=P(-1200, 0), facing=270, move="retreat", state="wavering", width=2000)
    st.note(P(500, 100), "Unarmed crowd killed, 7 Feb", "death")

    st.step("surrender", "The caliph gives himself up", "10 Feb 1258",
        """After his son Ahmed had won guarantees of safety for the family, al-Musta'sim came out on 10 February with his kin and about 3,000
        dignitaries. Hulegu told him to order the people to lay down their arms and leave the city, and those who obeyed were
        slaughtered. The caliph and his family were lodged in Kitbuqa's camp near the southern gate.""")
    st.put("caliph", at=P(-700, -2900), facing=180, move="march", state="captured", by="m")
    st.put("kitbuqa", at=P(-1000, -3100), facing=0, move="advance", state="ready")
    st.put("garrison-w", state="destroyed")
    st.note(P(-700, -2600), "Caliph held near southern gate", "capture")

    st.step("sack", "A week of looting", "13-20 Feb 1258",
        """The sack began on 13 February and went on for a week. It was a deliberate show of what defiance cost, not mindless ruin. Sayyids,
        scholars, merchants who dealt with the Mongols and the Christians for whom Hulegu's wife Doquz Khatun had interceded were told to mark
        their doors and were spared. The rest of the city was plundered and its people killed. Hulegu's own claim of two million dead is
        thought to be inflated, and Muslim writers gave 800,000 or more; the true toll is unknown.""")
    st.put("hulegu-main", at=P(-200, 600), facing=270, move="advance", state="engaged")
    st.put("hulegu-aux", at=P(900, 1100), facing=270, move="advance", state="engaged")
    st.put("baiju", at=P(-1800, 1000), facing=90, move="advance", state="engaged")
    st.note(P(0, 1600), "Sack, 13-20 Feb", "event")

    st.step("fate", "The treasure and the caliph's death", "15-20 Feb 1258",
        """On 15 February Hulegu entered the caliphal palace and made al-Musta'sim reveal his treasures. Part was shared among commanders
        such as Guo Kan, but most went by wagon to Karakorum or to Shahi Island in Azerbaijan. The palace was given to Makkikha to become a
        church. After an amnesty ended the looting on 20 February, the caliph was put to death. The story of him starving among his gold
        is later legend. Baghdad survived under the Ilkhanate, though Tabriz outshone it.""")
    st.put("caliph", state="killed")
    st.put("hulegu", at=P(300, 500), facing=0, move="march")
    st.note(P(300, 900), "Palace plundered, 15 Feb", "event")

    return st.doc(slug="siege-of-baghdad-1258", kind="siege",
        entity={"name": "Siege of Baghdad (1258)", "wikidata": "Q369560"},
        title="Siege of Baghdad (1258)", date_label="29 January - 10 February 1258", year=1258,
        intro="""In the winter of 1257-58 Hulegu, grandson of Genghis Khan, led a Mongol army, swelled by Georgian, Armenian and other vassals, against Baghdad,
        the seat of the Abbasid caliph al-Musta'sim. Having broken the Assassins in 1256, he demanded submission from a caliph who answered with
        scorn. Three columns closed on the city, a sortie was drowned by a broken canal dyke, and the capital was walled in with a palisade,
        moat and pontoon bridges. Siege engines breached the weakened walls within days, the east wall fell on 4 February and the caliph
        surrendered on 10 February. A week of sack followed. The fall ended the Abbasid caliphate in Iraq.""",
        outcome="Mongol victory: the city fell on 10 February, was sacked from 13 February, and the caliph was executed.",
        uncertainty="""The sources give no coordinates for camps, walls or units, so all positions, the palisade ring and the canal courses are
        conjectural reconstructions around the known directions of attack (Hulegu east, Baiju north-west, Kitbuqa south). The Dujayl flood
        happened far from the city and is shown nearer. Start of the assault is given as 29 or 30 January. Strengths are disputed (138,000 or
        more Mongols and allies; at most 50,000 defenders before the sortie, c. 30,000 after) and casualty claims of 200,000 to 2,000,000 are
        unreliable.""",
        sources=[{"title": "Siege of Baghdad - Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Baghdad", "kind": "web"}],
        sides=[
          {"id": "m", "name": "Mongol Ilkhanate and allies", "color": "#b91c1c", "polity": {"name": "Ilkhanate", "wikidata": "Q178084"},
           "commanders": [{"name": "Hulegu Khan", "wikidata": "Q177320", "role": "supreme commander"},
                          {"name": "Baiju", "wikidata": "Q561440", "role": "northern army"},
                          {"name": "Kitbuqa", "wikidata": "Q602993", "role": "southern army"}],
           "strength": "138,000-300,000 incl. auxiliaries", "losses": "not recorded"},
          {"id": "a", "name": "Abbasid Caliphate", "color": "#1d4ed8", "polity": {"name": "Abbasid Caliphate", "wikidata": "Q12536"},
           "commanders": [{"name": "Al-Musta'sim", "wikidata": "Q293454", "role": "caliph"}],
           "strength": "c. 30,000-50,000", "losses": "200,000 to 2,000,000 killed (disputed)"}],
        units=[
          {"id": "hulegu-main", "side": "m", "kind": "cavalry", "label": "Hulegu's main army", "strength": "c. 100,000+"},
          {"id": "hulegu-aux", "side": "m", "kind": "infantry", "label": "Georgian, Armenian, Chinese auxiliaries"[:28]},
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
          {"id": "pontoon-n", "kind": "route", "route_kind": "road", "label": "Pontoon bridge (north)", "line": line((-500, 3600), (500, 3700)), "conjectural": True},
          {"id": "pontoon-s", "kind": "route", "route_kind": "road", "label": "Pontoon bridge (south)", "line": line((-500, -3700), (500, -3600)), "conjectural": True},
          {"id": "camp", "kind": "camp", "label": "Hulegu's camp", "area": ring(4000, -1000, 500, 400), "conjectural": True},
          {"id": "karkh", "kind": "town", "label": "Karkh", "at": [44.36589, 33.31638]},
          {"id": "adhamiyah", "kind": "town", "label": "Adhamiyah", "at": [44.3652, 33.37]}],
    )
