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
RIO_ANCH = (-43.13, -23.0)       # off the mouth of Guanabara Bay
MONTEVIDEO = (-56.191, -34.906)
MVD_ANCH = (-56.15, -34.97)
PORT_LOUIS = (-58.132, -51.533)
TAHITI = (-149.467, -17.667)
ESPIRITU = (166.9, -15.417)
BOUGAINVILLE_I = (155.384, -6.244)
MOLUCCAS = (128.4, -2.3)         # Seram Sea, north of Seram: "made for the Moluccas", no island named
BATAVIA = (106.813, -6.135)
BATAVIA_ANCH = (106.85, -6.02)
MAURITIUS = (57.5, -20.16)
SAINT_MALO = (-2.026, 48.649)
PARIS = (2.352, 48.857)

L1 = [NANTES, (-2.3, 47.1), (-2.4, 46.3), AIX]
# Baret article order: Montevideo, then Rio, then "a second visit to Montevideo", then Patagonia
L2 = [AIX, (-5.0, 45.0), (-10.0, 43.8), (-11.0, 40.0), (-17.0, 28.0), (-23.0, 14.0), (-30.0, 0.0), (-33.5, -8.0),
      (-37.0, -14.0), (-37.8, -19.0), (-40.0, -24.5), (-46.0, -30.0), (-52.5, -35.2), (-55.0, -35.25), MVD_ANCH]
L3 = [MVD_ANCH, (-55.0, -35.25), (-52.5, -35.0), (-48.0, -29.5), (-44.0, -24.5), RIO_ANCH]
L4 = list(reversed(L3))
L5 = [MVD_ANCH, (-55.6, -35.6), (-56.0, -38.5), (-59.5, -43.0), (-63.0, -47.0), (-66.5, -50.5), (-68.35, -52.35),
      (-69.6, -52.65), (-70.4, -53.1), (-70.7, -53.4), (-70.8, -53.75), (-71.1, -54.0), (-73.0, -53.4),
      (-74.7, -52.75), (-77.0, -51.0)]
L6 = [(-77.0, -51.0), (-95.0, -40.0), (-115.0, -28.0), (-135.0, -20.0), (-141.5, -18.5)]
L7 = [(-141.5, -18.5), (-148.1, -17.8), (-149.6, -17.45)]
L8 = [(-149.6, -17.45), (-155.0, -16.5), (-165.0, -14.5), (-169.8, -14.1), (-176.0, -14.2), (-179.5, -14.6),
      (178.0, -15.0), (172.0, -15.3), (167.7, -15.4)]
L9 = [(167.7, -15.4), (167.55, -14.6), (166.9, -14.25), (166.2, -14.4), (163.0, -15.2), (155.0, -15.5),
      (148.0, -15.6), (151.0, -12.0), (154.5, -9.0)]
L9B = [(154.5, -9.0), (156.05, -7.5), (156.3, -6.75), (156.1, -6.2)]
L10 = [(156.1, -6.2), (155.3, -5.0), (153.6, -4.9), (152.65, -4.95)]
L11 = [(152.65, -4.95), (152.62, -4.4), (152.4, -3.85), (151.0, -3.3), (148.5, -2.8), (145.0, -3.0), (142.0, -2.7),
       (139.5, -1.5), (137.0, -0.4), (135.0, -0.2), (133.0, 0.2), (131.0, 0.5), (129.9, 0.3), (129.2, -1.2), MOLUCCAS]
L12 = [MOLUCCAS, (126.6, -2.75), (125.5, -3.3), (124.6, -6.2), (122.5, -6.85), (120.6, -6.85), (117.5, -6.7),
       (115.5, -6.3), (113.5, -6.0), (110.6, -6.0), (108.3, -6.0), (107.0, -5.82), BATAVIA_ANCH]
L13 = [BATAVIA_ANCH, (106.6, -5.9), (106.3, -5.75), (105.93, -5.88), (105.65, -6.2), (104.9, -6.45),
       (100.0, -10.0), (80.0, -17.0), (57.4, -20.1)]
L14 = [(57.4, -20.1), (48.0, -27.0), (35.0, -33.5), (18.5, -35.3), (10.0, -28.0), (-5.0, -12.0), (-18.0, 8.0),
       (-20.0, 20.0), (-19.0, 30.0), (-14.5, 38.0), (-10.8, 43.8), (-6.0, 47.6), (-5.5, 48.25), (-5.3, 48.75),
       (-4.0, 49.0), (-3.0, 49.0), (-2.15, 48.72)]

FR = ("French Navy", "Q217406")


def build() -> dict:
    st = Story()
    allseg = []

    def grow(*segs):
        allseg.extend(segs)
        st.state("route", active=True, line=chain(*allseg))

    # 1
    st.step("nantes", "Sailing from Nantes", "November 1766",
            """In 1766 Louis XV allowed Bougainville to circle the globe. He had already planted a French settlement in the Falkland Islands at his own expense. Now two ships were made ready, the frigate Boudeuse under Duclos-Guyot and the storeship Étoile under La Giraudais, with a crew of 214 on the Boudeuse and 116 on the Étoile. It was the first expedition to circumnavigate the globe with professional naturalists and geographers aboard. Bougainville left Nantes on 15 November 1766.""",
            date=when(1766, 11), camera={"center": [-2.0, 46.5], "zoom": 5.0},
            entities=[ent("Louis Antoine de Bougainville", "Q153911", role="commander"), ent(*FR, role="the service of the ships")])
    grow(L1)
    st.state("nantes", active=True)
    st.put("fleet", start=list(NANTES), at=list(L1[-1]), move="sail", via=L1[1:-1])
    conj(st)

    # 2
    st.step("rochefort", "Commerson and Baret join at Rochefort", "December 1766",
            """The botanist Philibert Commerson and his valet Jean Baret joined the expedition at Rochefort in late December and were assigned to the storeship Étoile. Because Commerson brought so much equipment, La Giraudais gave up his large cabin to him and his assistant, which gave the valet far more privacy than the crowded ship allowed. Baret was in fact Jeanne Baret, a woman, and would become the first woman known to sail round the world. Besides Bougainville's own account, three memoirs of the voyage mention her, by Commerson with Pierre Duclos-Guyot, by the paying passenger Prince of Nassau-Siegen and by the Étoile's surgeon François Vivès; they disagree on when her sex was found out.""",
            date=when(1766, 12), camera={"center": [-5.0, 45.0], "zoom": 5.2},
            entities=[ent("Jeanne Baret", "Q437168", role="valet and botanist, a woman in disguise"),
                      ent("Philibert Commerson", "Q595066", role="naturalist")])
    st.state("rochefort", active=True)
    st.note(offset(ROCHEFORT, east=-120_000, north=-140_000), "Baret joins as Commerson's valet", "event")

    # 3
    st.step("atlantic", "Across the Atlantic to Montevideo", "Early 1767",
            """On 31 January 1767, at the River Plate, Bougainville met the Spanish commander Felipe Ruiz Puente, the future governor of the islands, to transfer possession of the Falkland colony and evacuate its French population. For the botanists on the Étoile there was little to do after the ceremony of crossing the line, which Commerson described, until the ship reached Montevideo. There they set out across the surrounding plains and mountains; Commerson's leg still troubled him, and Baret seems to have done much of the carrying.""",
            date=when(1767, 1, end=(1767, 3)), camera={"center": [-50.0, -28.0], "zoom": 3.4},
            entities=[ent("Montevideo", "Q1335", role="River Plate base")])
    grow(L2)
    st.state("montevideo", active=True)
    st.put("fleet", at=list(MVD_ANCH), move="sail", via=L2[1:-1])
    conj(st)

    # 4
    st.step("falklands", "The Falklands given up, and Rio", "1767",
            """The colony at Port Louis, named after Louis XV, had never numbered more than 150 people. For financial reasons, since Bougainville had paid for the expeditions, and diplomatic ones, since Spain feared the islands would become a rear base for attacks on its Peruvian gold, the French government ordered him to dismantle the colony and sell it to Spain. He received 200,000 francs in Paris and a further 500,000 in Buenos Aires. Spain agreed to maintain the colony, preventing Britain from claiming title to the islands; the British, Bougainville wrote, had sent a colony to Port Egmont in 1766. From Montevideo the Étoile went on to Rio de Janeiro, where its chaplain was murdered ashore. Commerson was confined to the ship while his leg healed, but he and Baret still collected the vine he named Bougainvillea. Then came a second visit to Montevideo.""",
            date=when(1767, 2, end=(1767, 10)), camera={"center": [-52.0, -37.0], "zoom": 3.2},
            entities=[ent("Falkland Islands", "Q9648", role="islands of the French colony"),
                      ent("Port Louis", "Q3435209", role="French settlement of 1764, transferred to Spain in 1767"),
                      ent("Rio de Janeiro", "Q8678", role="port of call")])
    grow(L3, L4)
    st.state("portlouis", active=True)
    st.state("rio", active=True)
    st.put("fleet", at=list(MVD_ANCH), move="sail", via=L3[1:] + L4[1:-1])
    conj(st)

    # 5
    st.step("magellan", "Through the Strait of Magellan", "1767 to March 1768",
            """After the second visit to Montevideo the ships went south and waited in Patagonia for favourable winds to carry them through the Strait of Magellan. Baret went with Commerson on the most troublesome excursions over rugged terrain and gained a reputation for courage and strength. They then threaded the strait, from its wide eastern mouth past Cape Froward to its Pacific entrance by Cabo Pilar. In the weeks that followed, as the ships entered the Pacific, Baret helped Commerson organise and catalogue their plants, stones and shells.""",
            date=when(1767, 12, end=(1768, 2)), camera={"center": [-64.0, -45.0], "zoom": 3.4},
            entities=[ent("Strait of Magellan", "Q48365", role="passage to the Pacific")])
    grow(L5)
    st.state("strait", active=True)
    st.put("fleet", at=[-77.0, -51.0], move="sail", via=L5[1:-1])
    conj(st)

    # 6
    st.step("tuamotu", "Landfall among the Tuamotus", "22 March 1768",
            """Sailing west across the Pacific from the strait, Bougainville sighted islands of the Tuamotu group on 22 March 1768. He was looking for the Southern Continent. The Tuamotus, the largest chain of atolls in the world, are coral low islands, high sand bars built on coral reefs.""",
            date=when(1768, 3, end=(1768, 3)), camera={"center": [-135.0, -22.0], "zoom": 3.6},
            entities=[ent("Tuamotus", "Q183963", role="atolls sighted")])
    grow(L6)
    st.state("tuamotus", active=True)
    st.put("fleet", at=[-141.5, -18.5], move="sail", via=L6[1:-1])
    conj(st)

    # 7
    st.step("tahiti", "New Cythera", "April 1768",
            """On 2 April he sighted the peak of Mehetia and shortly after reached Tahiti, which he named New Cythera and claimed for France. He had narrowly missed being its discoverer: the British explorer Samuel Wallis had visited and claimed it less than a year before. Bougainville's account says Baret was exposed as a woman when Tahitians crowded round her ashore; the other journals do not corroborate it, though Vivès has Ahutoru point her out on board, and all three place her discovery later, in New Ireland. Ahutoru, born on Raiatea and the brother of Ereti, the chief of the village where Bougainville anchored, volunteered to sail with the French.""",
            date=when(1768, 4), camera={"center": [-148.0, -17.5], "zoom": 5.4},
            entities=[ent("Tahiti", "Q42000", role="New Cythera", show=True), ent("Samuel Wallis", "Q433993", role="British rival, there in 1767")])
    grow(L7)
    st.state("tahiti", active=True)
    st.put("fleet", at=[-149.6, -17.45], move="sail", via=L7[1:-1])
    conj(st)

    # 8
    st.step("samoa", "Samoa and the New Hebrides", "April to June 1768",
            """Leaving Tahiti on 15 April, the ships sailed west to southern Samoa and on to the New Hebrides, the modern Vanuatu. On sighting Espiritu Santo, the largest island of the group, Bougainville turned west, still looking for the Southern Continent.""",
            date=when(1768, 4, end=(1768, 5)), camera={"center": [-176.0, -14.5], "zoom": 3.4},
            entities=[ent("Espiritu Santo", "Q337524", role="island sighted")])
    grow(L8)
    st.state("espiritu", active=True)
    st.put("fleet", at=[167.7, -15.4], move="sail", via=L8[1:-1])
    conj(st)

    # 9
    st.step("reef", "Breakers off the Great Barrier Reef", "4 June 1768",
            """Heading west, the ships nearly ran into heavy breakers on 4 June, and Bougainville had to change course to the north and east. He had almost found the Great Barrier Reef. Turning away, he passed the Louisiade islands, which he named for Louis XV, and went on toward the Solomons.""",
            date=when(1768, 6, end=(1768, 6)), camera={"center": [158.0, -12.0], "zoom": 3.8},
            entities=[ent("Louisiade Archipelago", "Q1127200", role="islands he named for Louis XV")])
    grow(L9)
    st.state("louisiade", active=True)
    st.put("fleet", at=list(L9[-1]), move="sail", via=L9[1:-1])
    conj(st)

    # 10
    st.step("solomons", "The Solomons and Bougainville Island", "June 1768",
            """The ships sailed through what is now known as the Solomon Islands, but because of the hostility of the people there Bougainville avoided landing. He named the largest island of the archipelago, Bougainville Island, after himself; it is part of Papua New Guinea today.""",
            date=when(1768, 6, end=(1768, 7)), camera={"center": [155.0, -6.5], "zoom": 5.0},
            entities=[ent("Bougainville Island", "Q201766", role="named for him")])
    grow(L9B)
    st.state("bougainvilleisland", active=True)
    st.put("fleet", at=list(L9B[-1]), move="sail", via=L9B[1:-1])
    conj(st)

    # 11
    st.step("newireland", "Attack off New Ireland", "July 1768",
            """Bougainville anchored at New Ireland on 6 July 1768, and people from the island attacked the expedition. There, in mid-July by the surgeon Vivès's account, Baret was caught off guard, stripped and examined by a group of other servants; Duclos-Guyot and Nassau-Siegen also record that she was found to be a woman in New Ireland, without giving details. After the attack the French made for the Moluccas.""",
            date=when(1768, 7, end=(1768, 9)), camera={"center": [140.0, -3.0], "zoom": 3.4},
            entities=[ent("Maluku Islands", "Q3827", role="the Moluccas, made for after the attack")])
    grow(L10, L11)
    st.state("moluccas", active=True)
    st.put("fleet", at=list(MOLUCCAS), move="sail", via=L10[1:] + L11[1:-1])
    conj(st)

    # 12
    st.step("batavia", "Batavia", "1768",
            """After crossing the Pacific the expedition was desperately short of food, and it made a brief stop for supplies in the Dutch East Indies. At Batavia, the centre of the Dutch East India Company's trading network in Asia, the French received news of Samuel Wallis and Philip Carteret, whose British expedition had been in the Pacific before them and had reached Tahiti first.""",
            date=when(1768, 9, end=(1768, 10)), camera={"center": [114.0, -5.0], "zoom": 4.0},
            entities=[ent("Batavia", "Q1199713", role="Dutch port")])
    grow(L12)
    st.state("batavia", active=True)
    st.put("fleet", at=list(BATAVIA_ANCH), move="sail", via=L12[1:-1])
    conj(st)

    # 13
    st.step("mauritius", "Isle de France", "1768",
            """The longer stop was at Mauritius, then the Isle de France, an important French trading station. Commerson was delighted to find his old friend and fellow botanist Pierre Poivre holding office there, and he and Baret stayed behind as Poivre's guests; Bougainville probably encouraged this, as it rid him of the problem of a woman illegally on board. Baret was granted property in Port Louis in 1770 and most likely reached France in 1775; Commerson died on the island in 1773.""",
            date=when(1768, 11, end=(1768, 12)), camera={"center": [57.0, -22.0], "zoom": 4.4},
            entities=[ent("Isle de France", "Q12060804", role="French island colony"), ent("Jeanne Baret", "Q437168", role="stayed on the island")])
    grow(L13)
    st.state("mauritius", active=True)
    st.put("fleet", at=[57.4, -20.1], move="sail", via=L13[1:-1])
    conj(st)

    # 14
    st.step("saintmalo", "Home at Saint-Malo", "16 March 1769",
            """On 16 March 1769 the expedition reached Saint-Malo and completed its circumnavigation. Bougainville became the 14th navigator, and the first Frenchman, to sail around the world, though some hold that Richard of Normandie, who sailed in Magellan's fleet, was the first Frenchman to do so. The expedition had lost only seven of its 340 crew, an extremely low level of casualties that was considered a credit to Bougainville's enlightened management. The voyage bolstered the prestige of France after its defeats in the Seven Years' War.""",
            date=when(1769, 3), camera={"center": [-5.0, 30.0], "zoom": 3.0},
            entities=[ent("Saint-Malo", "Q163108", role="port of return")])
    grow(L14)
    st.state("saintmalo", active=True)
    st.put("fleet", at=list(L14[-1]), move="sail", via=L14[1:-1])
    conj(st)

    # 15
    st.step("legacy", "Ahutoru, the book and the noble savage", "1769 to 1771",
            """Bougainville brought Ahutoru to France and introduced him to high society and to the King and Queen at Versailles. After about a year in Paris, Ahutoru set out for home in 1770, with Bougainville paying part of the cost, but he died of smallpox on the way in late 1771. That year Bougainville published his Voyage autour du monde. It described Tahiti as an earthly paradise, and its picture of the noble savage influenced philosophers such as Jean-Jacques Rousseau; Denis Diderot's Supplément au voyage de Bougainville used the Tahitians as noble savages to criticise Western ways of living and thinking.""",
            date=when(1769, 4, end=(1771, 11)), camera={"center": [2.0, 47.0], "zoom": 4.6},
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
        site("moluccas", MOLUCCAS, "Moluccas", "Maluku Islands", "Q3827"),
        city("batavia", BATAVIA, "Batavia", name="Batavia", qid="Q1199713", kind="port"),
        city("mauritius", MAURITIUS, "Isle de France (Mauritius)", name="Isle de France", qid="Q12060804", kind="port"),
        city("saintmalo", SAINT_MALO, "Saint-Malo", name="Saint-Malo", qid="Q163108", kind="port"),
        city("paris", PARIS, "Paris and Versailles", name="Paris", qid="Q90", kind="city"),
        march("route", "Bougainville's route, 1766–69", sea_chain(L1), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="louis-antoine-de-bougainville", kind="exploration",
        entity={"name": "Louis Antoine de Bougainville", "wikidata": "Q153911"},
        title="Bougainville's circumnavigation, 1766–1769", date_label="1766–1769", year=1766,
        period={"start": {"year": 1766, "month": 11}, "end": {"year": 1771, "month": 11}},
        camera={"center": [-40.0, -10.0], "zoom": 1.8},
        intro="""In 1766 the French crown let Louis Antoine de Bougainville sail round the world. A soldier of the Seven Years' War, he had already founded a French colony on the Falkland Islands, and on this voyage he handed it over to Spain. Two ships, the Boudeuse and the Étoile, left Nantes in November 1766, the first expedition to circle the globe with professional naturalists and geographers aboard. At Rochefort the botanist Commerson joined with a valet who was a woman in disguise, Jeanne Baret, the first woman known to circumnavigate the globe. The ships called at Montevideo and Rio de Janeiro, passed through the Strait of Magellan, reached Tahiti in April 1768, sailed west by Samoa, the New Hebrides and the Solomons to Batavia and Mauritius, and came home to Saint-Malo in March 1769.""",
        outcome="""The voyage made Bougainville the first Frenchman to sail round the world, with only seven of its 340 crew lost, and his account of Tahiti powerfully expressed the idea of the noble savage.""",
        uncertainty="""Every sea leg is a reconstruction drawn between the named ports, straits and islands, not a traced track: the Atlantic crossing, the runs between Montevideo and Rio, the Patagonian coast and the strait, the Pacific crossing, the line through Samoa and the New Hebrides, the position of the breakers of 4 June, the passage through the Solomons, the leg from New Ireland along New Guinea to the Moluccas, where no island is named for the stop, the run on to Batavia, and the return from Mauritius round the Cape of Good Hope. The dates of the calls at Montevideo and Rio, of the strait passage, of the Samoa and New Hebrides sightings and of the stops at Batavia and Mauritius are estimates set between the dated events. Accounts differ on when Baret was found to be a woman: Bougainville places it on Tahiti in April 1768; Vivès describes an incident on New Ireland in mid-July, and Duclos-Guyot and Nassau-Siegen also record her discovery there. The crews are given as 214 aboard the Boudeuse and 116 aboard the Étoile, and the losses as seven of 340 crew. Ahutoru's death is dated both to October 1771 and to 6 November 1771, at Fort Dauphin in Madagascar. Poivre's post on the island is given as governor in one account and as intendant in another. The visit to the Louisiade islands is dated only to 1768; its place between the breakers and the Solomons is inferred.""",
        legend=[{"swatch": "#1d4ed8", "label": "Route of the expedition (reconstructed)", "style": "line"},
                {"swatch": "#b45309", "label": "Port, landfall or island", "style": "dot"}],
        sources=[{"title": "Louis Antoine de Bougainville — Wikipedia", "url": "https://en.wikipedia.org/wiki/Louis_Antoine_de_Bougainville", "kind": "web"},
                 {"title": "Jeanne Baret — Wikipedia", "url": "https://en.wikipedia.org/wiki/Jeanne_Baret", "kind": "web"},
                 {"title": "Ahutoru — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ahutoru", "kind": "web"},
                 {"title": "Philibert Commerson — Wikipedia", "url": "https://en.wikipedia.org/wiki/Philibert_Commerson", "kind": "web"},
                 {"title": "New Ireland (island) — Wikipedia", "url": "https://en.wikipedia.org/wiki/New_Ireland_(island)", "kind": "web"},
                 {"title": "Louisiade Archipelago — Wikipedia", "url": "https://en.wikipedia.org/wiki/Louisiade_Archipelago", "kind": "web"},
                 {"title": "Port Louis, Falkland Islands — Wikipedia", "url": "https://en.wikipedia.org/wiki/Port_Louis,_Falkland_Islands", "kind": "web"},
                 {"title": "Strait of Magellan — Wikipedia", "url": "https://en.wikipedia.org/wiki/Strait_of_Magellan", "kind": "web"},
                 {"title": "Samuel Wallis — Wikipedia", "url": "https://en.wikipedia.org/wiki/Samuel_Wallis", "kind": "web"}],
        sides=[{"id": "fr", "name": "France", "color": "#1d4ed8"}],
        units=[{"id": "fleet", "side": "fr", "kind": "fleet", "label": "Boudeuse and Étoile"}],
        features=features,
    )
