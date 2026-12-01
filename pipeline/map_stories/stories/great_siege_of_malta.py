"""Great Siege of Malta, 18 May - 8 September 1565 - map story builder.

Anchors: Fort St Angelo (14.51842, 35.89181) is the origin; Fort St Elmo, Birgu, Senglea, Fort St Michael,
Marsaxlokk, Marsa, Mdina, Naxxar, St Paul's Bay and the San Pawl tat-Targa ridge come from `places`.
Orientation: the Knights hold the Birgu and Senglea peninsulas on the south-east side of the Grand Harbour
and Fort St Elmo at the tip of Mount Sciberras; the Ottomans come from the south (Marsa, Santa Margherita,
the Kalkara/Corradino heights) and from Sciberras in the north-west, so they face north-east / north.
Mount Sciberras outline, battery spots, the Marsa camp spread, the Mdina field and ridge are reconstructed (conjectural).
The relief force lands at St Paul's Bay in the north-west and marches south-east to Mdina, then fights facing east.

SUPPORT:
arrival: Great Siege of Malta > Arrival of the Ottomans; Great Siege of Malta > Armies
batteries: Great Siege of Malta > Arrival of the Ottomans; Great Siege of Malta > Capture of Fort St. Elmo
elmo-assaults: Great Siege of Malta > Capture of Fort St. Elmo
elmo-falls: Great Siege of Malta > Capture of Fort St. Elmo; Dragut > Siege of Malta and death
relief-small: Great Siege of Malta > Deliberation in Messina
sea-attack: Great Siege of Malta > The Senglea Peninsula
august-assault: Great Siege of Malta > St. Michael and Birgu; Great Siege of Malta > Fort St. Michael and Mdina
siege-engines: Great Siege of Malta > Fort St. Michael and Mdina
relief-lands: Great Siege of Malta > Gran Soccorso and battle in Mdina; Great Siege of Malta > Deliberation in Messina
mdina-battle: Great Siege of Malta > Gran Soccorso and battle in Mdina
withdrawal: Great Siege of Malta > Gran Soccorso and battle in Mdina; Great Siege of Malta > Aftermath
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (14.51842, 35.89181)
P = local_frame(ANCHOR)

SCIBERRAS = ellipse(P(-650, 600), 1000, 260, rotate=-35)
RIDGE_MDINA = ellipse(P(-6900, 3150), 900, 160, rotate=70)
MARSA_FLAT = ellipse(P(-2100, -950), 700, 350)


HARBOUR = ["ot-fleet", "ot-mustafa", "ot-batt-sciberras", "ot-batt-margherita", "ot-batt-senglea", "ot-janissaries", "ot-corsairs",
           "ot-boats", "ot-engines", "kn-elmo", "kn-birgu", "kn-senglea", "kn-michael", "kn-valette", "kn-ferry", "kn-guiral", "relief-small"]


def build() -> dict:
    st = Story()

    # ---- 1 arrival
    st.step("arrival", "The armada anchors", "18-22 May 1565", """
        The Ottoman fleet appears off Malta at dawn on 18 May but does not land at once. Over the next days it
        works along the southern coast and anchors in Marsaxlokk bay, roughly ten kilometres from the Grand
        Harbour. By most accounts, Balbi's in particular, Piyale Pasha wanted to shelter the fleet in Marsamxett,
        nearer the action, while Mustafa Pasha, commanding the land forces, meant to take Mdina first, then gave
        way; letters from spies in Constantinople suggest the plan had always been to take St Elmo first. The
        Knights, who had harvested the crops, even unripe grain, and poisoned the wells, hold Birgu, Senglea
        and Fort St Elmo. The Ottomans make their main camp at Marsa, and attacks on
        Birgu begin on 21 May and on Senglea a day later.""")
    st.put("ot-fleet", at=P(2300, -5700), facing=0, width=500, depth=250, shape="block")
    st.put("ot-army", at=P(-2100, -950), facing=60, width=500, depth=200, shape="block")
    st.put("kn-elmo", at=P(35, 1060), facing=220, width=140, depth=70, shape="block")
    st.put("kn-birgu", at=P(480, -420), facing=150, width=260, depth=90, shape="block")
    st.put("kn-senglea", at=P(-120, -560), facing=200, width=240, depth=90, shape="block")
    st.put("kn-michael", at=P(60, -800), facing=190, width=140, depth=60, shape="block")
    st.put("kn-valette", at=P(0, 0))
    st.put("ot-mustafa", at=P(-2100, -950))
    st.pin("ot-mustafa", "ot-army")
    st.note(P(2300, -5100), "Ottoman fleet anchors, Marsaxlokk", "event")
    st.note(P(-2100, -450), "Main camp at Marsa", "label")

    # ---- 2 batteries
    st.step("batteries", "Guns on the heights", "late May 1565", """
        The Ottomans emplace batteries on Santa Margherita hill and on the Sciberras peninsula, from where
        they can fire on Fort St Elmo and across the water at Birgu. Grand Master de Valette expects the
        enemy to need St Elmo to shelter the fleet in Marsamxett, so he sends reinforcements and half his heavy
        artillery there. About three dozen guns on Mount Sciberras open an unremitting bombardment on 27 May.
        Each night the wounded are ferried out and fresh men brought in across the harbour.""")
    st.put("ot-fleet", frame=False)
    st.put("ot-batt-sciberras", at=P(-300, 800), facing=40, width=260, depth=60, shape="block", conjectural=True)
    st.put("ot-batt-margherita", at=P(640, -1020), facing=340, width=240, depth=60, shape="block", conjectural=True)
    st.put("ot-janissaries", at=P(-420, 560), facing=30, width=200, depth=60, shape="block", conjectural=True)
    st.put("kn-elmo", state="engaged")
    st.put("ot-batt-sciberras", state="engaged")
    st.fire("ot-batt-sciberras", st.at("kn-elmo"))
    st.fire("ot-batt-margherita", st.at("kn-birgu"))
    st.note(P(-300, 1000), "Bombardment of St Elmo from 27 May", "clash")

    # ---- 3 elmo assaults
    st.step("elmo-assaults", "Assaults on Fort St Elmo", "3-16 June 1565", """
        On 3 June Janissaries seize the fort's ravelin and ditch. By 8 June the garrison sends word that
        the fort cannot be held, but the Grand Master answers that it must stand until help arrives. The
        Turks attack the damaged walls on 10 and 15 June and make an all-out assault on 16 June, in which
        even galley oarsmen and Maltese soldiers fight. Dragut, arrived from Tripoli, sets up batteries that
        threaten the ferry lifeline from Birgu.""")
    st.put("ot-janissaries", at=P(-60, 900), facing=20, width=200, depth=60, move="attack", state="engaged", conjectural=True)
    st.put("ot-corsairs", at=P(-260, 960), facing=30, width=180, depth=50, state="engaged", conjectural=True)
    st.put("ot-dragut", at=P(-500, 760))
    st.put("kn-ferry", at=P(250, 560), facing=0, width=60, depth=40, shape="block", conjectural=True)
    st.fire("ot-batt-sciberras", st.at("kn-ferry"))
    st.note(P(150, 1180), "All-out assault, 16 June", "clash")

    # ---- 4 falls
    st.step("elmo-falls", "St Elmo falls", "18-23 June 1565", """
        On 18 June Dragut is struck in the head in a trench emplacement; in one account by a piece of the
        trench struck off by a gun he had ordered lowered, in Bosio's by a shot from St Angelo. He dies on 23 June, the day the Turks
        take what remains of the fort and kill the defenders, more than 1,500 men, sparing nine captured Knights.
        A few Maltese escape by swimming. The fort has cost the Ottomans at least 6,000 men, half their
        Janissaries by one count. Piyale can now anchor his fleet in Marsamxett. De Valette answers the
        mutilation of dead Knights by beheading Turkish prisoners.""")
    st.put("kn-elmo", state="destroyed")
    st.put("ot-janissaries", at=P(35, 1090), move="attack", state="ready")
    st.put("ot-fleet", at=P(-1000, 1350), facing=180, width=300, depth=120, move="sail", conjectural=True, frame=True,
           via=[P(2800, -7900), P(5300, -8300), P(6800, -5000), P(6800, -2300), P(3600, 0), P(1500, 1400), P(700, 1900), P(-250, 1450)])
    st.hide("ot-dragut")
    st.note(P(35, 1250), "Fort St Elmo taken, 23 June", "capture")

    # ---- 5 small relief
    st.step("relief-small", "The small relief", "3 July 1565", """
        Viceroy García de Toledo of Sicily had persuaded Philip II to release an advance force of some
        600 men under Melchor de Robles. After several tries, the piccolo soccorso, ferried by Juan de Cardona,
        lands on 3 July and slips into Birgu, lifting spirits. It is too small to change the odds. Philip is
        wary of risking his new fleet, so the main relief waits in Sicily while the Ottomans ring Birgu and
        Senglea with about 65 siege guns.""")
    st.put("relief-small", at=P(1500, 1300), facing=200, width=80, depth=40, shape="block", conjectural=True)
    st.put("relief-small", at=P(380, -320), facing=150, move="landing", conjectural=True)
    st.put("ot-batt-senglea", at=P(-1200, -1050), facing=40, width=300, depth=60, shape="block", conjectural=True)
    st.put("ot-batt-sciberras", at=P(-700, 560), facing=100, width=300, depth=60, move="advance", conjectural=True)
    st.note(P(380, -120), "Robles' force enters Birgu", "event")

    # ---- 6 sea attack
    st.step("sea-attack", "The attack on Senglea", "15 July 1565", """
        Mustafa orders a double attack on the Senglea peninsula. About a hundred small boats, hauled across
        Mount Sciberras to avoid St Angelo's guns, carry some 1,000 Janissaries toward the promontory while
        the corsairs assault Fort St Michael by land. A defector has warned de Valette, who builds a palisade
        along the shore. A sea-level battery of five guns built by Chevalier de Guiral at the foot of St Angelo
        sinks all but one boat with two salvos, killing or drowning over 800. The land attack fails as defenders
        cross a floating bridge to St Michael.""")
    st.put("ot-boats", at=P(-900, 300), facing=190, width=240, depth=80, shape="block", conjectural=True)
    st.put("kn-guiral", at=P(-60, -90), facing=250, width=90, depth=30, shape="block", conjectural=True)
    st.put("ot-boats", at=P(-380, -300), move="landing", state="engaged", conjectural=True)
    st.put("kn-guiral", state="engaged")
    st.put("ot-corsairs", at=P(180, -1050), facing=350, width=240, depth=60, move="attack", state="engaged", conjectural=True)
    st.put("kn-michael", state="engaged")
    st.fire("kn-guiral", st.at("ot-boats"))
    st.note(P(-420, -260), "Boats sunk at point-blank range", "death")

    # ---- 7 august assault
    st.step("august-assault", "The August assaults", "19-21 August 1565", """
        The Turks keep up the bombardment and mount another major assault on Birgu on 19 to 21 August. What
        happened is unclear: Bradford has a mine breaching the walls and de Valette leading about a hundred men
        from the Piazza; Balbi says only that the Grand Master ran to the threatened post sword in hand; Bosio
        describes a panic when townsfolk saw Turkish standards, with no Turks inside. At some point in August
        the Council of Elders proposes retreating to St Angelo, and de Valette vetoes it.""")
    st.put("ot-army", at=P(500, -1400), facing=350, move="advance", state="engaged", conjectural=True)
    st.put("kn-birgu", state="engaged")
    st.pin("kn-valette", "kn-birgu")
    st.note(P(500, -600), "Assault on Birgu; accounts differ", "clash")

    # ---- 8 siege engines
    st.step("siege-engines", "Manta and siege tower", "late August 1565", """
        Towards the end of August, with the Ottomans growing desperate, they try to take Fort St Michael,
        first with a manta, a small shield-covered siege engine, then with a full siege tower. Both times
        Maltese engineers tunnel out through the rubble and destroy the machines with point-blank chain
        shot. Meanwhile García de Toledo, at a council in Messina on 15 August, has adopted Álvaro de Bazán's
        plan to land reinforcements quickly and withdraw; his fleet sails from Syracuse on 25 August with 8,000
        soldiers, but storms drive it back twice, the first time scattered to Trapani.""")
    st.put("ot-engines", at=P(70, -1000), facing=350, width=90, depth=50, shape="block", state="engaged", conjectural=True)
    st.put("kn-michael", state="engaged")
    st.fire("kn-michael", st.at("ot-engines"))
    st.note(P(70, -930), "Engines destroyed by chain shot", "death")

    # ---- 9 relief lands
    st.step("relief-lands", "The great relief lands", "early September 1565", """
        With weather turning, Mustafa orders a march on Mdina to winter there, but the city fires its guns at
        absurd range and the bluff frightens the demoralised Turks. By 8 September the Ottomans have embarked
        their artillery and are preparing to leave. García de Toledo lands 8,000 men at St Paul's Bay in the north of the island and returns to
        Sicily to fetch more. The Turks are confused, and Sande and Corgna lead the column with its
        supplies to Mdina. The besiegers have by now lost perhaps a third of their men to fighting and disease.""")
    for u in HARBOUR:
        st.put(u, frame=False)
    st.put("ot-army", at=P(-3800, -200), facing=270, move="march", state="ready", conjectural=True)
    st.put("relief-great", at=P(-10600, 5900), facing=150, width=300, depth=80, shape="block", conjectural=True)
    st.put("relief-great", at=P(-10200, 600), facing=170, move="march", conjectural=True)
    st.put("kn-mdina", at=P(-10480, -660), facing=90, width=120, depth=60, shape="block", conjectural=True)

    # ---- 10 mdina battle
    st.step("mdina-battle", "The fight before Mdina", "mid-September 1565", """
        Mustafa, learning that the relief is smaller than he feared and that its command is divided, readies
        10,000 men to catch it before it recovers. A Sardinian renegade tells the Christians. Della Corgna
        advises staying behind the walls, but Sande leads arquebusiers out to a hill near the city and reaches
        it first. The rest of the army joins. The fight is fierce under a hot sun until the veteran Spanish
        infantry break the Ottoman line and drive it to the shore.""")
    st.put("relief-great", at=P(-9600, 400), facing=90, width=360, depth=80, move="advance", state="engaged", conjectural=True)
    st.put("ot-field", at=P(-8500, 500), facing=270, width=440, depth=60, shape="block", state="engaged", conjectural=True)
    st.put("ot-army", at=P(-3800, -200))
    st.hide("ot-army")
    st.put("kn-mdina", state="engaged")
    st.fire("relief-great", st.at("ot-field"))
    st.note(P(-9000, 450), "Sande occupies the hill first", "clash")

    # ---- 11 withdrawal
    st.step("withdrawal", "The Ottomans embark", "mid-September 1565", """
        The Turks are routed to the beach, where the Christians cut down many in the water until Piyale's
        galleys cover the embarkation with their guns. On 13 September Mustafa orders all forces off the
        islands, leaving their heaviest baggage. García de Toledo, sighting the fleet with the third relief,
        lands it again in Sicily and chases the Ottomans with 50 galleys, but they have already scattered
        to Modon or home. Birgu and Senglea are essentially levelled, and the Knights have lost about a
        third of their number.""")
    st.put("ot-fleet", at=P(-4400, 6800), facing=0, width=500, depth=250, move="sail", conjectural=True, frame=True,
           via=[P(-250, 1450), P(200, 2100), P(-1000, 3000), P(-2300, 4300), P(-3400, 5600)])
    st.put("ot-field", at=P(-4800, 5700), facing=0, width=400, depth=60, move="rout", state="routed", conjectural=True)
    st.put("relief-great", at=P(-6200, 3000), facing=60, width=360, depth=80, move="pursuit", state="ready", conjectural=True)
    st.note(P(-4800, 6000), "Survivors embark under cover of galleys", "event")

    return st.doc(
        slug="great-siege-of-malta", kind="siege",
        entity={"name": "Great Siege of Malta", "wikidata": "Q58732"},
        title="Great Siege of Malta", date_label="18 May - 8 September 1565", year=1565,
        intro="""In 1565 an Ottoman armada under the joint command of the land commander Mustafa Pasha and the admiral
        Piyale Pasha, with the corsair Dragut joining from Tripoli, landed on Malta to destroy the Order of St John.
        Grand Master Jean de Valette held the fortified towns of Birgu and Senglea and Fort St Elmo with a garrison of
        roughly 6,100 people if militia, servants and galley slaves are counted. The Ottomans first took St Elmo, on
        23 June, at great cost, then broke their strength on the other forts. A Spanish-led relief from Sicily,
        landing in September, turned a failing siege into a retreat. The size of the besieging army is disputed,
        with contemporary estimates from 15,000-16,000 to about 48,000.""",
        outcome="The Ottomans withdrew in mid-September 1565; Malta and the Order survived, and Valletta was later built on Mount Sciberras.",
        uncertainty="""Contemporary figures for the Ottoman army differ: de Valette, four days into the siege, expected 15,000 to 16,000 soldiers to land, and after the siege wrote of 40,000 fighting men; Anastagi gives 22,000, Bosio about 30,000 and the knight Hipolito Sans about 48,000, a figure that may not be independent of Balbi's; a figure of 35,000 to 40,000 is also given. Ottoman dead are put at 35,000 (Balbi), 30,000 casualties including sailors (Bosio) and about 25,000 (several other sources). The defenders are given as 2,500, or 6,100 with militia, servants and galley slaves, and elsewhere as about 500 Knights with some 6,000 foot soldiers. Unit sizes shown are schematic. Battery positions, the Marsa camp, the outline of Mount Sciberras, the floating bridge and engines, the Mdina field and ridge, the embarkation beach and all marching and sailing routes are reconstructed. The September dates do not agree: the landing at St Paul's Bay is dated 7 September (and also 7 July), the siege is said to end on 8 September, Mustafa readies his men on the night of 10 September, and both the relief's stand on the San Pawl tat-Targa ridge at Naxxar and Mustafa's order to withdraw are dated 13 September; the day of the fight before Mdina is not given. Accounts of the 19-21 August assault (Bradford, Balbi, Bosio) differ, and Dragut's death is told in two versions. The siege tower is set against Fort St Michael in one account and has sharpshooters firing over the walls of Fort St Angelo in another.""",
        sources=[{"title": "Great Siege of Malta - Wikipedia", "url": "https://en.wikipedia.org/wiki/Great_Siege_of_Malta", "kind": "web"},
                 {"title": "Dragut - Wikipedia", "url": "https://en.wikipedia.org/wiki/Dragut", "kind": "web"}],
        sides=[
            {"id": "ot", "name": "Ottoman besiegers", "color": "#b91c1c",
             "polity": {"name": "Ottoman Empire", "wikidata": "Q12560"},
             "commanders": [{"name": "Piyale Pasha", "wikidata": "Q949051", "role": "admiral"},
                            {"name": "Mustafa Pasha", "role": "land commander"},
                            {"name": "Dragut", "wikidata": "Q367350", "role": "corsair commander, killed during the siege"}],
             "strength": "contemporary estimates range from 15,000-16,000 to about 48,000", "losses": "estimates range from about 25,000 to 35,000 dead"},
            {"id": "kn", "name": "Knights and Maltese", "color": "#1d4ed8",
             "polity": {"name": "Knights Hospitaller", "wikidata": "Q187549"},
             "commanders": [{"name": "Jean de Valette", "wikidata": "Q264097", "role": "Grand Master"},
                            {"name": "García de Toledo", "wikidata": "Q2428789", "role": "Viceroy of Sicily, relief fleet"},
                            {"name": "Álvaro de Sande", "wikidata": "Q3613440", "role": "relief commander"},
                            {"name": "Ascanio della Corgna", "wikidata": "Q3624796", "role": "relief commander"}],
             "strength": "about 6,100 including militia, servants and galley slaves", "losses": "at least 2,500"},
        ],
        units=[
            {"id": "ot-fleet", "side": "ot", "kind": "fleet", "label": "Ottoman fleet"},
            {"id": "ot-army", "side": "ot", "kind": "army", "label": "Main army, Marsa camp"},
            {"id": "ot-mustafa", "side": "ot", "kind": "commander", "label": "Mustafa Pasha"},
            {"id": "ot-batt-sciberras", "side": "ot", "kind": "artillery", "label": "Batteries, Mt Sciberras"},
            {"id": "ot-batt-margherita", "side": "ot", "kind": "artillery", "label": "Batteries, Santa Margherita"},
            {"id": "ot-batt-senglea", "side": "ot", "kind": "artillery", "label": "Batteries on the south heights"},
            {"id": "ot-janissaries", "side": "ot", "kind": "infantry", "label": "Janissaries"},
            {"id": "ot-corsairs", "side": "ot", "kind": "light_infantry", "label": "Corsairs"},
            {"id": "ot-dragut", "side": "ot", "kind": "commander", "label": "Dragut"},
            {"id": "ot-boats", "side": "ot", "kind": "transport", "label": "Small boats, c. 1,000 men"},
            {"id": "ot-engines", "side": "ot", "kind": "siege_engine", "label": "Manta and siege tower"},
            {"id": "ot-field", "side": "ot", "kind": "infantry", "label": "Field force, c. 10,000", "strength": "10,000 men readied"},
            {"id": "kn-elmo", "side": "kn", "kind": "infantry", "label": "Fort St Elmo garrison", "strength": "over 1,500 killed"},
            {"id": "kn-birgu", "side": "kn", "kind": "infantry", "label": "Birgu garrison"},
            {"id": "kn-senglea", "side": "kn", "kind": "infantry", "label": "Senglea garrison"},
            {"id": "kn-michael", "side": "kn", "kind": "infantry", "label": "Fort St Michael"},
            {"id": "kn-valette", "side": "kn", "kind": "commander", "label": "de Valette"},
            {"id": "kn-ferry", "side": "kn", "kind": "transport", "label": "Night ferry to St Elmo"},
            {"id": "kn-guiral", "side": "kn", "kind": "artillery", "label": "Guiral's sea battery", "strength": "5 cannon"},
            {"id": "relief-small", "side": "kn", "kind": "infantry", "label": "Robles' relief, c. 600", "strength": "c. 600"},
            {"id": "relief-great", "side": "kn", "kind": "infantry", "label": "Great relief, 8,000", "strength": "8,000"},
            {"id": "kn-mdina", "side": "kn", "kind": "infantry", "label": "Mdina garrison"},
        ],
        terrain=[
            {"id": "sciberras", "kind": "hill", "label": "Mount Sciberras", "area": SCIBERRAS, "conjectural": True},
            {"id": "marsa", "kind": "field", "label": "Marsa", "area": MARSA_FLAT, "conjectural": True},
            {"id": "ridge-mdina", "kind": "ridge", "label": "San Pawl tat-Targa ridge", "line": [list(offset(P(-7200, 2700), 0, 0)), list(P(-6900, 3150)), list(P(-6650, 3700))], "conjectural": True},
            {"id": "elmo", "kind": "fortification", "label": "Fort St Elmo", "area": ellipse(P(35, 1120), 120, 90)},
            {"id": "angelo", "kind": "fortification", "label": "Fort St Angelo", "area": ellipse(P(0, 0), 90, 80)},
            {"id": "michael", "kind": "fortification", "label": "Fort St Michael", "area": ellipse(P(57, -810), 110, 70)},
            {"id": "birgu", "kind": "town", "label": "Birgu", "at": list(P(490, -430))},
            {"id": "senglea", "kind": "town", "label": "Senglea", "at": list(P(-100, -520))},
            {"id": "mdina", "kind": "city", "label": "Mdina", "at": list(P(-10480, -660))},
            {"id": "marsaxlokk", "kind": "village", "label": "Marsaxlokk", "at": list(P(2400, -5565))},
            {"id": "stpauls", "kind": "village", "label": "St Paul's Bay", "at": list(P(-10930, 6240))},
            {"id": "naxxar", "kind": "village", "label": "Naxxar", "at": list(P(-6777, 2394))},
        ],
    )
