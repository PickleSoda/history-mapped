"""Hernando de Soto's expedition through La Florida, 1539-1543 - map story builder (schema 3, exploration).
Sources: the Wikipedia article on Hernando de Soto (sections on the North American expedition), read through `brief` and `research`.
Anchors: Tampa Bay, Anhaica, Tupelo, Havana, Mexico City from P625 or OSM; route waypoints from DB/P625 points
(Joara, Knoxville, Little Egypt for Coosa, Marengo County for Mabila, Little Rock, Caddo Gap, Pine Bluff, Caddo Mounds,
Panuco River mouth, Panuco); reconstructed: every other site and the whole
route (Swanton and Hudson disagree), the Mabila site, the burial/death place, the Texas backtrack, the river and gulf legs.
The story ends in 1543 with the survivors in Mexico City; no trans-Pacific legs are involved."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

HAVANA = (-82.359, 23.135)
TAMPA = (-82.572, 27.689)
MELROSE = (-82.04, 29.70)
ANHAICA = (-84.273, 30.434)
OCUTE = (-82.9, 31.9)
COFITA = (-80.6, 33.9)
JOARA = (-81.717, 35.796)
E_TENN = (-83.923, 35.962)
COOSA = (-84.68, 34.6)
MABILA = (-87.789, 32.242)
TUPELO = (-88.703, 34.258)
CROSSING = (-90.8, 34.17)
LITTLE_ROCK = (-92.317, 34.734)
CADDO_GAP = (-93.619, 34.4)
PINE_BLUFF = (-92.003, 34.23)
GUACHOYA = (-91.3, 33.3)
TEXAS = (-95.151, 31.597)
MOUTH = (-89.2, 29.1)
PANUCO_MOUTH = (-97.783, 22.267)
PANUCO = (-98.183, 22.05)
MEXICO = (-99.133, 19.433)

L1 = [HAVANA, (-83.5, 25.5), (-83.3, 27.0), TAMPA]
L2 = [TAMPA, (-82.3, 28.7), MELROSE, (-83.2, 30.0), ANHAICA]
L3 = [ANHAICA, (-83.5, 31.2), OCUTE, (-81.5, 33.0), COFITA]
L4 = [COFITA, JOARA, E_TENN, COOSA]
L5 = [COOSA, (-86.3, 32.6), MABILA]
L6 = [MABILA, (-88.2, 32.9), TUPELO]
L7 = [TUPELO, (-89.8, 34.0), CROSSING, LITTLE_ROCK, CADDO_GAP, PINE_BLUFF, GUACHOYA]
L8 = [GUACHOYA, (-93.5, 32.8), TEXAS, (-93.0, 32.3), GUACHOYA]
L9 = [GUACHOYA, (-91.2, 31.0), (-90.2, 29.7), MOUTH]
L10 = [MOUTH, (-92.5, 29.3), (-95.5, 28.4), (-97.4, 24.5), PANUCO_MOUTH, PANUCO, (-98.9, 21.0), MEXICO]
SPAIN = ("Crown of Castile", "Q217196")
SOTO = ("Hernando de Soto", "Q60040")


def build() -> dict:
    st = Story()
    st.step("landing", "Landing at Espiritu Santo", "May 1539",
            """In May 1539 de Soto brought nine ships, more than 620 men and about 220 horses ashore in La Florida, most likely at Tampa Bay, though Weddle argues for Charlotte Harbor or San Carlos Bay. He named the country Espiritu Santo. The company included priests, craftsmen, farmers and merchants, some with families, from Cuba, Europe and Africa. Near the landing the Spaniards found Juan Ortiz, a Spaniard who had been captured by the Uzita while searching for the lost Narvaez expedition and was living with the Mocoso people; he had learned Timucua and now became the interpreter on whom the march relied.""",
            date=when(1539, 5), camera={"center": [-83.0, 26.5], "zoom": 5.4},
            entities=[ent(*SPAIN, role="sovereign of the expedition", show=True), ent(*SOTO, role="governor and leader")])
    st.state("route", active=True, line=chain(L1))
    st.state("havana", active=True)
    st.state("tampa", active=True, state="founded")
    st.put("soto", start=list(HAVANA), at=list(TAMPA), move="sail", via=L1[1:-1])
    conj(st)

    st.step("timucua", "Timucua country and Napituca", "Summer-autumn 1539",
            """The army marched north along Florida's west coast, meeting ambushes; it seized the food stored in villages, captured women to be used as sexual slaves by the soldiers, and forced men and boys to serve as guides and bearers. It fought two battles with Timucua groups, with heavy Timucua losses. After defeating the warriors who resisted, de Soto had 200 executed, in what came to be called the Napituca Massacre, the first large-scale massacre by Europeans in what is now the United States. In a 1539 battle with Chief Vitachuco, who had plotted to kill de Soto but was betrayed by interpreters, survivors took refuge in Two-mile Pond at Melrose and fought on from the water until most surrendered.""",
            date=when(1539, 6, end=(1539, 10)), camera={"center": [-83.0, 29.5], "zoom": 6.2},
            entities=[ent(*SOTO, role="leader")])
    st.state("route", line=chain(L1, L2[:3]))
    st.state("napituca", active=True, state="contested")
    st.put("soto", at=list(MELROSE), move="march", via=[L2[1]])
    conj(st)

    st.step("anhaica", "Winter at Anhaica", "Winter 1539-1540",
            """The expedition reached Anhaica, capital of the Apalachee, and wintered there. It is one of the few places on the route where archaeologists have found physical traces of the Spaniards, and its location near the old Bay of Horses of the 1527 Narvaez disaster is described by the chroniclers. From here, hearing of gold mined toward the rising sun, de Soto turned his column to the northeast.""",
            date=when(1539, 11, end=(1540, 2)), camera={"center": [-84.0, 30.5], "zoom": 6.6},
            entities=[ent(*SOTO, role="leader")])
    st.state("route", line=chain(L1, L2))
    st.state("anhaica", active=True)
    st.put("soto", at=list(ANHAICA), move="march", via=[L2[3]])
    conj(st)

    st.step("georgia", "Through Georgia to Cofitachequi", "Spring 1540",
            """Leaving Apalachee, the column went through what is now Georgia toward Ocute territory. Glass beads and iron objects found in 2009 in Telfair County are taken as evidence of the passage. In present-day South Carolina the expedition was received by the female chief of Cofitachequi, who gave pearls, food and other goods. The Spaniards found no gold there except pieces probably from the earlier Ayllon coast expedition. All these sites are placed from modern reconstructions.""",
            date=when(1540, 3, end=(1540, 5)), camera={"center": [-82.3, 32.2], "zoom": 5.8},
            entities=[ent(*SOTO, role="leader")])
    st.state("route", line=chain(L1, L2, L3))
    st.state("cofita", active=True)
    st.put("soto", at=list(COFITA), move="march", via=L3[1:-1])
    conj(st)

    st.step("appalachia", "The Appalachians and Coosa", "Summer 1540",
            """De Soto climbed into the Appalachians of western North Carolina and spent a month resting the horses while men looked for gold. He then entered eastern Tennessee. Swanton had him follow the Tennessee River into Alabama; Hudson, whose reconstruction came forty years later with better archaeology, has him turn south through northern Georgia. The army then stayed about a month in the Coosa chiefdom.""",
            date=when(1540, 6, end=(1540, 8)), camera={"center": [-82.7, 35.1], "zoom": 6.0},
            entities=[ent(*SOTO, role="leader")])
    st.state("route", line=chain(L1, L2, L3, L4))
    st.state("coosa", active=True)
    st.put("soto", at=list(COOSA), move="march", via=L4[1:-1])
    conj(st)

    st.step("mabila", "The Battle of Mabila", "18 October 1540",
            """Heading south toward the Gulf to meet two supply ships from Havana, de Soto demanded women and servants from Tuskaloosa and, when he refused, took him hostage. Tuskaloosa then gave him bearers and said the women would be handed over at his fortified town of Mabila. There a fight broke out, whether by ambush or after Spaniards tried to force their way into a house occupied by Tuskaloosa. The Spaniards fought their way out and burned the town; the fighting lasted eight or nine hours. The chronicler Elvas wrote that about 2,500 perished there and that 200 Spaniards fell, with 150 more badly wounded. De Soto won but lost most of his goods and nearly a quarter of his horses, and he steered away from the coast so that news of the loss would not reach Spain.""",
            date=when(1540, 10, 18), camera={"center": [-87.5, 32.0], "zoom": 6.8},
            entities=[ent("Battle of Mabila", "Q6721586", role="battle"), ent(*SOTO, role="leader")])
    st.state("route", line=chain(L1, L2, L3, L4, L5))
    st.state("mabila", active=True, state="burning")
    st.put("soto", at=list(MABILA), move="march", via=[L5[1]])
    conj(st)

    st.step("tupelo", "Winter among the Chickasaw", "Winter 1540-1541",
            """Wounded and sick, without equipment and surrounded by enemies, the Spaniards turned inland into Mississippi and wintered, most likely near present-day Tupelo. In the spring of 1541 de Soto demanded 200 men as porters from the Chickasaw; they refused and attacked the Spanish camp at night.""",
            date=when(1540, 12, end=(1541, 4)), camera={"center": [-88.7, 33.5], "zoom": 6.8},
            entities=[ent(*SOTO, role="leader")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6))
    st.state("tupelo", active=True)
    st.put("soto", at=list(TUPELO), move="march", via=[L6[1]])
    conj(st)

    st.step("mississippi", "Crossing the Mississippi", "May-June 1541",
            """On 8 May 1541 the army reached the Mississippi River. De Soto saw it as an obstacle. A commission appointed in 1935 judged Sunflower Landing the most likely crossing place, and he may have followed Charley's Trace through the Delta swamps. The men spent a month building flatboats and crossed by night to avoid Native patrols, the first Europeans documented as crossing the river.""",
            date=when(1541, 5, end=(1541, 6)), camera={"center": [-90.5, 34.0], "zoom": 7.2},
            entities=[ent(*SOTO, role="leader")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7[:3]))
    st.state("crossing", active=True)
    st.put("soto", at=list(CROSSING), move="march", via=[L7[1]])
    conj(st)

    st.step("death", "Death of de Soto", "21 May 1542",
            """After the crossing the army travelled west through what is now Arkansas, wintering at Autiamique on the Arkansas River and clashing with the Tula on the Caddo River in October 1541; its interpreter Juan Ortiz died, and it eventually returned to the Mississippi. De Soto died of fever on 21 May 1542 in the village of Guachoya. Sources disagree whether that lay near Lake Village or McArthur, Arkansas, or near Ferriday, Louisiana. Before his death he chose Luis de Moscoso Alvarado, his former field commander, to take command. De Soto had deceived the local people into believing he was a deity, an "immortal Son of the Sun"; as some had grown sceptical, his men hid his death, and by one account they sank his body, wrapped in blankets weighted with sand, in the river at night. His burial place is unknown.""",
            date=when(1542, 5, 21), camera={"center": [-92.2, 33.9], "zoom": 6.4},
            entities=[ent(*SOTO, role="died here"), ent(*SPAIN, show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7))
    st.state("guachoya", active=True)
    st.put("soto", at=list(GUACHOYA), move="march", via=L7[3:-1])
    conj(st)

    st.step("texas", "The turn west and back", "Summer 1542 to spring 1543",
            """Moscoso's leaders chose to go home by land to Mexico. They went southwest into a dry country in present-day Texas where hunter-gatherers lived and no villages could be raided, and the army was too large to feed itself. They backtracked to the farming country along the Mississippi and built seven pinnaces, melting down all the iron, including horse tackle and slave shackles, for nails. Spring floods delayed the launch by about two months. The Texas turnaround point is reconstructed.""",
            date=when(1542, 6, end=(1543, 5)), camera={"center": [-93.2, 32.6], "zoom": 6.2},
            entities=[ent(*SOTO, role="command passed to Moscoso")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8))
    st.put("soto", at=list(GUACHOYA), move="march", via=L8[1:-1])
    conj(st)

    st.step("river", "Down the river under arrows", "July 1543",
            """By July 1543 the survivors set off down the Mississippi in their boats. For some two weeks war canoes shadowed them. The first fleet was led by the paramount chief Quigualtam, whose men shot at the boats for days; the Spaniards' crossbows no longer worked, and they used armour and sleeping mats as shields. About eleven Spaniards died on this stretch. At the river mouth they turned onto the open Gulf.""",
            date=when(1543, 7), camera={"center": [-90.5, 30.8], "zoom": 6.6},
            entities=[ent(*SOTO, role="expedition under Moscoso")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9))
    st.state("mouth", active=True)
    st.put("soto", at=list(MOUTH), move="sail", via=L9[1:-1])
    conj(st)

    st.step("panuco", "Panuco and Mexico City", "Autumn 1543",
            """Keeping close to the Gulf shore, the boats took about fifty days to reach the Panuco River and the frontier town of Panuco, where the party rested a month and quarrelled, some men dying in fights. In Mexico City the viceroy Antonio de Mendoza offered another expedition to La Florida, but few volunteered. Of about 700 recorded at the start, 300 to 350 survived, with 311 commonly given. Most settled in Mexico, Peru, Cuba and other colonies.""",
            date=when(1543, 9, end=(1543, 12)), camera={"center": [-93.5, 24.0], "zoom": 4.6},
            entities=[ent(*SPAIN, role="claimed La Florida", show=True), ent(*SOTO, role="leader until 1542")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10))
    st.state("panuco", active=True)
    st.state("mexico", active=True)
    st.put("soto", at=list(MEXICO), move="sail", via=L10[1:-1])
    conj(st)

    features = [
        city("havana", HAVANA, "Havana", name="Havana", qid="Q1563", kind="port"),
        site("tampa", TAMPA, "Landing, Tampa Bay (conjectural)", "Tampa Bay landing", None, conjectural=True),
        site("napituca", MELROSE, "Two-mile Pond, Melrose (conjectural)", "Two-mile Pond", None, conjectural=True),
        site("anhaica", ANHAICA, "Anhaica", "Anhaica", "Q2849885"),
        site("cofita", COFITA, "Cofitachequi (conjectural)", "Cofitachequi", None, conjectural=True),
        site("coosa", COOSA, "Coosa (conjectural)", "Coosa", None, conjectural=True),
        site("mabila", MABILA, "Mabila (conjectural)", "Battle of Mabila", "Q6721586", conjectural=True),
        site("tupelo", TUPELO, "Winter camp near Tupelo", "Tupelo camp", None, conjectural=True),
        site("crossing", CROSSING, "Crossing near Sunflower Landing (conjectural)", "Mississippi crossing", None, conjectural=True),
        site("guachoya", GUACHOYA, "Guachoya, de Soto's death (disputed)", "Guachoya", None, conjectural=True),
        site("mouth", MOUTH, "Mouth of the Mississippi (approx.)", "Mississippi mouth", None, conjectural=True),
        site("panuco", PANUCO, "Panuco", "Panuco", None, conjectural=True),
        city("mexico", MEXICO, "Mexico City", name="Mexico City", qid=None, kind="city"),
        march("route", "Route of the expedition, 1539-1543", chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10), route_kind="campaign"),
        region("la-florida", "extent", "Country traversed (conjectural)", hull(TAMPA, ANHAICA, COFITA, JOARA, E_TENN, COOSA, MABILA, TUPELO, CROSSING, GUACHOYA, km=60), side="s", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="hernando-de-soto", kind="exploration",
        entity={"name": "Hernando de Soto", "wikidata": "Q60040"},
        title="De Soto's expedition through La Florida, 1539-1543", date_label="1539-1543", year=1539,
        period={"start": {"year": 1539, "month": 5}, "end": {"year": 1543, "month": 12}},
        camera={"center": [-88.0, 29.5], "zoom": 4.6},
        intro="""In May 1539 Hernando de Soto landed on the Gulf coast of Florida with more than 620 men and about 220 horses, hoping for gold and a passage to the Pacific. Over three years his army wandered through what are now Florida, Georgia, the Carolinas, Tennessee, Alabama, Mississippi and Arkansas, fighting Native chiefdoms of the Mississippian world and living off their stores. De Soto became the first European documented to cross the Mississippi, and died beside it in May 1542. His successor Moscoso led the survivors down the river and along the Gulf to Panuco and Mexico City, where about 311 of the roughly 700 recorded at the start arrived in 1543.""",
        outcome="""The expedition found no gold and founded no colony, and 300 to 350 of about 700 men returned; but its chroniclers left the earliest record of the Southeast's Native societies.""",
        uncertainty="""Apart from Anhaica, tied to the expedition by archaeology, the sites and route are reconstructions; the course is disputed only in details up to Mabila, contested beyond. From eastern Tennessee, Swanton takes de Soto along the Tennessee River into Alabama, Hudson south into northern Georgia; this account follows Hudson. Also uncertain: the landing, the Napituca site, Cofitachequi, Coosa, Mabila (central or southern Alabama; 2021 finds in Marengo County point to its province), the Tupelo camp, the crossing (Sunflower Landing; or Commerce, Friars Point, Walls, Memphis), Guachoya, the Texas turnaround, the river and Gulf legs. Coosa is called both a vassal of Tuskaloosa by then and itself a paramount chiefdom over a wider confederation. The 1541 march west is said to have crossed Arkansas, Oklahoma and Texas, though the expedition's states are elsewhere listed as ending with "most likely Arkansas". Starting figures: over 620 men and 220 horses landed, 237 horses shipped, 700 participants, or 600 to 1,000 men and 200 horses. At Mabila an estimate of 2,000 to 6,000 Native dead names no source; Spanish accounts of the time gave 2,500 to 3,000. Spaniards killed in action are put at 22, 18, 25, 20 or 82 by Ranjel-Oviedo, Elvas, Canete, Biedma and Garcilaso, though Elvas is also quoted saying 200 fell; twenty more died within weeks by one count, 48 or more within days by another. Horses lost: nearly a quarter, or 12 in the fire (Elvas), 7 (Ranjel-Oviedo) or 45 (Garcilaso).""",
        legend=[{"swatch": "#b91c1c", "label": "Route (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Country traversed (conjectural)", "style": "fill"}],
        sources=[{"title": "Hernando de Soto - Wikipedia", "url": "https://en.wikipedia.org/wiki/Hernando_de_Soto", "kind": "web"},
                 {"title": "Mabila - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mabila", "kind": "web"},
                 {"title": "Luis de Moscoso Alvarado - Wikipedia", "url": "https://en.wikipedia.org/wiki/Luis_de_Moscoso_Alvarado", "kind": "web"},
                 {"title": "Tuskaloosa - Wikipedia", "url": "https://en.wikipedia.org/wiki/Tuskaloosa", "kind": "web"},
                 {"title": "Coosa chiefdom - Wikipedia", "url": "https://en.wikipedia.org/wiki/Coosa_chiefdom", "kind": "web"}],
        sides=[{"id": "s", "name": "Spain", "color": "#b91c1c", "polity": {"name": SPAIN[0], "wikidata": SPAIN[1]}}],
        units=[{"id": "soto", "side": "s", "kind": "expedition", "label": "De Soto's expedition"}],
        features=features,
    )
