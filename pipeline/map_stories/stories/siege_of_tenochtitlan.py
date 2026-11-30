"""Siege of Tenochtitlan, 26 May - 13 August 1521 - map story builder.

Anchors: Templo Mayor (osm, -99.13143, 19.43506) as the city centre; Tlatelolco, Chapultepec, Tacuba,
Coyoacan, Iztapalapa, Tepeyac and Texcoco from `places`. Causeway lines, the Chapultepec aqueduct and the
island outline are conjectural (the lake is drained today); the base map draws no 1521 water.
Orientation: the Spanish divisions converge on the island city from W (Alvarado, Tacuba causeway, facing east),
S (Olid at Coyoacan, then Sandoval from Iztapalapa, facing north); brigantines operate on the lake between.
The Mexica hold the island, fighting outward; Tlatelolco lies north of Tenochtitlan.
Sources: Wikipedia, Fall of Tenochtitlan (sections on preparations, first battles, advance, last stand).
"""
from pipeline.map_stories.geo import ellipse
from pipeline.map_stories.layout import Story, ent, local_frame, when

ANCHOR = (-99.13143, 19.43506)
P = local_frame(ANCHOR)

TACUBA = P(-6220, 2260)
CHAPUL = P(-4770, -1590)
ISLAND = ellipse(P(-200, 600), 1700, 1900, 0, 28)
TACUBA_CW = [P(-1300, 300), P(-3000, 900), P(-4800, 1800), TACUBA]
SOUTH_CW = [P(0, -1100), P(-200, -3000), P(-300, -4500), P(-1700, -7000), P(-3200, -9400)]
IZTA_CW = [P(-300, -4500), P(1500, -6500), P(4080, -8460)]
NORTH_CW = [P(-400, 2300), P(600, 4000), P(1650, 5970)]
AQUEDUCT = [CHAPUL, P(-3000, -900), P(-1300, -300)]


def build() -> dict:
    st = Story()
    mx = lambda t: t  # noqa: E731

    st.step("preparations", "Cortes builds a fleet at Texcoco", "Dec 1520 - May 1521", """
        After the flight of the Noche Triste, Cortes regrouped in Tlaxcala and planned to trap and besiege the
        Mexica in their capital. Martin Lopez had thirteen brigantines built in pieces and carried to Texcoco, where
        they were assembled and launched into the lake. At Texcoco Cortes replaced the ruler Coanacotzin with
        Ixtlilxochitl II, and Chalco, Tlalmanalco and other towns came over. The Spaniards counted about 84 horsemen,
        some 194 crossbowmen and gunners and 650 foot, with Tlaxcalan and other allies in the tens of thousands.""",
        date=when(1520, 12, end=(1521, 5)), light="day")
    # Texcoco itself (P625 -98.89667, 19.52944) lies ~27 km ENE, beyond the frame: the launched fleet waits on the lake.
    st.put("brigs", at=P(9000, 3800), label="13 brigantines", frame=False, strength_n=13, conjectural=True)
    st.put("mx-main", at=P(0, 0), facing=0, width=1000, depth=700, label="Tenochtitlan garrison", strength_n=80000)
    st.put("mx-tlat", at=P(-590, 1810), facing=0, width=500, depth=400, label="Tlatelolco")
    st.put("mx-canoes", at=P(1800, 300), facing=90, width=900, depth=200, label="War canoes", strength_n=400)

    st.step("camps", "Three causeway camps", "22 May 1521", """
        Cortes divided his land forces into three, which took up their positions on 22 May. Alvarado took 30
        horse, 18 crossbowmen and arquebusiers, 150 foot and some 8,000 Tlaxcalans to Tacuba; Olid took 30 horse,
        20 crossbowmen and arquebusiers, 175 foot and 8,000 Tlaxcalans to Coyoacan; Sandoval took 24 horse, 14
        arquebusiers and crossbowmen, 150 foot and 8,000 men of Chalco and Huejotzingo to Iztapalapa. Cortes
        himself kept command of the brigantines. The island city, linked to the shore only by its causeways, was
        about to be shut in.""", date=when(1521, 5, 22), light="day")
    st.put("alv", at=P(-6000, 2200), facing=90, width=90, depth=40, label="Alvarado (c. 200)", strength_n=200)
    st.put("alv-al", at=P(-6200, 2330), facing=90, width=250, depth=60, label="Tlaxcalan allies", strength_n=8000)
    st.put("olid", at=P(-3200, -9250), facing=0, width=100, depth=40, label="Olid (c. 225)", strength_n=225)
    st.put("olid-al", at=P(-3100, -9550), facing=0, width=250, depth=60, label="Olid's allies", strength_n=8000)
    st.put("sand", at=P(4080, -8300), facing=315, width=90, depth=40, label="Sandoval (c. 190)", strength_n=190)
    st.put("sand-al", at=P(4250, -8500), facing=315, width=250, depth=60, label="Chalca, Huejotzinca", strength_n=8000)

    st.step("chapultepec", "The aqueduct is cut", "late May 1521", """
        Alvarado and Olid first marched to Chapultepec, where springs supplied much of the city's water by
        aqueduct, and broke the supply. They then tried to push onto the Tlacopan causeway, but a hard
        counterattack from both causeway and lake threw them back. The first assault showed what the causeways
        meant: broken by bridges and gaps, with canoes free to strike either flank.""", date=when(1521, 5, 26), light="day")
    st.put("olid", at=P(-4400, -1800), facing=90, move="march", conjectural=True)
    st.put("olid-al", at=P(-4600, -1900), facing=90, move="march", conjectural=True)
    st.put("alv", at=P(-4600, 1800), move="advance", state="engaged")
    st.put("alv-al", at=P(-4850, 1750), move="advance", state="engaged")
    st.put("mx-canoes", at=P(-3500, 1500), facing=270, move="attack", state="engaged", width=600,
           via=[P(1200, 2900), P(-1800, 3200)])
    st.note(CHAPUL, "Springs cut off", "event")
    st.note(P(-3800, 1400), "Tlacopan assault thrown back", "clash")

    st.step("lake", "The first battle on the lake", "late May - June 1521", """
        Cortes launched the brigantines against more than a thousand canoes. A favourable breeze rose and his
        sloops overturned many canoes, killing or capturing many of their crews. Camped with Olid's forces, he
        then cut an opening in the causeway so the vessels could guard the troops on both sides, and shared them
        out: four to Alvarado, six to Olid, and two to Sandoval on the Tepeaquilla (Tepeyac) causeway to the
        north. After this, the Mexica could no longer attack from their canoes on the side opposite the brigantines.""",
        date=when(1521, 5, 26, end=(1521, 6)), light="day")
    st.put("brigs", at=P(1600, -2500), facing=270, move="sail", frame=True, state="engaged")
    st.put("mx-canoes", at=P(800, -1900), move="sail", state="wavering", facing=90, via=[P(-2300, -1900)])
    st.put("olid", at=P(-500, -4900), facing=0, move="march", state="ready", conjectural=True,
           via=[P(-3200, -9300), P(-1700, -7000)])
    st.put("olid-al", at=P(-700, -5200), facing=0, move="march", state="ready", conjectural=True,
           via=[P(-3200, -9500), P(-1700, -7100)])
    st.hide("sand")  # to the Tepeaquilla causeway; route not recorded
    st.hide("sand-al")
    st.put("alv", state="ready")
    st.put("alv-al", state="ready")
    st.note(P(-90, -1900), "Causeway breached for ships", "event")

    st.step("causeways", "Fighting along the causeways", "June 1521", """
        The Spaniards tried to attack by day and withdraw at night, but the Mexica reoccupied abandoned bridges at
        once. Cortes therefore had his forces hold the causeways at night, the horsemen sleeping there with their
        horses saddled and bridled. The Mexica dug pits in the shallows and planted hidden stakes, and caught two
        launches in an ambush, killing their captains. Cortes answered with a counter-ambush of six launches,
        after which the Mexica brought in food and water less openly, and several lakeside towns, Iztapalapa
        among them, made peace.""", date=when(1521, 6), light="day")
    st.put("alv", at=P(-3200, 1050), move="advance", state="engaged", width=100, depth=45)
    st.put("alv-al", at=P(-3500, 1100), move="advance", state="engaged")
    st.put("olid", at=P(-300, -3600), move="advance", state="engaged", width=100, depth=45)
    st.put("olid-al", at=P(-300, -3900), move="advance", state="engaged")
    st.put("sand", at=P(190, 3300), facing=180, state="engaged", conjectural=True)
    st.put("sand-al", at=P(335, 3550), facing=180, state="engaged", conjectural=True)
    st.put("brigs", at=P(-2000, -1200), facing=0, move="blockade", state="ready")
    st.put("mx-canoes", at=P(-1200, -1700), facing=180, state="ready", width=400, move="sail")
    st.note(P(-1600, -1500), "Stake ambush takes two launches", "death")

    st.step("stjohn", "The day of St John", "late June 1521", """
        On the feast of St John Cuauhtemoc struck all three camps together. At the Tacuba causeway Alvarado
        charged his horse across a gap; canoes filled it behind him, and he was wounded, with five men dragged
        to the temple. Cortes then pushed a simultaneous attack toward the market square, but left a channel
        unfilled; a Mexica counterattack wounded him, nearly took him, killed Olea and Guzman who gave their lives
        for him, and seized sixty-five Spaniards. Their sacrifice was watched from the camps.""",
        date=when(1521, 6, 24), light="day")
    st.put("mx-main", at=P(-200, -1000), width=700, depth=500, move="attack", state="engaged")
    st.put("olid", state="engaged")
    st.put("alv", state="engaged")
    st.put("olid", at=P(-300, -3950), move="retreat", state="engaged")
    st.put("olid-al", at=P(-300, -4250), move="retreat", state="wavering")
    st.note(P(-3200, 1050), "Alvarado wounded at the gap", "death")
    st.note(P(-150, -1150), "Cortes wounded; 65 captured", "capture")

    st.step("attrition", "Allies depart, famine begins", "late June - July 1521", """
        After the defeat, most Spanish allies went home: of some 24,000, only 200 remained in the three camps.
        Cortes changed method: each district captured was razed and its rubble used to fill canals and gaps,
        letting foot and horse fight in formation instead of hand to hand in the streets. The launches, having
        found a way to break the stakes, had the freedom of the lake. When the prophecy that the Spaniards would
        die in ten days failed, many allies returned. In the city famine set in; famine and smallpox had already
        killed thousands, and many who drank brackish water fell ill with dysentery.""", date=when(1521, 7), light="day")
    st.put("alv", at=P(-2300, 700), move="advance", state="engaged", width=100, depth=45)
    st.put("alv-al", at=P(-2600, 750), move="advance", state="engaged")
    st.put("olid", at=P(-300, -2200), move="advance", state="engaged")
    st.put("olid-al", at=P(-300, -2500), move="advance", state="engaged")
    st.put("mx-main", at=P(-100, -300), width=800, depth=500, state="engaged", move="retreat")
    st.put("sand", at=P(10, 3000), move="advance", facing=180)
    st.put("sand-al", at=P(190, 3300), facing=180, move="advance")
    st.note(P(-200, -400), "Famine and disease in the city", "event")

    st.step("closing", "Into the city", "July 1521", """
        With the brigantines free on the lake and all three causeways held, the Spaniards advanced into the main
        quarters. When Cuauhtemoc's allies in Matlazingo, Malinalco and Tulapa struck at the Spaniards from the
        rear, Cortes sent Andres de Tapia and Sandoval with horse and foot to help his allies against them, and
        tributaries that tried to send help to the city were crushed. Cuauhtemoc retained the support of
        Tlatelolco, but little outside help reached him.""", date=when(1521, 7, 20), light="day")
    st.put("alv", at=P(-1500, 450), move="advance")
    st.put("alv-al", at=P(-1800, 500), move="advance")
    st.put("olid", at=P(-300, -1200), move="advance")
    st.put("olid-al", at=P(-300, -1500), move="advance")
    st.put("sand", at=P(-150, 2700), facing=180, move="advance")
    st.put("sand-al", at=P(0, 2950), facing=180, move="advance")
    st.put("mx-main", at=P(-100, 100), width=700, depth=500)
    st.put("brigs", at=P(2200, 700), facing=0, move="sail", via=[P(-300, -2100), P(1900, -1500)])

    st.step("tlatelolco", "Advance on the Tlatelolco market", "August 1521", """
        Cortes ordered all three camps toward the great market at Tlatelolco. Alvarado's men reached it first,
        and Gutierrez de Badajoz climbed the temple, set it alight and planted Spanish banners. Cortes and
        Sandoval joined them after four more days of fighting. Tlatelolco refused to switch sides, and the
        Mexica still performed their rites; while the fighting raged, seventy Spanish prisoners were sacrificed
        at the altar of Huitzilopochtli.""", date=when(1521, 8), light="day")
    st.put("alv", at=P(-900, 1500), move="attack", facing=45)
    st.put("alv-al", at=P(-1200, 1450), move="attack", facing=45)
    st.put("olid", at=P(-300, -200), move="advance", state="engaged")
    st.put("olid-al", at=P(-300, -500), move="advance", state="engaged")
    st.put("sand", at=P(0, 2400), move="attack", facing=180)
    st.put("sand-al", at=P(150, 2700), move="attack", facing=180)
    st.put("mx-tlat", state="engaged")
    st.hide("mx-canoes")
    st.put("mx-main", at=P(-300, 800), width=500, depth=400, state="wavering", move="retreat")
    st.note(P(-590, 1810), "Temple burned, banners raised", "event")

    st.step("laststand", "The last stand and the flight", "c. 12-13 August 1521", """
        The Mexica could fight no more, and after discussions with the nobles Cuauhtemoc began talks with the
        Spaniards. After several failed peace overtures, Cortes ordered Sandoval to attack the part of the city
        where the ruler had withdrawn. Hundreds of canoes crowded
        the lake in flight, and the brigantines closed in. Cuauhtemoc tried to escape with family and
        valuables in fifty canoes, but was taken by Sandoval's launches and brought to Cortes.""", date=when(1521, 8, 13), light="day")
    st.put("mx-main", state="routed", move="retreat", at=P(-250, 1300), width=500)
    st.put("mx-tlat", state="routed")
    st.put("mx-canoes", at=P(1200, 2000), facing=90, move="rout", state="routed", width=700, start=P(-200, 2400))
    st.put("brigs", at=P(1000, 2300), facing=0, move="attack", state="engaged")
    st.put("cuauh", at=P(-200, 1700), label="Cuauhtemoc", frame=True)
    st.put("cuauh", at=P(1000, 2100), move="flee" if False else "rout")
    st.note(P(1000, 2100), "Cuauhtemoc captured on the lake", "capture")

    st.step("surrender", "The surrender and its cost", "13 August 1521", """
        The Mexica surrendered on 13 August. Cortes demanded the gold lost on the Noche Triste; under torture
        Cuauhtemoc and the lord of Tacuba confessed to dumping gold and jewels into the lake, but little gold
        remained. Tens of
        thousands of inhabitants were dead or captive, and the survivors marched out of the city over the next
        three days. The Spaniards' native allies, primarily Tlaxcalans, went on attacking after the surrender,
        slaughtering thousands of the remaining civilians, women and children among them, and looting the city;
        Cortes wrote to Charles V that he could not restrain them. Almost all the Aztec nobility were dead; the
        empire was gone, and New Spain rose on its ruins.""",
        date=when(1521, 8, 13), light="dusk")
    st.put("alv", at=P(-700, 1300), state="ready", facing=90)
    st.put("sand", at=P(500, 1800), state="ready", move="advance")
    st.put("olid", at=P(-300, 300), state="ready", facing=0)
    st.put("mx-main", state="destroyed")
    st.put("mx-tlat", state="destroyed")
    st.put("cuauh", at=P(1000, 2100), state="captured", by="sp")
    st.note(P(-100, 600), "City destroyed; tens of thousands dead or captive", "event")

    return st.doc(slug="siege-of-tenochtitlan", kind="siege",
        entity={"name": "Siege of Tenochtitlan", "wikidata": "Q593267"},
        title="Siege of Tenochtitlan", date_label="26 May - 13 August 1521", year=1520,
        intro="""In 1521 Hernan Cortes and his native allies besieged Tenochtitlan, the capital of the Mexica, an island
            city in Lake Texcoco joined to the shore by three causeways. After the disaster of the Noche Triste, Cortes
            rebuilt his force around Tlaxcala, won over lakeshore peoples, and had thirteen brigantines built to
            contest the water. The siege opened in late May with three land divisions at Tacuba, Coyoacan and
            Iztapalapa. It lasted roughly eighty days, through desperate fights on the causeways, a near disaster
            in late June, famine and smallpox in the city, and a final push to Tlatelolco. It ended with the
            capture of Cuauhtemoc on 13 August.""",
        outcome="Spanish and Tlaxcalan victory: Tenochtitlan fell, the Aztec Empire ended and New Spain began.",
        uncertainty="""Causeway routes, the island outline, the aqueduct and interim positions are conjectural. The siege is dated 26 May to 13 August, but its start is
            also put at 10 May and its length at over 90 days or eight months. A causeway defeat with Spaniards
            captured and sacrificed is dated 30 June, after St John's day. Sandoval, placed at Iztapalapa and then on
            the Tepeaquilla causeway, is also said to have held the eastern approach; his route between them is not
            recorded. Allies: 50,000 to 200,000, up to 200,000 over the whole three-year conquest, and 20,000 in the
            muster before the siege. Horse: 84 in that muster, 86 in other counts. Canoes: 400 war canoes, but
            more than a thousand in the first lake battle. Spanish dead in the siege: over 100, though some
            reports say forty; 450 to 860 Spaniards and 20,000 allies are also given, and about 860 Spaniards and
            20,000 Tlaxcalans for all fighting in the region, 1519-1521. Mexica losses, given
            without a named authority: 100,000 killed in action, at least 40,000 civilians killed and captured, and 100,000 to
            240,000 dead in the whole campaign. Israel Charney, John C. Cox and Norman Naimark, among others,
            consider the siege a genocide. Most first-hand accounts are Spanish, chiefly Cortes's letters and
            Bernal Diaz's history; Spanish and indigenous accounts alike have biases and exaggerations.""",
        sources=[{"title": "Fall of Tenochtitlan - Wikipedia", "url": "https://en.wikipedia.org/wiki/Fall_of_Tenochtitlan", "kind": "web"}],
        sides=[
            {"id": "sp", "name": "Spanish and allies", "color": "#b91c1c",
             "polity": {"name": "Spanish Empire", "wikidata": "Q80702"},
             "commanders": [{"name": "Hernan Cortes", "wikidata": "Q7326", "role": "commander"},
                            {"name": "Pedro de Alvarado", "wikidata": "Q210900", "role": "Tacuba division"},
                            {"name": "Cristobal de Olid", "wikidata": "Q550491", "role": "Coyoacan division"},
                            {"name": "Gonzalo de Sandoval", "wikidata": "Q1374269", "role": "Iztapalapa division"}],
             "strength": "900-1,300 Spaniards, 86 horse, 13 brigantines, 50,000-200,000 allies",
             "losses": "over 100 Spaniards in the siege (some reports as few as 40; 450-860 in other counts); thousands of allies"},
            {"id": "mx", "name": "Mexica", "color": "#0f766e",
             "polity": {"name": "Aztec Empire", "wikidata": "Q2608489"},
             "commanders": [{"name": "Cuauhtemoc", "wikidata": "Q297050", "role": "tlatoani"}],
             "strength": "c. 80,000 warriors, 400 canoes",
             "losses": "c. 100,000 killed in action, 300 canoes sunk; at least 40,000 civilians killed and captured"}],
        units=[
            {"id": "brigs", "side": "sp", "kind": "fleet", "label": "13 brigantines", "strength": "13 vessels"},
            {"id": "alv", "side": "sp", "kind": "infantry", "label": "Alvarado's Spaniards", "strength": "c. 200"},
            {"id": "alv-al", "side": "sp", "kind": "light_infantry", "label": "Tlaxcalan allies", "strength": "c. 8,000"},
            {"id": "olid", "side": "sp", "kind": "infantry", "label": "Olid's Spaniards", "strength": "c. 225"},
            {"id": "olid-al", "side": "sp", "kind": "light_infantry", "label": "Olid's allies", "strength": "c. 8,000"},
            {"id": "sand", "side": "sp", "kind": "infantry", "label": "Sandoval's Spaniards", "strength": "c. 190"},
            {"id": "sand-al", "side": "sp", "kind": "light_infantry", "label": "Chalca, Huejotzinca", "strength": "c. 8,000"},
            {"id": "mx-main", "side": "mx", "kind": "light_infantry", "label": "Tenochtitlan garrison", "strength": "c. 80,000"},
            {"id": "mx-tlat", "side": "mx", "kind": "light_infantry", "label": "Tlatelolco"},
            {"id": "mx-canoes", "side": "mx", "kind": "fleet", "label": "War canoes", "strength": "400"},
            {"id": "cuauh", "side": "mx", "kind": "commander", "label": "Cuauhtemoc"}],
        terrain=[
            {"id": "island", "kind": "island", "label": "Island city (outline)", "area": ISLAND, "conjectural": True},
            {"id": "cw-tacuba", "kind": "road", "label": "Tacuba causeway", "line": TACUBA_CW, "conjectural": True},
            {"id": "cw-south", "kind": "road", "label": "Coyoacan causeway", "line": SOUTH_CW, "conjectural": True},
            {"id": "cw-izta", "kind": "road", "label": "Iztapalapa causeway", "line": IZTA_CW, "conjectural": True},
            {"id": "cw-north", "kind": "road", "label": "Tepeyac causeway", "line": NORTH_CW, "conjectural": True},
            {"id": "aqueduct", "kind": "road", "label": "Chapultepec aqueduct", "line": AQUEDUCT, "conjectural": True},
            {"id": "templo", "kind": "site", "label": "Templo Mayor", "at": P(0, 0)},
            {"id": "tlat", "kind": "site", "label": "Tlatelolco market", "at": P(-590, 1810)},
            {"id": "chap", "kind": "site", "label": "Chapultepec", "at": CHAPUL},
            {"id": "tacuba", "kind": "town", "label": "Tacuba", "at": TACUBA}])
