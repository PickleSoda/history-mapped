"""Bartolomeu Dias's voyage round southern Africa, 1487-1488 (and its sequel to 1500) - map story builder (schema 3, exploration).
Sources: Wikipedia, Bartolomeu Dias, read through `brief` and `research` (sections Voyage around Africa, Later years and death, Legacy).
Anchors: Lisbon, Mossel Bay, Walvis Bay, Sao Jorge da Mina, Principe from their P625; Tombua, Kwaaihoek, Cape of Good Hope from OSM via `places`.
Reconstructed: every sailing line (no contemporary record survives), the open-ocean arc, the Rio do Resgate leg and the 1500 wreck position."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain, site

LISBON = (-9.139, 38.722)
MINA = (-1.348, 5.083)
PRINCIPE = (7.4, 1.617)
TOMBUA = (12.128, -15.743)
WALVIS = (14.507, -22.949)
MOSSEL = (22.133, -34.183)
KWAAIHOEK = (26.636, -33.704)
CAPE = (18.472, -34.358)

LEG1 = [LISBON, (-16.0, 28.0), (-18.5, 15.0), (-14.0, 8.5), (-5.5, 4.0), (1.0, 3.5), (6.5, 0.8), (8.0, -1.0), (10.5, -4.8), (11.4, -6.1)]
LEG2 = [(11.4, -6.1), (11.5, -9.0), (11.6, -13.0), (11.7, -15.7)]
LEG3 = [(11.7, -15.7), (13.0, -19.5), (14.0, -22.9)]
LEG4 = [(14.0, -22.9), (10.0, -27.0), (5.0, -33.0), (7.0, -37.5), (14.0, -37.5), (19.5, -36.0), (21.5, -35.0), MOSSEL]
LEG5 = [MOSSEL, (24.0, -34.6), (26.0, -34.2), (26.7, -34.0)]
LEG6 = [(26.7, -34.0), (22.0, -35.2), (18.3, -35.0)]
LEG7 = [(18.3, -35.0), (16.0, -31.0), (13.5, -23.5), (11.7, -15.7)]
LEG8 = [(11.7, -15.7), (11.0, -6.0), (8.0, -1.0), PRINCIPE]
LEG9 = [PRINCIPE, (0.0, 3.5), (-6.0, 4.2), (-11.0, 6.0)]
LEG10 = [(-11.0, 6.0), (-5.5, 4.0), (-1.5, 4.6), MINA]
LEG11 = [MINA, (-8.0, 4.0), (-17.0, 12.0), (-16.5, 28.0), (-11.0, 36.0), LISBON]

POLITY = ("Portuguese Empire", "Q200464")
JOHN = ("John II of Portugal", "Q217637")
DIAS = ("Bartolomeu Dias", "Q130377")


def build() -> dict:
    st = Story()
    full_to_tombua = [LEG1, LEG2]

    st.step("departure", "Three ships leave Lisbon", "About July 1487",
            """After years in the royal household, Dias was given command of a new push down the African coast, beyond the pillars Diogo Cao had left. He had two small caravels, the Sao Cristovao and the Sao Pantaleao, and a square-rigged supply ship under his brother Diogo. Experienced pilots such as Pero de Alenquer came along, and the crews carried stone padroes to mark landfalls, plus six Africans earlier taken to Portugal, to be set ashore as envoys. King John II also wanted word of Prester John. The usual date, 1486, is probably a year early.""",
            date=when(1487, 7), camera={"center": [-12.0, 32.0], "zoom": 4.2},
            entities=[ent(*POLITY, role="sponsoring crown", show=True), ent(*JOHN, role="king who ordered the voyage"), ent(*DIAS, role="captain")])
    st.state("lisbon", active=True)
    st.state("route", active=True, line=chain([LISBON, LEG1[1]]))
    st.put("fleet", start=list(LISBON), at=list(LEG1[1]), move="sail")
    conj(st)
    st.put("supply", start=list(LISBON), at=list(LEG1[1]), move="sail")

    st.step("to-congo", "Straight to the Congo", "Late 1487",
            """The ships ran south without recorded delay and reached the Congo, then crept along the coast, naming headlands for the saints of the day. The Gulf of Guinea leg is a plausible guess, since no log survives: almost every maritime record of the age was lost in the 1755 Lisbon earthquake, and the story comes mainly from Joao de Barros, writing some sixty years afterwards. The line drawn runs past the Portuguese fort at Sao Jorge da Mina, built in 1482, and the island of Principe, which the sources name only on the way home.""",
            date=when(1487, 8, end=(1487, 10)), camera={"center": [0.0, 5.0], "zoom": 3.6},
            entities=[ent(*POLITY, show=True)])
    st.state("route", line=chain(LEG1))
    st.state("mina", active=True)
    st.put("fleet", at=list(LEG1[-1]), move="sail", via=LEG1[2:-1])
    conj(st)
    st.put("supply", at=list(LEG1[-1]), move="sail", via=LEG1[2:-1])

    st.step("supply-ship", "The supply ship is left behind", "Late 1487",
            """Beyond the Congo the coast ran south along what is now Angola. At the bay known today as Porto Alexandre, near present Tombua, Dias left the supply ship and its small crew to wait, to be restocked on the way home. The two caravels went on lightly loaded. By December they had passed the farthest padrao of Diogo Cao, so that every league beyond was new to Portuguese pilots. The exact anchorage of the waiting ship is only as precise as the old place name.""",
            date=when(1487, 11, end=(1487, 12)), camera={"center": [12.0, -11.0], "zoom": 4.6},
            entities=[ent(*POLITY, show=True)])
    st.state("route", line=chain(LEG1, LEG2))
    st.state("tombua", active=True)
    st.put("fleet", at=list(LEG2[-1]), move="sail", via=LEG2[1:-1])
    conj(st)
    st.put("supply", at=list(TOMBUA), move="sail")

    st.step("walvis", "Golfo da Conceicao", "8 December 1487",
            """On 8 December 1487 Dias reached the Golfo da Conceicao, today's Walvis Bay in Namibia, a desert coast with little water and no sign of the rich realm the Portuguese hoped to find. This bay lies far beyond the last mark set by Diogo Cao. From here the two caravels worked slowly south along the Namibian shore, a coast of fog and surf. Dias had by now travelled farther down Africa than any European sailor known to the sources.""",
            date=when(1487, 12, end=(1487, 12)), camera={"center": [13.0, -20.0], "zoom": 5.0},
            entities=[ent(*POLITY, show=True), ent("Walvis Bay", "Q220843", role="Golfo da Conceicao")])
    st.state("route", line=chain(LEG1, LEG2, LEG3))
    st.state("walvis", active=True)
    st.put("fleet", at=[14.0, -22.9], move="sail", via=LEG3[1:-1])
    conj(st)

    st.step("open-ocean", "Into the open Atlantic", "December 1487 - January 1488",
            """South of Walvis Bay the ships turned southwest, away from the shore, and for about thirty days saw no land. Historians still argue whether a storm drove them out or whether Dias or his pilots chose it, having learned that stronger westerlies lay in the open sea. Either way the broad arc carried the ships around the tip of the continent without sight of it, and it became the model for later Portuguese voyages south. The curve drawn here is a reconstruction.""",
            date=when(1487, 12, end=(1488, 1)), camera={"center": [10.0, -32.0], "zoom": 4.4},
            entities=[ent(*POLITY, show=True)])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4[:5]))
    st.hide("supply")
    st.put("fleet", at=list(LEG4[4]), move="sail", via=LEG4[1:4])
    conj(st)

    st.step("mossel-bay", "Landfall at Mossel Bay", "4 February 1488",
            """Turning east after the long run in open water, the ships found land again on 4 February 1488 at a bay on the south coast, later called Mossel Bay. The crew had already passed the southern tip of Africa unseen. Dias met herders on shore and the meeting turned hostile, as later accounts relate. Here the Portuguese realised that the coast no longer ran south, and their route to the east lay open. A museum at Mossel Bay now commemorates the landing.""",
            date=when(1488, 2, end=(1488, 2)), camera={"center": [20.0, -35.0], "zoom": 5.4},
            entities=[ent(*POLITY, show=True), ent("Mossel Bay", "Q995615", role="landfall")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4))
    st.state("mossel", active=True)
    st.put("fleet", at=list(MOSSEL), move="sail", via=LEG4[5:-1])
    conj(st)

    st.step("kwaaihoek", "Farthest point at Kwaaihoek", "12 March 1488",
            """The ships kept east and confirmed that the coast gradually bent northeast. Dias had in fact done what Portugal had sought for decades. On 12 March 1488 he anchored at Kwaaihoek, near the mouth of the Boesmans River, and set up the Padrao de Sao Gregorio, the last of his stone pillars at the eastern end of the voyage. By now the sailors were worn out, the ships battered and the stores low. Dias wanted to push on towards India, but his officers refused.""",
            date=when(1488, 3, end=(1488, 3)), camera={"center": [24.0, -34.5], "zoom": 6.0},
            entities=[ent(*POLITY, show=True), ent(*DIAS, role="captain")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5))
    st.state("kwaaihoek", active=True)
    st.put("fleet", at=list(LEG5[-1]), move="sail", via=LEG5[1:-1])
    conj(st)

    st.step("turn-back", "The officers vote to turn", "March 1488",
            """With provisions short and the crew restless, the officers voted unanimously to return, and Dias, who wished to continue, gave way. The turn happened only a short sail east of the mouth of the Boesmans River. Later tradition holds that he gave up with regret, and that the Indian Ocean, so nearly reached, would wait nearly a decade for da Gama. The two ships now made west along the coast they had just discovered, in sight of land this time.""",
            date=when(1488, 3, end=(1488, 4)), camera={"center": [22.0, -35.0], "zoom": 5.4},
            entities=[ent(*POLITY, show=True)])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5, LEG6))
    st.put("fleet", at=list(LEG6[-1]), move="sail", via=LEG6[1:-1])
    conj(st)

    st.step("cape", "The Cape of Storms", "May 1488",
            """On the way home, hugging the coast, the ships at last sighted the great cape they had passed unseen in the open sea. Tradition says Dias named it the Cape of Storms, the Cabo das Tormentas, and that King John II later renamed it the Cape of Good Hope, the Cabo da Boa Esperanca, because it promised a sea road east. Dias set up a final padrao there before heading north. The naming story is traditional, and the sources for the king's renaming are late.""",
            date=when(1488, 5, end=(1488, 5)), camera={"center": [18.5, -34.0], "zoom": 6.2},
            entities=[ent(*POLITY, show=True), ent(*JOHN, role="king who renamed the cape (tradition)")])
    st.state("cape", active=True)
    st.put("fleet", at=list(CAPE), move="sail")
    conj(st)

    st.step("supply-burnt", "The supply ship is burnt", "July 1488",
            """The caravels sailed north and found the waiting supply ship in July, after nine months apart. Six of its nine crewmen had died in clashes with local people, and the hull was eaten through by shipworm. Dias had the useful stores moved across, and the vessel was burnt on the beach. Then the two ships were on their own again, now with all the goods that remained, bound for the Gulf of Guinea. The return line is drawn conjecturally along the coast.""",
            date=when(1488, 7, end=(1488, 7)), camera={"center": [13.0, -22.0], "zoom": 4.2},
            entities=[ent(*POLITY, show=True)])
    st.state("return", active=True, line=chain(LEG6[-1:], LEG7))
    st.state("tombua", state="destroyed")
    st.put("fleet", at=list(TOMBUA), move="sail", via=LEG7[1:-1])
    conj(st)
    st.put("supply", at=list(TOMBUA), start=list(TOMBUA))

    st.step("guinea", "Principe, Resgate and Mina", "Late 1488",
            """Few details of the voyage home survive. The ships called at the island of Principe, then at the Rio do Resgate on the Liberian coast, and then at the Portuguese trading fort of Sao Jorge da Mina, in today's Ghana. Mina was the crown's gold station in West Africa, so the return took the expedition through its own king's most valuable foothold on the continent. The Rio do Resgate position drawn here is only a rough guess, as the old river name does not match a single mouth.""",
            date=when(1488, 8, end=(1488, 11)), camera={"center": [0.0, 4.0], "zoom": 3.6},
            entities=[ent(*POLITY, show=True), ent("Elmina Castle", "Q55264655", role="Portuguese trading fort"), ent("Principe", "Q210636", role="island port of call")])
    st.state("return", line=chain(LEG6[-1:], LEG7, LEG8, LEG9, LEG10))
    st.state("principe", active=True)
    st.hide("supply")
    st.put("fleet", at=list(MINA), move="sail", via=LEG8[1:] + LEG9[1:] + LEG10[1:-1])
    conj(st)

    st.step("home", "Back in Lisbon", "December 1488",
            """Dias reached Lisbon in December 1488 after sixteen months away. He had covered about a thousand miles of new coast, had rounded the tip of Africa, and had shown that ships should run far out into the Atlantic on the southbound leg. Yet the court greeted the voyage quietly, with no public proclamation, and he got little visible reward. The Portuguese left the Indian Ocean alone for a decade, held back by the death of the king's only son, a war in Morocco and John's failing health.""",
            date=when(1488, 12, end=(1488, 12)), camera={"center": [-10.0, 33.0], "zoom": 4.2},
            entities=[ent(*POLITY, show=True), ent(*JOHN, role="king"), ent("Lisbon", "Q597", role="home port")])
    st.state("return", line=chain(LEG6[-1:], LEG7, LEG8, LEG9, LEG10, LEG11))
    st.put("fleet", at=list(LISBON), move="sail", via=LEG11[1:-1])
    conj(st)

    st.step("after", "Da Gama and the lost captain", "1497 - 29 May 1500",
            """When the great India fleet was fitted out, Dias helped design its ships and sailed with da Gama in 1497 as far as the Cape Verde Islands before turning to Sao Jorge da Mina. In 1500 he captained a ship under Pedro Alvares Cabral, which reached Brazil in April. Off the Cape of Good Hope on 29 May 1500, a storm sank four ships, Dias's among them. He died near the cape he had been the first European to round. The wreck spot drawn is only the cape itself.""",
            date=when(1497, 7, end=(1500, 5)), camera={"center": [0.0, 10.0], "zoom": 2.4},
            entities=[ent("Vasco da Gama", "Q7328", role="took the route Dias opened"), ent(*POLITY, show=True)])
    st.hide("fleet")
    st.state("cape", state="destroyed")

    features = [
        city("lisbon", LISBON, "Lisbon", name="Lisbon", qid="Q597", kind="port"),
        city("mina", MINA, "Sao Jorge da Mina", name="Sao Jorge da Mina", qid="Q55264655", kind="port"),
        city("principe", PRINCIPE, "Principe", name="Principe", qid="Q210636", kind="port"),
        city("tombua", TOMBUA, "Porto Alexandre (Tombua)", name="Tombua", kind="port"),
        city("walvis", WALVIS, "Golfo da Conceicao", name="Walvis Bay", qid="Q220843", kind="port"),
        city("mossel", MOSSEL, "Mossel Bay", name="Mossel Bay", qid="Q995615", kind="port"),
        site("kwaaihoek", KWAAIHOEK, "Padrao de Sao Gregorio, Kwaaihoek", "Kwaaihoek", None),
        site("cape", CAPE, "Cabo das Tormentas", "Cape of Good Hope", None),
        march("route", "Outward voyage, 1487-88", sea_chain(LEG1, LEG2, LEG3, LEG4, LEG5), route_kind="voyage"),
        march("return", "Homeward voyage, 1488", sea_chain(LEG6, LEG7, LEG8, LEG9, LEG10, LEG11), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="bartolomeu-dias", kind="exploration",
        entity={"name": "Bartolomeu Dias", "wikidata": "Q130377"},
        title="Bartolomeu Dias rounds the Cape of Good Hope, 1487-1488", date_label="1487-1488", year=1487,
        period={"start": {"year": 1487, "month": 7}, "end": {"year": 1500, "month": 5}},
        camera={"center": [5.0, -5.0], "zoom": 2.6},
        intro="""In 1487 the Portuguese crown sent three ships under Bartolomeu Dias to extend the exploration of Africa begun by Diogo Cao, and to look for the realm of Prester John. Dias ran the coast to Walvis Bay, then turned far out into the Atlantic, rounded the southern tip of the continent without seeing it, and made landfall in February 1488 on the south coast. His crew forced a turn at Kwaaihoek in March. On the way home he finally saw the cape he had passed. Dias was not rewarded handsomely, and died in a storm off the same cape in 1500. The voyage proved that the Atlantic and the Indian Ocean joined, and opened the road da Gama followed.""",
        outcome="Dias returned to Lisbon in December 1488, the first European to round southern Africa; da Gama used his route in 1497.",
        uncertainty="""No contemporary record of the voyage survives, since the Lisbon earthquake of 1755 destroyed the archives, and the main account is Joao de Barros, written decades later. Every sailing line here, the open-ocean arc, the Gulf of Guinea legs and the Rio do Resgate stop, is reconstructed. The departure is dated about July 1487, not the traditional 1486. Whether the turn into the open sea was a storm or a deliberate choice is disputed. The Cape's naming story is tradition.""",
        legend=[{"swatch": "#1d4ed8", "label": "Outward voyage (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Homeward voyage (reconstructed)", "style": "line"}],
        sources=[{"title": "Bartolomeu Dias - Wikipedia", "url": "https://en.wikipedia.org/wiki/Bartolomeu_Dias", "kind": "web"}],
        sides=[{"id": "p", "name": "Portugal", "color": "#1d4ed8", "polity": {"name": POLITY[0], "wikidata": POLITY[1]}}],
        units=[{"id": "fleet", "side": "p", "kind": "fleet", "label": "Dias's two caravels"},
               {"id": "supply", "side": "p", "kind": "ship", "label": "Supply ship"}],
        features=features,
    )
