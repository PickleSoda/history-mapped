"""Fridtjof Nansen, 1888-1896 — map story builder (schema 3, exploration).
Sources: Wikipedia article on Nansen (Crossing of Greenland, Fram expedition), read through `brief` and `research`.
Anchors: Isafjordur, Nuuk, Vardo, Tromso, Kristiania, Cape Chelyuskin from OSM/Wikidata points; Cape Flora (about 79.95N 50E)
and the wintering hut are approximate. Reconstructed: the Greenland ice route, the Fram drift track, the sledge track, the
kayak leg and the wintering site. Nothing crosses the 180th meridian."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain, site

ISAFJORDUR = (-23.12, 66.07)
SERMILIK = (-37.84, 65.95)
UMIVIK = (-40.6, 64.23)
SUMMIT = (-45.5, 64.7)
GODTHAAB = (-51.74, 64.18)
KRISTIANIA = (10.74, 59.91)
VARDO = (31.10, 70.37)
CHELYUSKIN = (104.26, 77.72)
ICE_START = (132.9, 78.8)
TROMSO = (18.96, 69.65)
FLORA = (50.0, 79.95)
HUT = (56.3, 81.2)
LEFT_SHIP = (102.0, 84.07)
FARTHEST = (95.0, 86.22)

GL1 = [ISAFJORDUR, (-28.0, 66.2), (-34.5, 66.2), SERMILIK, (-39.0, 64.6), (-41.6, 62.05), (-40.0, 63.6)]
GL2 = [UMIVIK, (-43.0, 64.4), SUMMIT, (-48.5, 64.5), GODTHAAB]
GL3 = [GODTHAAB, (-52.5, 62.0), (-48.0, 60.0), (-43.9, 59.7), (-20.0, 62.0), (-3.0, 61.0), (5.0, 60.3)]
FR1 = [KRISTIANIA, (10.6, 59.4), (10.5, 58.9), (8.0, 57.8), (5.3, 58.4), (4.5, 60.4), (4.6, 62.2), (8.0, 63.7), (11.5, 65.6),
       (11.0, 67.6), (13.5, 69.0), (16.0, 70.0), (19.5, 70.9), (25.8, 71.5), (31.6, 70.8), VARDO]
FR2 = [VARDO, (45.0, 71.0), (58.0, 70.2), (68.0, 74.0), (85.0, 76.0), CHELYUSKIN, (118.0, 77.8), ICE_START]
DRIFT1 = [ICE_START, (125.0, 77.5), (118.0, 80.0), (110.0, 81.0), (102.0, 83.5)]
DRIFT2 = [(102.0, 83.5), (85.0, 85.0), (66.0, 85.9), (40.0, 85.3), (12.8, 84.4), (8.0, 80.4)]
DASH = [LEFT_SHIP, (99.0, 85.2), FARTHEST]
RETREAT = [FARTHEST, (85.0, 84.0), (72.0, 82.5), (62.0, 81.4)]
KAYAK = [(62.0, 81.4), (59.0, 81.5), (57.0, 81.4), HUT]
SOUTH = [HUT, (54.0, 80.8), (51.5, 80.2), FLORA]
HOME = [FLORA, (42.0, 77.0), (31.0, 72.5), VARDO]
FRAMHOME = [(8.0, 80.4), (10.0, 76.0), (15.0, 71.0), TROMSO]
NORWAY = ("Union between Sweden and Norway", "Q62589")
DENMARK = ("Denmark", "Q35")
FRAM = ("Nansen's Fram expedition", "Q1964751")
NANSEN = ("Fridtjof Nansen", "Q72292")
JOH = ("Hjalmar Johansen", "Q201189")
SVE = ("Otto Sverdrup", "Q321261")


def build() -> dict:
    st = Story()

    st.step("jason", "By sealer to the ice coast", "June 1888", """Nansen's plan was to cross Greenland from east to west, so that his party of six could not turn back: no ship could be relied on to fetch them from the dangerous eastern shore, and the only way left was forward to the settled west. The parliament refused money; a Danish businessman and student collections paid. The sealer Jason took the party from Ísafjörður on 3 June 1888 and sighted Greenland a week later, but pack ice kept the coast out of reach for weeks.""",
            date=when(1888, 6, end=(1888, 7)), camera={"center": [-30.0, 65.5], "zoom": 4.6},
            entities=[ent(*NANSEN, role="leader"), ent(*SVE, role="member of the party"), ent(*DENMARK, role="ruled Greenland", show=True)])
    st.state("glroute", active=True, line=chain(GL1[:4]))
    st.state("isafjordur", active=True)
    st.put("gl", start=list(ISAFJORDUR), at=list(SERMILIK), move="sail", via=GL1[1:3]); conj(st)
    st.note(offset(ISAFJORDUR, east=0, north=90_000), "Jason, 3 June 1888", "event")

    st.step("boats", "Adrift on the floes, rowing north", "July–August 1888", """On 17 July the party left Jason in small boats within sight of Sermilik Fjord, which Nansen hoped would lead up onto the icecap. The ice carried them south instead, and by 29 July they stood 380 kilometres below their starting point. They rowed north through the floes for twelve days, meeting an Inuit camp near Cape Steen Bille, and reached Umivik Bay on 11 August, still far south of the intended start, but the season was growing late.""",
            date=when(1888, 7, end=(1888, 8)), camera={"center": [-39.0, 64.0], "zoom": 4.6},
            entities=[ent(*NANSEN, role="leader"), ent(*DENMARK, role="ruled Greenland", show=True)])
    st.state("glroute", line=chain(GL1, GL2[:1]))
    st.put("gl", at=list(UMIVIK), move="sail", via=GL1[4:]); conj(st)
    st.state("umivik", active=True)

    st.step("ascent", "Up onto the icecap", "15 August – 11 September 1888", """The party set out from Umivik on the evening of 15 August, aiming at Christianhaab on Disko Bay, 600 kilometres away, hauling their gear on light sledges through crevasses, storms and rain. On 26 August Nansen saw they could not reach the last ship in time and turned due west for Godthaab, saving at least 150 kilometres. They climbed until 11 September, reaching 2,719 metres, with night temperatures near minus 45 degrees.""",
            date=when(1888, 8, end=(1888, 9)), camera={"center": [-45.0, 65.5], "zoom": 5.0},
            entities=[ent(*NANSEN, role="leader"), ent(*SVE, role="member of the party")])
    st.state("glroute", line=chain(GL1, GL2[:3]))
    st.put("gl", at=list(SUMMIT), move="explore", via=[(-43.0, 64.4)]); conj(st)
    st.note(offset(SUMMIT, east=-20_000, north=120_000), "Summit, 2,719 m", "event")

    st.step("godthaab", "Down to Godthaab", "September 1888 – April 1889", """From the summit the slope eased, but fresh snow made the sledges drag like loads in sand. On 26 September they reached a fjord edge, and Sverdrup built a makeshift boat from sledge parts, willows and the tent. Nansen and Sverdrup rowed the last stage, reaching Godthaab on 3 October after 49 days; the rest followed on 12 October. Waiting for a ship, they stayed seven months in Greenland, until the Danish ship Hvidbjørnen entered the harbour on 15 April 1889.""",
            date=when(1888, 9, end=(1889, 4)), camera={"center": [-48.0, 64.5], "zoom": 5.2},
            entities=[ent(*NANSEN, role="leader"), ent(*DENMARK, role="ruled Greenland", show=True)])
    st.state("glroute", line=chain(GL1, GL2))
    st.put("gl", at=list(GODTHAAB), move="explore", via=[(-48.5, 64.5)]); conj(st)
    st.state("godthaab", active=True)

    st.step("framplan", "A ship built to be frozen in", "1890 – June 1893", """In 1890 Nansen proposed to ride the current that Henrik Mohn thought ran across the polar sea: wreckage of the sunken Jeannette had turned up off Greenland. Experts such as Greely called the scheme suicidal, yet parliament and a public appeal paid. Colin Archer built Fram with a rounded hull meant to be squeezed upward by the ice, launched 6 October 1892. Nansen picked twelve men; Hjalmar Johansen took the only place left, as stoker. Fram sailed from Christiania on 24 June 1893.""",
            date=when(1893, 6), camera={"center": [10.0, 61.0], "zoom": 4.4},
            entities=[ent(*FRAM, role="the expedition", show=False), ent(*NORWAY, role="home country", show=True), ent(*NANSEN, role="leader"), ent(*JOH, role="stoker and dog driver")])
    st.hide("gl")
    st.state("glroute", active=False)
    st.state("framroute", active=True, line=chain(FR1[:4]))
    st.state("kristiania", active=True)
    st.put("fram", start=list(KRISTIANIA), at=list(FR1[3]), move="sail", via=FR1[1:3]); conj(st)

    st.step("vardo", "Along the Siberian coast", "July–September 1893", """Fram left Vardø, her last Norwegian port of call, on 21 July, following the north-east passage route Nordenskiöld had opened in 1878–79. Fog and ice slowed her across the little-charted Kara Sea, and the crew met dead water, a layer of fresh water that drags at a ship's progress. They passed Cape Chelyuskin, the northern tip of Eurasia, on 10 September, with the ice edge ten days ahead.""",
            date=when(1893, 7, end=(1893, 9)), camera={"center": [70.0, 74.0], "zoom": 3.4},
            entities=[ent(*FRAM, role="the expedition"), ent(*NANSEN, role="leader")])
    st.state("framroute", line=chain(FR1, FR2[:6]))
    st.state("vardo", active=True)
    st.state("chelyuskin", active=True)
    st.put("fram", at=list(CHELYUSKIN), move="sail", via=FR1[4:] + FR2[1:5]); conj(st)

    st.step("beset", "Into the pack", "September 1893 – 1894", """Heavy pack ice appeared near 78 degrees north, as Fram neared the area where the Jeannette had been crushed. Nansen followed the ice edge to 78°49′N 132°53′E, stopped the engine and raised the rudder: the drift began. It wandered north and south at first, and by 19 November Fram lay south of her entry latitude. Only in January 1894 did the northward set steady, and 80°N fell on 22 March. Nansen calculated that at this rate the ship might take five years to reach the pole, and her northward progress rarely exceeded 1.5 kilometres a day.""",
            date=when(1893, 9, end=(1894, 3)), camera={"center": [120.0, 79.5], "zoom": 4.4},
            entities=[ent(*FRAM, role="the expedition"), ent(*NANSEN, role="leader")])
    st.state("framroute", line=chain(FR1, FR2))
    st.state("drift", active=True, line=chain(DRIFT1[:3]))
    st.put("fram", at=list(DRIFT1[2]), move="sail", via=[FR2[6], ICE_START, DRIFT1[1]]); conj(st)
    st.note(offset(ICE_START, east=0, north=-250_000), "Beset, 78°49′N 132°53′E", "event")

    st.step("record", "Drifting north, planning a sledge dash", "1894 – January 1895", """Watching the slow drift, Nansen practised with dog teams and in November 1894 announced a new plan: at 83°N he and Johansen would leave the ship and make for the pole, then for Franz Josef Land and Spitsbergen, while Sverdrup kept Fram drifting. Kayaks were built for open water. Violent ice tremors in January 1895 sent the crew onto the floe, but the hull held, and on 8 January Fram reached 83°34′N, beyond Greely's record.""",
            date=when(1894, 11, end=(1895, 1)), camera={"center": [105.0, 82.0], "zoom": 4.4},
            entities=[ent(*FRAM, role="the expedition"), ent(*SVE, role="second-in-command"), ent(*JOH, role="chosen for the dash")])
    st.state("drift", line=chain(DRIFT1))
    st.put("fram", at=[102.0, 83.5], move="sail", via=[(110.0, 81.0)]); conj(st)

    st.step("dash", "The dash for the pole", "March–April 1895", """With the ship at 84°04′N, Nansen and Johansen left on 14 March 1895 after two false starts, with dogs, sledges and kayaks. They allowed 50 days for 660 kilometres, but uneven surfaces slowed them and the floes drifted south under their feet. On 3 April Nansen began to doubt that the pole was attainable: unless their speed improved, their food would not last to the pole and on to Franz Josef Land. On 7 April, facing a chaos of ice blocks, he recorded 86°13′N, almost three degrees beyond the old record, and turned back.""",
            date=when(1895, 3, end=(1895, 4)), camera={"center": [98.0, 85.0], "zoom": 4.2},
            entities=[ent(*NANSEN, role="leader of the sledge party"), ent(*JOH, role="dog driver")])
    st.state("dashroute", active=True, line=chain(DASH))
    st.put("sledge", start=list(LEFT_SHIP), at=list(FARTHEST), move="march", via=[DASH[1]]); conj(st)
    st.put("fram", at=[100.0, 84.5], move="sail", via=[(101.0, 84.0)]); conj(st)
    st.note(offset(FARTHEST, east=30_000, north=0), "Farthest north, 86°13′N", "event")

    st.step("retreat", "South with unwound watches", "April–August 1895", """The turn south went well until 13 April, when both men forgot to wind their chronometers, so their longitude was lost; Nansen restarted them on a guess of 86°E. Fox and then bear tracks appeared, seals were plentiful by the end of May, and on 31 May he judged Cape Fligely 93 kilometres off. They rested a month on a floe from 22 June, then glimpsed land. At the ice edge on 6 August they shot the last dogs, lashed the kayaks together, rigged a sail and made for the unknown coast.""",
            date=when(1895, 4, end=(1895, 8)), camera={"center": [75.0, 83.0], "zoom": 3.6},
            entities=[ent(*NANSEN, role="leader"), ent(*JOH, role="companion"), ent(*("Franz Josef Land", "Q185018"), role="their goal")])
    st.state("dashroute", line=chain(DASH, RETREAT))
    st.put("sledge", at=list(RETREAT[-1]), move="march", via=RETREAT[1:3]); conj(st)
    st.put("fram", at=[85.0, 85.0], move="sail", via=[(95.0, 84.8)]); conj(st)

    st.step("hut", "Eight months in a stone hut", "August 1895 – May 1896", """Among the islands Nansen tentatively identified a headland as Cape Felder, on the western edge of Franz Josef Land. Late in August, with the cold coming on, they camped in a sheltered cove on what is now called Jackson Island and built a hut from stones and moss, roofed with walrus hide. Bear, walrus and seal filled the larder, so the enemy was idleness rather than hunger. After a muted Christmas, they could not leave until 19 May 1896.""",
            date=when(1895, 8, end=(1896, 5)), camera={"center": [48.0, 82.0], "zoom": 4.0},
            entities=[ent(*NANSEN, role="leader"), ent(*JOH, role="companion"), ent(*("Franz Josef Land", "Q185018"), role="where they wintered", show=False)])
    st.state("dashroute", line=chain(DASH, RETREAT, KAYAK))
    st.state("hut", active=True, state="founded")
    st.put("sledge", at=list(HUT), move="sail", via=KAYAK[1:3]); conj(st)
    st.put("fram", at=[12.8, 84.4], move="sail", via=[(66.0, 85.9), (40.0, 85.3)]); conj(st)

    st.step("jackson", "A chance meeting near Cape Flora", "May–August 1896", """On 19 May they resumed the journey south along the shore. On 17 June, repairing kayaks damaged by a walrus, Nansen heard a dog and human voices; the figure who approached was the British explorer Frederick Jackson, camped at Cape Flora on Northbrook Island. Nansen thought that without the walrus delay the two parties might never have met. After weeks of rest, the pair boarded Jackson's supply ship Windward on 7 August and reached Vardø on 13 August.""",
            date=when(1896, 5, end=(1896, 8)), camera={"center": [42.0, 75.5], "zoom": 3.4},
            entities=[ent(*NANSEN, role="leader"), ent(*JOH, role="companion"), ent(*NORWAY, role="home country", show=True)])
    st.state("dashroute", line=chain(DASH, RETREAT, KAYAK, SOUTH))
    st.state("flora", active=True)
    st.state("homeroute", active=True, line=chain(HOME))
    st.hide("fram")
    st.put("sledge", at=list(FLORA), move="sail", via=SOUTH[1:3]); conj(st)
    st.put("windward", start=list(FLORA), at=list(VARDO), move="sail", via=HOME[1:3]); conj(st)

    st.step("framout", "Fram comes home", "August–September 1896", """Nansen reached Hammerfest on 18 August, and on 20 August he heard that Sverdrup had brought Fram to Skjervøy: she had come out of the ice north and west of Spitsbergen, as Nansen had predicted, and was heading for Tromsø. She had not crossed the pole nor beaten his northern mark. The two parties met in Tromsø, and on 9 September Fram entered Christiania harbour to what the historian Roland Huntford called the largest crowds the city had ever seen. King Oscar II received the crew and tributes came from the world.""",
            date=when(1896, 8, end=(1896, 9)), camera={"center": [14.0, 68.0], "zoom": 3.6},
            entities=[ent(*FRAM, role="the expedition"), ent(*NORWAY, role="home country", show=True), ent(*NANSEN, role="leader")])
    st.state("drift", line=chain(DRIFT1, DRIFT2))
    st.state("framhome", active=True, line=chain(FRAMHOME))
    st.state("tromso", active=True)
    st.hide("sledge"); st.hide("windward")
    st.put("fram", at=list(TROMSO), move="sail", via=FRAMHOME[:3], start=[12.8, 84.4]); conj(st)

    features = [
        city("isafjordur", ISAFJORDUR, "Ísafjörður", name="Ísafjörður", kind="port"),
        city("godthaab", GODTHAAB, "Godthaab (Nuuk)", name="Nuuk", qid="Q226", kind="town"),
        city("kristiania", KRISTIANIA, "Christiania (Oslo)", name="Oslo", qid="Q585", kind="port"),
        city("vardo", VARDO, "Vardø", name="Vardø", kind="port"),
        city("tromso", TROMSO, "Tromsø", name="Tromsø", kind="port"),
        site("umivik", UMIVIK, "Umivik Bay, start of the crossing", "Umivik Bay", None),
        site("chelyuskin", CHELYUSKIN, "Cape Chelyuskin", "Cape Chelyuskin", None),
        site("hut", HUT, "Winter hut, Jackson Island (approximate)", "Winter hut", None),
        site("flora", FLORA, "Cape Flora", "Cape Flora", None),
        march("glroute", "Greenland route, 1888", sea_chain(GL1[:2]), route_kind="campaign"),
        march("framroute", "Fram's voyage to the ice, 1893", sea_chain(FR1[:2]), route_kind="voyage"),
        march("drift", "Fram's drift, 1893–96", sea_chain(DRIFT1[:2]), route_kind="voyage"),
        march("dashroute", "Nansen and Johansen's track, 1895–96", sea_chain(DASH[:2]), route_kind="campaign"),
        march("homeroute", "Return to Vardø, 1896", sea_chain(HOME[:2]), route_kind="voyage"),
        march("framhome", "Fram's way to Tromsø, 1896", sea_chain(FRAMHOME[:2]), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="fridtjof-nansen", kind="exploration",
        entity={"name": "Fridtjof Nansen", "wikidata": "Q72292"},
        title="Nansen: Greenland crossing and the Fram drift, 1888–1896", date_label="1888–1896", year=1888,
        period={"start": {"year": 1888, "month": 6}, "end": {"year": 1896, "month": 9}},
        camera={"center": [30.0, 72.0], "zoom": 2.2},
        intro="""Between 1888 and 1896 the Norwegian Fridtjof Nansen carried out two polar ventures: a Greenland crossing planned to leave no line of retreat, and a voyage meant to work with the polar current rather than against it. In 1888 he led five companions on skis from the icebound east coast of Greenland to the west coast, the first crossing of the interior. In 1893 he had the ship Fram frozen into the pack off Siberia to drift with the current, then left her with Hjalmar Johansen to push toward the pole, reaching 86°13′N, the farthest north then recorded. A winter in a stone hut on Franz Josef Land and a chance meeting with a British expedition led to their rescue, and Fram herself emerged from the ice near Spitsbergen as Nansen had forecast.""",
        outcome="Greenland was crossed in 1888, Fram came out of the ice as predicted, and Nansen's farthest north stood until 24 April 1900, when members of the Duke of the Abruzzi's Italian expedition reached 86°34′N.",
        uncertainty="All routes are reconstructions: the Greenland track after Umivik, the Fram drift (known only at a few dated positions such as 78°49′N 132°53′E, 83°34′N, 85°55′N on 15 November 1895 and 84°25′N 12°50′E in mid-March 1896), the sledge track, the kayak leg and the position of the wintering hut on Jackson Island. Cape Flora is approximate. Because the chronometers were unwound, the pair's own longitude after 13 April 1895 was a guess. Nansen's farthest north is recorded as 86°13.6′N, as 86°13′6″N and as 86°14′. Nansen's route to Godthaab was a change of plan, not the first aim.",
        legend=[{"swatch": "#1d4ed8", "label": "Route (reconstructed)", "style": "line"}, {"swatch": "#b91c1c", "label": "Sledge track", "style": "line"}],
        sources=[{"title": "Fridtjof Nansen — Wikipedia", "url": "https://en.wikipedia.org/wiki/Fridtjof_Nansen", "kind": "web"},
                 {"title": "Nansen's Fram expedition — Wikipedia", "url": "https://en.wikipedia.org/wiki/Nansen%27s_Fram_expedition", "kind": "web"}],
        sides=[{"id": "n", "name": "Nansen's expeditions", "color": "#1d4ed8", "polity": {"name": NORWAY[0], "wikidata": NORWAY[1]}}],
        units=[{"id": "gl", "side": "n", "kind": "expedition", "label": "Greenland party"},
               {"id": "fram", "side": "n", "kind": "ship", "label": "Fram"},
               {"id": "sledge", "side": "n", "kind": "group", "label": "Nansen and Johansen"},
               {"id": "windward", "side": "n", "kind": "ship", "label": "Windward (Jackson's ship)"}],
        features=features,
    )
