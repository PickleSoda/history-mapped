"""Bartholomew Roberts' pirate career, 1719-1722 — map story builder (schema 3, exploration kind: a pirate cruise; campaign spread limit is too small).
Sources: Wikipedia, 'Bartholomew Roberts' (sections read through `research`), plus the Q-ids listed by `brief`.
Anchors: island, cape and town points from P625 or OSM (`places`); Anomabu and Point Cestos are approximate.
Reconstructed: every sailing line (only the ports and waters named in the sources are fixed), the hunting-ground
regions, and the exact position of Swallow before 5 February 1722."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

ANOMABU = (-1.12, 5.05)       # approximate offshore of Anomabu (Gold Coast); conjectural
PRINCIPE = (7.40, 1.62)       # P625 island
NORONHA = (-32.42, -3.85)     # Fernando de Noronha, OSM
SALVADOR = (-38.48, -12.98)   # Bay of All Saints, OSM
DEVIL = (-52.58, 5.29)        # Devil's Island, OSM
BARBADOS = (-59.55, 13.17)    # P625
DOMINICA = (-61.37, 15.41)    # OSM
CANSO = (-60.995, 45.334)     # P625
FERRYLAND = (-52.886, 47.024)  # OSM
TREPASSEY = (-53.363, 46.737)  # P625
CARRIACOU = (-61.445, 12.483)  # OSM
STKITTS = (-62.72, 17.30)     # Basseterre area; island P625 is -62.747,17.320
STBARTH = (-62.826, 17.897)   # OSM
STLUCIA = (-60.90, 13.88)     # off the east coast, island OSM -60.98,13.9
CAPEVERDE = (-23.0, 16.72)    # Sal, OSM
SENEGAL = (-17.2, 16.0)       # off the Senegal river mouth, conjectural
FREETOWN = (-13.40, 8.48)     # Sierra Leone, OSM -13.27,8.48
CESTOS = (-9.6, 5.40)         # Point Cestos / Cestos river mouth, approximate
ANNOBON = (5.64, -1.43)       # OSM
LOPEZ = (8.713, -0.623)       # Cape Lopez, OSM
OUIDAH = (2.09, 6.37)         # OSM
OUIDAH_SEA = (2.10, 6.20)
CAPECOAST = (-1.241, 5.104)   # P625

L1 = [ANOMABU, (2.0, 4.5), (5.0, 3.5), PRINCIPE]
L2 = [PRINCIPE, (-10.0, -1.0), NORONHA]
L3 = [NORONHA, (-31.0, -9.0), (-35.0, -13.0), SALVADOR]
L4 = [SALVADOR, (-35.0, -13.0), (-33.0, -5.0), (-40.0, 2.0), (-49.0, 5.5), DEVIL]
L5 = [DEVIL, (-56.0, 9.0), BARBADOS, (-59.5, 14.5), (-60.5, 15.2), DOMINICA]
L6 = [DOMINICA, (-61.0, 25.0), (-62.0, 35.0), (-61.5, 43.0), (-60.0, 44.6), CANSO]
L7 = [CANSO, (-57.0, 45.5), (-53.2, 46.3), TREPASSEY, FERRYLAND]
L8 = [FERRYLAND, (-52.0, 42.0), (-58.0, 30.0), (-62.0, 20.0), (-60.8, 14.0), (-60.8, 12.5), CARRIACOU]
L9 = [CARRIACOU, (-60.5, 13.0), (-60.2, 15.0), (-60.2, 16.5), (-61.0, 17.7), STKITTS, STBARTH]
L10 = [STBARTH, (-60.0, 17.0), (-59.8, 14.0), STLUCIA]
L11 = [STLUCIA, (-60.0, 14.0), (-40.0, 14.0), (-28.0, 15.5), CAPEVERDE]
L12 = [CAPEVERDE, SENEGAL, (-17.5, 12.0), (-17.0, 10.0), (-14.5, 8.0), FREETOWN]
L13 = [FREETOWN, (-12.0, 6.5), (-10.5, 5.7), CESTOS]
L14 = [CESTOS, (-5.0, 4.0), (0.0, 4.2), (4.0, 3.5), (6.0, 2.0), (7.0, 0.0), (7.8, -0.9), ANNOBON]
L15 = [ANNOBON, (7.8, -0.9), (6.0, 2.0), (4.0, 3.5), (2.0, 4.5), OUIDAH_SEA]
L16 = [OUIDAH_SEA, (2.0, 4.5), (4.0, 3.5), (6.0, 2.0), (7.5, -0.7)]

ROYAL_NAVY = ("Royal Navy", "Q172771")
BRAZIL = ("Colonial Brazil", "Q2088324")
CAPEVERDE_E = ("Portuguese Cape Verde", "Q3023340")


def build() -> dict:
    st = Story()

    st.step("anomabu", "Taken at Anomabu", "June 1719", """Bartholomew Roberts was a Welsh mate, then second mate on the slave ship Princess, which lay at anchor off Anomabu on the Gold Coast when two pirate vessels under the Welshman Howell Davis seized her. Roberts and some of the crew were forced to join. Davis soon found that the new man could navigate, and began to ask his advice. Roberts is said to have hesitated at first, then to have judged pirate life better than poor pay and hard work, and chosen it for good.""",
            date=when(1719, 6), camera={"center": [1.0, 4.5], "zoom": 5.0},
            entities=[ent("Howell Davis", "Q2989294", role="pirate captain who took the Princess"),
                      ent("Bartholomew Roberts", "Q313430", role="forced man turned pirate")])
    st.state("route", active=True, line=chain(L1[:2]))
    st.state("anomabu", active=True)
    st.put("pirates", start=list(ANOMABU), at=list(L1[1]), move="sail")
    conj(st)

    st.step("principe", "Davis dies at Principe", "June 1719", """Davis led his men on to the island of Principe in the Gulf of Guinea, where he was killed on 19 June 1719 in an attack that the sources describe as a battle and sack. The crew then chose a successor, and Roberts, a recent recruit, took command. He decided against staying in African waters and took the ship across the Atlantic towards Brazil. The Principe attack has its own map story; the sailing line here only joins the two named places.""",
            date=when(1719, 6, end=(1719, 7)), camera={"center": [4.0, 3.0], "zoom": 5.0},
            entities=[ent("Attack on Príncipe", "Q138299989", role="where Davis died"),
                      ent("Howell Davis", "Q2989294", role="killed here")])
    st.state("route", line=chain(L1))
    st.state("principe", active=True)
    st.put("pirates", at=list(PRINCIPE), move="sail", via=L1[2:-1])
    conj(st)

    st.step("brazil", "Across to Brazil", "July - September 1719", """Roberts and his men crossed the Atlantic and refitted at the uninhabited island of Ferdinando, now Fernando de Noronha. They then spent about nine weeks off the Brazilian coast without sighting a ship. They were about to give up and sail for the West Indies when they came on a fleet of 42 Portuguese ships in the Bay of All Saints, waiting for two seventy-gun men-of-war to escort them to Lisbon.""",
            date=when(1719, 7, end=(1719, 9)), camera={"center": [-20.0, -6.0], "zoom": 3.3},
            entities=[ent(*BRAZIL, role="colony whose coast was raided", show=True)])
    st.state("route", line=chain(L1, L2, L3))
    st.state("noronha", active=True)
    st.state("salvador", active=True)
    st.state("groundbrazil", active=True)
    st.put("pirates", at=list(SALVADOR), move="sail", via=L2[1:] + L3[1:-1])
    conj(st)

    st.step("sagrada", "The richest ship in the fleet", "autumn 1719", """In the Bay of All Saints Roberts took one vessel and made her master point out the richest ship in the fleet. This was the Sagrada Familia, forty guns and a crew of 170, which the pirates boarded and captured. She held 40,000 gold moidores and jewellery meant for the King of Portugal, including a cross set with diamonds. The pirates then sailed north for Devil's Island off Guiana to spend their plunder.""",
            date=when(1719, 10), camera={"center": [-45.0, -4.0], "zoom": 3.6},
            entities=[ent(*BRAZIL, show=True)])
    st.state("route", line=chain(L1, L2, L3, L4))
    st.state("devil", active=True)
    st.put("pirates", at=list(DEVIL), move="sail", via=L4[1:-1])
    conj(st)
    st.note(SALVADOR, "Sagrada Familia taken: 40,000 moidores", "capture")

    st.step("kennedy", "Betrayed on the Surinam", "late 1719", """After a few weeks of spending, the pirates went on to the River Surinam and took a sloop. Roberts set off with forty men in the sloop after a brigantine, leaving Walter Kennedy in charge of the Rover. Wind kept the sloop pinned for eight days, and on his return Roberts found that Kennedy had sailed away with the ship and most of the loot. The men renamed the sloop Fortune and swore to a written set of articles, now known as the pirate code.""",
            date=when(1719, 12), camera={"center": [-54.0, 7.0], "zoom": 5.2},
            entities=[ent("Walter Kennedy", "Q4017942", role="took the Rover and the loot")])
    st.state("route", line=chain(L1, L2, L3, L4))
    st.note(DEVIL, "Kennedy deserts with the Rover", "event")

    st.step("barbados", "Fight with the Barbados ships", "February 1720", """In late February 1720 the French pirate Montigny la Palisse joined Roberts in the sloop Sea King. Barbados had fitted out two armed ships, Summerset and Philipa, to end the menace, and they met the pirates on 26 February. Sea King fled and Fortune, badly damaged, broke off the fight and escaped. Twenty of her crew died of wounds on the way to Dominica, where she was repaired. Roberts is said to have sworn vengeance on Barbados and Martinique.""",
            date=when(1720, 2), camera={"center": [-59.0, 13.0], "zoom": 5.0},
            entities=[ent("Barbados", "Q244", role="sent ships against the pirates"),
                      ent("Martinique", "Q17054", role="also sent sloops")])
    st.state("route", line=chain(L1, L2, L3, L4, L5))
    st.state("barbados", active=True)
    st.state("groundcarib", active=True)
    st.put("pirates", at=list(DOMINICA), move="sail", via=L5[1:-1])
    conj(st)

    st.step("newfoundland", "Raid on Newfoundland", "June 1720", """Fortune turned north to Canso in Nova Scotia and the banks around Cape Breton and Newfoundland, where Roberts kept a hidden careening yard on the Mira River. He took a dozen vessels at Ferryland. On 21 June he sailed into Trepassey under black flags and found 22 merchant ships and 150 fishing boats, abandoned by their panicked crews. He took the merchantmen, kept a Bristol brig as his new ship with 16 guns, and burned the rest when he left in late June.""",
            date=when(1720, 6), camera={"center": [-57.0, 45.5], "zoom": 5.0},
            entities=[ent("Newfoundland", "Q48335", role="fishing fleet raided"),
                      ent("Trepassey", "Q7838668", role="harbour taken 21 June")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7))
    st.state("canso", active=True)
    st.state("trepassey", active=True, state="captured", by="pirates")
    st.state("groundnf", active=True)
    st.put("pirates", at=list(FERRYLAND), move="sail", via=L6[1:] + L7[1:-1])
    conj(st)

    st.step("carib", "Royal Fortune in the Leewards", "September - October 1720", """In July Roberts took nine or ten French ships and made one of them his flagship, Good Fortune, with 26 guns. He sailed south to the West Indies and careened at Carriacou in September, renaming her Royal Fortune. He then entered the road at Basse Terre on St Kitts under black flags, and every ship there struck her colours. Weeks of carousing at St Bartholomew followed, and in late October he took up to fifteen French and English ships off St Lucia. James Skyrme joined from the Greyhound.""",
            date=when(1720, 9, end=(1720, 10)), camera={"center": [-61.5, 15.5], "zoom": 5.0},
            entities=[ent("Saint Kitts", "Q204989", role="road entered under black flags"),
                      ent("Royal Navy", "Q172771", role="hunted the pirates later")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10))
    st.state("stkitts", active=True)
    st.state("carriacou", active=True)
    st.put("pirates", at=list(STLUCIA), move="sail", via=L8[1:] + L9[1:] + L10[1:-1])
    conj(st)

    st.step("leave", "Leaving the Caribbean", "spring 1721", """By spring 1721 Roberts had almost brought seaborne trade in the West Indies to a standstill, and he decided to try the African coast instead. On 18 April Thomas Anstis, commanding Good Fortune, slipped away from him in the night and went on raiding in the Caribbean. Royal Fortune carried on across the Atlantic and reached the Cape Verde islands by late April, where she was found to be leaking and was left. The crew moved into Sea King, which became the next Royal Fortune.""",
            date=when(1721, 4), camera={"center": [-40.0, 15.0], "zoom": 3.2},
            entities=[ent(*CAPEVERDE_E, role="islands where the leaking ship was left", show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11))
    st.state("capeverde", active=True)
    st.put("pirates", at=list(CAPEVERDE), move="sail", via=L11[1:-1])
    conj(st)
    st.note((-45.0, 14.5), "Anstis deserts, 18 April", "event")

    st.step("guinea", "Senegal and Sierra Leone", "June 1721", """The new Royal Fortune made the Guinea coast in early June, near the Senegal River. Two French ships gave chase and were captured. One, the Comte de Toulouse, became the Ranger under Thomas Sutton, and the other the storeship Little Ranger under James Skyrme. Roberts reached Sierra Leone on 12 June, where the retired pirate John Leadstone told him that HMS Swallow and HMS Weymouth had left at the end of April and meant to return before Christmas.""",
            date=when(1721, 6), camera={"center": [-15.0, 12.0], "zoom": 4.6},
            entities=[ent("Sierra Leone", "Q1044", role="river where he heard of the warships"),
                      ent(*ROYAL_NAVY, role="Swallow and Weymouth on the coast", show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12))
    st.state("freetown", active=True)
    st.state("groundafrica", active=True)
    st.put("pirates", at=list(FREETOWN), move="sail", via=L12[1:-1])
    conj(st)

    st.step("cestos", "Onslow taken", "August - December 1721", """On 8 August Roberts took two large ships at Point Cestos, now River Cess in Liberia. One was the frigate Onslow, carrying soldiers for Cape Coast Castle; some of them asked to join and were taken on at a quarter share, and the ship became the fourth Royal Fortune. In November and December the pirates careened their ships and rested at Cape Lopez and on the island of Annobon, on the equator side of the Gulf of Guinea.""",
            date=when(1721, 8, end=(1721, 12)), camera={"center": [-2.0, 3.0], "zoom": 4.0},
            entities=[ent("Cape Coast Castle", "Q1254826", role="destination of the troops")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12, L13, L14))
    st.state("cestos", active=True)
    st.state("capecoast", active=True)
    st.put("pirates", at=list(ANNOBON), move="sail", via=L13[1:] + L14[1:-1])
    conj(st)

    st.step("ouidah", "Ouidah roads", "January 1722", """After taking several vessels in January 1722 the pirates sailed into the harbour at Ouidah, now in Benin, with black flags flying. The eleven ships at anchor struck their colours at once and were given back to their owners for a ransom of eight pounds of gold dust each. The master of one slave ship refused, and Roberts had her set on fire. About eighty enslaved Africans aboard died in the flames or by drowning or sharks after jumping overboard.""",
            date=when(1722, 1), camera={"center": [3.0, 5.0], "zoom": 5.2},
            entities=[ent("Benin", "Q962", role="modern country of Ouidah")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12, L13, L14, L15))
    st.state("ouidah", active=True)
    st.put("pirates", at=list(OUIDAH_SEA), move="sail", via=L15[1:-1])
    conj(st)
    st.note(OUIDAH, "Eleven ships ransomed; one burned", "capture")

    st.step("lopez", "Death at Cape Lopez", "5 - 10 February 1722", """On 5 February HMS Swallow under Captain Chaloner Ogle found the pirates at Cape Lopez. She feigned flight and drew Ranger after her out of earshot, then fired and forced Ranger to strike. On 10 February Swallow came back to find Royal Fortune, whose crew were drunk after taking the Neptune. The helmsman failed to hold course past her broadside, and a second broadside killed Roberts with grapeshot in the throat. His men put his body overboard as he had wished.""",
            date=when(1722, 2, end=(1722, 2)), camera={"center": [8.0, -0.5], "zoom": 6.2},
            entities=[ent("Battle of Cape Lopez", "Q4087485", role="final fight"),
                      ent("Chaloner Ogle", "Q1060222", role="captain of HMS Swallow"),
                      ent(*ROYAL_NAVY, show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12, L13, L14, L15, L16))
    st.state("lopez", active=True)
    st.put("pirates", at=[LOPEZ[0] - 0.15, LOPEZ[1] - 0.1], move="sail", via=L16[1:-1])
    conj(st)
    st.put("swallow", start=[7.9, -1.3], at=[LOPEZ[0] - 0.3, LOPEZ[1] - 0.25], move="attack")
    conj(st)
    st.note((7.0, 0.3), "Roberts killed 10 February", "death")

    st.step("after", "Trials at Cape Coast", "1722", """The fight lasted two more hours, until the mainmast of Royal Fortune fell and the pirates asked for quarter. Only three pirates died, Roberts among them. In all 272 were taken, of whom 65 were Africans Roberts had freed, and these were sold back into slavery. The rest went to Cape Coast Castle, where 52 were hanged and twenty indentured to the Royal African Company. Ogle was knighted, and many historians treat the defeat as the end of the Golden Age of Piracy.""",
            date=when(1722, 3), camera={"center": [3.0, 2.5], "zoom": 4.6},
            entities=[ent("Cape Coast Castle", "Q1254826", role="where the captives were tried"),
                      ent("Chaloner Ogle", "Q1060222", role="knighted for the victory")])
    st.state("capecoast", active=True, state="held")
    st.hide("pirates")
    st.put("swallow", at=list(CAPECOAST), move="sail", via=[(6.0, 2.0), (2.0, 4.5)])
    conj(st)

    features = [
        city("anomabu", ANOMABU, "Anomabu", name="Anomabu", kind="port"),
        city("principe", PRINCIPE, "Principe", name="Príncipe", qid="Q210636", kind="port"),
        city("noronha", NORONHA, "Fernando de Noronha", name="Fernando de Noronha", kind="port"),
        city("salvador", SALVADOR, "Bay of All Saints", name="Bay of All Saints", kind="port"),
        city("devil", DEVIL, "Devil's Island", name="Devil's Island", kind="port"),
        city("barbados", BARBADOS, "Barbados", name="Barbados", qid="Q244", kind="port"),
        city("canso", CANSO, "Canso", name="Canso", qid="Q2936541", kind="port"),
        city("trepassey", TREPASSEY, "Trepassey", name="Trepassey", qid="Q7838668", kind="port"),
        city("carriacou", CARRIACOU, "Carriacou", name="Carriacou", kind="port"),
        city("stkitts", STKITTS, "St Kitts", name="Saint Kitts", qid="Q204989", kind="port"),
        city("capeverde", CAPEVERDE, "Cape Verde", name="Cape Verde", kind="port"),
        city("freetown", FREETOWN, "Sierra Leone", name="Sierra Leone", qid="Q1044", kind="port"),
        city("cestos", CESTOS, "Point Cestos", name="Point Cestos", kind="port"),
        city("capecoast", CAPECOAST, "Cape Coast Castle", name="Cape Coast Castle", qid="Q1254826", kind="port"),
        city("ouidah", OUIDAH, "Ouidah", name="Ouidah", kind="port"),
        site("lopez", LOPEZ, "Battle of Cape Lopez, 1722", "Battle of Cape Lopez", "Q4087485"),
        march("route", "Roberts' wake, 1719-22", sea_chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12, L13, L14, L15, L16),
              route_kind="campaign"),
        region("groundbrazil", "affected", "Brazilian waters, 1719", hull((-38.5, -13.0), (-33.0, -8.0), (-34.0, -4.0), (-40.0, -3.0), km=60), side="pirates"),
        region("groundcarib", "affected", "Windward Islands, 1720", hull(BARBADOS, DOMINICA, STKITTS, CARRIACOU, km=70), side="pirates"),
        region("groundnf", "affected", "Newfoundland banks, 1720", hull(CANSO, FERRYLAND, TREPASSEY, (-58.0, 45.0), km=60), side="pirates"),
        region("groundafrica", "affected", "West African coast, 1721-22", hull(FREETOWN, CESTOS, (-5.0, 4.2), OUIDAH_SEA, (6.0, 2.0), LOPEZ, km=50), side="pirates"),
    ]
    return st.doc(
        schema=3, slug="bartholomew-roberts", kind="exploration",
        entity={"name": "Bartholomew Roberts", "wikidata": "Q313430"},
        title="Bartholomew Roberts' pirate career, 1719-1722", date_label="1719-1722", year=1719,
        period={"start": {"year": 1719, "month": 6}, "end": {"year": 1722, "month": 3}},
        camera={"center": [-25.0, 10.0], "zoom": 2.6},
        intro="""Bartholomew Roberts, born John Roberts in Pembrokeshire in 1682, was a mate in the slave trade until pirates took his ship off the Gold Coast in June 1719. Within weeks he commanded them. Over the next thirty months he worked three theatres: the Brazilian coast and the Caribbean, the Newfoundland fishery, and then the shores of West Africa, where slave ships lay at anchor and the Royal Navy was far away. He took more than 400 prizes, mostly small, and is counted the most successful pirate of the Golden Age. His career ended at Cape Lopez in February 1722, when HMS Swallow caught and killed him.""",
        outcome="Roberts was killed at Cape Lopez on 10 February 1722 and his ship taken; 52 of his men were hanged at Cape Coast Castle, and his defeat is often seen as the end of the Golden Age of Piracy.",
        uncertainty="""Every sailing line is a reconstruction joining ports the sources name; the sources give no tracks. Anomabu, Point Cestos, Swallow's position before 5 February 1722 and the offshore anchorages are approximate. The four hunting-ground regions are conjectural hulls around the named places. Captain Johnson's General History tells some episodes, such as the hanging of the Martinique governor and the flag with two skulls, that other sources do not support; this story leaves them out or marks them as unproven. Dates are those of the Wikipedia article; Old and New Style are not distinguished.""",
        legend=[{"swatch": "#111827", "label": "Pirate route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Waters hunted", "style": "fill"}],
        sources=[{"title": "Bartholomew Roberts - Wikipedia", "url": "https://en.wikipedia.org/wiki/Bartholomew_Roberts", "kind": "web"}],
        sides=[{"id": "pirates", "name": "Roberts' crew", "color": "#111827"},
               {"id": "navy", "name": "Royal Navy", "color": "#1d4ed8"}],
        units=[{"id": "pirates", "side": "pirates", "kind": "fleet", "label": "Roberts' ships"},
               {"id": "swallow", "side": "navy", "kind": "ship", "label": "HMS Swallow"}],
        features=features,
    )
