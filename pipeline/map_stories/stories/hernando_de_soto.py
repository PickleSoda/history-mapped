"""Hernando de Soto's expedition through La Florida, 1539-1543 - map story builder (schema 3, exploration).
Sources: the Wikipedia article on Hernando de Soto (sections on the North American expedition), read through `brief` and `research`.
Anchors: Tampa Bay, Anhaica, Tupelo, Havana, Mexico City from P625 or OSM; reconstructed: every other site and the whole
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
CHIAHA = (-83.4, 35.3)
COOSA = (-85.35, 34.25)
MABILA = (-87.6, 31.5)
TUPELO = (-88.703, 34.258)
CROSSING = (-90.8, 34.17)
GUACHOYA = (-91.3, 33.3)
TEXAS = (-94.3, 33.6)
MOUTH = (-89.2, 29.1)
PANUCO = (-98.2, 22.2)
MEXICO = (-99.133, 19.433)

L1 = [HAVANA, (-83.5, 25.5), (-83.3, 27.0), TAMPA]
L2 = [TAMPA, (-82.3, 28.7), MELROSE, (-83.2, 30.0), ANHAICA]
L3 = [ANHAICA, (-83.5, 31.2), OCUTE, (-81.5, 33.0), COFITA]
L4 = [COFITA, (-81.8, 34.8), CHIAHA, (-84.4, 34.8), COOSA]
L5 = [COOSA, (-86.3, 32.6), MABILA]
L6 = [MABILA, (-88.2, 32.9), TUPELO]
L7 = [TUPELO, (-89.8, 34.0), CROSSING, GUACHOYA]
L8 = [GUACHOYA, (-92.8, 34.2), TEXAS, (-92.6, 33.3), GUACHOYA]
L9 = [GUACHOYA, (-91.2, 31.0), (-90.2, 29.7), MOUTH]
L10 = [MOUTH, (-92.5, 29.3), (-95.5, 28.4), (-97.4, 24.5), PANUCO, (-98.9, 21.0), MEXICO]
SPAIN = ("Crown of Castile", "Q217196")
SOTO = ("Hernando de Soto", "Q60040")


def build() -> dict:
    st = Story()
    st.step("landing", "Landing at Espiritu Santo", "May 1539",
            """In May 1539 de Soto brought nine ships, more than 620 men and about 220 horses ashore in La Florida, most likely at Tampa Bay, though Weddle argues for Charlotte Harbor or San Carlos Bay. He named the country Espiritu Santo. The company included priests, craftsmen, farmers and merchants, some with families, from Cuba, Europe and Africa. Near the landing the Spaniards found Juan Ortiz, a survivor of the earlier Narvaez expedition who had learned Timucua and now became the interpreter on whom the march relied.""",
            date=when(1539, 5), camera={"center": [-83.0, 26.5], "zoom": 5.4},
            entities=[ent(*SPAIN, role="sovereign of the expedition", show=True), ent(*SOTO, role="governor and leader")])
    st.state("route", active=True, line=chain(L1))
    st.state("havana", active=True)
    st.state("tampa", active=True, state="founded")
    st.put("soto", start=list(HAVANA), at=list(TAMPA), move="sail", via=L1[1:-1])
    conj(st)

    st.step("timucua", "Timucua country and Napituca", "Summer-autumn 1539",
            """The army marched north along the Gulf side, seizing stored food, taking captives as bearers and guides, and meeting ambushes. It fought two actions with Timucua groups. After the battle with the followers of Chief Vitachuco, about 200 prisoners were executed at Napituca, which the article calls the first large-scale massacre by Europeans in what is now the United States. The Two-mile Pond fight at Melrose belongs to the same campaign; its exact site is a modern identification.""",
            date=when(1539, 6, end=(1539, 10)), camera={"center": [-83.0, 29.5], "zoom": 6.2},
            entities=[ent(*SOTO, role="leader")])
    st.state("route", line=chain(L1, L2[:-1]))
    st.state("napituca", active=True, state="contested")
    st.put("soto", at=list(MELROSE), move="march", via=L2[1:3])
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
            """De Soto climbed into the Appalachians of western North Carolina and spent a month resting the horses while men looked for gold. He then entered eastern Tennessee. Swanton had him follow the Tennessee River into Alabama; Hudson, whose reconstruction came forty years later with better archaeology, has him turn south through northern Georgia. The map follows Hudson. The army then stayed about a month in Coosa, a chiefdom subject to the paramount chief Tuskaloosa.""",
            date=when(1540, 6, end=(1540, 8)), camera={"center": [-84.5, 34.6], "zoom": 6.2},
            entities=[ent(*SOTO, role="leader")])
    st.state("route", line=chain(L1, L2, L3, L4))
    st.state("coosa", active=True)
    st.put("soto", at=list(COOSA), move="march", via=L4[1:-1])
    conj(st)

    st.step("mabila", "The Battle of Mabila", "18 October 1540",
            """Heading south to meet supply ships from Havana, the Spaniards seized Tuskaloosa and demanded women and bearers. He led them to his fortified town of Mabila, where a fight broke out, whether by ambush or by a Spanish forcing of a house. After nine hours the town was burned. About 200 Spaniards died, by Elvas's account, and an estimated 2,000 to 6,000 Native people. De Soto won but lost most of his goods and a quarter of his horses, and he steered away from the coast so that news of the loss would not reach Spain.""",
            date=when(1540, 10, 18), camera={"center": [-87.5, 32.0], "zoom": 6.8},
            entities=[ent("Battle of Mabila", "Q6721586", role="battle"), ent(*SOTO, role="leader")])
    st.state("route", line=chain(L1, L2, L3, L4, L5))
    st.state("mabila", active=True, state="burning")
    st.put("soto", at=list(MABILA), move="march", via=[L5[1]])
    conj(st)

    st.step("tupelo", "Winter among the Chickasaw", "Winter 1540-1541",
            """De Soto turned inland into Mississippi and wintered near the present Tupelo area. In the spring of 1541 he asked the Chickasaw for 200 porters, they refused, and they attacked the Spanish camp at night. The expedition by now had lost many men and animals, and the survivors were poorly clothed. The Tupelo placement is the one most often given for the winter camp, not a certainty.""",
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
            """De Soto died of fever on 21 May 1542 in the village of Guachoya. Sources disagree whether that lay near Lake Village, Arkansas, or near Ferriday, Louisiana. Luis de Moscoso Alvarado, his field commander, took charge. Some Native people had been led to believe de Soto was an immortal Son of the Sun, so his death was hidden; by one account the body was weighted with sand and sunk in the river at night. His burial place is unknown.""",
            date=when(1542, 5, 21), camera={"center": [-91.4, 32.8], "zoom": 7.2},
            entities=[ent(*SOTO, role="died here"), ent(*SPAIN, show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8[:2]))
    st.state("guachoya", active=True)
    st.put("soto", at=list(GUACHOYA), move="march", via=[(-92.8, 34.2)])
    conj(st)

    st.step("texas", "The turn west and back", "Summer 1542 to spring 1543",
            """Moscoso's leaders chose to go home by land to Mexico. They went southwest into a dry country in present-day Texas where hunter-gatherers lived and no villages could be raided, and the army was too large to feed itself. They backtracked to the farming country along the Mississippi and built seven pinnaces, melting down all the iron, including horse tackle and shackles, for nails. Spring floods delayed the launch by about two months. The Texas turnaround point is reconstructed.""",
            date=when(1542, 6, end=(1543, 5)), camera={"center": [-92.5, 33.5], "zoom": 6.6},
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
        site("napituca", MELROSE, "Napituca / Two-mile Pond (conjectural)", "Napituca", None, conjectural=True),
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
        region("la-florida", "extent", "Country traversed (conjectural)", hull(TAMPA, ANHAICA, COFITA, CHIAHA, COOSA, MABILA, TUPELO, CROSSING, GUACHOYA, km=60), side="s", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="hernando-de-soto", kind="exploration",
        entity={"name": "Hernando de Soto", "wikidata": "Q60040"},
        title="De Soto's expedition through La Florida, 1539-1543", date_label="1539-1543", year=1539,
        period={"start": {"year": 1539, "month": 5}, "end": {"year": 1543, "month": 12}},
        camera={"center": [-88.0, 29.5], "zoom": 4.6},
        intro="""In May 1539 Hernando de Soto landed on the Gulf coast of Florida with more than 620 men and about 220 horses, hoping for gold and a passage to the Pacific. Over three years his army wandered through what are now Florida, Georgia, the Carolinas, Tennessee, Alabama, Mississippi and Arkansas, fighting Native chiefdoms of the Mississippian world and living off their stores. De Soto became the first European documented to cross the Mississippi, and died beside it in May 1542. His successor Moscoso led the survivors down the river and along the Gulf to Panuco and Mexico City, where about 311 of the roughly 700 recorded at the start arrived in 1543.""",
        outcome="""The expedition found no gold and founded no colony, and 300 to 350 of about 700 men returned; but its chroniclers left the earliest record of the Southeast's Native societies.""",
        uncertainty="""Every site and the whole route are reconstructions: Swanton and Hudson disagree on the passage from Tennessee to Alabama, and the map follows Hudson. The landing place (Tampa Bay, Charlotte Harbor or San Carlos Bay), Napituca, Cofitachequi, Coosa, Mabila, the Tupelo camp, the crossing place, and Guachoya (Lake Village or Ferriday) are conjectural, as are the Texas turnaround, the river and Gulf legs, and the shaded area. Casualty figures come from the chroniclers; the Mabila toll especially is an estimate.""",
        legend=[{"swatch": "#b91c1c", "label": "Route (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Country traversed (conjectural)", "style": "fill"}],
        sources=[{"title": "Hernando de Soto - Wikipedia", "url": "https://en.wikipedia.org/wiki/Hernando_de_Soto", "kind": "web"}],
        sides=[{"id": "s", "name": "Spain", "color": "#b91c1c", "polity": {"name": SPAIN[0], "wikidata": SPAIN[1]}}],
        units=[{"id": "soto", "side": "s", "kind": "expedition", "label": "De Soto's expedition"}],
        features=features,
    )
