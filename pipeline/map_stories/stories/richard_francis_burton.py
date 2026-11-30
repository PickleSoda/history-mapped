"""Richard Francis Burton's journeys, 1853-1859 — map story builder (schema 3, exploration).
Sources: Wikipedia, Richard Francis Burton (sections on the Hajj, early explorations, the African Great Lakes, Burton and Speke), read through brief and research.
Anchors: city points from OSM/Wikidata P625 via places. Reconstructed: every route line (the sources give dates and stops, not tracks), the
Sagharrah stage, the coastal landing opposite Zanzibar and Speke's northward line to Lake Victoria.
Left out: the Crimean War episode (Beatson's Horse) and the later quarrel, which sit off the map of the journeys."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, march, sea_chain, site

ALEXANDRIA = (29.895, 31.199)
CAIRO = (31.236, 30.044)
SUEZ = (32.537, 29.975)
YANBU = (38.069, 24.089)
MEDINA = (39.611, 24.471)
MECCA = (39.826, 21.4225)
ARAFAT = (39.984, 21.355)
JEDDAH = (39.174, 21.550)
ADEN = (45.0285, 12.790)
ZEILA = (43.475, 11.353)
HARAR = (42.128, 9.312)
BERBERA = (45.013, 10.440)
ZANZIBAR = (39.207, -6.166)
COAST = (38.906, -6.442)       # mainland landing opposite Zanzibar (Bagamoyo area), conjectural
KAZEH = (32.810, -5.020)       # Tabora
UJIJI = (29.692, -4.908)
VICTORIA = (32.95, -2.55)      # southern shore of Lake Victoria, conjectural
TANGANYIKA = (29.9, -6.0)

# Legs (conjectural tracks)
H1 = [ALEXANDRIA, (30.6, 30.6), CAIRO]
H2 = [CAIRO, (32.0, 30.0), SUEZ]
H2S = [SUEZ, (33.0, 29.2), (34.3, 27.8), (36.2, 25.5), YANBU]
H3 = [YANBU, (38.8, 24.3), MEDINA]
H4 = [MEDINA, (40.0, 23.3), (40.0, 22.2), MECCA]
H5 = [MECCA, ARAFAT]
H6 = [ARAFAT, MECCA, JEDDAH]
H7 = [JEDDAH, (38.3, 22.6), (36.2, 25.5), (34.3, 27.8), (33.0, 29.2), SUEZ]
H8 = [SUEZ, (32.0, 30.0), CAIRO]
S1 = [ADEN, (44.0, 12.1), (43.7, 11.6), ZEILA]
S2 = [ZEILA, (43.1, 10.6), (42.6, 9.9), HARAR]
S3 = [HARAR, (43.4, 9.7), (44.3, 10.0), BERBERA]
G0 = [ZANZIBAR, (39.0, -6.3), COAST]
G1 = [COAST, (37.6, -6.3), (36.0, -6.0), (34.4, -5.6), KAZEH]
G2 = [KAZEH, (31.5, -5.0), (30.3, -4.9), UJIJI]
G3 = [UJIJI, (30.3, -4.9), (31.5, -5.0), KAZEH]
G4 = [KAZEH, (33.0, -4.0), VICTORIA]
G5 = [KAZEH, (34.4, -5.6), (36.0, -6.0), (37.6, -6.3), COAST, ZANZIBAR]
G6_VIA = [(39.15, -5.9), (39.3, -5.6), (40.0, -5.2), (41.5, -3.0), (43.5, -0.5), (46.5, 2.5), (49.5, 5.0), (51.0, 8.0),
          (52.0, 10.5), (52.0, 12.3), (49.0, 12.2), (46.5, 12.4)]
G6 = [ZANZIBAR, *G6_VIA, ADEN]

OTTOMAN = ("Ottoman Empire", "Q12560")
EIC = ("East India Company", "Q83164")
ZANZ = ("Sultanate of Zanzibar", "Q157904")
BURTON = ("Richard Francis Burton", "Q125057")
SPEKE = ("John Hanning Speke", "Q125084")


def build() -> dict:
    st = Story()

    st.step("cairo", "Disguised for the Hajj", "April–June 1853",
            """Captain Burton took leave from the Bombay Army with the approval of the Royal Geographical Society and the East India
            Company directors. After years among Muslims in India and Sindh he had prepared for the pilgrimage to Mecca and Medina, down to
            circumcision. He took the guise of a Persian mirza, then of a Sunni sheikh, doctor, magician and dervish, accompanied by an
            enslaved Indian boy named Nur. In April 1853 he travelled through Alexandria, and by May he was in Cairo, where he stayed through
            Ramadan in June and equipped himself with a Quran case whose compartments held a watch, compass, money and numbered slips of
            paper for notes.""",
            date=when(1853, 4, end=(1853, 6)), camera={"center": [30.8, 30.6], "zoom": 6.0},
            entities=[ent(*BURTON, role="the pilgrim"), ent(*OTTOMAN, role="ruled Egypt and the Hijaz", show=True),
                      ent("Cairo", "Q85", role="base for the preparations")])
    st.state("hajj", active=True, line=chain(H1))
    st.state("alexandria", active=True)
    st.state("cairo", active=True)
    st.put("hajj", start=list(ALEXANDRIA), at=list(CAIRO), move="march", via=[(30.6, 30.6)])
    conj(st)

    st.step("yanbu", "By sea to Yanbu", "June–July 1853",
            """From Cairo Burton went on with a group of nomads to Suez, then sailed down the Red Sea to Yanbu. There he joined a caravan
            to Medina, where he arrived on 27 July.""",
            date=when(1853, 6, end=(1853, 7)), camera={"center": [35.5, 27.3], "zoom": 5.0},
            entities=[ent(*BURTON, role="pilgrim"), ent(*OTTOMAN, show=True)])
    st.state("hajj", line=chain(H1, H2, sea_chain(H2S), H3))
    st.state("suez", active=True)
    st.state("yanbu", active=True)
    st.state("medina", active=True)
    st.put("hajj", at=list(MEDINA), move="march", via=[SUEZ, (34.3, 27.8), YANBU, (38.8, 24.3)])
    conj(st)

    st.step("mecca", "Medina to Mecca", "August–September 1853",
            """Burton left Medina with a caravan on 31 August and entered Mecca on 11 September. There he took part in the Tawaf, then
            travelled to Mount Arafat and joined the stoning of the Devil, taking notes on the Kaaba, the Black Stone and the Zamzam Well. The
            danger was real: he later wrote that nothing could save a European detected by the crowd. Bandits attacked his caravan, which was a
            common experience at the time. He was not the first non-Muslim European to make the Hajj, but his entry into Mecca is the most
            famous and the best documented of the period.""",
            date=when(1853, 8, end=(1853, 9)), camera={"center": [39.8, 23.0], "zoom": 6.0},
            entities=[ent(*BURTON, role="pilgrim"), ent("Mecca", "Q5806", role="destination of the Hajj"),
                      ent("Medina", "Q35484", role="stop on the road"), ent(*OTTOMAN, show=True)])
    st.state("hajj", line=chain(H1, H2, sea_chain(H2S), H3, H4, H5))
    st.state("mecca", active=True)
    st.state("arafat", active=True)
    st.put("hajj", at=list(ARAFAT), move="march", via=[(40.0, 23.3), (40.0, 22.2), MECCA])
    conj(st)

    st.step("jeddah", "Home through Jeddah", "1853–1854",
            """Leaving Mecca, Burton went to Jeddah and then back to Cairo. He returned to army duty in Bombay, and in India he wrote his
            Personal Narrative of a Pilgrimage to Al-Medinah and Meccah. The pilgrimage entitled him to be called Hajji and wear the green
            turban. In India the examiner Robert Lambert Playfair recommended failing him in the East India Company's Arabic examination,
            although the scholar George Percy Badger rated his Arabic highly.""",
            date=when(1853, 9, end=(1854, 4)), camera={"center": [36.0, 25.0], "zoom": 4.8},
            entities=[ent(*BURTON, role="Hajji"), ent(*EIC, role="employer", show=True)])
    st.state("hajj", line=chain(H1, H2, sea_chain(H2S), H3, H4, H5, H6, sea_chain(H7), H8))
    st.state("jeddah", active=True)
    st.put("hajj", at=list(CAIRO), move="sail", via=[JEDDAH, (38.3, 22.6), (36.2, 25.5), (34.3, 27.8), (33.0, 29.2), SUEZ,
                                                     (32.0, 30.0)])
    conj(st)

    st.step("aden", "Aden and Zeila", "May–November 1854",
            """In May 1854 Burton went to Aden to prepare an RGS-backed expedition to Somaliland that included John Hanning Speke. It ran
            from 29 October 1854 to 9 February 1855. Burton crossed the Gulf of Aden and spent much of the time at Zeila as guest of its
            governor Sharmarke Ali Saleh, in the guise of an Arab merchant, Hajji Mirza Abdullah, waiting for word that the road to Harar was
            safe.""",
            date=when(1854, 5, end=(1854, 11)), camera={"center": [44.2, 11.8], "zoom": 6.0},
            entities=[ent(*BURTON, role="leader"), ent(*SPEKE, role="companion"), ent("Aden", "Q131694", role="base"),
                      ent("Zeila", "Q157800", role="staging post"), ent(*EIC, show=True)])
    st.hide("hajj")
    st.state("hajj", active=False)
    st.state("somali", active=True, line=chain(S1))
    st.state("aden", active=True)
    st.state("zeila", active=True)
    st.put("somali", start=list(ADEN), at=list(ZEILA), move="sail", via=[(44.0, 12.1), (43.7, 11.6)])
    conj(st)

    st.step("harar", "Ten days in Harar", "December 1854–January 1855",
            """Having waited for a safe road, Burton met Gerard Adan at the village of Sagharrah on 29 December and openly declared himself a
            British officer carrying a letter for the Emir of Harar. On 3 January 1855 he entered Harar, where the Emir received him graciously,
            though he was in effect a prisoner. He stayed ten days. Burton wrote of a tradition that Harar would fall when the first white
            Christian entered; with his entry the tradition was broken.""",
            date=when(1854, 12, end=(1855, 1)), camera={"center": [43.0, 10.4], "zoom": 6.2},
            entities=[ent(*BURTON, role="the Emir's guest, in reality his prisoner"),
                      ent("Harar", "Q190184", role="walled city of the Emir")])
    st.state("somali", line=chain(S1, S2))
    st.state("harar", active=True)
    st.put("somali", at=list(HARAR), move="march", via=[(43.1, 10.6), (42.6, 9.9)])
    conj(st)

    st.step("berbera", "Attack at Berbera", "January–April 1855",
            """The return from Harar was short of supplies, and Burton wrote that he would have died of thirst had he not seen desert birds
            and realised that water was near. He reached Berbera on 31 January 1855. Then the Indian Navy schooner Mahi carried the party back
            to Berbera on 7 April for the Nile expedition. The camp was attacked by Somali warriors of the Isaaq clan, put at 200 by the
            British. Speke was wounded in eleven places, and Burton took a javelin through both cheeks. The British authorities viewed the failure
            harshly, and a two-year investigation largely cleared Burton of blame, though his career prospects were damaged.""",
            date=when(1855, 1, end=(1855, 4)), camera={"center": [44.0, 10.3], "zoom": 6.2},
            entities=[ent(*BURTON, role="wounded"), ent(*SPEKE, role="wounded in eleven places"),
                      ent("Berbera", "Q191718", role="camp attacked")])
    st.state("somali", line=chain(S1, S2, S3))
    st.state("berbera", active=True, state="contested")
    st.put("somali", at=list(BERBERA), move="march", via=[(43.4, 9.7), (44.3, 10.0)])
    conj(st)
    st.note((45.05, 10.33), "Attack on the camp, 1855", "clash")

    st.step("zanzibar", "The Great Journey begins", "June 1857",
            """After recovering from his wounds in London, Burton went to Constantinople during the Crimean War and then returned to
            England. In 1856 the RGS funded Burton and Speke to explore the unknown lake regions of Central Africa. They would follow a caravan route from Zanzibar to Ujiji set up in 1825 by
            an Arab ivory and slave merchant. They left Zanzibar on 5 June 1857, after staying with the British consul Atkins Hamerton. The caravan
            had Baluchi mercenaries under Ramji, 36 porters and eventually 132 people, led by Said bin Salim.""",
            date=when(1857, 6), camera={"center": [37.5, -6.0], "zoom": 5.8},
            entities=[ent(*BURTON, role="leader"), ent(*SPEKE, role="co-leader"),
                      ent("Zanzibar", "Q2222874", role="starting point"), ent(*ZANZ, role="coastal power", show=True)])
    st.hide("somali")
    st.state("somali", active=False)
    st.state("lakes", active=True, line=chain(G0))
    st.state("zanzibar", active=True)
    st.put("lakes", start=list(ZANZIBAR), at=list(COAST), move="sail", via=[(39.0, -6.3)])
    conj(st)

    st.step("kazeh", "Fever on the caravan road", "June–November 1857",
            """From the start malaria and other fevers struck both men, who were at times carried in hammocks. Pack animals died and
            porters deserted, taking supplies with them. By 7 November 1857 they had travelled over 600 miles on foot and by donkey and
            reached Kazeh, near present-day Tabora, where they rested and recuperated among Arab slave traders who had a settlement there.""",
            date=when(1857, 6, end=(1857, 11)), camera={"center": [35.8, -5.5], "zoom": 5.8},
            entities=[ent(*BURTON, role="leader"), ent(*SPEKE, role="co-leader"),
                      ent("Tabora", "Q643112", role="Kazeh, near present-day Tabora")])
    st.state("lakes", line=chain(G0, G1))
    st.state("kazeh", active=True)
    st.put("lakes", at=list(KAZEH), move="explore", via=[(37.6, -6.3), (36.0, -6.0), (34.4, -5.6)])
    conj(st)

    st.step("tanganyika", "Lake Tanganyika", "December 1857–February 1858",
            """They left Kazeh for Ujiji on 14 December. Speke wanted to turn north, sure that the Nile rose in a great lake, but Burton
            insisted on going west. The expedition reached Lake Tanganyika on 13 February 1858. Burton was awestruck, becoming the first European
            known to have seen it, though Speke, temporarily blinded, could not see the water. Much surveying equipment had been lost, ruined or
            stolen, so they could not survey the area as well as they wished.""",
            date=when(1857, 12, end=(1858, 2)), camera={"center": [31.3, -5.0], "zoom": 6.4},
            entities=[ent(*BURTON, role="first European known to see the lake"), ent(*SPEKE, role="temporarily blind"),
                      ent("Lake Tanganyika", "Q5511", role="goal"), ent("Ujiji", "Q526169", role="lakeside town")])
    st.state("lakes", line=chain(G0, G1, G2))
    st.state("ujiji", active=True)
    st.state("tanganyika", active=True)
    st.put("lakes", at=list(UJIJI), move="explore", via=[(31.5, -5.0), (30.3, -4.9)])
    conj(st)

    st.step("victoria", "Speke goes north", "May–August 1858",
            """In May 1858 the two men decided to explore a second lake they had heard of to the north-east on the way back to the coast.
            Burton, ill again, was too weak to make the trip and stayed at Kazeh, and Speke went on a 47-day side trip without him. In late
            July or early August 1858 he reached the southern shore of the great Lake Victoria, or Victoria Nyanza. Short of supplies and
            instruments, he could not survey it properly, but was privately convinced that it was the long-sought source of the Nile. Burton
            regarded the question as still unsettled.""",
            date=when(1858, 5, end=(1858, 8)), camera={"center": [32.0, -4.0], "zoom": 5.8},
            entities=[ent(*SPEKE, role="reached Lake Victoria"), ent(*BURTON, role="ill at Kazeh"),
                      ent("Tabora", "Q643112", role="Kazeh, near present-day Tabora")])
    st.put("lakes", start=list(UJIJI), at=list(KAZEH), move="march", via=[(30.3, -4.9), (31.5, -5.0)])
    st.state("speke", active=True, line=chain(G4))
    st.state("victoria", active=True)
    st.put("speke", start=list(KAZEH), at=list(VICTORIA), move="explore", via=[(33.0, -4.0)])
    conj(st)

    st.step("return", "Back to Zanzibar", "September 1858–March 1859",
            """After Speke's return from the north, the two men left Kazeh for the coast on 26 September 1858 with 152 porters. Again
            both suffered severe illnesses and had to be carried in a litter by the porters some of the way. From the coast they went by ship
            to Zanzibar, which they reached on 4 March 1859.""",
            date=when(1858, 9, end=(1859, 3)), camera={"center": [37.0, -5.8], "zoom": 5.4},
            entities=[ent(*BURTON, role="returned ill"), ent(*SPEKE, role="rejoined for the return"), ent(*ZANZ, show=True)])
    st.hide("speke")
    st.state("speke", active=False)
    st.state("lakes", line=chain(G0, G1, G2, G3, G5))
    st.put("lakes", start=list(KAZEH), at=list(ZANZIBAR), move="march", via=[(34.4, -5.6), (36.0, -6.0), (37.6, -6.3), COAST])
    conj(st)

    st.step("aden2", "Sailing for Aden", "March 1859",
            """They left Zanzibar for Aden on 22 March 1859. Speke at once boarded HMS Furious for London, where he gave lectures and
            claimed Lake Victoria as the Nile's source; Burton, refused a medical certificate to travel at Aden, reached London on 21 May.
            Burton now turned against the theory that the lake was the source of the Nile, and a prolonged public quarrel followed that
            damaged the reputations of both men. Burton described the journey in Lake Regions of Equatorial Africa (1860), and Speke gave his
            own account in 1863.""",
            date=when(1859, 3), camera={"center": [46.0, 4.0], "zoom": 3.6},
            entities=[ent(*BURTON, role="returned ill"), ent(*SPEKE, role="went home first"), ent("Aden", "Q131694", role="end of the journey")])
    st.state("home", active=True, line=sea_chain(G6))
    st.put("lakes", at=list(ADEN), move="sail", via=G6_VIA)
    conj(st)

    features = [
        city("alexandria", ALEXANDRIA, "Alexandria", name="Alexandria", qid=None, kind="port"),
        city("cairo", CAIRO, "Cairo", name="Cairo", qid="Q85", kind="city"),
        city("suez", SUEZ, "Suez", name="Suez", qid=None, kind="port"),
        city("yanbu", YANBU, "Yanbu", name="Yanbu", qid=None, kind="port"),
        city("medina", MEDINA, "Medina", name="Medina", qid="Q35484", kind="city"),
        city("mecca", MECCA, "Mecca", name="Mecca", qid="Q5806", kind="city"),
        site("arafat", ARAFAT, "Mount Arafat", "Mount Arafat", None),
        city("jeddah", JEDDAH, "Jeddah", name="Jeddah", qid=None, kind="port"),
        city("aden", ADEN, "Aden", name="Aden", qid="Q131694", kind="port"),
        city("zeila", ZEILA, "Zeila", name="Zeila", qid="Q157800", kind="port"),
        city("harar", HARAR, "Harar", name="Harar", qid="Q190184", kind="city"),
        city("berbera", BERBERA, "Berbera", name="Berbera", qid="Q191718", kind="port"),
        city("zanzibar", ZANZIBAR, "Zanzibar", name="Zanzibar", qid="Q2222874", kind="port"),
        city("kazeh", KAZEH, "Kazeh (Tabora)", name="Tabora", qid="Q643112", kind="city"),
        city("ujiji", UJIJI, "Ujiji", name="Ujiji", qid="Q526169", kind="city"),
        site("tanganyika", TANGANYIKA, "Lake Tanganyika", "Lake Tanganyika", "Q5511"),
        site("victoria", VICTORIA, "Lake Victoria", "Lake Victoria", "Q5505"),
        march("hajj", "Burton's Hajj, 1853", chain(H1, H2, sea_chain(H2S), H3, H4, H5, H6, sea_chain(H7), H8), route_kind="pilgrimage"),
        march("somali", "Somaliland, 1854–55", chain(S1, S2, S3), route_kind="campaign"),
        march("lakes", "Burton and Speke to the lakes, 1857–59", chain(G0, G1, G2, G3, G5), route_kind="campaign"),
        march("speke", "Speke to Lake Victoria, 1858", chain(G4), route_kind="campaign"),
        march("home", "Zanzibar to Aden, 1859", sea_chain(G6), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="richard-francis-burton", kind="exploration",
        entity={"name": "Richard Francis Burton", "wikidata": "Q125057"},
        title="Richard Francis Burton: Mecca, Harar and Lake Tanganyika, 1853–1859",
        date_label="1853–1859", year=1853,
        period={"start": {"year": 1853, "month": 4}, "end": {"year": 1859, "month": 3}},
        camera={"center": [38.0, 12.0], "zoom": 3.2},
        intro="""Between 1853 and 1859 the Bombay Army officer Richard Francis Burton made three journeys. In 1853 he reached Medina and
        Mecca disguised as a Muslim pilgrim. In 1855 he spent ten days in the walled city of Harar, in name the Emir's guest but in reality
        his prisoner. In 1857 and 1858 he and John Hanning Speke led an RGS expedition from Zanzibar inland to Lake Tanganyika, which Burton was
        the first European known to see. Speke, travelling north without him, found Lake Victoria. The story follows these three journeys and the
        quarrel over the Nile that came out of the last one.""",
        outcome="""The Hajj in disguise became one of Burton's best-known achievements and he was the first European known to have seen
        Lake Tanganyika, but Speke's claim that Lake Victoria was the source of the Nile was followed by a prolonged public quarrel that
        damaged the reputations of both men.""",
        uncertainty="""Every route is a reconstruction between dated stops, not a traced track, from the Red Sea crossings and the
        Zeila–Harar road to the caravan track through Kazeh, Speke's line to Lake Victoria and the sea lane round the Horn of Africa to
        Aden. The coastal landing opposite Zanzibar and Speke's lake-shore point are conjectural. The Crimean War episode and the
        stays in India are not shown. The day Speke first saw Lake Victoria is given both as 30 July 1858 and as 3 August 1858. Burton's stance on
        the lake shifted: from the coast he wrote to the Royal Geographical Society that there were grave reasons for believing it the
        source of the principal feeder of the White Nile, then turned against that theory once back in England. The origins
        of the quarrel between the two men are disputed: one account traces their later disputes to a misunderstanding during the attack at
        Berbera, when Burton thought Speke was retreating; some biographers blame Speke's friends, particularly Laurence Oliphant; Burton's
        sympathisers say Speke resented Burton's leadership; and Tim Jeal, who has seen Speke's papers, suggests it was more likely Burton
        who was jealous and resentful of Speke's success. Burton said Speke broke an agreement to give their first public speech together;
        most modern researchers doubt that such an agreement existed.""",
        legend=[{"swatch": "#b45309", "label": "Burton's routes (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Speke's side trip and sea lanes", "style": "line"}],
        sources=[{"title": "Richard Francis Burton — Wikipedia", "url": "https://en.wikipedia.org/wiki/Richard_Francis_Burton", "kind": "web"},
                 {"title": "John Hanning Speke — Wikipedia", "url": "https://en.wikipedia.org/wiki/John_Hanning_Speke", "kind": "web"},
                 {"title": "Lake Victoria — Wikipedia", "url": "https://en.wikipedia.org/wiki/Lake_Victoria", "kind": "web"}],
        sides=[{"id": "b", "name": "Burton's expeditions", "color": "#b45309",
                "polity": {"name": EIC[0], "wikidata": EIC[1]}}],
        units=[{"id": "hajj", "side": "b", "kind": "group", "label": "Burton as a pilgrim"},
               {"id": "somali", "side": "b", "kind": "expedition", "label": "Somaliland expedition"},
               {"id": "lakes", "side": "b", "kind": "expedition", "label": "Burton and Speke"},
               {"id": "speke", "side": "b", "kind": "group", "label": "Speke's northern journey"}],
        features=features,
    )
