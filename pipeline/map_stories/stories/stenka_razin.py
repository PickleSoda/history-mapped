"""Stenka Razin's raids and rebellion, 1667-1671 — map story builder (schema 3, campaign).
Sources: the Wikipedia article on Stenka Razin, read through `brief` and `research`.
Anchors: towns from their P625 or OSM points (Tsaritsyn, Astrakhan, Saratov, Samara, Simbirsk/Ulyanovsk, Chyorny Yar,
Derbent, Baku, Rasht, Oral/Yaitsk, Starocherkassk, Moscow). Reconstructed: every sea and river leg, Farahabad,
Miankaleh and the east-coast base, the island of Suina, Kagalnik, and the rebel-zone hulls."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

STAROCH = (40.037, 47.242)
TSARITSYN = (44.515, 48.708)
ASTRAKHAN = (48.035, 46.35)
CHERNY = (46.109, 48.060)
YAITSK = (51.372, 51.222)
DERBENT = (48.289, 42.058)
BAKU = (49.835, 40.367)
RASHT = (49.589, 37.276)
FARAH = (53.30, 36.80)      # conjectural: coast near Farahabad (Behshahr)
MIAN = (53.75, 36.87)       # Miankaleh peninsula (OSM reserve point)
EASTBASE = (53.9, 38.4)     # conjectural: east-coast base
SUINA = (52.9, 38.0)        # conjectural: Suina is not firmly located
SARATOV = (46.035, 51.530)
SAMARA = (50.101, 53.196)
SIMBIRSK = (48.403, 54.315)
KAGALNIK = (39.95, 47.12)   # conjectural
MOSCOW = (37.618, 55.751)
NIZHNY = (44.005, 56.326)
PENZA = (45.019, 53.195)
TAMBOV = (41.45, 52.73)

DON_VOLGA = [STAROCH, (42.0, 47.9), (43.5, 48.4), TSARITSYN]
VOLGA_DOWN = [TSARITSYN, (45.5, 47.5), CHERNY, (47.4, 46.9), ASTRAKHAN]
TO_YAITSK = [ASTRAKHAN, (48.4, 45.8), (50.6, 46.3), (51.7, 46.9), (51.3, 48.5), (51.0, 50.0), YAITSK]
YAIK_BACK = [YAITSK, (51.0, 50.0), (51.3, 48.5), (51.7, 46.9)]
CASP_S = [(51.7, 46.9), (50.3, 45.9), (49.3, 44.2), (48.9, 42.6), DERBENT]
CASP_S2 = [DERBENT, (49.2, 41.5), BAKU]
CASP_S3 = [BAKU, (50.2, 39.5), (50.1, 38.0), (49.6, 37.4), RASHT]
CASP_E = [RASHT, (50.4, 37.5), (52.0, 37.0), FARAH, MIAN]
CASP_N = [MIAN, EASTBASE, SUINA]
BACK_ASTR = [SUINA, (52.8, 40.0), (51.8, 43.0), (50.5, 45.5), (48.4, 45.8), ASTRAKHAN]
VOLGA_UP1 = [ASTRAKHAN, (47.4, 46.9), CHERNY, TSARITSYN, (45.4, 50.07), SARATOV]
VOLGA_UP2 = [SARATOV, (46.9, 52.3), SAMARA, (49.5, 53.9), SIMBIRSK]
FLIGHT = [SIMBIRSK, SAMARA, SARATOV, TSARITSYN, (42.0, 47.9), KAGALNIK]

TSARDOM = ("Tsardom of Russia", "Q186096")
SAFAVID = ("Safavid Empire", "Q18234383")
RAZIN = ("Stenka Razin", "Q193175")


def build() -> dict:
    st = Story()
    razin_ent = ent(*RAZIN, role="Cossack leader")

    st.step("leaves-don", "Leaving the Don", "Spring 1667", """In 1667 Stenka Razin gathered a band of Don Cossacks and
        left the Don for the Volga. The tsar's government paid the Cossacks to guard the southern frontier, but wars with Poland and Sweden had
        raised taxes and conscription, and runaway peasants and the poor were drifting south to join men like him. His goal was a base on the
        Yaik River from which to raid the Caspian. Moscow had heard of the plan, and the voivodes of Astrakhan warned the governor of Tsaritsyn
        to bar the way.""",
            date=when(1667, 4, end=(1667, 5)),
            camera={"center": [44.0, 48.0], "zoom": 5.2},
            entities=[ent(*TSARDOM, role="the government he defied", show=True), razin_ent])
    st.state("c-route", active=True, line=chain(DON_VOLGA))
    st.state("starocherkassk", active=True)
    st.put("razin", start=list(STAROCH), at=list(TSARITSYN), move="sail", via=DON_VOLGA[1:-1])
    conj(st)

    st.step("yaitsk", "Past Tsaritsyn to Yaitsk", "Summer 1667", """At Tsaritsyn the governor, Unkovsky, argued with Razin
        and was threatened with fire, then let the boats go by, either from fear or because his garrison sympathised. Razin took the legend of an
        invincible man from the episode. He went down the Volga, beat several detachments of musketeers, and in July took the fortress of
        Yaitsk by a trick: his men entered dressed as pilgrims going to the cathedral, then opened the gates to the rest.""",
            date=when(1667, 6, end=(1667, 7)),
            camera={"center": [48.5, 48.5], "zoom": 4.6},
            entities=[ent(*TSARDOM, show=True), razin_ent])
    st.state("c-route", line=chain(DON_VOLGA, VOLGA_DOWN, TO_YAITSK))
    st.state("tsaritsyn", active=True)
    st.state("astrakhan", active=True)
    st.state("yaitsk", active=True, state="captured", by="cossacks")
    st.put("razin", at=list(YAITSK), move="sail", via=VOLGA_DOWN[1:] + TO_YAITSK[1:-1])
    conj(st)

    st.step("south", "Yaitsk lost, the sea to Derbent", "Spring 1668", """In spring 1668 Razin took most of his men down the Yaik
        while a few held Yaitsk. Government forces beat that garrison and the base was gone. He sailed south along the Caspian shore, looking
        for plunder in Persia. The strong fortress port of Derbent in Dagestan held out against him, so his boats went on towards the
        Absheron peninsula. The tsar's own men were reluctant to fight him, and in Persian eyes he was simply a pirate from the north.""",
            date=when(1668, 3, end=(1668, 5)),
            camera={"center": [50.0, 44.0], "zoom": 5.0},
            entities=[ent(*SAFAVID, role="the shah's coast, raided", show=True), razin_ent])
    st.state("c-route", line=chain(DON_VOLGA, VOLGA_DOWN, TO_YAITSK, YAIK_BACK, CASP_S))
    st.state("yaitsk", state="held", by="tsar")
    st.state("derbent", active=True)
    st.put("razin", at=list(DERBENT), move="sail", via=YAIK_BACK[1:] + CASP_S[1:-1])
    conj(st)

    st.step("baku-rasht", "Baku, Rasht and the shah", "Summer 1668", """Razin's flotilla went on to the small port of Baku. At Rasht, on
        the south-west Caspian, Persians struck by surprise and killed roughly four hundred Cossacks. Razin is said to have gone to Isfahan to
        ask the shah for land in return for loyalty, but he left on his boats and raided again before a bargain could be struck. The sources
        give no date for each stop, so the order within the season is approximate.""",
            date=when(1668, 6, end=(1668, 9)),
            camera={"center": [50.0, 39.5], "zoom": 5.2},
            entities=[ent(*SAFAVID, role="raided, then asked for land", show=True), razin_ent])
    st.state("c-route", line=chain(DON_VOLGA, VOLGA_DOWN, TO_YAITSK, YAIK_BACK, CASP_S, CASP_S2, CASP_S3))
    st.state("baku", active=True)
    st.state("rasht", active=True)
    st.put("razin", at=list(RASHT), move="sail", via=CASP_S2[1:] + CASP_S3[1:-1])
    conj(st)
    st.note(RASHT, "About 400 Cossacks killed", "death")

    st.step("farahabad", "Farahabad and a hungry winter", "Autumn 1668 to winter", """Arriving at Farahabad on the southern shore, Razin passed
        himself off as a merchant for several days, then he and his men plundered the town for two days. The band spent the winter on the
        Miankaleh peninsula, where starvation and disease thinned it. The exact positions of Farahabad's landing and the winter camp are not
        fixed by the sources, so the points on the map are the modern places.""",
            date=when(1668, 10, end=(1669, 3)),
            camera={"center": [52.0, 37.8], "zoom": 5.6},
            entities=[ent(*SAFAVID, show=True), razin_ent])
    st.state("c-route", line=chain(DON_VOLGA, VOLGA_DOWN, TO_YAITSK, YAIK_BACK, CASP_S, CASP_S2, CASP_S3, CASP_E))
    st.state("farahabad", active=True, state="captured", by="cossacks")
    st.state("miankaleh", active=True)
    st.put("razin", at=list(MIAN), move="sail", via=CASP_E[1:-1])
    conj(st)

    st.step("suina", "East-coast base and the Persian fleet", "Spring-July 1669", """In spring 1669 Razin built a base on the eastern shore and began
        raiding Turkmen villages. He then settled on the island of Suina, and off it in July he destroyed a Persian fleet sent against him.
        Princes now treated with him as a power. The island's identity is uncertain, so the map shows only a reconstructed point in the
        south-east Caspian, not a located battle.""",
            date=when(1669, 4, end=(1669, 7)),
            camera={"center": [52.5, 38.0], "zoom": 5.6},
            entities=[ent(*SAFAVID, role="its fleet destroyed", show=True), razin_ent])
    st.state("c-route", line=chain(DON_VOLGA, VOLGA_DOWN, TO_YAITSK, YAIK_BACK, CASP_S, CASP_S2, CASP_S3, CASP_E, CASP_N))
    st.state("suina", active=True)
    st.put("razin", at=list(SUINA), move="sail", via=CASP_N[1:-1])
    conj(st)
    st.note(SUINA, "Persian fleet destroyed", "clash")

    st.step("pardon", "Home to Astrakhan, pardoned", "August 1669", """In August 1669 Razin came back to Astrakhan and took a fresh pardon
        from Tsar Alexei Mikhailovich. The common people were fascinated by his tales and his loot. The lawless border country of the lower
        Volga, half nomadic and used to plunder, was the natural soil for the uprising that followed. The pardon did not hold, and the
        next move came from Razin himself.""",
            date=when(1669, 8),
            camera={"center": [49.0, 44.5], "zoom": 4.8},
            entities=[ent(*TSARDOM, role="gave the pardon", show=True), ent("Alexei I of Russia", "Q7731", role="tsar"), razin_ent])
    st.state("c-route", line=chain(DON_VOLGA, VOLGA_DOWN, TO_YAITSK, YAIK_BACK, CASP_S, CASP_S2, CASP_S3, CASP_E, CASP_N, BACK_ASTR))
    st.put("razin", at=list(ASTRAKHAN), move="sail", via=BACK_ASTR[1:-1])
    conj(st)

    st.step("rebellion", "Open revolt on the Don and Volga", "Spring 1670", """In 1670, supposedly on his way to report at the Cossack
        headquarters on the Don, Razin rose openly against the government. He took Cherkassk and then Tsaritsyn. Now the rebellion was no
        longer a raid: he said he was against the traitor boyars and the officials, not the tsar, and the poor of the region came to him. He
        set off down the Volga with an army of almost seven thousand.""",
            date=when(1670, 4, end=(1670, 5)),
            camera={"center": [43.0, 48.0], "zoom": 5.4},
            entities=[ent(*TSARDOM, role="the government he rose against", show=True), razin_ent])
    st.hide("razin")
    st.put("army", start=list(STAROCH), at=list(TSARITSYN), move="march", via=DON_VOLGA[1:-1])
    st.state("starocherkassk", state="captured", by="cossacks")
    st.state("tsaritsyn", state="captured", by="cossacks")
    st.state("c-route2", active=True, line=chain(DON_VOLGA))
    conj(st)

    st.step("astrakhan", "Astrakhan falls", "June 1670", """At Chyorny Yar the garrison of musketeers rose against its officers and went over to
        Razin in June. On 24 June he reached Astrakhan, the rich gateway to the East, which was ringed by stone walls and heavy guns. He
        took it, killed those who resisted, including two Prozorovsky princes, and gave the bazaars to plunder. Razin had the city run as
        a Cossack republic, its people organised into thousands, hundreds and tens under an assembly that named him sovereign.""",
            date=when(1670, 6, end=(1670, 7)),
            camera={"center": [47.0, 47.5], "zoom": 5.8},
            entities=[ent(*TSARDOM, show=True), razin_ent])
    st.state("c-route2", line=chain(DON_VOLGA, VOLGA_DOWN))
    st.state("chernyyar", active=True, state="captured", by="cossacks")
    st.state("astrakhan", active=True, state="captured", by="cossacks")
    st.put("army", at=list(ASTRAKHAN), move="march", via=VOLGA_DOWN[1:-1])
    conj(st)

    st.step("upvolga", "Up the Volga: Saratov and Samara", "Late July-September 1670", """After about three weeks Razin left Astrakhan with two hundred
        barges of troops. His plan was a Cossack republic along the whole Volga and then a march on Moscow. Saratov and Samara fell to him
        as he went north, and his agents spread proclamations ahead of him. The size of the host and the timing of each stop are not
        precisely recorded, so the dates are given only for the season.""",
            date=when(1670, 7, end=(1670, 9)),
            camera={"center": [47.5, 51.5], "zoom": 5.0},
            entities=[ent(*TSARDOM, show=True), razin_ent])
    st.state("c-route2", line=chain(DON_VOLGA, VOLGA_DOWN, VOLGA_UP1, VOLGA_UP2))
    st.state("saratov", active=True, state="captured", by="cossacks")
    st.state("samara", active=True, state="captured", by="cossacks")
    st.put("army", at=list(SAMARA), move="march", via=VOLGA_UP1[1:] + [VOLGA_UP2[1]])
    st.state("zone", active=True, area=hull(ASTRAKHAN, SARATOV, SAMARA, TSARITSYN, km=60))
    conj(st)

    st.step("simbirsk", "Defeat at Simbirsk", "1-4 October 1670", """Simbirsk refused every assault. On the Sviyaga River, near the town, two
        hard fights on 1 and 4 October ended with Razin routed by Prince Yuri Baryatinsky's army. He fled down the Volga and left most of his
        followers to be cut down. His prestige was broken: Saratov and Samara would not open their gates to him, and the Don Cossacks, told
        that the Patriarch had cursed him, turned against him.""",
            date=when(1670, 10, end=(1670, 10)),
            camera={"center": [48.5, 53.5], "zoom": 6.0},
            entities=[ent(*TSARDOM, role="the army of Baryatinsky", show=True), razin_ent])
    st.state("simbirsk", active=True, state="held", by="tsar")
    st.state("saratov", state="held", by="tsar")
    st.state("samara", state="held", by="tsar")
    st.state("c-route2", line=chain(DON_VOLGA, VOLGA_DOWN, VOLGA_UP1, VOLGA_UP2))
    st.put("army", at=list(SIMBIRSK), move="march", via=[(49.5, 53.9)])
    st.put("tsarmy", start=[47.0, 54.0], at=[48.55, 54.25], move="march")
    st.note(SIMBIRSK, "Razin routed, 4 Oct", "clash")
    conj(st)

    st.step("spread", "The revolt spreads, then burns out", "Winter 1670-71", """The rising was not over. Razin's emissaries had stirred the
        districts that became the governorates of Nizhny Novgorod, Tambov and Penza, and agitation reached as far as Moscow. Eight battles
        were fought before the movement weakened, and it went on for months after his capture. The tsar's troops answered with great
        brutality, and displayed mutilated bodies in public. The shaded area is only a rough picture of where unrest was reported.""",
            date=when(1670, 11, end=(1671, 5)),
            camera={"center": [44.0, 53.5], "zoom": 4.6},
            entities=[ent(*TSARDOM, role="sent troops against the rebels", show=True)])
    st.hide("army")
    st.hide("tsarmy")
    st.state("zone", area=hull(NIZHNY, TAMBOV, PENZA, SARATOV, SAMARA, km=70))
    st.state("nizhny", active=True)
    st.state("penza", active=True)

    st.step("end", "Kagalnik and Red Square", "April-June 1671", """In 1671 Stepan and his brother Frol were seized at the fortress of
        Kagalnik by Cossack elders, who handed them to the tsar's officials. They were taken to Moscow, and on 16 June 1671 Razin was
        quartered on a scaffold on Red Square, after bowing to the church and the Kremlin and saying 'Forgive me.' His brother was
        executed five years later. The repression of the countryside, by contrast, was longer and bloodier than anything the rebels had done.""",
            date=when(1671, 4, end=(1671, 6)),
            camera={"center": [39.5, 51.5], "zoom": 4.8},
            entities=[ent(*TSARDOM, role="executed him", show=True), ent("Alexei I of Russia", "Q7731", role="tsar"), razin_ent])
    st.put("razin", start=list(SIMBIRSK), at=list(KAGALNIK), move="sail", via=FLIGHT[1:-1])
    st.state("kagalnik", active=True, state="captured", by="tsar")
    st.state("moscow", active=True)
    st.state("c-route3", active=True, line=chain([KAGALNIK, (39.0, 50.0), (38.0, 52.5), MOSCOW]))
    st.put("razin", at=list(MOSCOW), move="march", via=[(39.0, 50.0), (38.0, 52.5)])
    conj(st)

    features = [
        city("starocherkassk", STAROCH, "Starocherkassk (Cherkassk)", name="Starocherkasskaya", qid="Q2373220"),
        city("tsaritsyn", TSARITSYN, "Tsaritsyn", name="Tsaritsyn", qid="Q914"),
        city("astrakhan", ASTRAKHAN, "Astrakhan", name="Astrakhan", qid="Q3927", kind="port"),
        city("yaitsk", YAITSK, "Yaitsk", name="Oral", qid="Q487439"),
        city("derbent", DERBENT, "Derbent", name="Derbent", qid="Q131416", kind="port"),
        city("baku", BAKU, "Baku", name="Baku", qid="Q9248", kind="port"),
        city("rasht", RASHT, "Rasht", name="Rasht", qid="Q178373"),
        site("farahabad", FARAH, "Farahabad (approx.)", "Farahabad", None),
        site("miankaleh", MIAN, "Miankaleh peninsula", "Miankaleh", None),
        site("suina", SUINA, "Suina (uncertain)", "Suina", None),
        site("chernyyar", CHERNY, "Chyorny Yar", "Chyorny Yar", None),
        city("saratov", SARATOV, "Saratov", name="Saratov", qid=None),
        city("samara", SAMARA, "Samara", name="Samara", qid=None),
        city("simbirsk", SIMBIRSK, "Simbirsk", name="Simbirsk", qid=None),
        city("nizhny", NIZHNY, "Nizhny Novgorod", name="Nizhny Novgorod", qid=None),
        city("penza", PENZA, "Penza", name="Penza", qid=None),
        site("kagalnik", KAGALNIK, "Kagalnik (approx.)", "Kagalnik", None),
        city("moscow", MOSCOW, "Moscow", name="Moscow", qid="Q649"),
        march("c-route", "Razin's Caspian raids, 1667-69", sea_chain(DON_VOLGA + VOLGA_DOWN + TO_YAITSK), route_kind="campaign"),
        march("c-route2", "Rebel march up the Volga, 1670", chain(DON_VOLGA, VOLGA_DOWN), route_kind="campaign"),
        march("c-route3", "To Moscow in chains, 1671", chain([KAGALNIK, (39.0, 50.0), (38.0, 52.5), MOSCOW]), route_kind="campaign"),
        region("zone", "affected", "Rebel zone, 1670-71", hull(ASTRAKHAN, SARATOV, TSARITSYN, km=60), side="cossacks"),
    ]
    return st.doc(
        schema=3, slug="stenka-razin", kind="campaign",
        entity={"name": "Stenka Razin", "wikidata": "Q193175"},
        title="Stenka Razin: Caspian raids and the Volga rebellion, 1667-1671",
        date_label="1667-1671", year=1667,
        period={"start": {"year": 1667, "month": 4}, "end": {"year": 1671, "month": 6}},
        camera={"center": [46.0, 47.0], "zoom": 4.2},
        intro="""Stenka Razin was a Don Cossack who turned from river piracy into the leader of the largest popular rising of seventeenth-century
        Russia. From 1667 he took a Cossack band down the Volga into the Caspian, held Yaitsk for a season, and for two years plundered the
        Persian coast from Derbent to Farahabad. After a pardon at Astrakhan he rose openly in 1670, seized Tsaritsyn and Astrakhan and took
        his army up the Volga until the walls of Simbirsk broke it. Serfdom, heavy wartime taxes and a centralising tsar fed his following;
        the story follows his routes and the places the sources name.""",
        outcome="""Razin was betrayed by Cossack elders at Kagalnik and executed in Moscow on 16 June 1671. The revolt was crushed with great brutality,
        the Cossacks lost autonomy, and the tsar drew closer to the nobility.""",
        uncertainty="""The sea and river routes, the exact landings at Farahabad and Miankaleh, the east-coast base and the island of Suina, the
        site of Kagalnik, and the rebel-zone shading are reconstructions (conjectural). The sources give approximate seasons, not days, for
        the Persian expedition; the Wikipedia account of Razin's early life and the number of men (almost 7,000) are the only figures used.
        Accounts differ on how far Razin's aims were political or plunder.""",
        legend=[{"swatch": "#b91c1c", "label": "Razin's route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Area of revolt (approximate)", "style": "fill"}],
        sources=[{"title": "Stenka Razin — Wikipedia", "url": "https://en.wikipedia.org/wiki/Stenka_Razin", "kind": "web"}],
        sides=[{"id": "cossacks", "name": "Razin's Cossacks", "color": "#b91c1c"},
               {"id": "tsar", "name": "Tsardom of Russia", "color": "#1d4ed8",
                "polity": {"name": TSARDOM[0], "wikidata": TSARDOM[1]}}],
        units=[{"id": "razin", "side": "cossacks", "kind": "fleet", "label": "Razin's flotilla"},
               {"id": "army", "side": "cossacks", "kind": "army", "label": "Rebel army"},
               {"id": "tsarmy", "side": "tsar", "kind": "army", "label": "Baryatinsky's army"}],
        features=features,
    )
