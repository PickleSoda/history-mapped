"""Leif Erikson's voyage to Vinland, 1000-1003 — map story builder (schema 3, exploration).
Sources: the Wikipedia articles Leif Erikson and L'Anse aux Meadows, read through `brief` and `research`.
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

LEG0 = [TRONDHEIM, (-3.0, 62.3), (-20.0, 62.2), (-35.0, 60.6), (-42.0, 59.3), (-44.8, 60.0), BRATT]
LEG1 = [BRATT, (-48.5, 60.8), (-54.0, 62.5), (-60.0, 65.0), (-62.5, 66.0)]
LEG2 = [(-62.5, 66.0), (-60.5, 62.5), (-57.5, 58.0), (-56.0, 54.2)]
LEG3 = [(-56.0, 54.2), (-54.8, 52.6), (-54.9, 51.9), (-55.3, 51.7)]
LEG4 = [(-55.3, 51.7), (-52.5, 53.0), (-48.5, 57.0), (-45.0, 59.6), (-44.8, 60.0), BRATT]

NORSE_GL = ("Norse settlements in Greenland", "Q16488964")
NORWAY = ("Kingdom of Norway", "Q2196956")
ICELAND = ("Icelandic Commonwealth", "Q62389")
LEIF = ("Leif Erikson", "Q42838")
ERIK = ("Erik the Red", "Q172345")


def build() -> dict:
    st = Story()

    st.step("norway", "At the court of Olaf", "Early 1000",
            """One saga has Leif at the Norwegian court of King Olaf Tryggvason, where he took the new faith and was sent to
            bring it to Greenland. On that way home a storm drove him off course to an unknown shore. This version is the
            Saga of Erik the Red; the other main source tells it differently, and some scholars doubt the missionary
            commission altogether. The line from Trondheim to Greenland is drawn only as the usual passage.""",
            date=when(1000, 1, end=(1000, 4)), camera={"center": [-15.0, 62.0], "zoom": 3.0},
            entities=[ent(*NORWAY, role="Olaf's kingdom", show=True), ent(*LEIF, role="Greenland chief's son")])
    st.state("trondheim", active=True)
    st.put("leif", start=list(TRONDHEIM), at=list(TRONDHEIM))
    st.note((-3.0, 63.4), "Alternative account: sails from Norway", "label")

    st.step("greenland", "Home in the Eastern Settlement", "Summer 1000",
            """Leif grew up at his father's estate of Brattahlid in the Eastern Settlement, the colony Erik the Red had
            founded in Greenland. In the Saga of the Greenlanders he buys the ship of Bjarni Herjolfsson, who had sighted
            unknown coasts years before, and gathers thirty-five men. Erik was meant to go too but fell from his horse on
            the way to the ship, which was read as a bad omen, so Leif sailed without him.""",
            date=when(1000, 6, end=(1000, 8)), camera={"center": [-35.0, 61.0], "zoom": 3.4},
            entities=[ent(*NORSE_GL, role="the colony", show=True), ent(*ERIK, role="father, stayed behind"),
                      ent("Bjarni Herjólfsson", "Q355228", role="sold the ship"), ent(*LEIF, role="leader")])
    st.state("route", active=True, line=sea_chain(LEG0))
    st.state("trondheim", active=True)
    st.state("brattahlid", active=True)
    st.put("leif", at=list(BRATT), move="sail", via=LEG0[1:-1])
    conj(st)

    st.step("helluland", "Flat-Rock Land", "Summer 1000",
            """Following Bjarni's course in reverse, Leif crossed the open sea to a coast of bare rock and ice that he
            named Helluland, Flat-Rock Land. He went ashore, found no grass, and judged the country of little use. Which
            coast this was is unsettled: southern Baffin Island is the usual guess, northern Labrador the other. The
            marker below is a stand-in for that uncertainty, not a surveyed landing.""",
            date=when(1000, 8, end=(1000, 8)), camera={"center": [-52.0, 62.5], "zoom": 3.6},
            entities=[ent(*LEIF, role="leader")])
    st.state("route", line=sea_chain(LEG0, LEG1))
    st.state("helluland", active=True)
    st.put("leif", at=list(LEG1[-1]), move="sail", via=LEG1[1:-1])
    conj(st)

    st.step("markland", "Forest Land", "Late summer 1000",
            """Turning south, the ship made a second landfall on a low, wooded coast with white sand beaches. Leif called it
            Markland, Forest Land. The saga stresses the timber, a resource Greenland lacked, but he did not stay. The
            usual reading places it on the Labrador coast near Cape Porcupine, though the sagas give no bearings that
            would let anyone fix it more tightly.""",
            date=when(1000, 8, end=(1000, 9)), camera={"center": [-57.0, 58.0], "zoom": 3.8},
            entities=[ent(*LEIF, role="leader")])
    st.state("route", line=sea_chain(LEG0, LEG1, LEG2))
    st.state("helluland", active=True)
    st.state("markland", active=True)
    st.put("leif", at=list(LEG2[-1]), move="sail", via=LEG2[1:-1])
    conj(st)

    st.step("belle-isle", "Island and cape", "September 1000",
            """After two more days at sea with a north-east wind, the crew reached an island lying north of the mainland.
            They landed, drank the dew from the grass and found it sweet. Then they sailed into the sound between the island
            and a cape that stretched north from the mainland, and steered west around it. The article's tentative
            matches are Belle Isle and Cape Bauld, at the mouth of the Strait of Belle Isle.""",
            date=when(1000, 9, end=(1000, 9)), camera={"center": [-55.5, 52.4], "zoom": 5.2},
            entities=[ent(*LEIF, role="leader")])
    st.state("route", line=sea_chain(LEG0, LEG1, LEG2, LEG3))
    st.state("markland", active=True)
    st.state("bauld", active=True)
    st.put("leif", at=list(LEG3[-1]), move="sail", via=LEG3[1:-1])
    conj(st)

    st.step("landfall", "Leif's Booths", "Autumn 1000",
            """Where a river came down from a lake into the sea, the crew beached the ship, carried their sleeping skins
            ashore and decided to winter, since the land was mild and the water full of salmon. They built large houses,
            later remembered by Greenlanders as Leifsbudir, Leif's Booths. The Norse site at L'Anse aux Meadows on
            Newfoundland, dated to about 990 to 1050, is the leading candidate, perhaps one base among several.""",
            date=when(1000, 10, end=(1000, 10)), camera={"center": [-55.5, 51.9], "zoom": 6.0},
            entities=[ent("L'Anse aux Meadows", "Q189113", role="likely site", show=False),
                      ent(*LEIF, role="leader")])
    st.state("route", line=sea_chain(LEG0, LEG1, LEG2, LEG3))
    st.state("lanse", active=True)
    st.state("vinland", active=True)
    st.put("leif", at=list(LANSE), move="sail", via=[(-55.45, 51.68)])
    conj(st)

    st.step("winter", "Vines and the foster father", "Winter 1000-1001",
            """Leif split the men into parties that explored by day and came home by night, never going so far that they
            could not return. One evening his foster father Tyrker was missing. He turned up laughing and speaking in his
            native tongue, and then announced that he had found vines and grapes. Leif named the country Vinland. Some
            scholars regard Tyrker, like Leif's missionary errand, as a literary figure rather than a recorded person.""",
            date=when(1000, 11, end=(1001, 3)), camera={"center": [-55.5, 51.9], "zoom": 6.4},
            entities=[ent(*LEIF, role="leader")])
    st.state("vinland", active=True)
    st.note((-55.2, 52.05), "Grapes, timber, salmon", "event")

    st.step("departure", "Back across the sea", "Spring 1001",
            """In spring Leif loaded the ship with timber and vines and sailed for Greenland. On the way he sighted a
            reef with men clinging to it, a shipwrecked Icelander and his crew, and took them aboard. The saga says this
            rescue, together with the later Christian mission, earned him the name Leif the Lucky. He never went back to
            Vinland, though other Greenlanders and Icelanders did.""",
            date=when(1001, 4, end=(1001, 5)), camera={"center": [-50.0, 56.0], "zoom": 4.0},
            entities=[ent(*LEIF, role="leader")])
    st.state("route2", active=True, line=sea_chain(LEG4))
    st.state("vinland", active=True)
    st.put("leif", at=list(LEG4[2]), move="sail", via=LEG4[1:2])
    conj(st)
    st.note((-51.5, 53.9), "Castaways rescued", "event")

    st.step("home", "Return to Brattahlid", "Summer 1001",
            """The ship came back into Eiriksfjord and Leif brought his cargo and the rescued crew to the family farm. The
            news of a mild, wooded land to the west spread through the colony and prompted further voyages by others,
            among them his brother Thorvald and later Thorfinn Karlsefni; the dates and order of those expeditions are not
            tied down here and lie outside this story.""",
            date=when(1001, 6, end=(1001, 8)), camera={"center": [-45.0, 60.5], "zoom": 5.0},
            entities=[ent(*NORSE_GL, role="the colony", show=True), ent(*LEIF, role="returned chief's son")])
    st.state("route2", active=True, line=sea_chain(LEG4))
    st.state("brattahlid", active=True)
    st.put("leif", at=list(BRATT), move="sail", via=LEG4[3:5])
    conj(st)

    st.step("chief", "Chief of Greenland", "Winter 1001 to 1003",
            """The winter after the voyage Erik the Red died, shortly after 1000 by the article's reckoning, and Leif became
            paramount chief of the Greenland settlements. He is last mentioned alive in 1018 and by 1025 his son Thorkell
            held the chieftaincy, so Leif probably died in Greenland between those dates. The sources place no later voyage
            by him, and the grave and exact death are unknown.""",
            date=when(1001, 12, end=(1003, 12)), camera={"center": [-45.5, 61.0], "zoom": 5.4},
            entities=[ent(*NORSE_GL, role="his chiefdom", show=True), ent(*ERIK, role="died"),
                      ent(*LEIF, role="paramount chief")])
    st.state("route", line=sea_chain(LEG0, LEG1, LEG2, LEG3))
    st.state("route2", active=True, line=sea_chain(LEG4))
    st.state("brattahlid", active=True)
    st.state("vinland", active=True)
    st.state("lanse", active=True)
    st.hide("leif")

    features = [
        city("trondheim", TRONDHEIM, "Trondheim (Nidaros)", name="Trondheim", qid=None, kind="port"),
        city("brattahlid", BRATT, "Brattahlid", name="Eastern Settlement", qid="Q513705", kind="site"),
        {"id": "helluland", "kind": "site", "label": "Helluland (uncertain)", "at": list(HELLU), "active": False},
        {"id": "markland", "kind": "site", "label": "Markland (uncertain)", "at": list(MARK), "active": False},
        {"id": "bauld", "kind": "site", "label": "Belle Isle and Cape Bauld (tentative)", "at": list(BAULD), "active": False},
        site("lanse", LANSE, "L'Anse aux Meadows", "L'Anse aux Meadows", "Q189113"),
        march("route", "Leif's outward voyage (reconstructed)", sea_chain(LEG0, LEG1, LEG2, LEG3), route_kind="voyage",
              conjectural=True),
        march("route2", "Return voyage (reconstructed)", sea_chain(LEG4), route_kind="voyage", conjectural=True),
        region("vinland", "extent", "Vinland (conjectural area)", hull(BELLE, BAULD, LANSE, km=30), conjectural=True),
    ]
    return st.doc(
        schema=3, slug="leif-erikson", kind="exploration",
        entity={"name": "Leif Erikson", "wikidata": "Q42838"},
        title="Leif Erikson's voyage to Vinland, 1000-1003", date_label="1000-1003", year=1000,
        period={"start": {"year": 1000, "month": 1}, "end": {"year": 1003, "month": 12}},
        camera={"center": [-35.0, 60.0], "zoom": 2.8},
        intro="""Around the year 1000 a Greenland chief's son named Leif Erikson sailed west from the Norse colony his father had
        founded and reached the American coast, five centuries before Columbus. The two sagas that tell the story were written
        down around 1200 and disagree on its shape: in one he finds the land by being blown off course on the way from Norway,
        in the other he deliberately retraces the route of the trader Bjarni Herjolfsson, touching Helluland, Markland and a
        wooded, grape-bearing country he calls Vinland. Archaeology at L'Anse aux Meadows in Newfoundland confirms a Norse
        presence there around 1000. This map follows the second account and shows the Norway passage as an alternative.""",
        outcome="""Leif wintered in Vinland, returned to Greenland the next spring and became its chief. The sagas record no further
        voyage by him, and Norse contact with the continent remained small and short-lived.""",
        uncertainty="""Every sailing line and the area called Vinland are reconstructed; the sagas give directions and day counts,
        not coordinates. Helluland (Baffin Island or northern Labrador), Markland (near Cape Porcupine) and the Belle Isle and
        Cape Bauld identifications are tentative, and L'Anse aux Meadows may be one base rather than Leifsbudir itself. The two
        sagas conflict on whether Leif was blown off course from Norway or sought the land on purpose; the Norway leg is drawn as
        an alternative. Whether Tyrker, Freydis or the missionary errand are historical is debated. Timing within the years is approximate.""",
        legend=[{"swatch": "#1d4ed8", "label": "Voyage (reconstructed)", "style": "line"},
                {"swatch": "#16a34a", "label": "Vinland area (conjectural)", "style": "fill"}],
        sources=[{"title": "Leif Erikson — Wikipedia", "url": "https://en.wikipedia.org/wiki/Leif_Erikson", "kind": "web"},
                 {"title": "L'Anse aux Meadows — Wikipedia", "url": "https://en.wikipedia.org/wiki/L%27Anse_aux_Meadows", "kind": "web"}],
        sides=[{"id": "norse", "name": "Norse Greenlanders", "color": "#1d4ed8",
                "polity": {"name": NORSE_GL[0], "wikidata": NORSE_GL[1]}}],
        units=[{"id": "leif", "side": "norse", "kind": "fleet", "label": "Leif's ship, 35 men"}],
        features=features,
    )
