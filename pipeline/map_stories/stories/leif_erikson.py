"""Leif Erikson's voyage to Vinland, 1000-1003 — map story builder (schema 3, exploration).
Sources: the Wikipedia articles Leif Erikson, L'Anse aux Meadows, Vinland, Erik the Red, Norse settlements in Greenland
and Olaf Tryggvason, read through `brief` and `research`.
Anchors: Brattahlid, Cape Farewell, Trondheim and L'Anse aux Meadows from their own coordinates; Belle Isle and
Cape Bauld by the article's tentative identifications. Reconstructed: every sailing line and the area called Vinland.
The Norway-to-Greenland leg of the Saga of Erik the Red is drawn as an alternative, not as fact."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

TRONDHEIM = (10.395, 63.430)
BRATT = (-45.516, 61.156)
FAREWELL = (-43.912, 59.774)
HELLU = (-62.0, 66.2)       # Helluland: Baffin Island or northern Labrador (conjectural)
MARK = (-57.0, 53.9)        # Markland: near Cape Porcupine, Labrador (conjectural)
BELLE = (-55.35, 51.93)     # Belle Isle (tentative)
BAULD = (-55.43, 51.64)     # Cape Bauld (tentative)
LANSE = (-55.531, 51.595)   # L'Anse aux Meadows P625

FJORD = [(-47.2, 60.5), (-46.5, 60.72), (-46.1, 60.88), (-45.85, 61.0), (-45.62, 61.10)]  # sea -> Eiriksfjord -> Brattahlid
FJORD_OUT = list(reversed(FJORD))
LEG0 = [TRONDHEIM, (10.1, 63.48), (9.85, 63.57), (9.65, 63.68), (9.3, 63.82), (8.5, 64.05), (-3.0, 62.3), (-20.0, 62.2),
        (-35.0, 60.6), (-42.0, 59.3), (-44.0, 59.45), (-46.3, 59.95), *FJORD, BRATT]
LEG1 = [BRATT, *FJORD_OUT, (-48.5, 60.2), (-54.0, 62.5), (-60.0, 65.0), (-62.5, 66.0)]
LEG2 = [(-62.5, 66.0), (-60.5, 62.5), (-57.5, 58.0), (-56.0, 54.2)]
LEG3 = [(-56.0, 54.2), (-55.2, 52.6), (-55.3, 52.06), (-55.48, 51.9), (-55.38, 51.7)]  # off Belle Isle, round Cape Bauld
LEG4 = [LANSE, (-55.45, 51.69), (-55.3, 51.73), (-52.5, 53.0), (-48.5, 57.0), *FJORD, BRATT]

NORSE_GL = ("Norse settlements in Greenland", "Q16488964")
NORWAY = ("Kingdom of Norway", "Q2196956")
ICELAND = ("Icelandic Commonwealth", "Q62389")
LEIF = ("Leif Erikson", "Q42838")
ERIK = ("Erik the Red", "Q172345")


def build() -> dict:
    st = Story()

    st.step("norway", "At the court of Olaf", "995-1000",
            """One saga has Leif at the Norwegian court of King Olaf Tryggvason, where he took the new faith and was sent to
            bring it to Greenland. On that way home a storm drove him off course to an unknown shore. This version is the
            Saga of Erik the Red; the Saga of the Greenlanders tells it differently, and Leif's missionary commission may
            itself be fictional. A version of Olaf Tryggvason's Saga in Flateyjarbók makes no mention of his being blown off
            course: after he reached Greenland, the whole country was converted, his father included.""",
            date=when(1000, 1, end=(1000, 4)), camera={"center": [-15.0, 62.0], "zoom": 3.0},
            entities=[ent(*NORWAY, role="Olaf's kingdom", show=True), ent(*LEIF, role="Greenland chief's son")])
    st.state("trondheim", active=True)
    st.state("passage", active=True)
    st.note((-3.0, 63.4), "Alternative account: sails from Norway", "label")

    st.step("greenland", "Home in the Eastern Settlement", "c. 1000",
            """Leif grew up at his father's estate of Brattahlid in the Eastern Settlement, the colony Erik the Red had
            founded in Greenland. In the Saga of the Greenlanders he buys the ship of Bjarni Herjolfsson, who had sighted
            unknown coasts years before, and gathers thirty-five men. Erik was meant to go too but fell from his horse on
            the way to the ship, which was read as a bad omen, so Leif sailed without him.""",
            date=when(1000, 6, end=(1000, 8)), camera={"center": [-45.5, 61.0], "zoom": 5.0},
            entities=[ent(*NORSE_GL, role="the colony", show=True), ent(*ERIK, role="father, stayed behind"),
                      ent("Bjarni Herjólfsson", "Q355228", role="sold the ship"), ent(*LEIF, role="leader")])
    st.state("passage", active=False)
    st.state("trondheim", active=False)
    st.state("brattahlid", active=True)
    st.put("leif", start=list(BRATT), at=list(BRATT))

    st.step("helluland", "Flat-Rock Land", "c. 1000",
            """Following Bjarni's course in reverse, Leif landed first on a rocky and desolate coast that he named
            Helluland, Flat-Rock Land. Which coast this was is unsettled: Helluland is generally taken to include Baffin
            Island, and northern Labrador has also been suggested.""",
            date=when(1000, 8, end=(1000, 8)), camera={"center": [-52.0, 62.5], "zoom": 3.6},
            entities=[ent(*LEIF, role="leader")])
    st.state("route", active=True, line=sea_chain(LEG1))
    st.state("helluland", active=True)
    st.put("leif", at=list(LEG1[-1]), move="sail", via=LEG1[1:-1])
    conj(st)

    st.step("markland", "Forest Land", "c. 1000",
            """Sailing on, Leif made a second landfall in a forested country he named Markland, Forest Land. Wood was
            scarce in Greenland, and Greenlanders may have gone on fetching timber from Markland for centuries. Markland
            is generally taken to cover at least the southern part of Labrador; one suggestion puts this landing near
            Cape Porcupine.""",
            date=when(1000, 8, end=(1000, 9)), camera={"center": [-57.0, 58.0], "zoom": 3.8},
            entities=[ent(*LEIF, role="leader")])
    st.state("route", line=sea_chain(LEG1, LEG2))
    st.state("helluland", active=True)
    st.state("markland", active=True)
    st.put("leif", at=list(LEG2[-1]), move="sail", via=LEG2[1:-1])
    conj(st)

    st.step("belle-isle", "Island and cape", "c. 1000",
            """After two more days at sea, Leif landed on an island to the north. He then returned to the mainland,
            passing a cape on its north side, and sailed on to the west of it. The island may be Belle Isle and the cape
            Cape Bauld.""",
            date=when(1000, 9, end=(1000, 9)), camera={"center": [-55.5, 52.4], "zoom": 5.2},
            entities=[ent(*LEIF, role="leader")])
    st.state("route", line=sea_chain(LEG1, LEG2, LEG3))
    st.state("markland", active=True)
    st.state("bauld", active=True)
    st.put("leif", at=list(LEG3[-1]), move="sail", via=LEG3[1:-1])
    conj(st)

    st.step("landfall", "Leif's Booths", "Autumn, c. 1000",
            """West of the cape they landed in a verdant country with a mild climate and plenty of salmon. As winter
            approached, Leif decided to camp there, and the crew built a small settlement that later visitors from
            Greenland called Leifsbudir, Leif's Booths. The Norse site at L'Anse aux Meadows on Newfoundland, carbon-dated
            to 990-1050 with tree-ring evidence of Norse activity in 1021, has been suggested as Leifsbudir; it may also
            have been a ship-repair station and waypoint within a wider Vinland.""",
            date=when(1000, 10, end=(1000, 10)), camera={"center": [-55.5, 51.9], "zoom": 6.0},
            entities=[ent("L'Anse aux Meadows", "Q189113", role="possible site", show=False),
                      ent(*LEIF, role="leader")])
    st.state("route", line=sea_chain(LEG1, LEG2, LEG3))
    st.state("lanse", active=True)
    st.state("vinland", active=True)
    st.put("leif", at=list(LANSE), move="sail", via=[(-55.45, 51.68)])
    conj(st)

    st.step("winter", "Vines and the foster father", "Winter, c. 1000",
            """Leif sent out parties to explore the country. One day his old foster father Tyrker went missing and was
            found mumbling to himself; he explained that he had found vines and grapes, and Leif therefore named the land
            Vinland, Wineland. Several scholars have suggested that Tyrker is a work of fiction.""",
            date=when(1000, 11, end=(1001, 3)), camera={"center": [-55.5, 51.9], "zoom": 6.4},
            entities=[ent(*LEIF, role="leader")])
    st.state("vinland", active=True)
    st.note((-55.62, 51.5), "Grapes, timber, salmon", "event")

    st.step("departure", "Back across the sea", "The next spring",
            """In spring Leif sailed for Greenland with a cargo of grapes and timber. On the way he spotted a ship aground
            on the rocks and rescued its crew, an Icelandic castaway and his men. In the Saga of the Greenlanders this
            rescue earned him the name Leif the Lucky; the Saga of Erik the Red credits the name to the rescue and to his
            converting Greenland to Christianity. He never went back to Vinland, though other Greenlanders and Icelanders
            did.""",
            date=when(1001, 4, end=(1001, 5)), camera={"center": [-50.0, 56.0], "zoom": 4.0},
            entities=[ent(*LEIF, role="leader")])
    st.state("route2", active=True, line=sea_chain(LEG4))
    st.state("vinland", active=True)
    st.put("leif", at=list(LEG4[4]), move="sail", via=LEG4[1:4])
    conj(st)
    st.note((-51.5, 53.9), "Castaways rescued", "event")

    st.step("home", "Return to Brattahlid", "That spring",
            """The ship came back into Eiriksfjord with its cargo and the rescued crew. Leif's voyage encouraged other
            Norse to make the journey. In the Saga of the Greenlanders his brother Thorvald sailed in the autumn after
            Leif's return and Thorfinn Karlsefni later; the Saga of Erik the Red puts Thorvald in Karlsefni's
            expedition.""",
            date=when(1001, 5, end=(1001, 6)), camera={"center": [-45.0, 60.5], "zoom": 5.0},
            entities=[ent(*NORSE_GL, role="the colony", show=True), ent(*LEIF, role="returned chief's son")])
    st.state("route2", active=True, line=sea_chain(LEG4))
    st.state("brattahlid", active=True)
    st.put("leif", at=list(BRATT), move="sail", via=LEG4[5:-1])
    conj(st)

    st.step("chief", "Chief of Greenland", "Shortly after 1000",
            """The winter after Leif's return his father Erik the Red died, shortly after 1000, and Leif became paramount
            chief in Greenland. He is last mentioned alive in 1018, and by 1025 the chieftaincy of Eiriksfjord had passed
            to his son Thorkell, so Leif probably died in Greenland between those dates. Nothing is recorded of his death,
            and he never returned to Vinland.""",
            date=when(1001, 12, end=(1003, 12)), camera={"center": [-45.5, 61.0], "zoom": 5.4},
            entities=[ent(*NORSE_GL, role="his chiefdom", show=True), ent(*ERIK, role="died"),
                      ent(*LEIF, role="paramount chief")])
    st.state("route", line=sea_chain(LEG1, LEG2, LEG3))
    st.state("route2", active=True, line=sea_chain(LEG4))
    st.state("brattahlid", active=True)
    st.state("vinland", active=True)
    st.state("lanse", active=True)
    st.hide("leif")

    features = [
        city("trondheim", TRONDHEIM, "Trondheim (Nidaros)", name="Trondheim", qid="Q25804", kind="port"),
        city("brattahlid", BRATT, "Brattahlid", name="Eastern Settlement", qid="Q513705", kind="site"),
        {"id": "helluland", "kind": "site", "label": "Helluland (uncertain)", "at": list(HELLU), "active": False},
        {"id": "markland", "kind": "site", "label": "Markland (uncertain)", "at": list(MARK), "active": False},
        {"id": "bauld", "kind": "site", "label": "Belle Isle and Cape Bauld (tentative)", "at": list(BAULD), "active": False},
        site("lanse", LANSE, "L'Anse aux Meadows", "L'Anse aux Meadows", "Q189113"),
        march("passage", "Passage from Norway, alternative account (reconstructed)", sea_chain(LEG0),
              route_kind="voyage", conjectural=True),
        march("route", "Leif's outward voyage (reconstructed)", sea_chain(LEG1, LEG2, LEG3), route_kind="voyage",
              conjectural=True),
        march("route2", "Return voyage (reconstructed)", sea_chain(LEG4), route_kind="voyage", conjectural=True),
        region("vinland", "extent", "Leif's landfall area (conjectural)", hull(LANSE, (-55.65, 51.5), km=18),
               conjectural=True),
    ]
    return st.doc(
        schema=3, slug="leif-erikson", kind="exploration",
        entity={"name": "Leif Erikson", "wikidata": "Q42838"},
        title="Leif Erikson's voyage to Vinland, c. 1000", date_label="c. 1000", year=1000,
        period={"start": {"year": 1000, "month": 1}, "end": {"year": 1003, "month": 12}},
        camera={"center": [-35.0, 60.0], "zoom": 2.8},
        intro="""Around the year 1000 a Greenland chief's son named Leif Erikson sailed west from the Norse colony his father had
        founded and reached the American coast, five centuries before Columbus. The two sagas that tell the story are thought to
        have been written around 1200 and disagree on its shape: in one he finds the land by being blown off course on the way
        from Norway, in the other he deliberately retraces the route of the trader Bjarni Herjolfsson, touching Helluland,
        Markland and a wooded, grape-bearing country he calls Vinland. Archaeology at L'Anse aux Meadows in Newfoundland
        confirms a Norse presence there around 1000. This story follows the second account and gives the Norway version as an
        alternative.""",
        outcome="""Leif wintered in Vinland, returned to Greenland the next spring and became its paramount chief after his
        father's death. He never went back. No permanent Norse settlement followed, though sporadic voyages, at least to
        Markland for timber and trade, possibly went on for centuries.""",
        uncertainty="""Every sailing line and the landfall area are reconstructed; the sagas give directions and day counts, not
        coordinates. Helluland is generally taken to include Baffin Island (northern Labrador is the other suggestion) and
        Markland at least southern Labrador; Cape Porcupine, Belle Isle and Cape Bauld are tentative identifications. L'Anse aux
        Meadows has been suggested as Leifsbudir, but Hóp and Straumfjörð have also been matched to it; Stuart C. Brown called
        Helge Ingstad's case for Leifsbudir "wholly unconvincing", and Erik Wahlgren argued that the site cannot be Vinland and
        guessed that Leif camped at Passamaquoddy Bay. Later archaeological evidence suggests Vinland may have been the areas
        around the Gulf of St. Lawrence, with L'Anse aux Meadows a ship-repair station and waypoint. The two sagas conflict on
        whether Leif was blown off course from Norway or sought the land on purpose. Whether Tyrker, Freydís or the missionary
        errand are historical is debated. The sagas are dated to around 1200 or to the 13th century; the voyage is placed around
        1000. Accounts of Erik the Red's death differ: the winter after Leif's return, shortly after 1000; an epidemic that
        killed many colonists in the winter after Leif set out; or an epidemic brought by immigrants who arrived in 1002.""",
        legend=[{"swatch": "#1d4ed8", "label": "Voyage (reconstructed)", "style": "line"},
                {"swatch": "#16a34a", "label": "Landfall area (conjectural)", "style": "fill"}],
        sources=[{"title": "Leif Erikson — Wikipedia", "url": "https://en.wikipedia.org/wiki/Leif_Erikson", "kind": "web"},
                 {"title": "L'Anse aux Meadows — Wikipedia", "url": "https://en.wikipedia.org/wiki/L%27Anse_aux_Meadows", "kind": "web"},
                 {"title": "Vinland — Wikipedia", "url": "https://en.wikipedia.org/wiki/Vinland", "kind": "web"},
                 {"title": "Erik the Red — Wikipedia", "url": "https://en.wikipedia.org/wiki/Erik_the_Red", "kind": "web"},
                 {"title": "Norse settlements in Greenland — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Norse_settlements_in_Greenland", "kind": "web"},
                 {"title": "Olaf Tryggvason — Wikipedia", "url": "https://en.wikipedia.org/wiki/Olaf_Tryggvason", "kind": "web"}],
        sides=[{"id": "norse", "name": "Norse Greenlanders", "color": "#1d4ed8",
                "polity": {"name": NORSE_GL[0], "wikidata": NORSE_GL[1]}}],
        units=[{"id": "leif", "side": "norse", "kind": "fleet", "label": "Leif's ship, 35 men"}],
        features=features,
    )
