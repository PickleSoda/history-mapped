"""Battle of Saipan, 15 June - 9 July 1944 - map story builder.

Anchors (places/research): Charan Kanoa [145.7017, 15.1489], Garapan, Mount Tapochau peak, Aslito Field,
Nafutan Point, Lake Susupe, Tanapag, Flores Point, Makunsha, Banzai Cliff all from `places`.
Orientation: the landing is from the west; the Marines face east on the beaches (south of Garapan), then
everything turns north. Japanese defenders face west at the beaches, then south-west on the central line
(Garapan - Mount Tapochau - Magicienne Bay), finally south from Makunsha/Tanapag. Death Valley, the exact line
trace, the ridge between Tapochau and Marpi and unit centres are reconstructed (conjectural).
Sources: Wikipedia, Battle of Saipan (sections on forces, D-Day, southern, central and northern Saipan).
"""
from pipeline.map_stories.geo import bearing, distance, ellipse, local, mid, offset
from pipeline.map_stories.layout import Story, ent, local_frame, when

ANCHOR = (145.7017, 15.1489)  # Charan Kanoa
P = local_frame(ANCHOR)


def Q(lon, lat):
    e, n = local((lon, lat), ANCHOR)
    return P(e, n)


def fr(a, b, depth=300):
    """A front from a (the troops' left) to b (their right): at, facing, width, depth."""
    m = mid(a, b)
    return dict(at=m, facing=round((bearing(a, b) - 90) % 360), width=round(distance(a, b)), depth=depth)


GARAPAN = (145.7209, 15.2071)
TAPOCHAU = (145.7437, 15.1862)
ASLITO = (145.7321, 15.1187)
NAFUTAN = (145.7461, 15.0911)
TANAPAG = (145.7548, 15.2384)
MAKUNSHA = (145.7734, 15.2489)
FLORES = (145.7409, 15.2319)
BANZAI = (145.7991, 15.2773)
MARPI_PEAK = (145.8071, 15.2769)
SUSUPE = (145.7122, 15.1522)
MAGICIENNE = (145.755, 15.161)  # head of the bay on the coast ring, conjectural point


def build() -> dict:
    st = Story()

    # ---- 1. bombardment ----
    st.step("approach", "The fleet closes on Saipan", "11-14 June 1944",
            """More than 500 ships and some 300,000 men sailed from Hawaii, calling at Eniwetok and Kwajalein, bound for Saipan,
            the first objective in the Marianas. Japan meant to defend it on the western beaches south of Garapan, where
            pennants had been set out to range the guns, but American intelligence had guessed at only 15,000 to 18,000 defenders;
            there were nearly 32,000. From 11 June carrier aircraft and from 13 June battleships pounded the island. The two Marine
            divisions, which had met at Eniwetok on 7-8 June, came on in their transports, with the 27th Infantry Division held as reserve.""",
            date=when(1944, 6, 11, end=(1944, 6, 14)), light="day")
    st.put("us-fleet", at=P(-5200, 300), facing=90, label="Invasion fleet", frame=False)
    st.put("us-2mar", at=P(-3000, 1300), facing=90, width=1800, depth=300, label="2nd Marine Div (embarked)", conjectural=True)
    st.put("us-4mar", at=P(-3000, -1900), facing=90, width=3000, depth=300, label="4th Marine Div (embarked)", conjectural=True)
    st.put("jp-beach", at=P(-100, -600), facing=270, width=5200, depth=250, label="Beach defences", conjectural=True)
    st.put("jp-guns", at=Q(145.724, 15.158), facing=270, width=3000, depth=300, label="Guns on the heights", conjectural=True)
    st.put("jp-43rd", at=Q(145.745, 15.17), facing=270, width=2000, depth=400, label="43rd Division (inland)", conjectural=True)
    st.put("jp-navy", at=Q(145.722, 15.2), facing=270, width=1200, depth=250, label="Naval troops", conjectural=True)
    st.note(P(150, -1500), "Ranging pennants on the beaches", "label")

    # ---- 2. D-Day ----
    st.step("dday", "D-Day: the landings at Charan Kanoa", "15 June, from about 08:40",
            """After a morning bombardment from ships and aircraft, about 700 amphibious vehicles carried the V Amphibious Corps ashore. The 2nd Marine Division
            came in on Red and Green beaches at Charan Kanoa, the 4th Marine Division on Blue and Yellow beaches to the south. About
            8,000 men were ashore within twenty minutes, but Japanese artillery and mortars on the high ground hit them hard. The Americans
            suffered more than 2,000 casualties, and about 40% of the amphibious craft engaged were destroyed or damaged. By evening the beachhead was
            around 9 km wide and 1 km deep, two thirds of the planned size, with a wide gap just north of Charan Kanoa.""",
            date=when(1944, 6, 15), light="day")
    st.put("us-2mar", at=P(250, 1300), move="landing", state="engaged", label="2nd Marine Division")
    st.put("us-4mar", at=P(250, -1900), move="landing", state="engaged", label="4th Marine Division", width=3200, depth=450)
    st.put("jp-beach", state="engaged")
    st.put("jp-guns", state="engaged")
    st.note(P(200, 250), "Gap between the divisions", "label")
    st.note(P(-500, 900), "Over 2,000 casualties on D-Day", "clash")

    # ---- 3. night counterattacks / tanks ----
    st.step("night", "Night attacks and the tank assault", "15-17 June",
            """Saito threw small, badly coordinated units at the beachhead through the first night; tanks, artillery and star shells from
            the warships beat them off. On 16 June Holland Smith landed two regiments of the 27th Infantry Division and proposed putting off
            the Guam landing set for 18 June. That night about 35 Japanese tanks and 1,000 soldiers struck north of Charan Kanoa. Naval troops that were meant
            to join in never came. Bazookas, 37 mm guns, Shermans and self-propelled howitzers knocked out around 31 tanks.""",
            date=when(1944, 6, 15, end=(1944, 6, 17)), light="night")
    st.put("jp-tanks", at=Q(145.724, 15.176), facing=250, width=900, depth=150, label="Tank attack, 35 tanks", strength_n=1000, conjectural=True)
    st.put("jp-tanks", at=P(900, 1050), move="attack", state="engaged", conjectural=True)
    st.put("us-27div", at=P(-3000, -200), facing=90, width=1400, depth=300, label="27th Div (landing 16 June)", conjectural=True, frame=False)
    st.put("us-2mar", state="engaged")
    st.note(P(900, 1300), "c. 31 tanks knocked out", "clash")

    # ---- 4. Aslito and Nafutan ----
    st.step("aslito", "Aslito Field falls; Nafutan sealed off", "17-19 June",
            """The 2nd Marine Division cleared the area round Lake Susupe, while the 4th pushed east and reached the far coast, cutting off
            the southeast tip. On 18 June the 27th Infantry Division took Aslito Field as the Japanese fell back on Nafutan Point. Smith
            had thought 300 men held the point; there were over 1,000, and the fight there lasted more than a week. By 19 June the Japanese
            garrison had shrunk by about half and Saito pulled back to a new line in the centre of the island. The Americans had by then
            suffered over 6,000 casualties.""",
            date=when(1944, 6, 17, end=(1944, 6, 19)), light="day")
    st.put("us-4mar", at=Q(145.736, 15.135), facing=0, width=1400, depth=350, move="advance", state="ready", conjectural=True)
    st.put("us-27div", at=Q(145.727, 15.126), facing=180, width=1600, depth=300, move="landing", state="ready", frame=True, conjectural=True,
           label="27th Infantry Division")
    st.put("us-nafutan", at=Q(145.74, 15.108), facing=180, width=900, depth=200, label="27th Div regiment at Nafutan", conjectural=True)
    st.put("jp-nafutan", at=Q(145.746, 15.094), facing=0, width=600, depth=150, label="Nafutan garrison, 1,000+", strength_n=1000, state="engaged", conjectural=True)
    st.put("us-nafutan", state="engaged")
    st.put("us-2mar", at=Q(145.713, 15.166), facing=0, width=1400, depth=300, move="advance", state="ready", conjectural=True)
    st.put("jp-guns", state="wavering")
    st.hide("jp-beach")
    st.hide("jp-tanks")
    st.put("jp-43rd", at=Q(145.742, 15.19), facing=225, move="retreat", state="ready")
    st.put("jp-navy", state="ready")
    st.note(ASLITO, "Aslito Field taken 18 June", "capture")

    # ---- 5. central line ----
    st.step("central-line", "Saito's line across the island", "19-22 June",
            """With the beaches lost, Saito drew a line from Garapan on the west coast across the southern slopes of Mount Tapochau to
            Magicienne Bay on the east. It held most of the high ground, from which the Japanese could watch American movements, and the
            slopes were full of caves hidden by brush. Holland Smith landed the last regiment of the 27th Division on 20 June and prepared a frontal
            assault with all three divisions. It began on 22 June, with the Marines on each coast and the Army division ordered into the
            hilly ground between them.""",
            date=when(1944, 6, 19, end=(1944, 6, 22)), light="day")
    st.put("jp-43rd", **fr(MAGICIENNE, GARAPAN, 450), label="43rd Div main line", move="retreat", conjectural=True)
    st.put("us-2mar", at=Q(145.72, 15.178), facing=40, width=1400, depth=300, move="advance", conjectural=True)
    st.put("us-27div", at=Q(145.73, 15.15), facing=45, width=1700, depth=300, move="advance", conjectural=True)
    st.put("us-4mar", at=Q(145.742, 15.158), facing=45, width=1200, depth=300, move="advance", conjectural=True)
    st.put("jp-nafutan", state="engaged")
    st.hide("jp-guns")
    st.put("jp-navy", at=Q(145.728, 15.214), facing=225, state="ready", move="retreat", conjectural=True)
    st.note(TAPOCHAU, "Mount Tapochau, 474 m", "label")

    # ---- 6. Death Valley ----
    st.step("death-valley", "Death Valley and Purple Heart Ridge", "22-24 June",
            """The Marines on the coasts gained ground, but the 27th Infantry Division started late and stalled in a valley below a low
            ridge held by about 4,000 Japanese, soon nicknamed Death Valley and Purple Heart Ridge. The American line bent into a
            horseshoe, opening gaps on the Marines' inner flanks and forcing them to halt. Holland Smith, a Marine, relieved the Army
            division's commander, Ralph Smith, which at once set off a controversy between the services. From 22 June P-47s flew from Aslito
            Field and XXIV Corps Artillery had 48 heavy guns in place.""",
            date=when(1944, 6, 22, end=(1944, 6, 24)), light="day")
    st.put("jp-deathvalley", at=Q(145.762, 15.188), facing=225, width=800, depth=400, label="Death Valley defenders, 4,000", strength_n=4000, state="engaged", conjectural=True)
    st.put("us-27div", at=Q(145.757, 15.179), facing=20, width=1200, depth=300, move="advance", state="engaged", conjectural=True)
    st.put("us-2mar", at=Q(145.722, 15.188), facing=20, width=1300, depth=300, move="advance", state="ready", conjectural=True)
    st.put("us-4mar", at=Q(145.77, 15.172), facing=30, width=1100, depth=300, move="advance", state="ready", conjectural=True)
    st.put("jp-43rd", **fr((145.748, 15.1705), GARAPAN, 450), state="engaged", conjectural=True)
    st.put("us-arty", at=Q(145.722, 15.138), facing=45, width=500, depth=150, label="XXIV Corps Artillery", conjectural=True)
    st.put("us-fleet", at=P(-4500, 3200), move="sail", frame=False)
    st.fire("us-arty", Q(145.76, 15.186), "48 heavy guns")
    st.note(Q(145.758, 15.183), "27th Div stalls in the valley", "clash")

    # ---- 7. Tapochau taken ----
    st.step("tapochau", "Mount Tapochau taken, Nafutan broken out", "25-30 June",
            """On 25 June the 2nd Marine Division won Mount Tapochau, the main observation post in the middle of the island, and the 4th
            Marine Division occupied most of the Kagman peninsula, which the Japanese had evacuated. About 500 Japanese broke out of Nafutan Point on the night of
            26 June, hit Aslito Field and were almost all killed by reserve Marines and gunners. Water and food were running out
            inside the caves, and on 27 June the 31st Army headquarters reported the island could not be held. On 28 June George Griner,
            sent from Hawaii, took over the 27th Division from the stand-in Sanderford Jarman, and on 30 June it cleared Death Valley. Saito's central line had broken.""",
            date=when(1944, 6, 25, end=(1944, 6, 30)), light="day")
    st.put("jp-nafutan", at=Q(145.735, 15.122), move="attack", state="destroyed", facing=330, label="Nafutan break-out, 500", conjectural=True)
    st.put("us-nafutan", at=Q(145.742, 15.1), facing=150, move="advance", state="ready", conjectural=True)
    st.put("us-2mar", at=Q(145.738, 15.193), facing=0, width=1500, depth=300, move="attack", state="engaged", conjectural=True)
    st.put("us-4mar", at=Q(145.773, 15.192), facing=0, width=1100, depth=300, move="advance", state="engaged", conjectural=True)
    st.put("us-27div", at=Q(145.762, 15.182), facing=45, width=1300, depth=300, move="attack", state="engaged", conjectural=True)
    st.put("jp-deathvalley", state="routed")
    st.put("jp-43rd", at=Q(145.755, 15.225), facing=200, width=3200, depth=300, move="retreat", state="wavering", conjectural=True)
    st.note(TAPOCHAU, "2nd Marine Div takes Tapochau, 25 June", "capture")
    st.note(Q(145.762, 15.193), "Death Valley cleared 30 June", "capture")

    # ---- 8. pursuit north ----
    st.step("pursuit", "Pursuit into northern Saipan", "1-6 July",
            """Saito hoped to hold a last line anchored on Tanapag and running southeast through Tarahoho to the east coast, but his army
            was falling apart; some men went north, others hid in caves or fought where they stood. The 2nd Marine Division took the
            ruins of Garapan and its harbour between 2 and 4 July. On 4 July the 27th Division reached the west coast at Flores
            Point, cutting off Japanese retreating from Garapan, while the 4th Marine Division swung northwest. Saito moved
            his final headquarters near Makunsha village, north of Tanapag. On 6 July he ordered a last gyokusai attack for the
            next day, and that night he took his own life.""",
            date=when(1944, 7, 1, end=(1944, 7, 6)), light="day")
    st.put("us-2mar", at=Q(145.719, 15.21), facing=0, move="advance", state="ready", conjectural=True)
    st.put("us-27div", at=Q(145.742, 15.225), facing=315, width=1200, depth=250, move="advance", state="ready", conjectural=True)
    st.put("us-4mar", at=Q(145.775, 15.22), facing=315, width=1500, depth=300, move="advance", state="ready", conjectural=True)
    st.put("jp-43rd", at=Q(145.775, 15.248), facing=190, width=1800, depth=300, move="retreat", state="wavering", conjectural=True)
    st.put("jp-navy", at=Q(145.762, 15.24), facing=200, state="wavering", move="retreat", conjectural=True, frame=True)
    st.put("jp-saito", at=list(MAKUNSHA), label="Saito's last headquarters", frame=True)
    for u in ("us-arty", "us-nafutan", "jp-nafutan", "jp-deathvalley"):
        st.hide(u)
    st.note(GARAPAN, "Garapan taken 2-4 July", "capture")

    # ---- 9. gyokusai ----
    st.step("gyokusai", "The last great charge", "7 July, at about 04:45",
            """At least 3,000 Japanese gathered near Makunsha: sailors, support troops, civilians and walking wounded, with three tanks,
            mortars and machine guns, though some carried only bayonets on sticks, knives or grenades tied to poles. It was the largest
            gyokusai charge of the Pacific War. Moving south down the Tanapag plain, at about 04:45 it struck two isolated battalions of the
            105th Infantry, a weak point in the American line, and overran them with some 900 casualties, 80% of their strength. The wave
            then swallowed two Marine artillery batteries and was stopped only by a hastily formed line round Tanapag village by late morning.""",
            date=when(1944, 7, 7), light="dawn")
    st.put("jp-gyokusai", at=Q(145.777, 15.248), facing=225, width=900, depth=300, label="Gyokusai charge, 3,000+", strength_n=3000, conjectural=True)
    st.put("jp-gyokusai", at=Q(145.758, 15.2405), move="charge", state="engaged", conjectural=True)
    st.put("us-105bn", at=Q(145.765, 15.243), facing=50, width=600, depth=200, label="105th Inf, two battalions", state="destroyed", conjectural=True)
    st.put("us-27div", at=Q(145.752, 15.236), facing=45, width=900, depth=250, move="advance", state="engaged", conjectural=True)
    st.hide("jp-43rd")
    st.hide("jp-navy")  # its sailors join the charge
    st.put("jp-saito", state="killed")
    st.note(Q(145.765, 15.243), "Two battalions overrun, 900 casualties", "death")
    st.note(TANAPAG, "Charge stopped at Tanapag by late morning", "event")
    st.note(MAKUNSHA, "Charge assembles", "event")

    # ---- 10. end ----
    st.step("secured", "The island is secured", "8-9 July",
            """The 27th Division, badly mauled, went into reserve on 8 July and the 2nd Marine Division swept the Tanapag plain for
            stragglers. The 4th Marine Division reached the west coast north of Makunsha and drove on towards Marpi Point. On the northern
            cliffs the Marines watched hundreds of civilians jump or be pushed to their deaths. On the evening of 9 July Turner declared the island secure, 24
            days into an operation he had expected to finish in a week. Saito's body was found on 11 July. Small groups kept up a guerrilla war in the caves for
            months.""",
            date=when(1944, 7, 8, end=(1944, 7, 9)), light="day")
    st.put("us-4mar", at=Q(145.797, 15.268), facing=0, width=1200, depth=300, move="advance", state="ready", conjectural=True)
    st.put("us-2mar", at=Q(145.772, 15.246), facing=0, width=1200, depth=300, move="advance", state="ready", conjectural=True)
    st.hide("us-105bn")
    st.put("us-27div", at=Q(145.738, 15.222), move="march", state="ready", conjectural=True)
    st.put("jp-gyokusai", state="destroyed")
    st.note(BANZAI, "Civilians die on the northern cliffs", "death")
    st.note(offset(MARPI_PEAK, 0, 700), "Island declared secure 9 July", "event")

    return st.doc(
        slug="battle-of-saipan", kind="battle",
        entity={"name": "Battle of Saipan", "wikidata": "Q700705"},
        title="Battle of Saipan", date_label="15 June - 9 July 1944", year=1944,
        intro="""In June 1944 the United States invaded Saipan, from which Japan ran the Mariana Islands of its South Seas
        Mandate, to win airfields from which new long-range bombers could reach the Japanese home islands. The assault
        landed two Marine divisions on the southwest beaches at Charan Kanoa on 15 June, and a third, Army division followed. Against
        them stood nearly 32,000 Japanese soldiers and sailors under Lieutenant General Yoshitsugu Saito, and some 26,000 to 28,000
        civilians lived on the island. The battle moved from the sugar-cane flatlands of the south through the cave-ridden slopes of Mount Tapochau to the
        northern cliffs, and ended in the biggest gyokusai charge of the Pacific War.""",
        outcome="American victory: Saipan was declared secure on 9 July, giving the United States bases within bomber range of Japan.",
        uncertainty="""Beach, Nafutan and village positions come from modern place coordinates; unit centres, the Japanese central line,
        Death Valley and the ridge to Marpi are conjectural reconstructions from written accounts, not from surveyed lines.
        Which regiment of the 27th Division was left at Nafutan, the exact path of each Marine division from 25 June to 6 July and where
        Japanese naval troops stood are not given, nor which Japanese units held the beaches. Counts of the assault force differ:
        over 60,000 troops assigned to the assault in one, about 71,000 in the assault force in another. Japanese dead are given both as
        over 25,000 buried by mid-August and as about 30,000 killed. Unit sizes follow the recorded strengths; their frontages are schematic.""",
        sources=[{"title": "Battle of Saipan - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Saipan", "kind": "web"}],
        sides=[
            {"id": "us", "name": "United States", "color": "#1d4ed8", "polity": {"name": "United States", "wikidata": "Q30"},
             "commanders": [{"name": "Richmond K. Turner", "wikidata": "Q728413", "role": "Northern Attack Force"},
                            {"name": "Holland Smith", "wikidata": "Q528235", "role": "Northern Troops and Landing Force"},
                            {"name": "Raymond Spruance", "wikidata": "Q316471", "role": "Fifth Fleet"}],
             "strength": "c. 71,000 assault troops", "losses": "c. 16,500 casualties: 3,100 killed, 13,000 wounded"},
            {"id": "jp", "name": "Empire of Japan", "color": "#b91c1c", "polity": {"name": "Empire of Japan"},
             "commanders": [{"name": "Yoshitsugu Saito", "wikidata": "Q3267616", "role": "43rd Division, senior army officer"},
                            {"name": "Chuichi Nagumo", "wikidata": "Q295839", "role": "Central Pacific Area Fleet"},
                            {"name": "Hideyoshi Obata", "wikidata": "Q705788", "role": "31st Army"}],
             "strength": "c. 31,600", "losses": "25,144+ dead buried by 15 August (c. 30,000 killed in all); 8,000-10,000 civilian deaths"},
        ],
        units=[
            {"id": "us-fleet", "side": "us", "kind": "fleet", "label": "Invasion fleet", "strength": "500+ ships"},
            {"id": "us-2mar", "side": "us", "kind": "infantry", "label": "2nd Marine Division", "strength": "c. 22,000", "strength_n": 22000},
            {"id": "us-4mar", "side": "us", "kind": "infantry", "label": "4th Marine Division", "strength": "c. 22,000", "strength_n": 22000},
            {"id": "us-27div", "side": "us", "kind": "infantry", "label": "27th Infantry Division", "strength": "c. 16,500", "strength_n": 16500},
            {"id": "us-nafutan", "side": "us", "kind": "infantry", "label": "27th Div regiment at Nafutan"},
            {"id": "us-arty", "side": "us", "kind": "artillery", "label": "XXIV Corps Artillery", "strength": "48 guns"},
            {"id": "us-105bn", "side": "us", "kind": "infantry", "label": "105th Inf, two battalions"},
            {"id": "jp-beach", "side": "jp", "kind": "infantry", "label": "Beach defences"},
            {"id": "jp-guns", "side": "jp", "kind": "artillery", "label": "Guns on the heights", "strength": "50+ pieces"},
            {"id": "jp-43rd", "side": "jp", "kind": "infantry", "label": "43rd Division"},
            {"id": "jp-navy", "side": "jp", "kind": "infantry", "label": "Naval troops", "strength": "c. 6,000"},
            {"id": "jp-tanks", "side": "jp", "kind": "heavy_cavalry", "label": "Tank attack, 35 tanks"},
            {"id": "jp-nafutan", "side": "jp", "kind": "infantry", "label": "Nafutan garrison"},
            {"id": "jp-deathvalley", "side": "jp", "kind": "infantry", "label": "Death Valley defenders"},
            {"id": "jp-gyokusai", "side": "jp", "kind": "infantry", "label": "Gyokusai charge"},
            {"id": "jp-saito", "side": "jp", "kind": "commander", "label": "Saito's headquarters"},
        ],
        terrain=[
            {"id": "tapochau", "kind": "hill", "label": "Mount Tapochau", "area": ellipse(TAPOCHAU, 900, 700)},
            {"id": "marpi-ridge", "kind": "ridge", "label": "Ridge to Mount Marpi", "conjectural": True,
             "line": [list(TAPOCHAU), [145.755, 15.215], [145.783, 15.245], list(MARPI_PEAK)]},
            {"id": "nafutan", "kind": "hill", "label": "Nafutan Point", "area": ellipse(NAFUTAN, 900, 700)},
            {"id": "aslito", "kind": "field", "label": "Aslito Field", "area": ellipse(ASLITO, 900, 500)},
            {"id": "susupe", "kind": "marsh", "label": "Lake Susupe", "area": ellipse(SUSUPE, 450, 350)},
            {"id": "death-valley", "kind": "label", "label": "Death Valley", "conjectural": True, "at": [145.758, 15.188]},
            {"id": "charan-kanoa", "kind": "town", "label": "Charan Kanoa", "at": list(ANCHOR)},
            {"id": "garapan", "kind": "town", "label": "Garapan", "at": list(GARAPAN)},
            {"id": "tanapag", "kind": "village", "label": "Tanapag", "at": list(TANAPAG)},
            {"id": "makunsha", "kind": "village", "label": "Makunsha", "at": list(MAKUNSHA)},
            {"id": "banzai", "kind": "label", "label": "Banzai Cliff", "at": list(BANZAI)},
        ],
    )
