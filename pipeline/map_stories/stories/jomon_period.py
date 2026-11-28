"""Jōmon period, c. 14,000-300 BC — map story builder (schema 3, diffusion).
Sources: Wikipedia "Jōmon period", read through `brief` and `research`.
Anchors: Ōdai Yamamoto I and Ikawazu from their P625; the rest are named regions.
Reconstructed: every route and area (conjectural); the outlines are schematic hulls."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

ODAI = (140.55497, 41.06729)   # P625 Ōdai Yamamoto I
IKAWAZU = (137.145, 34.621)    # places (Wikidata Q27862843)
N_KYUSHU = (130.4, 33.5)
W_KYUSHU = (129.95, 33.4)      # north-west Kyushu (Karatsu)
S_KYUSHU = (130.6, 31.6)
SHIKOKU = (133.5, 33.75)
KINKI = (135.5, 34.6)
KANTO = (139.9, 36.0)
TOHOKU = (140.6, 39.5)
N_TOHOKU = (140.7, 40.8)
HOKKAIDO = (142.8, 43.2)
SAKHALIN = (143.0, 50.5)
RYUKYU = (127.8, 26.5)
TAIWAN = (121.0, 24.0)
LUZON = (121.0, 16.0)
KOREA_S = (128.9, 35.1)
SCHINA = (110.0, 25.0)

KOREA_LEG = [KOREA_S, (129.5, 34.6), (130.0, 34.1), N_KYUSHU]
SOUTH_LEG = [LUZON, (121.0, 20.0), TAIWAN, (124.5, 25.0), RYUKYU, (129.0, 29.5), S_KYUSHU]
NORTH_LEG = [SAKHALIN, (142.5, 46.5), (142.0, 45.5), HOKKAIDO]
INLAND_LEG = [SCHINA, (118.0, 29.0), (124.0, 32.0), (129.5, 33.8)]
HOK_LEG = [N_TOHOKU, (141.0, 41.7), HOKKAIDO]
# Schematic range over Kyushu, Shikoku and Honshu: the article puts the population
# mainly in Honshu and Kyushu, with sites from Hokkaido to the Ryukyus.
RANGE = merge_rings(hull(N_KYUSHU, S_KYUSHU, SHIKOKU, (132.5, 34.8), (133.0, 35.4), KINKI, km=60),
                    hull(KINKI, (136.5, 36.0), (138.0, 37.0), IKAWAZU, KANTO, km=60),
                    hull(KANTO, (139.0, 37.5), (140.0, 40.0), (141.5, 39.0), N_TOHOKU, ODAI, km=55))
SETTLE_AREA = hull(W_KYUSHU, (130.0, 33.0), N_KYUSHU, km=35)
JOM = ("Jōmon period", "Q52824")
YAY = ("Yayoi period", "Q207858")


def build() -> dict:
    st = Story()
    st.step("origins", "A peninsula at the glacial edge", "about 14,000 BC", """
        Japan is still tied to the continent as a narrow peninsula when the Incipient Jōmon begins, about 14,000 BC by the conventional count. The oldest dated pottery, small fragments from about 14,500 BC, comes from Ōdai Yamamoto I in the far north of Honshu. The ancestors are traced to Northeast Asia, the Korean Peninsula, China and Southeast Asia. Genome studies of 2020 and 2021 found early mixing inside Japan in the Paleolithic, then constant gene flow from coastal East Asia, and point to an inland migration through southern or central China in the Paleolithic. Arrivals are drawn by the Korean route, the main link to the mainland, and that inland line; both are schematic.""",
        date=when(-14000, end=(-13000,)), camera={"center": [126.0, 33.0], "zoom": 3.6},
        entities=[ent(*JOM, role="culture", show=False), ent("Korea", "Q18097", role="mainland link")])
    st.state("route-korea", active=True, line=chain(KOREA_LEG))
    st.state("route-inland", active=True, line=chain(INLAND_LEG))
    st.state("origin", active=True)
    st.state("odai", active=True)
    st.put("g-korea", start=list(KOREA_S), at=list(N_KYUSHU), move="migrate", via=KOREA_LEG[1:-1])
    conj(st)

    st.step("south", "Islands and the southern chain", "about 12,000 BC", """
        As the glaciers melt after the last glacial period, about 12,000 BC, the seas rise and cut the archipelago off from the mainland. The closest point, in Kyushu, lies about 190 km from Korea, near enough for intermittent influence. Luzon, Taiwan, the Ryukyu Islands and Kyushu form a continuous island chain, and archaeological and biological evidence links the southern Jōmon with southern China and Northeast India through a shared broadleaf evergreen forest culture. Evidence on southern arrivals is mixed: Austronesian loanwords in Japanese suggest Austronesian speakers reached the islands in the Jōmon period, while genetic studies find no Austronesian-related input in Jōmon remains.""",
        date=when(-12000, end=(-9000,)), camera={"center": [125.0, 28.0], "zoom": 3.6},
        entities=[ent("Kyushu", "Q13987", role="closest to Korea"), ent("Korea", "Q18097")])
    st.state("route-south", active=True, line=chain(SOUTH_LEG))
    st.put("g-south", start=list(LUZON), at=list(S_KYUSHU), move="migrate", via=SOUTH_LEG[1:-1])
    conj(st)

    st.step("north", "Siberia, Sakhalin and Hokkaido", "undated, drawn c. 12,000 BC", """
        In the far north a different current arrives. Genome studies detect gene flow from ancient Siberia into the northern Jōmon of Hokkaido, with later gene flow from Hokkaido into parts of northern Honshu (Tohoku). Honshu, Hokkaido and Sakhalin connected the Jōmon with Siberia. The Jōmon population of Hokkaido consisted of two distinct populations, which later merged to form the proto-Ainu in northern Hokkaido. The sources give neither a date nor a track for the Siberian gene flow: the route down through Sakhalin and its place at about 12,000 BC are reconstructions.""",
        date=when(-12000, end=(-8000,)), camera={"center": [142.0, 44.0], "zoom": 4.4},
        entities=[ent("Sakhalin", "Q7792", role="northern link")])
    st.state("route-north", active=True, line=chain(NORTH_LEG))
    st.hide("g-korea")
    st.hide("g-south")
    st.put("g-north", start=list(SAKHALIN), at=list(HOKKAIDO), move="migrate", via=NORTH_LEG[1:-1])
    conj(st)
    st.state("area-hok", active=True, state="new", area=hull(HOKKAIDO, (141.5, 42.0), (144.0, 43.5), km=90))

    st.step("initial", "Forests, nuts and shell middens", "8500-5000 BC", """
        The article treats the Incipient and Initial phases together, down to 5000 BC; the Initial phase runs from about 8500 BC. After the Ice Age, evergreen broadleaf woods dominated southwest Honshu, Shikoku and Kyushu, while deciduous broadleaf trees and conifers were common in northeastern Honshu and southern Hokkaido. Nuts such as chestnut and oak, stored in underground pits, were a major food, and acorns are believed to have been leached of tannin in cold water. Along both coasts people lived on shellfish, leaving middens. The population was concentrated in Honshu and Kyushu, but sites range from Hokkaido to the Ryukyus; the range drawn is schematic.""",
        date=when(-8500, end=(-5000,)), camera={"center": [136.5, 36.5], "zoom": 4.4},
        entities=[ent(*JOM, show=False), ent("Shikoku", "Q13991", role="settled island")])
    for fid in ("route-korea", "route-south", "route-inland", "origin"):
        st.state(fid, active=False)
    st.hide("g-korea")
    st.hide("g-south")
    st.state("area-incipient", active=True, state="held", area=RANGE)

    st.step("early", "Warm climate, many villages", "5000-3520 BC", """
        The Early Jōmon coincides with the Holocene climatic optimum, when the climate became warmer and more humid, and the number of larger aggregated villages points to an explosion in population. There is evidence that people tended groves of lacquer and chestnut trees and grew plants such as soybean, bottle gourd, hemp and adzuki; an apparently domesticated peach, which seems to have come from China, appears around 4700-4400 BC. How far this was agriculture is debated, and there is no scientific consensus that the Jōmon were only hunter-gatherers.""",
        date=when(-5000, end=(-3520,)), camera={"center": [138.5, 37.5], "zoom": 4.6},
        entities=[ent("Holocene climatic optimum", "Q2511922", role="climate")])

    st.step("middle", "Flame-style pots, the warmest phase", "3520-2470 BC", """
        The Middle Jōmon is the warmest phase by the pollen record. It leaves highly ornate pottery, including the flame-style vessels, plus dogu figurines and lacquered wood. Magatama beads move from household jewelry into graves, and there are large burial mounds and monuments. Pit-houses grow more complex, some with paved stone floors. Cooling begins towards the end of the phase. The outline stays schematic, as the article gives no site counts, and the later gene flow from Hokkaido into northern Tohoku, undated in the sources, is drawn in this frame.""",
        date=when(-3520, end=(-2470,)), camera={"center": [139.5, 38.5], "zoom": 4.6},
        entities=[ent(*JOM, show=False)])
    st.put("g-north", start=list(HOKKAIDO), at=list(N_TOHOKU), move="migrate", via=[(141.5, 42.0)])
    st.state("route-hok", active=True, line=chain(list(reversed(HOK_LEG))))
    conj(st)

    st.step("late", "Cooling and a shrinking population", "2470-1250 BC", """
        After about 1500 BC the climate cooled into a neoglacial stage, populations seem to have contracted dramatically, and comparatively few archaeological sites are known. The Japanese chestnut becomes essential, as a nut tree and as the most used timber for houses. Recent studies suggest that the Y lineage D-M55 became dominant late in the period, shortly before the Yayoi arrived, pointing to a population boom and bust. The range is left as drawn: the article gives no regional pattern for the decline.""",
        date=when(-2470, end=(-1250,)), camera={"center": [139.0, 37.5], "zoom": 4.6},
        entities=[ent(*JOM, show=False)])
    st.state("area-incipient", label="Jōmon range, fewer sites (schematic)")
    st.hide("g-north")
    for fid in ("route-north", "route-hok"):
        st.state(fid, active=False)

    st.step("korea", "Korean-type settlements in Kyushu", "about 900 BC", """
        In the Final Jōmon, steadily increasing contact with the Korean Peninsula leads to the founding of Korean-type settlements in western Kyushu from about 900 BC. Settlers brought wet rice farming, bronze and iron metallurgy, and pottery like that of the Mumun period. Yayoi-style pottery shows up at a Jōmon site in northern Kyushu about 800 BC. The new settlements seem to have coexisted with those of the Jōmon and Yayoi for around a thousand years. The crossing is drawn as a single sea route.""",
        date=when(-900, end=(-800,)), camera={"center": [130.5, 34.0], "zoom": 5.0},
        entities=[ent("Mumun pottery period", "Q721164", role="mainland culture"), ent("Korea", "Q18097")])
    st.put("g-mumun", start=list(KOREA_S), at=list(W_KYUSHU), move="migrate", via=[(129.5, 34.6), (129.8, 33.9)])
    conj(st)
    st.state("area-yayoi", active=True, state="new", area=SETTLE_AREA)

    st.step("final", "Final Jōmon and the Yayoi", "500-300 BC", """
        Recent findings place the end of the Jōmon at 300 BC; the Yayoi period began between 500 and 300 BC on radiocarbon evidence. Across most of Japan, including central and southern Honshu, the Jōmon were replaced by the Yayoi people and admixed with them. At the end of the period the population fell sharply; scientists suggest food shortages and other environmental problems as a possible cause, and the remains show no violence on a scale to explain the deaths. Yayoi culture, which began on the north coast of Kyushu, later spread south and east, drawn as a spread arrow.""",
        date=when(-500, end=(-300,)), camera={"center": [134.0, 35.5], "zoom": 4.6},
        entities=[ent(*YAY, role="successor", show=True), ent(*JOM, show=False)])
    st.put("g-mumun", at=list(KINKI), move="spread", via=[N_KYUSHU, (132.5, 34.0)])
    conj(st)
    st.state("area-yayoi", state="new", area=hull(W_KYUSHU, N_KYUSHU, SHIKOKU, KINKI, km=60))

    st.step("north-after", "The north goes its own way", "after 300 BC", """
        In Hokkaido and northern Tohoku the Jōmon were not replaced by the Yayoi. The related Zoku-Jōmon, or Epi-Jōmon, culture followed, a period unique to the north, and around the 7th century AD it gave way to or merged with the Satsumon culture. The article also names the Okhotsk culture as a successor in Hokkaido, and connects the Ainu language to an "Okhotsk component" that spread southwards. The Ryukyu Islands were mostly outside the Jōmon period altogether and use the Shellmidden chronology.""",
        date=when(-300), camera={"center": [142.0, 42.5], "zoom": 4.6},
        entities=[ent("Okhotsk culture", "Q1093651", role="successor in Hokkaido"), ent("Satsumon culture", "Q2614019", role="later successor")])
    st.hide("g-mumun")
    st.state("area-incipient", active=False)
    st.state("area-hok", state="new", label="Epi-Jōmon north (schematic)", area=hull(HOKKAIDO, N_TOHOKU, (141.0, 41.0), (144.0, 43.5), km=90))

    features = [
        city("odai", ODAI, "Ōdai Yamamoto I", name="Ōdai Yamamoto I Site", qid="Q7077228", kind="site"),
        march("route-korea", "Via Korea (reconstructed)", chain(KOREA_LEG), route_kind="migration"),
        march("route-south", "Southern island chain (reconstructed)", chain(SOUTH_LEG), route_kind="migration"),
        march("route-inland", "Inland line via China, Paleolithic (reconstructed)", chain(INLAND_LEG), route_kind="migration"),
        march("route-north", "Siberia via Sakhalin (reconstructed)", chain(NORTH_LEG), route_kind="migration"),
        march("route-hok", "Hokkaido-Tohoku gene flow (reconstructed)", chain(HOK_LEG), route_kind="migration"),
        city("origin", N_KYUSHU, "Kyushu landfall", name="Northern Kyushu", kind="site"),
        region("area-incipient", "spread", "Jōmon range (schematic)", RANGE, side="j", conjectural=True),
        region("area-hok", "spread", "Hokkaido Jōmon", hull(HOKKAIDO, (141.5, 42.0), (144.0, 43.5), km=90), side="n", conjectural=True),
        region("area-yayoi", "spread", "Korean-type and Yayoi settlement", SETTLE_AREA, side="y", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="jomon-period", kind="diffusion",
        entity={"name": "Jōmon period", "wikidata": "Q52824"},
        title="The Jōmon across the Japanese islands, c. 14,000-300 BC", date_label="c. 14,000-300 BC", year=-14000,
        period={"start": {"year": -14000}, "end": {"year": -300}},
        camera={"center": [135.0, 36.5], "zoom": 4.0},
        intro="""The Jōmon period runs from about 14,000 to 300 BC and takes its name from the cord-marked pottery its people made. They were hunter-gatherers and early cultivators who reached a high degree of settled life, living off the nut forests and shell-rich coasts of the Japanese islands. Their origins are debated: their ancestors are traced to Northeast Asia, Korea, China and Southeast Asia, most likely arriving by different routes at different times, though some evidence points to a single wave. This story traces the proposed arrivals, life across the islands, the warmest phase, the later decline and the end of the culture as the Yayoi arrive. The phase dates are conventional and rest mainly on pottery typology, with radiocarbon dating as support.""",
        outcome="From about 300 BC the farming Yayoi culture succeeded the Jōmon outside Hokkaido and northern Tohoku, its people admixing with the Jōmon; in the far north the related Epi-Jōmon carried on.",
        uncertainty="Every route is a conjectural reconstruction: Korea, the southern island chain, inland China and the Sakhalin line. The sources date none of these arrivals, nor the later gene flow from Hokkaido into Tohoku. The areas are schematic hulls, not recorded borders. Scholars disagree whether the Jōmon arrived in one wave or several, and how far they farmed. Phase dates come mainly from pottery typology; the conventional end at 500 BC has been refined by recent findings to 300 BC, and in the north the culture continued as the Epi-Jōmon.",
        legend=[{"swatch": "#b45309", "label": "Migration route (reconstructed)", "style": "line"},
                {"swatch": "#65a30d", "label": "Jōmon range (schematic)", "style": "fill"},
                {"swatch": "#2563eb", "label": "Korean-type settlement", "style": "fill"}],
        sources=[{"title": "Jōmon period — Wikipedia", "url": "https://en.wikipedia.org/wiki/J%C5%8Dmon_period", "kind": "web"},
                 {"title": "Yayoi period — Wikipedia", "url": "https://en.wikipedia.org/wiki/Yayoi_period", "kind": "web"}],
        sides=[{"id": "j", "name": "Jōmon groups", "color": "#65a30d", "polity": {"name": JOM[0], "wikidata": JOM[1]}},
               {"id": "n", "name": "Northern Jōmon", "color": "#0891b2"},
               {"id": "y", "name": "Korean-type settlers", "color": "#2563eb"}],
        units=[{"id": "g-korea", "side": "j", "kind": "group", "label": "Groups from Korea"},
               {"id": "g-south", "side": "j", "kind": "group", "label": "Groups from the south"},
               {"id": "g-north", "side": "n", "kind": "group", "label": "Groups from Siberia"},
               {"id": "g-mumun", "side": "y", "kind": "group", "label": "Korean-type settlers"}],
        features=features,
    )
