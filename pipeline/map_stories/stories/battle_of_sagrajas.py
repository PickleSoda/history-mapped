"""Battle of Sagrajas (az-Zallaqah), 23 October 1086 — map story builder.
Anchors: Wikidata P625 battle point (-6.90139, 38.92306); Sagrajas hamlet and Badajoz from `places`.
Orientation (reconstruction): the Muslim army camped south of a small stream (Wadi Bira in the source) toward Badajoz,
facing north; Alfonso's army came from the north (fled later to Coria) and faced south. Almoravid reserve hid behind a
high mound on the Muslim right (east, conjectural). Stream, mound and hill lines are hand-drawn and conjectural.
Sources: Wikipedia, Battle of Sagrajas (sections Mobilization, Process of the battle, Victory, Consequences).
"""
from pipeline.map_stories.geo import arc, ellipse, offset
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (-6.90139, 38.92306)
P = local_frame(ANCHOR)

STREAM = [P(-2600, -350), P(-1400, -420), P(-300, -380), P(900, -450), P(2200, -400)]
BADAJOZ = (-6.97011, 38.87819)
SAGRAJAS = (-6.90194, 38.92241)


def build() -> dict:
    st = Story()
    # Step 1
    st.step("camps", "Two camps on either side of a stream", "October 1086",
        """Yusuf ibn Tashfin halted at Badajoz and chose the plain of al-Zallaqah, ground the Muslims knew and the Castilians did not, and Alfonso VI accepted it as the field. The Muslims camped in two camps, Almoravid and Andalusi, facing Alfonso's host across a small stream, the Wadi Bira of the sources. Alfonso's army had been swollen by volunteers from southern France, Italy, Aragon, Galicia and Asturias. Which bank each side held and the exact camp sites are reconstructed.""",
        light="day")
    st.put("andalusi", at=P(100, -1000), facing=0, width=1100, depth=60, conjectural=True)
    st.put("m-camp", at=P(500, -1500), facing=0, width=500, depth=120, conjectural=True)
    st.put("dawud", at=P(-300, -700), facing=0, width=800, depth=60, conjectural=True)
    st.put("yusuf", at=P(1500, -1900), facing=0, width=900, depth=80, frame=False, conjectural=True)
    st.put("c-van", at=P(-700, 1700), facing=180, width=700, depth=50, conjectural=True)
    st.put("c-main", at=P(0, 2200), facing=180, width=1000, depth=60, conjectural=True)
    st.put("c-right", at=P(1100, 2100), facing=180, width=600, depth=50, conjectural=True)
    st.put("c-left", at=P(-1100, 2100), facing=180, width=600, depth=50, conjectural=True)
    st.put("c-camp", at=P(0, 3000), facing=180, width=600, depth=120, frame=False, conjectural=True)
    st.put("alfonso", at=P(0, 2050), facing=180, conjectural=True)

    st.step("deploy", "Yusuf conceals his reserve", "Morning, 23 October",
        """Al-Mu'tamid led the Muslim vanguard, with ten thousand Almoravid cavalry under Dawud ibn Aisha set in front of the Andalusi camp to absorb Alfonso's charge. The remaining Andalusi forces formed the rear guard. Yusuf's main force lay hidden behind a high mound out of the enemy's sight. Alfonso split his army: Counts Garcia and Zodric led a first division, Sancho Ramirez of Aragon and Count Raymond took the wings, and Alfonso held the centre.""",
        light="dawn")
    st.put("c-van", facing=180, state="ready")
    st.put("yusuf", at=P(1800, -2150), conjectural=True, frame=True)

    st.step("first-charge", "Garcia and Zodric strike at al-Mu'tamid", "Morning",
        """Alfonso sent the first division to ride at al-Mu'tamid's camp and spread panic. Before it could reach the Andalusis it met Dawud ibn Aisha's Almoravid horse. Dawud's many archers blunted the first charge and forced the Castilians back on their second line, though the Almoravids paid in casualties for holding.""",
        light="day")
    st.put("c-van", at=P(-300, -250), facing=180, move="charge", state="engaged", via=[P(-500, 600)])
    st.put("dawud", at=P(-300, -420), state="engaged")
    st.note(P(-300, -330), "First Castilian charge held by archers", "clash")

    st.step("front-breaks", "The Andalusi front gives way", "23 October",
        """The Seville line met the next Castilian assault with poorer arms and was driven from its ground. Several Andalusi leaders fled to Badajoz, believing the day lost. Al-Mu'tamid and his Sevillan knights nevertheless stood, surrounded by thousands of Castilians, supported by Dawud's Almoravids.""",
        )
    st.put("c-main", at=P(100, -700), facing=180, move="attack", state="engaged", via=[P(100, 800)])
    st.put("alfonso", at=P(100, -520), move="advance", via=[P(100, 800)])
    st.put("c-van", at=P(-600, 400), move="retreat", state="ready")
    st.put("andalusi", at=P(100, -1250), move="retreat", state="wavering")
    st.put("m-camp", at=P(500, -1650))
    st.put("c-right", at=P(1100, -350), facing=180, move="advance", state="engaged")
    st.put("c-left", at=P(-1100, -500), facing=180, move="advance", state="engaged")
    st.note(P(-1500, -2000), "Some Andalusi leaders flee to Badajoz", "event")

    st.step("to-the-tents", "Alfonso presses to the Almoravid tents", "23 October",
        """Seeing the Andalusis crumple, Alfonso turned on Dawud ibn Aisha's knights, who were hard pressed and sent word to Yusuf. Yusuf dispatched Amir Sir ibn Abi Bakr with further Almoravid troops, who cut into the Castilian host and joined al-Mu'tamid, giving the Andalusis time to recover. Alfonso still drove on, broke the trench around the Almoravid tents and pushed al-Mu'tamid back.""")
    st.put("dawud", at=P(-300, -900), move="retreat", state="wavering")
    st.put("c-main", at=P(400, -1420), move="attack")
    st.put("alfonso", at=P(400, -1250))
    st.put("andalusi", at=P(-600, -1650), move="retreat")
    st.put("m-camp", at=P(500, -1650), state="engaged")
    st.put("amir-sir", at=P(900, -1300), facing=0, width=500, depth=50, conjectural=True, state="engaged", frame=True)
    st.put("amir-sir", at=P(300, -950), facing=0, move="advance", via=[P(1200, -1500)])
    st.put("yusuf", state="ready")
    st.note(P(150, -1580), "Alfonso reaches the tents and trench", "clash")

    st.step("yusuf-flank", "Yusuf's reserve takes the Castilian camp", "23 October",
        """With the Castilians busy pursuing al-Mu'tamid, Yusuf ibn Tashfin rode out from behind the mound with his reserve and struck the Castilian camp from an unexpected direction. Camels brought from Morocco frightened the Castilian horses. The camp's guards were cut down and the survivors fled toward Alfonso. The route Yusuf took is reconstructed.""")
    st.put("yusuf", at=P(300, 2600), facing=0, width=900, depth=80, move="flank", state="engaged", via=[P(2600, 600)], frame=True, conjectural=True)
    st.put("c-camp", state="engaged")
    st.note(P(0, 3000), "Camp attacked; horses panic at camels", "clash")

    st.step("takrur", "The Takrur horse charge", "23 October",
        """Alfonso broke off his pursuit and turned back to save his camp. Al-Mu'tamid ordered his men forward, Sir ibn Abi Bakr charged, and the troops who had fled to Badajoz returned, so that Alfonso was caught between al-Mu'tamid and Yusuf. Yusuf then ordered in four thousand black cavalry, possibly from Takrur, armed with large lamta shields and javelins. Their charge broke the Christian cavalry, and one of them wounded Alfonso severely in the thigh, leaving him with a permanent limp.""")
    st.put("takrur", at=P(1300, 900), facing=270, width=700, depth=50, conjectural=True)
    st.put("takrur", at=P(560, 250), facing=270, move="charge", state="engaged", via=[P(1100, 500)])
    st.put("c-main", at=P(0, 250), facing=0, move="retreat", state="engaged")
    st.put("alfonso", at=P(0, 380), move="retreat")
    st.put("c-right", at=P(700, -300), state="wavering")
    st.put("c-van", state="wavering")
    st.put("andalusi", at=P(0, -500), move="advance", state="ready")
    st.put("amir-sir", at=P(-150, -150), move="charge")
    st.put("yusuf", at=P(100, 1000), facing=180, move="attack")
    st.note(P(-350, 520), "Alfonso wounded in the thigh", "death")

    st.step("rout", "The Castilian host breaks", "23 October",
        """Caught between the two Muslim forces, the Castilian army broke. The bloodshed gave the field its Arabic name, az-Zallaqah, the slippery ground. Muslim sources claim that only 500 Christians survived, while English-language accounts give 24,000 dead and Spanish ones 1,250. Spanish historians nonetheless stress how catastrophic the defeat was.""")
    for u in ("c-van", "c-main", "c-right", "c-left"):
        st.put(u, state="routed")
    st.put("c-left", at=P(-2100, 300), move="rout")
    st.put("c-main", at=P(-1100, 1000), move="rout")
    st.put("c-van", at=P(-1700, 900), move="rout")
    st.put("c-right", at=P(1700, 600), move="rout")

    st.step("hill", "Alfonso withdraws to a hill, then rides for Coria", "Sunset and night",
        """As the sun began to set Alfonso retreated with a small band to a nearby hill, then slipped away in the dark toward Coria. He is said to have reached safety with only about three hundred knights. The Muslim army kept the field, and Yusuf had victory proclaimed in North Africa and al-Mu'tamid sent word to Seville.""",
        light="night")
    st.put("alfonso", at=P(-600, 4300), facing=0, move="retreat", via=[P(-1500, 1500), P(-1100, 2900)], frame=False)
    for u in ("c-van", "c-main", "c-right", "c-left", "c-camp"):
        st.hide(u)
    st.put("takrur", state="ready")

    return st.doc(
        slug="battle-of-sagrajas", kind="battle", schema=2,
        entity={"name": "Battle of Sagrajas", "wikidata": "Q392538"},
        title="Battle of Sagrajas (az-Zallaqah)", date_label="23 October 1086", year=1086,
        intro="""Alarmed by the advance of Alfonso VI of Leon and Castile, who had taken Toledo in 1085, the taifa kings of al-Andalus called in the Almoravid ruler Yusuf ibn Tashfin from Morocco. In October 1086 the two armies met on the plain of az-Zallaqah north of Badajoz, separated by a small stream. Alfonso's assaults broke the Andalusi front and reached the Almoravid tents, but Yusuf's hidden reserve fell on the Castilian camp, and a charge by his four thousand black cavalry decided the day. Alfonso, wounded, escaped by night to Coria with a small band.""",
        outcome="Decisive Muslim victory: Alfonso VI fled wounded, and the Castilian advance on the taifas was halted.",
        uncertainty="""Army sizes vary enormously between Muslim, English-language and Spanish accounts, so block sizes are schematic. The sources name no exact camp sites, so all positions, the stream's course, which bank each side held, which wing Sancho Ramirez and Count Raymond led, the mound hiding the Almoravid reserve, the hill Alfonso withdrew to and Yusuf's route to the Castilian camp are reconstructed and marked conjectural. The Wadi Bira is not identified in the map data. That the four thousand black horsemen came from Takrur is, in one passage of the source, only the suggestion of historian Umar al-Naqar.""",
        sources=[{"title": "Battle of Sagrajas — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Sagrajas", "kind": "web"}],
        sides=[
            {"id": "a", "name": "Muslim coalition", "color": "#15803d", "polity": {"name": "Almoravid dynasty", "wikidata": "Q75613"},
             "commanders": [{"name": "Yusuf ibn Tashfin", "wikidata": "Q369981", "role": "Almoravid ruler"},
                            {"name": "Al-Mu'tamid ibn Abbad", "wikidata": "Q299578", "role": "ruler of Seville"}],
             "strength": "sources range from 7,500 to 48,000", "losses": "not given; described only as average"},
            {"id": "b", "name": "Christian kingdoms", "color": "#b91c1c", "polity": {"name": "Kingdom of Castile", "wikidata": "Q179293"},
             "commanders": [{"name": "Alfonso VI", "wikidata": "Q235080", "role": "King of Leon and Castile"},
                            {"name": "Sancho Ramirez", "wikidata": "Q344802", "role": "King of Aragon"}],
             "strength": "sources range from 2,500 to 80,000", "losses": "1,250 dead (Spanish sources) to 24,000 (English); Muslim sources say only 500 survived"},
        ],
        units=[
            {"id": "andalusi", "side": "a", "kind": "heavy_cavalry", "label": "Andalusi, Seville"},
            {"id": "dawud", "side": "a", "kind": "heavy_cavalry", "label": "Dawud ibn Aisha", "strength": "c. 10,000", "strength_n": 10000},
            {"id": "yusuf", "side": "a", "kind": "heavy_cavalry", "label": "Yusuf's reserve"},
            {"id": "amir-sir", "side": "a", "kind": "cavalry", "label": "Amir Sir's column"},
            {"id": "takrur", "side": "a", "kind": "light_cavalry", "label": "Takrur cavalry", "strength": "4,000", "strength_n": 4000},
            {"id": "m-camp", "side": "a", "kind": "camp", "label": "Almoravid camp"},
            {"id": "c-van", "side": "b", "kind": "heavy_cavalry", "label": "Garcia and Zodric"},
            {"id": "c-main", "side": "b", "kind": "heavy_cavalry", "label": "Alfonso's centre"},
            {"id": "c-right", "side": "b", "kind": "heavy_cavalry", "label": "Sancho Ramirez"},
            {"id": "c-left", "side": "b", "kind": "heavy_cavalry", "label": "Count Raymond"},
            {"id": "c-camp", "side": "b", "kind": "camp", "label": "Castilian camp"},
            {"id": "alfonso", "side": "b", "kind": "commander", "label": "Alfonso VI"},
        ],
        terrain=[
            {"id": "stream", "kind": "stream", "label": "Wadi Bira (approx.)", "line": STREAM, "conjectural": True},
            {"id": "mound", "kind": "hill", "label": "Mound hiding Yusuf", "area": ellipse(P(1800, -1600), 500, 350), "conjectural": True},
            {"id": "hill", "kind": "hill", "label": "Alfonso's hill", "area": ellipse(P(-1500, 1500), 400, 300), "conjectural": True},
            {"id": "sagrajas", "kind": "village", "label": "Sagrajas", "at": list(SAGRAJAS)},
            {"id": "badajoz", "kind": "town", "label": "Badajoz", "at": list(BADAJOZ)},
            {"id": "badajoz-road", "kind": "road", "label": "Road to Badajoz (approx.)", "line": [P(-300, -2000), P(-2600, -2900), list(BADAJOZ)], "conjectural": True},
        ],
    )
