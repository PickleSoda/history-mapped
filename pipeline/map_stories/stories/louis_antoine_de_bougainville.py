"""Bougainville's circumnavigation, 1766-1769 — map story builder (schema 3, exploration).
Sources: Wikipedia 'Louis Antoine de Bougainville' (sections on the Falklands, circumnavigation, Tahiti, return,
Voyage autour du monde) and 'Jeanne Baret' (With Bougainville), read through `brief` and `research`.
Anchors: island and town points from their Wikidata P625. Reconstructed: every sea leg, the Strait of Magellan
passage, the Pacific crossing, the line through Vanuatu and the reef, and the Indian Ocean and Atlantic returns."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain, site

NANTES = (-1.554, 47.217)
AIX = (-1.17, 46.01)            # roads off Rochefort (Rochefort P625 -0.967,45.942 is up the Charente)
ROCHEFORT = (-0.967, 45.942)
RIO = (-43.2, -22.9)
MONTEVIDEO = (-56.191, -34.906)
PORT_LOUIS = (-58.132, -51.533)
TAHITI = (-149.467, -17.667)
ESPIRITU = (166.9, -15.417)
BOUGAINVILLE_I = (155.384, -6.244)
BURU = (126.632, -3.446)
BATAVIA = (106.813, -6.135)
MAURITIUS = (57.5, -20.16)
CAPE = (18.474, -34.357)
SAINT_MALO = (-2.026, 48.649)
PARIS = (2.352, 48.857)

L1 = [NANTES, (-2.3, 47.1), (-2.4, 46.3), AIX]
L2 = [AIX, (-5.0, 44.5), (-10.0, 40.0), (-17.0, 28.0), (-23.0, 14.0), (-30.0, 0.0), (-37.0, -12.0), (-42.5, -23.2)]
L3 = [(-42.5, -23.2), (-48.0, -29.0), (-53.0, -34.5), (-56.15, -34.97)]
L4 = [(-56.15, -34.97), (-56.0, -40.0), (-58.0, -46.0), (-57.9, -51.45)]
L5 = [(-57.9, -51.45), (-62.0, -52.2), (-68.35, -52.35), (-69.6, -52.65), (-70.4, -53.1),
      (-71.3, -53.95), (-73.0, -53.4), (-74.7, -52.75), (-77.0, -51.0)]
L6 = [(-77.0, -51.0), (-95.0, -40.0), (-115.0, -28.0), (-135.0, -20.0), (-141.5, -18.5)]
L7 = [(-141.5, -18.5), (-148.1, -17.8), (-149.6, -17.45)]
L8 = [(-149.6, -17.45), (-155.0, -16.5), (-165.0, -14.5), (-169.8, -14.1), (-176.0, -14.2), (-179.5, -14.6),
      (178.0, -15.0), (172.0, -15.3), (167.7, -15.4)]
L9 = [(167.7, -15.4), (163.0, -15.2), (155.0, -15.5), (148.0, -15.6), (151.0, -12.0), (154.5, -9.0), (155.9, -6.6)]
L10 = [(155.9, -6.6), (154.0, -5.4), (152.6, -4.9)]
L11 = [(152.6, -4.9), (145.0, -1.8), (135.0, -0.6), (128.0, -2.0), (127.3, -3.4)]
L12 = [(127.3, -3.4), (122.0, -5.8), (118.0, -6.5), (112.0, -6.0), (106.85, -6.05)]
L13 = [(106.85, -6.05), (105.6, -6.1), (100.0, -10.0), (80.0, -17.0), (57.4, -20.1)]
L14 = [(57.4, -20.1), (48.0, -27.0), (35.0, -33.5), (18.5, -35.3), (10.0, -28.0), (-5.0, -12.0), (-18.0, 8.0),
       (-18.0, 28.0), (-11.0, 40.0), (-6.0, 46.5), (-3.0, 48.75)]

FR = ("French Navy", "Q217406")


def build() -> dict:
    st = Story()
    allseg = []

    def grow(*segs):
        allseg.extend(segs)
        st.state("route", active=True, line=chain(*allseg))

    # 1
    st.step("nantes", "Sailing from Nantes", "November 1766",
            """In 1766 Louis XV allowed Bougainville to circle the globe. He had already planted a French settlement in the Falkland Islands at his own expense. Now two ships were made ready, the frigate Boudeuse under Duclos-Guyot and the storeship Étoile under La Giraudais, with 214 men on one and 116 on the other. Professional naturalists and a geographer were aboard for the first time on such a voyage. Bougainville left Nantes on 15 November 1766.""",
            date=when(1766, 11), camera={"center": [-2.0, 46.5], "zoom": 5.0},
            entities=[ent("Louis Antoine de Bougainville", "Q153911", role="commander"), ent(*FR, role="the service of the ships")])
    grow(L1)
    st.state("nantes", active=True)
    st.put("fleet", start=list(NANTES), at=list(L1[-1]), move="sail", via=L1[1:-1])
    conj(st)

    # 2
    st.step("rochefort", "The Étoile joins at Rochefort", "December 1766",
            """The botanist Philibert Commerson and his valet Jean Baret boarded the Étoile at Rochefort in late December. La Giraudais gave up his large cabin to Commerson's crates and to his assistant, which gave the valet unusual privacy. Baret was in fact Jeanne Baret, a woman, and would become the first woman known to sail round the world. Bougainville, the captain and the passengers kept journals; they disagree on when her sex was found out.""",
            date=when(1766, 12), camera={"center": [-5.0, 45.0], "zoom": 5.2},
            entities=[ent("Jeanne Baret", "Q437168", role="valet and botanist, a woman in disguise"),
                      ent("Philibert Commerson", "Q595066", role="naturalist")])
    st.state("rochefort", active=True)
    st.note(offset(ROCHEFORT, east=-120_000, north=-140_000), "Baret joins as Commerson's valet", "event")

    # 3
    st.step("atlantic", "Rio and the River Plate", "Early 1767",
            """The ships crossed the line, with the ceremony Commerson described, and reached Rio de Janeiro, where the Étoile's chaplain was murdered ashore and the botanists, confined to the ship, still collected the vine Commerson named Bougainvillea. They went on to Montevideo. On the River Plate Bougainville met the Spanish commander Ruiz Puente on 31 January 1767 to hand over the Falkland colony to Spain, for which he was paid 200,000 francs in Paris and 500,000 in Buenos Aires.""",
            date=when(1767, 1, end=(1767, 3)), camera={"center": [-48.0, -22.0], "zoom": 3.6},
            entities=[ent("Rio de Janeiro", "Q8678", role="port of call"), ent("Montevideo", "Q1335", role="River Plate base")])
    grow(L2, L3)
    st.state("rio", active=True)
    st.state("montevideo", active=True)
    st.put("fleet", at=[-56.15, -34.97], move="sail", via=L2[1:] + L3[1:-1])
    conj(st)

    # 4
    st.step("falklands", "Port Louis and the Falklands", "1767",
            """The colony at Port Louis, named for the king, had never held more than 150 people. Paris decided to give it up because Spain feared the islands as a base against its Peruvian gold, and because Bougainville was out of pocket. The ships left Montevideo for the south. The sources read here do not describe the visit to Port Louis; that it lay on the way to the Strait of Magellan, and that the French left the islands now, is the mainstream reconstruction. The British had meanwhile settled Port Egmont.""",
            date=when(1767, 2, end=(1767, 6)), camera={"center": [-58.0, -46.0], "zoom": 4.0},
            entities=[ent("Falkland Islands", "Q9648", role="islands of the French colony"),
                      ent("Port Louis", "Q3435209", role="French settlement of 1764")])
    grow(L4)
    st.state("portlouis", active=True, state="founded")
    st.put("fleet", at=[-57.9, -51.45], move="sail", via=L4[1:-1])
    conj(st)

    # 5
    st.step("magellan", "Through the Strait of Magellan", "Late 1767 to early 1768",
            """The ships waited in Patagonia for favourable winds, and Baret, who carried the load on Commerson's hard excursions, won a name for courage. They then threaded the Strait of Magellan, from Cape Virgenes in the east past Cape Froward to Cape Pillar, and came out into the Pacific. The weeks that followed saw Baret help Commerson sort his plants, stones and shells. No exact passage dates survive in the sources read for this story.""",
            date=when(1767, 12, end=(1768, 2)), camera={"center": [-70.0, -53.0], "zoom": 5.0},
            entities=[ent("Strait of Magellan", "Q48365", role="passage to the Pacific")])
    grow(L5)
    st.state("strait", active=True)
    st.put("fleet", at=[-77.0, -51.0], move="sail", via=L5[1:-1])
    conj(st)

    # 6
    st.step("tuamotu", "Landfall among the Tuamotus", "22 March 1768",
            """After weeks across the empty south-eastern Pacific, Bougainville raised islands of the Tuamotu group on 22 March 1768. He was looking for the great Southern Continent that geographers of the age still expected, and he sailed west along the chain without a settled plan for a stop. The Tuamotus are low coral atolls, easily missed, and the long run from the strait had left the crews hungry for fresh food.""",
            date=when(1768, 3, end=(1768, 3)), camera={"center": [-135.0, -22.0], "zoom": 3.6},
            entities=[])
    grow(L6)
    st.state("tuamotus", active=True)
    st.put("fleet", at=[-141.5, -18.5], move="sail", via=L6[1:-1])
    conj(st)

    # 7
    st.step("tahiti", "New Cythera", "April 1768",
            """On 2 April he sighted the peak of Mehetia and soon anchored off Tahiti, which he named New Cythera and claimed for France, unaware that Samuel Wallis had visited and claimed it for Britain less than a year before. Bougainville's account says Baret was exposed as a woman when Tahitians crowded round her ashore; other journals place her unmasking later, in New Ireland. The Tahitian Ahutoru chose to sail with the French.""",
            date=when(1768, 4), camera={"center": [-148.0, -17.5], "zoom": 5.4},
            entities=[ent("Tahiti", "Q42000", role="New Cythera", show=True), ent("Samuel Wallis", "Q433993", role="British rival, there in 1767")])
    grow(L7)
    st.state("tahiti", active=True, state="captured", by="fr")
    st.put("fleet", at=[-149.6, -17.45], move="sail", via=L7[1:-1])
    conj(st)

    # 8
    st.step("samoa", "Samoa and the New Hebrides", "May 1768",
            """Leaving Tahiti, the ships ran west to the southern Samoan islands and on to the New Hebrides, in the modern Vanuatu, still seeking the Southern Continent. On sighting Espiritu Santo, the largest island, Bougainville turned west again. No landing at either group is recorded in the sources used here, and the route between the islands is reconstructed.""",
            date=when(1768, 5), camera={"center": [-176.0, -14.5], "zoom": 3.4},
            entities=[ent("New Hebrides", "Q752431", role="Vanuatu of today"), ent("Espiritu Santo", "Q337524", role="island sighted")])
    grow(L8)
    st.state("espiritu", active=True)
    st.put("fleet", at=[167.7, -15.4], move="sail", via=L8[1:-1])
    conj(st)

    # 9
    st.step("reef", "Breakers off the Great Barrier Reef", "4 June 1768",
            """Heading west, the ships nearly ran on heavy breakers on 4 June and Bougainville had to bear north and east. He had almost found the Great Barrier Reef, the long coral wall off eastern Australia. This forced the shift that took the expedition through the Louisiade seas toward the Solomons rather than on to the Australian coast. The exact position of the breakers is not given in the sources read for this story.""",
            date=when(1768, 6, end=(1768, 6)), camera={"center": [152.0, -12.0], "zoom": 4.2},
            entities=[])
    grow(L9[:-1])
    st.state("louisiade", active=True)
    st.put("fleet", at=[154.5, -9.0], move="sail", via=L9[1:-2])
    conj(st)

    # 10
    st.step("solomons", "The Solomons and Bougainville Island", "June 1768",
            """The ships sailed through what are now the Solomon Islands. The people there were hostile, so no one landed, but Bougainville named the large island at the north-west end of the group after himself; it is part of Papua New Guinea today. The crews were short of food. The sources give no more detail of the passage than the refusal to land.""",
            date=when(1768, 6, end=(1768, 7)), camera={"center": [154.0, -6.0], "zoom": 4.8},
            entities=[ent("Bougainville Island", "Q201766", role="named for him"), ent("Papua New Guinea", "Q691", role="state of today")])
    grow([L9[-2], L9[-1]])
    st.state("bougainvilleisland", active=True)
    st.put("fleet", at=[155.9, -6.6], move="sail", via=[[155.3, -7.5]])
    conj(st)

    # 11
    st.step("newireland", "Attack off New Ireland", "July 1768",
            """Off New Ireland people attacked the expedition, and in mid-July, several journals say, Baret was caught out and her sex confirmed by other servants. Short of food, the French made for the Moluccas. The route runs along the north coast of New Guinea to Buru in the Dutch sphere, where supplies could be had. The sources do not name the stops on this leg.""",
            date=when(1768, 7, end=(1768, 9)), camera={"center": [140.0, -3.0], "zoom": 3.4},
            entities=[ent("Buru", "Q271030", role="Moluccan island reached")])
    grow(L10, L11)
    st.state("buru", active=True)
    st.put("fleet", at=[127.3, -3.4], move="sail", via=L10[0:] + L11[1:-1])
    conj(st)

    # 12
    st.step("batavia", "Batavia", "Autumn 1768",
            """At Dutch Batavia, the hub of the East Indies, the French learned that Wallis and Philip Carteret had been before them to Tahiti and the Pacific. The crews were desperately short of food, and they took on supplies before the long Indian Ocean crossing. The month of arrival is not given in the sources read; late 1768 is the mainstream reconstruction.""",
            date=when(1768, 9, end=(1768, 12)), camera={"center": [112.0, -6.0], "zoom": 4.4},
            entities=[ent("Batavia", "Q1199713", role="Dutch port")])
    grow(L12)
    st.state("batavia", active=True)
    st.put("fleet", at=[106.85, -6.05], move="sail", via=L12[1:-1])
    conj(st)

    # 13
    st.step("mauritius", "Isle de France", "Late 1768 to early 1769",
            """The longer stop was Mauritius, then the French Isle de France. Commerson found his friend Pierre Poivre governing it, and he and Baret stayed as Poivre's guests; Bougainville probably welcomed this, since it removed a woman illegally on board. Baret was granted property in Port Louis in 1770 and later returned to France; Commerson died on the island in 1773. The ships went on round the Cape.""",
            date=when(1768, 12, end=(1769, 1)), camera={"center": [57.0, -22.0], "zoom": 4.4},
            entities=[ent("Mauritius", "Q1027", role="French island station"), ent("Jeanne Baret", "Q437168", role="stayed on the island")])
    grow(L13)
    st.state("mauritius", active=True)
    st.put("fleet", at=[57.4, -20.1], move="sail", via=L13[1:-1])
    conj(st)

    # 14
    st.step("saintmalo", "Home at Saint-Malo", "16 March 1769",
            """On 16 March 1769 the expedition reached Saint-Malo and completed its circumnavigation, the first by a French ship. Of 340 men only seven had died, a remarkably low toll that was credited to Bougainville's careful management. The voyage had restored some French prestige after the losses of the Seven Years' War. The return passed the Cape of Good Hope; the sources used here give no ports between Mauritius and France.""",
            date=when(1769, 3), camera={"center": [-5.0, 30.0], "zoom": 3.0},
            entities=[ent("Saint-Malo", "Q163108", role="port of return")])
    grow(L14)
    st.state("saintmalo", active=True)
    st.put("fleet", at=[-2.4, 48.75], move="sail", via=L14[1:-1])
    conj(st)

    # 15
    st.step("legacy", "Ahutoru, the book and the noble savage", "1769 to 1771",
            """Bougainville brought the Tahitian Ahutoru to France and presented him to society and to the king at Versailles. Ahutoru left again two years later and died of smallpox in October 1771. That year Bougainville published his Voyage autour du monde, which presented Tahiti as an earthly paradise and fed the idea of the noble savage that Rousseau's circle and Diderot's Supplement took up.""",
            date=when(1769, 4, end=(1771, 10)), camera={"center": [2.0, 47.0], "zoom": 4.6},
            entities=[ent("Louis Antoine de Bougainville", "Q153911", role="author of the Voyage")])
    st.state("paris", active=True)

    features = [
        city("nantes", NANTES, "Nantes", name="Nantes", qid="Q12191", kind="port"),
        city("rochefort", ROCHEFORT, "Rochefort", name="Rochefort", qid="Q207587", kind="port"),
        city("rio", RIO, "Rio de Janeiro", name="Rio de Janeiro", qid="Q8678", kind="port"),
        city("montevideo", MONTEVIDEO, "Montevideo", name="Montevideo", qid="Q1335", kind="port"),
        city("portlouis", PORT_LOUIS, "Port Louis (French colony, 1764)", name="Port Louis", qid="Q3435209", kind="port"),
        site("strait", (-70.4, -53.1), "Strait of Magellan", "Strait of Magellan", "Q48365"),
        site("tuamotus", (-141.76, -18.75), "Tuamotus", "Tuamotus", "Q183963"),
        site("tahiti", TAHITI, "Tahiti (New Cythera)", "Tahiti", "Q42000"),
        site("espiritu", ESPIRITU, "Espiritu Santo", "Espiritu Santo", "Q337524"),
        site("louisiade", (153.0, -11.2), "Louisiade seas", "Louisiade Archipelago", "Q1127200"),
        site("bougainvilleisland", BOUGAINVILLE_I, "Bougainville Island", "Bougainville Island", "Q201766"),
        site("buru", BURU, "Buru", "Buru", "Q271030"),
        city("batavia", BATAVIA, "Batavia", name="Batavia", qid="Q1199713", kind="port"),
        city("mauritius", MAURITIUS, "Port Louis, Isle de France", name="Mauritius", qid="Q1027", kind="port"),
        city("saintmalo", SAINT_MALO, "Saint-Malo", name="Saint-Malo", qid="Q163108", kind="port"),
        city("paris", PARIS, "Paris and Versailles", name="Paris", qid="Q90", kind="city"),
        march("route", "Bougainville's route, 1766–69", sea_chain(L1), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="louis-antoine-de-bougainville", kind="exploration",
        entity={"name": "Louis Antoine de Bougainville", "wikidata": "Q153911"},
        title="Bougainville's circumnavigation, 1766–1769", date_label="1766–1769", year=1766,
        period={"start": {"year": 1766, "month": 11}, "end": {"year": 1771, "month": 10}},
        camera={"center": [-40.0, -10.0], "zoom": 1.8},
        intro="""In 1766 the French crown let Louis Antoine de Bougainville sail round the world. A soldier of the Seven Years' War, he had already founded a French colony on the Falkland Islands and handed it over to Spain. Two ships, the Boudeuse and the Étoile, left Nantes in November 1766 with some 340 men by the sources count, scientists among them, and a woman in disguise, Jeanne Baret, who became the first woman known to circumnavigate. They crossed the Atlantic, passed through the Strait of Magellan, reached Tahiti in April 1768, crossed the date line among the Samoan and Vanuatu islands, passed the Solomons and Batavia, and came home to Saint-Malo in March 1769.""",
        outcome="""The first French circumnavigation ended with only seven of 340 men lost, and the account of Tahiti shaped the European idea of the noble savage.""",
        uncertainty="""Every sea leg is reconstructed from the named capes, straits and islands, not traced: the Atlantic run, the Strait of Magellan passage, the Pacific crossing, the line through Samoa and the New Hebrides, the position of the breakers of 4 June, the New Guinea coast leg and the two returns. The Port Louis call, the Rio dates and the month of Batavia are not in the sources read; they follow the mainstream account. Journals disagree on when Baret was unmasked: Bougainville says Tahiti, others say New Ireland. The article gives his birth as 12 November 1729 while Wikidata has 11 November.""",
        legend=[{"swatch": "#1d4ed8", "label": "Route of the expedition (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Port, landfall or island", "style": "dot"}],
        sources=[{"title": "Louis Antoine de Bougainville — Wikipedia", "url": "https://en.wikipedia.org/wiki/Louis_Antoine_de_Bougainville", "kind": "web"},
                 {"title": "Jeanne Baret — Wikipedia", "url": "https://en.wikipedia.org/wiki/Jeanne_Baret", "kind": "web"}],
        sides=[{"id": "fr", "name": "France", "color": "#1d4ed8"}],
        units=[{"id": "fleet", "side": "fr", "kind": "fleet", "label": "Boudeuse and Étoile"}],
        features=features,
    )
