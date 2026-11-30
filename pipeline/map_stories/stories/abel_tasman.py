"""Abel Tasman's voyages, 1642-1644 — map story builder (schema 3, exploration).
Sources: Wikipedia 'Abel Tasman' (Biography sections), read through brief and research.
Anchors: Batavia, Tasmania, NZ and Tonga points from Wikidata/OSM; capes and bays from OSM.
Reconstructed: every open-sea leg, the Fiji track, the return to Batavia and the whole 1644 voyage."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain, site

BATAVIA = (106.813, -6.135)
MAURITIUS = (57.57, -20.28)
MACQUARIE = (145.40, -42.34)
STORM_BAY = (147.45, -43.35)
FREDERIK = (147.97, -42.86)
EDDYSTONE = (148.35, -40.995)
FOULWIND = (171.47, -41.75)
GOLDEN = (172.85, -40.68)
MARIA = (172.64, -34.48)
KINGS = (172.13, -34.16)
TONGATAPU = (-175.20, -21.17)
CIKOBIA = (-178.8, -17.3)
VANUA = (179.97, -16.12)     # near the eastern tip (Udu) of Vanua Levu, approximate
TAS_SIGHT = (145.0, -42.0)   # off the west coast north of Macquarie Harbour
BANDA = (129.9, -4.55)

L1 = [BATAVIA, (106.3, -5.85), (105.85, -5.92), (105.65, -6.2), (105.0, -6.4), (95.0, -14.0), (78.0, -19.5), MAURITIUS]
L2 = [MAURITIUS, (70.0, -37.0), (90.0, -43.0), (120.0, -44.5), (140.0, -44.0), TAS_SIGHT]
L3 = [TAS_SIGHT, (145.3, -43.2), (146.0, -43.75), (146.9, -43.75), (147.5, -43.55), STORM_BAY,
      (148.1, -43.3), (148.1, -42.9), FREDERIK, (148.25, -42.85), (148.4, -42.5), (148.45, -42.2), (148.45, -41.5), EDDYSTONE]
L4 = [EDDYSTONE, (156.0, -41.5), (165.0, -41.5), (171.2, -42.1), FOULWIND]
L5 = [FOULWIND, (171.9, -41.0), (172.0, -40.6), (172.5, -40.33), (173.1, -40.4), (173.15, -40.6), GOLDEN]
L6 = [GOLDEN, (173.8, -40.3), (172.9, -37.5), MARIA, KINGS]
L7 = [KINGS, (178.0, -28.5), (-178.0, -24.0), TONGATAPU]
L8 = [TONGATAPU, (-177.5, -19.5), CIKOBIA, (-179.5, -16.2), VANUA]
L9 = [VANUA, (172.0, -12.0), (160.0, -7.0), (155.0, -3.2), (152.0, -1.6), (149.4, -2.2), (147.5, -3.1), (145.0, -3.0), (140.0, -1.8), (137.0, -0.6), (134.5, -0.2),
      (132.5, 0.1), (131.6, -0.55), (130.7, -0.65), (130.2, -0.7), (128.5, -2.2), (125.0, -3.0), (124.4, -5.0), (124.3, -6.3),
      (121.0, -6.6), (112.0, -5.5), (108.5, -5.75), BATAVIA]
M1 = [BATAVIA, (108.5, -5.75), (112.0, -5.5), (118.0, -7.0), (124.6, -6.0), BANDA, (133.5, -7.2), (138.0, -8.7), (140.5, -9.5)]
M2 = [(140.5, -9.5), (141.2, -11.5), (141.3, -15.5), (140.6, -17.2), (140.0, -16.3), (138.5, -16.0), (136.6, -15.0),
      (137.2, -14.3), (137.2, -12.4), (137.0, -10.8), (135.5, -10.9), (132.5, -10.9), (130.0, -10.9), (124.0, -14.5), (118.0, -19.5)]
M3 = [(118.0, -19.5), (112.0, -11.0), (106.5, -8.0), (104.9, -7.0), (105.0, -6.4), (105.65, -6.2), (105.85, -5.92), (106.3, -5.85), BATAVIA]

VOC = ("Dutch East India Company", "Q159766")
REP = ("Dutch Republic", "Q170072")
VD = ("Antonie van Diemen", "Q380415")


def build() -> dict:
    st = Story()
    e_main = [ent(*VOC, role="sponsor", show=True), ent(*VD, role="governor-general who sent him")]

    st.step("orders", "Orders at Batavia", "August 1642", """In August 1642 the Council of the Indies at Batavia, with Governor-General Antonie van Diemen at its head, commissioned Abel Tasman and the pilot Frans Visscher to search little-charted waters: east of the Cape of Good Hope, west of Staten Land and south of the Solomon Islands. One aim was the phantom Provinces of Beach, a supposed gold island that had haunted maps since the fifteenth century. Two small ships, Heemskerck and Zeehaen, were fitted out. Tasman, a former ordinary seaman who had learned his craft on VOC ships, already knew Batavia and the Maluku and Formosa runs. The Company wanted new trade routes and partners; it also wished to know whether a southern continent lay in the way.""",
            date=when(1642, 8), camera={"center": [108.0, -8.0], "zoom": 4.5}, entities=e_main + [ent("Batavia", "Q1199713", role="departure port")])
    st.state("batavia", active=True)
    st.put("fleet1", at=list(BATAVIA), state="ready")

    st.step("mauritius", "Across to Mauritius", "14 August – 8 October 1642", """Tasman sailed from Batavia on 14 August 1642 and reached Mauritius after 22 days, on 5 September. The island offered fresh water and timber for repairs, and the crews could eat well, with help from the governor, Adriaan van der Stel. Mauritius was chosen as the turning point because of the prevailing winds: from there the ships could ride the westerlies east. The two ships stayed a little over four weeks and left on 8 October. The route across the Indian Ocean is a reconstruction, not a logged track.""",
            date=when(1642, 8, end=(1642, 10)), camera={"center": [82.0, -14.0], "zoom": 3.2}, entities=e_main)
    st.state("route", active=True, line=chain(L1))
    st.state("mauritius", active=True)
    st.put("fleet1", start=list(BATAVIA), at=list(MAURITIUS), move="sail", via=L1[1:-1]); conj(st)

    st.step("forties", "Into the Roaring Forties", "8 October – 24 November 1642", """From Mauritius the two ships ran south into the Roaring Forties for a fast eastward crossing. No expedition had yet sailed so far east at that latitude; Pieter Nuyts had come closest in 1626 and 1627. On 7 November, nearly a month out, snow and hail made the ship's council turn northeast and aim instead for the Solomon Islands. The track is reconstructed from the recorded dates, not a logged course.""",
            date=when(1642, 10, end=(1642, 11)), camera={"center": [100.0, -38.0], "zoom": 3.0}, entities=e_main)
    st.state("route", line=chain(L1, L2))
    st.put("fleet1", at=list(TAS_SIGHT), move="sail", via=L2[1:-1]); conj(st)

    st.step("tasmania", "Van Diemen's Land", "24 November 1642", """On 24 November 1642 Tasman sighted the west coast of Tasmania, north of Macquarie Harbour. He named it Van Diemen's Land for his patron. A storm blew the ships away from Adventure Bay on South Bruny Island, and the area became Storm Bay. Tasman was the first European known to reach the island, and the Australian island and state of Tasmania was later renamed after him.""",
            date=when(1642, 11, end=(1642, 12)), camera={"center": [146.5, -43.0], "zoom": 6.0},
            entities=e_main + [ent("Van Diemen's Land", None, role="named by Tasman")])
    st.state("route", line=chain(L1, L2, L3[:6]))
    st.state("tas", active=True)
    st.put("fleet1", at=list(STORM_BAY), move="sail", via=L3[1:5]); conj(st)

    st.step("claim", "Claiming the island", "1–5 December 1642", """On 1 December Tasman anchored north of Cape Frederick Hendrick. Next day two boats under Visscher rowed through the Marion Narrows into Blackman Bay and gathered edible greens. Tasman named the whole inlet Frederick Hendrik Bay, and on 3 December formally claimed the land. He then followed the east coast northward for two days. At Eddystone Point the coast turned northwest, and Bass Strait winds hit the ships. Tasman was after a southern continent, not more islands, so he turned east.""",
            date=when(1642, 12, end=(1642, 12)), camera={"center": [148.0, -42.0], "zoom": 6.2}, entities=e_main + [ent("Van Diemen's Land", None, role="claimed by Tasman")])
    st.state("route", line=chain(L1, L2, L3))
    st.state("claim", active=True)
    st.put("fleet1", at=list(EDDYSTONE), move="sail", via=L3[6:-1]); conj(st)

    st.step("nz", "Staten Landt", "13–14 December 1642", """After a rough passage east, on 13 December 1642 the crews became the first Europeans to see New Zealand: the northwest coast of the South Island. Tasman called it Staten Landt, in honour of the States General, and supposed it to be the western edge of the Southern Land, perhaps joined to Staten Land near Cape Horn. In 1643 Brouwer's Valdivia expedition showed that Staaten Landt was separate. On 14 December the ships anchored some 7 km offshore, about 20 km south of Cape Foulwind. Local Maori named the place Tiropahi, where a large sailing ship was seen.""",
            date=when(1642, 12, end=(1642, 12)), camera={"center": [170.0, -41.5], "zoom": 5.0},
            entities=e_main + [ent("South Island", "Q120755", role="Staten Landt, first sighted"), ent("Māori", "Q6122670", role="people of the coast")])
    st.state("route", line=chain(L1, L2, L3, L4))
    st.put("fleet1", at=list(FOULWIND), move="sail", via=L4[1:-1]); conj(st)

    st.step("murderers", "Murderers' Bay", "Mid-December 1642", """About five days later the ships anchored some 7 km off what is now Golden Bay. In the evening the Dutch saw lights ashore and heard calls and a horn-like instrument; a sailor answered on the trumpet. Maori in a waka attacked sailors rowing between the two ships, and four of them were clubbed to death with patu. The Zeehaen fired on approaching canoes. Archaeologist Ian Barber suggests Maori may have been guarding a tapu cultivation area where they feared the Dutch would land. Tasman named the place Murderers' Bay.""",
            date=when(1642, 12, end=(1642, 12)), camera={"center": [172.8, -40.7], "zoom": 7.0},
            entities=e_main + [ent("Māori", "Q6122670", role="people of Golden Bay", show=False)])
    st.state("route", line=chain(L1, L2, L3, L4, L5))
    site_state = st.state("murder", active=True)
    st.put("fleet1", at=list(GOLDEN), move="sail", via=L5[1:-1]); conj(st)

    st.step("north", "North to Cape Maria van Diemen", "late December 1642 – January 1643", """The expedition then sailed north, passing Cook Strait without recognising it: Tasman mistook it for a bight and called it Zeehaen's Bight. At the northern tip he named Cape Maria van Diemen and the Three Kings Islands, two names that survive. Cape Pieter Boreels, further down the west coast of the North Island, was later renamed Cape Egmont by James Cook. Tasman still supposed this was the coast of the Southern Land, an idea many European cartographers kept for a century, until Cook sailed round New Zealand in 1769.""",
            date=when(1642, 12, end=(1643, 1)), camera={"center": [173.0, -37.5], "zoom": 5.4},
            entities=e_main + [ent("New Zealand", None, role="coast followed north")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6))
    st.put("fleet1", at=list(KINGS), move="sail", via=L6[1:-1]); conj(st)

    st.step("tonga", "Tonga", "20 January 1643", """Heading northeast, the ships came on the Tongan archipelago on 20 January 1643. This was on the way back to Batavia. The route from the Three Kings is reconstructed, and the position at Tongatapu is an approximation for the whole archipelago. The ships were then about five weeks past their first sighting of New Zealand, which Tasman took for the western side of the Southern Land; that continent itself had not appeared.""",
            date=when(1643, 1, end=(1643, 1)), camera={"center": [-178.0, -25.0], "zoom": 4.6},
            entities=e_main + [ent("Tuʻi Tonga Empire", "Q842390", role="Tongan archipelago")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7))
    st.state("tonga", active=True)
    st.put("fleet1", at=list(TONGATAPU), move="sail", via=L7[1:-1]); conj(st)

    st.step("fiji", "Reefs of Fiji", "Early 1643", """Sailing on, Tasman's ships came close to wreck on the dangerous reefs of northeastern Fiji. He charted the eastern tip of Vanua Levu and Cikobia-i-Lau before making his way back into the open sea. Fiji, like Tonga, lay on his route back to Batavia, and the position at the eastern tip of Vanua Levu is approximate. The track through the reefs is a schematic reconstruction around those two charted points.""",
            date=when(1643, 1, end=(1643, 2)), camera={"center": [-179.0, -17.5], "zoom": 5.5}, entities=e_main)
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8))
    st.put("fleet1", at=list(VANUA), move="sail", via=L8[1:-1]); conj(st)

    st.step("home", "Back to Batavia", "June 1643", """The expedition turned northwest toward New Guinea and arrived back in Batavia on 15 June 1643. It had found two new lands, but neither a promising area for trade nor a useful new shipping route. The Company was upset that Tasman had not explored more fully what he had found, and later decided a more persistent explorer would be chosen. For over a century, until James Cook, Europeans did not visit Tasmania or New Zealand again. More than a century later, James Cook used knowledge from Tasman's expeditions.""",
            date=when(1643, 2, end=(1643, 6)), camera={"center": [140.0, -8.0], "zoom": 3.0},
            entities=e_main + [ent("Batavia", "Q1199713", role="return port")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9))
    st.put("fleet1", at=list(BATAVIA), move="sail", via=L9[1:-1]); conj(st)

    st.step("second", "Second voyage: New Guinea", "From 30 January 1644", """Tasman left Batavia on 30 January 1644 with three vessels, Limmen, Zeemeeuw and the tender Braek. He followed the south coast of New Guinea eastward, hoping to find a passage to the east side of New Holland. Beyond its general direction, his track is a reconstruction. The Torres Strait lay between New Guinea and Australia, but Tasman missed it. The Company wanted a way to the eastern side of New Holland, a coast it knew only in pieces from accidental sightings, and the three vessels were meant to find it.""",
            date=when(1644, 1, end=(1644, 4)), camera={"center": [127.0, -9.0], "zoom": 4.2}, entities=e_main)
    st.hide("fleet1")
    st.state("route2", active=True, line=chain(M1))
    st.put("fleet2", start=list(BATAVIA), at=list(M1[-1]), move="sail", via=M1[1:-1]); conj(st)

    st.step("carpentaria", "The north Australian coast", "mid 1644", """Missing the strait, Tasman followed the shore of the Gulf of Carpentaria and then the north Australian coast westward, mapping it and noting New Holland and its people. Only the general course is documented; the route from the gulf to the northwest coast of Australia is a schematic reconstruction. The Company was left with a charted coast, but no promising area for trade and no useful new shipping route.""",
            date=when(1644, 4, end=(1644, 7)), camera={"center": [128.0, -14.0], "zoom": 4.2}, entities=e_main)
    st.state("route2", line=chain(M1, M2))
    st.put("fleet2", at=list(M2[-1]), move="sail", via=M2[1:-1]); conj(st)

    st.step("end", "Return to Batavia", "August 1644", """Tasman was back in Batavia about seven months after leaving, in August 1644. On 2 November 1644 he joined the Council of Justice in Batavia. He retired in 1653 and died there on 10 October 1659. His journal was not published until 1898, though some charts circulated and later explorers used them. The pilot Frans Visscher published a memoir on the discovery of the South Land. The Tasman map, based on the charts of both voyages, is held by the State Library of New South Wales, though its date and origin are debated.""",
            date=when(1644, 8, end=(1644, 8)), camera={"center": [112.0, -12.0], "zoom": 3.6}, entities=e_main)
    st.state("route2", line=chain(M1, M2, M3))
    st.put("fleet2", at=list(BATAVIA), move="sail", via=M3[1:-1]); conj(st)

    features = [
        city("batavia", BATAVIA, "Batavia", name="Batavia", qid="Q1199713", kind="port"),
        city("mauritius", MAURITIUS, "Mauritius", name="Mauritius", kind="port"),
        site("tas", MACQUARIE, "Tasmania west coast", "Van Diemen's Land", None),
        site("claim", FREDERIK, "Frederick Hendrik Bay", "Frederick Hendrik Bay", None),
        site("murder", GOLDEN, "Murderers' Bay", "Murderers' Bay", None),
        site("tonga", TONGATAPU, "Tongatapu", "Tongatapu", None),
        march("route", "Voyage of 1642–43", sea_chain(L1, L2, L3, L4, L5, L6, L7, L8, L9), route_kind="voyage"),
        march("route2", "Voyage of 1644", sea_chain(M1, M2, M3), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="abel-tasman", kind="exploration",
        entity={"name": "Abel Tasman", "wikidata": "Q42188"},
        title="Abel Tasman's voyages, 1642–1644", date_label="1642–1644", year=1642,
        period={"start": {"year": 1642, "month": 8}, "end": {"year": 1644, "month": 8}},
        camera={"center": [140.0, -22.0], "zoom": 2.2},
        intro="""In 1642 the Dutch East India Company sent Abel Tasman from Batavia with two small ships, Heemskerck and Zeehaen, to look for new lands and trade in the unknown south and east. Sailing by Mauritius and then east in the Roaring Forties, he reached the west coast of Tasmania, which he named Van Diemen's Land, and in December became the first European to sight New Zealand. A fatal clash with Maori in Golden Bay followed. Returning by Tonga and the reefs of Fiji, he reached Batavia in June 1643. In 1644 he led a second voyage along the south coast of New Guinea and the north Australian coast. The Company judged the results disappointing, and for over a century no European returned to Tasmania or New Zealand.""",
        outcome="Tasman's voyages charted parts of Tasmania, New Zealand, Fiji and the north Australian coast, but the Company found neither a promising area for trade nor a useful new shipping route, and for over a century no Europeans visited Tasmania or New Zealand again.",
        uncertainty="All open-sea legs are reconstructed from the recorded dates and places; the Roaring Forties track, the approaches to Tonga and Fiji, the route home in 1643 and the whole 1644 route (including the missed Torres Strait and the course to Australia's northwest) are conjectural. The position at Tongatapu is an approximation for the Tongan archipelago as a whole, and the position at the eastern tip of Vanua Levu is approximate. Place names given by Tasman do not all match their modern locations.",
        legend=[{"swatch": "#1d4ed8", "label": "Route (reconstructed)", "style": "line"}],
        sources=[{"title": "Abel Tasman — Wikipedia", "url": "https://en.wikipedia.org/wiki/Abel_Tasman", "kind": "web"}],
        sides=[{"id": "voc", "name": "Dutch East India Company", "color": "#1d4ed8", "polity": {"name": VOC[0], "wikidata": VOC[1]}}],
        units=[{"id": "fleet1", "side": "voc", "kind": "fleet", "label": "Heemskerck and Zeehaen"},
               {"id": "fleet2", "side": "voc", "kind": "fleet", "label": "Limmen, Zeemeeuw and Braek"}],
        features=features,
    )
