"""Revolutions of 1848-1849 (the Springtime of Peoples) — map story builder (schema 3, diffusion).

Anchors: city coordinates from `places` (OSM) or the city's usual centre; Custoza and
Novara from the battles' own Wikidata P625; Világos (Șiria) from `places`. Dates, causes
and outcomes from the Wikipedia article "Revolutions of 1848" (Chronology; Italian
states, France, German states, Habsburg monarchy, Hungary, Czech lands) and the lead
sections of the Roman Republic, Surrender at Világos and Republic of San Marco pages,
all read through the cached `research` command. The shaded regions are schematic hulls
around the cities named as outbreaks or as put down, never real extents, so they are
`conjectural`; so are the news routes, and the army routes other than the endpoints.
"""

from pipeline.map_stories.geo import hull_region, merge_rings
from pipeline.map_stories.layout import Story, ent, route, when

PLACES = {
    "palermo": ((13.3613, 38.1157), "sicily", "Palermo"),
    "paris": ((2.3522, 48.8566), "france", "Paris"),
    "karlsruhe": ((8.4037, 49.0069), "centre", "Baden (Karlsruhe)"),
    "munich": ((11.5755, 48.1374), "centre", "Munich"),
    "vienna": ((16.3738, 48.2082), "centre", "Vienna"),
    "budapest": ((19.0402, 47.4979), "centre", "Pest and Buda"),
    "berlin": ((13.4050, 52.5200), "centre", "Berlin"),
    "milan": ((9.1900, 45.4642), "italy", "Milan"),
    "venice": ((12.3346, 45.4372), "italy", "Venice"),
    "frankfurt": ((8.6821, 50.1109), "centre", "Frankfurt"),
    "prague": ((14.4208, 50.0880), "centre", "Prague"),
    "rome": ((12.4964, 41.9028), "italy", "Rome"),
    "komarom": ((18.1218, 47.7417), "centre", "Komárom"),
}
P = {k: v[0] for k, v in PLACES.items()}
CUSTOZA = [10.7959, 45.3789]
NOVARA = [8.7162, 45.4313]
VILAGOS = [21.6386, 46.2673]
ZAGREB = [15.9819, 45.8150]
VERONA = [10.9916, 45.4384]
KREMSIER = [17.3930, 49.2984]
TOWN_QID = {
    "palermo": ("Palermo", "Q2656"), "paris": ("Paris", "Q90"), "vienna": ("Vienna", "Q1741"), "budapest": ("Budapest", "Q1781"),
    "berlin": ("Berlin", "Q64"), "milan": ("Milan", "Q490"), "venice": ("Venice", "Q641"), "frankfurt": ("Frankfurt", "Q1794"),
    "prague": ("Prague", "Q1085"), "rome": ("Rome", "Q220"),
}

#: First-reach step of each place (cumulative hull) and the step where it is put down.
REACHED = [["palermo"], ["paris"], ["karlsruhe", "munich"], ["vienna"], ["budapest"], ["berlin"], ["milan", "venice"], ["frankfurt"],
           ["prague"], [], [], [], [], ["rome"], [], [], []]
SUPPRESSED = [[], [], [], [], [], [], [], [], ["prague"], ["paris"], ["milan"], ["vienna"], ["berlin"], [], ["karlsruhe", "palermo"],
              ["rome", "venice"], ["budapest", "komarom"]]
INTENSITY = [0.3, 0.45, 0.55, 0.65, 0.7, 0.8, 0.9, 0.9, 0.85, 0.8, 0.7, 0.65, 0.55, 0.6, 0.6, 0.45, 0.3]


def _hulls(places: list[str], buffer_km: float) -> list:
    clusters: dict[str, list] = {}
    for p in places:
        clusters.setdefault(PLACES[p][1], []).append(P[p])
    return merge_rings(*[hull_region(pts, buffer_km if len(pts) > 1 else buffer_km * 0.8, max_points=20) for pts in clusters.values()])


def build() -> dict:
    st = Story()
    seen: list[str] = []
    put_down: list[str] = []

    def conj() -> None:
        st.s["moves"][-1]["conjectural"] = True

    def spread(i: int) -> None:
        for p in REACHED[i]:
            st.state(f"o-{p}", active=True, state="infected")
        for p in SUPPRESSED[i]:
            st.state(f"o-{p}", state="destroyed")
        seen.extend(REACHED[i])
        put_down.extend(SUPPRESSED[i])
        st.state("reached", active=True, area=_hulls(seen, 130), intensity=INTENSITY[i])
        if REACHED[i]:
            st.state("rising", active=True, area=_hulls(REACHED[i], 90), intensity=min(1.0, INTENSITY[i] + 0.1))
        else:
            st.state("rising", active=False)
        if put_down:
            st.state("crushed", active=True, area=_hulls(put_down, 70), intensity=0.8)

    # 1 ── January 1848
    st.step("palermo", "Palermo rises", "12 January 1848", """
        The first revolution of 1848 broke out in Palermo, on 12 January, against Bourbon rule in the Kingdom of
        the Two Sicilies. Earlier revolts in Sicily had been put down, but this one produced an independent
        state with an unusually advanced liberal constitution and a plan for a confederation of Italian states.
        It would last about sixteen months before the Bourbons were restored. It came a month before the
        February days in France, though contemporaries found the Paris revolution far more significant.""",
        date=when(1848, 1, 12, end=(1848, 2, 20)), camera={"center": [13.4, 38.1], "zoom": 5.4},
        entities=[ent("Revolutions of 1848", "Q3588", role="the wave begins"), ent("Palermo", "Q2656", role="January rising"),
                  ent("Sicilian revolution of 1848", "Q2708273", role="the first revolution"), ent("Kingdom of the Two Sicilies", "Q180393", role="Bourbon kingdom", show=True)])
    spread(0)

    # 2 ── Paris
    st.step("paris", "Paris overthrows the king", "22–24 February 1848", """
        Protests in Paris began on 22 February, after the government banned the banquets that had been used to
        campaign for a wider franchise. They became a revolution when soldiers killed 65 demonstrators on the
        23rd. On the 24th King Louis Philippe abdicated and fled, and a provisional government of moderate
        republicans and socialists proclaimed the Second Republic. It granted universal manhood suffrage and
        set up national workshops for the unemployed. Contemporaries judged Paris the signal for all Europe.""",
        date=when(1848, 2, 22, end=(1848, 2, 24)), camera={"center": [4.0, 47.0], "zoom": 4.6},
        entities=[ent("French Revolution of 1848", "Q622774", role="22–24 February"), ent("Louis Philippe I", "Q7771", role="abdicated"),
                  ent("French Second Republic", "Q58326", role="proclaimed", show=True), ent("Paris", "Q90", role="revolution")])
    spread(1)

    # 3 ── South-west Germany
    st.step("south-germany", "News crosses the Rhine", "27 February – mid-March 1848", """
        The news from Paris spread through the continent within about a week. Demonstrations began in Baden on
        27 February, and the small and middle-sized German states followed, each presenting the same list of
        March demands, with a German national parliament at its head. Munich rose in the first half of March.
        In Vienna the news came, one account says, like a thunderbolt, and Tsar Nicholas I ordered a partial
        mobilisation against the republic in France.""",
        date=when(1848, 2, 27, end=(1848, 3, 12)), camera={"center": [10.0, 49.5], "zoom": 4.8},
        entities=[ent("Russian Empire", "Q34266", role="Nicholas I mobilised")])
    st.state("news-paris-east", active=True, line=route(P["paris"], P["karlsruhe"], P["munich"], P["vienna"]))
    spread(2)

    # 4 ── Vienna
    st.step("vienna", "Metternich falls", "13–15 March 1848", """
        Fighting in Vienna from 13 to 15 March forced out the chancellor Klemens von Metternich, who had run
        Austrian policy for decades. On hearing the news from Paris he is said to have exclaimed that it was
        all over. Emperor Ferdinand I promised an imperial constitution; on 25 April the Pillersdorf constitution
        was issued for the whole monarchy except Hungary, and it set up a Reichstag. The court that governed
        many peoples had lost its minister in three days.""",
        date=when(1848, 3, 13, end=(1848, 3, 15)), camera={"center": [16.0, 48.5], "zoom": 5.2},
        entities=[ent("Klemens von Metternich", "Q45662", role="forced to resign"), ent("Austrian Empire", "Q131964", show=True, role="Habsburg monarchy"),
                  ent("Vienna", "Q1741", role="March days")])
    spread(3)

    # 5 ── Pest and Buda
    st.step("budapest", "Pest and Buda: the Twelve Points", "15–18 March 1848", """
        On 15 March mass demonstrations in Pest and Buda, with the poet Sándor Petőfi reading the Twelve
        Points aloud, made the imperial governor accept demands for a free press, a Hungarian ministry
        responsible to an elected parliament, a national guard, civil equality and union with Transylvania. On
        18 March Ferdinand agreed. The April laws then made Hungary a constitutional monarchy under the same
        crown, with equality before the law and an end to the old restrictions on land.""",
        date=when(1848, 3, 15, end=(1848, 3, 18)), camera={"center": [18.5, 47.5], "zoom": 5.4},
        entities=[ent("Hungarian Revolution of 1848", "Q473716", role="begins 15 March"), ent("Lajos Kossuth", "Q157040", role="leader of the Diet"),
                  ent("Kingdom of Hungary", "Q171150", show=True, role="autonomy within the monarchy"), ent("Budapest", "Q1781", role="Pest and Buda")])
    st.state("news-vienna-pest", active=True, line=route(P["vienna"], (17.5, 47.9), P["budapest"]))
    spread(4)

    # 6 ── Berlin
    st.step("berlin", "Barricades in Berlin", "18–19 March 1848", """
        On 18 March a short but deadly spell of barricade fighting broke out in Berlin. King Frederick William
        IV ordered the army out of the city, appointed a liberal ministry and committed Prussia to the cause of
        German unification. With Vienna and Berlin both yielding, the two German great powers had given way
        within a week, and governments across the German states granted press freedom and promised a parliament.
        The king's liberalism proved to be a matter of tactics.""",
        date=when(1848, 3, 18, end=(1848, 3, 19)), camera={"center": [12.0, 51.0], "zoom": 4.6},
        entities=[ent("Frederick William IV", "Q57180", role="withdrew his troops"), ent("Kingdom of Prussia", "Q27306", show=True, role="liberal ministry"),
                  ent("Berlin", "Q64", role="March fighting")])
    st.state("news-frankfurt-berlin", active=True, line=route(P["frankfurt"], (9.5, 51.3), P["berlin"]))
    spread(5)

    # 7 ── Milan and Venice
    st.step("milan-venice", "Milan's Five Days and Venice", "18–22 March 1848", """
        When the Vienna news reached Austrian northern Italy a few days later, the people of Milan fought the
        garrison in the Five Days, 18 to 22 March, and revolutionary governments were declared in Milan and in
        Venice, where the Republic of San Marco was founded on 22 March. The Kingdom of Piedmont–Sardinia then
        declared war on Austria, opening the First Italian War of Independence. In Modena the duke left his
        city on 21 March rather than fight Bolognese volunteers.""",
        date=when(1848, 3, 18, end=(1848, 3, 22)), camera={"center": [11.0, 45.2], "zoom": 5.4},
        entities=[ent("Five Days of Milan", "Q623164", role="18–22 March"), ent("Republic of San Marco", "Q2037576", role="declared in Venice", show=True),
                  ent("Kingdom of Sardinia", "Q165154", role="declares war on Austria", show=True), ent("Milan", "Q490", role="Five Days"), ent("Venice", "Q641", role="republic")])
    st.state("news-vienna-italy", active=True, line=route(P["vienna"], (13.58, 46.5), P["venice"], P["milan"]))
    spread(6)

    # 8 ── Spring
    st.step("frankfurt", "Elections and the Frankfurt Assembly", "April–May 1848", """
        Spring brought elections under wide franchises: the French Constituent Assembly (23 April), the Austrian
        Reichstag, the Hungarian Diet and, for the first time, a parliament for all Germany. The Frankfurt
        National Assembly met on 18 May and named Archduke John of Austria as head of a provisional central power
        that had no army or revenue of its own. The republican Hecker uprising in Baden in April, put down by
        state troops, showed from the first how far liberals and radicals were apart.""",
        date=when(1848, 4, 1, end=(1848, 5, 31)), camera={"center": [10.0, 49.5], "zoom": 5.0},
        entities=[ent("Frankfurt Parliament", "Q157638", role="met 18 May"), ent("Frankfurt", "Q1794", role="seat of the Assembly")])
    spread(7)

    # 9 ── Prague
    st.step("prague", "Prague bombarded", "12–17 June 1848", """
        Czech liberals had drawn up their demands at the St. Wenceslas Spa in March, and Austroslavism,
        promoted by František Palacký, sought greater autonomy within the monarchy rather than union with a
        Germany that included Bohemia. The June uprising in Prague was provoked by Prince Windisch-Grätz, the
        commander, and put down with artillery fire on the city, despite the liberal ministry's efforts at
        conciliation. It was the first victory of the Habsburg army over the revolution.""",
        date=when(1848, 6, 12, end=(1848, 6, 17)), camera={"center": [15.0, 49.5], "zoom": 5.4},
        entities=[ent("Whitsuntide events in Prague", "Q686474", role="12–17 June"), ent("Prague", "Q1085", role="bombarded")])
    spread(8)

    # 10 ── June Days
    st.step("june-days", "The June Days in Paris", "22–26 June 1848", """
        After conservatives won the April elections and a radical attempt on the Assembly failed on 15 May, the
        French government moved against the left and, on 21 June, closed the national workshops. Workers rose in
        the June Days. The Assembly gave General Cavaignac dictatorial powers, and he suppressed the insurrection
        with great bloodshed, afterwards turning on the wider left. Moderate republicans had crushed the workers
        who put them in power, and conservatives began to look for order.""",
        date=when(1848, 6, 22, end=(1848, 6, 26)), camera={"center": [3.0, 48.0], "zoom": 5.0},
        entities=[ent("June Days Uprising", "Q671542", role="22–26 June"), ent("French Second Republic", "Q58326", show=True, role="Cavaignac's dictatorship")])
    spread(9)

    # 11 ── Custoza
    st.step("custoza", "Radetzky wins at Custoza", "22–27 July 1848", """
        In northern Italy the Austrian army under Field Marshal Radetzky, defeated the Piedmontese army at Custoza, near Verona, in late July. Austria regained
        near-total control of its Italian provinces, and Milan fell back under Habsburg rule. Venice, however,
        stayed independent. The victory was a model for the Habsburg court: an army still loyal to the dynasty
        could undo what mobs and parliaments had won.""",
        date=when(1848, 7, 22, end=(1848, 7, 27)), camera={"center": [10.5, 45.3], "zoom": 6.0},
        entities=[ent("Battle of Custoza 1848", "Q48202", role="Austrian victory"), ent("Joseph Radetzky", "Q153500", role="Austrian commander"),
                  ent("Kingdom of Sardinia", "Q165154", show=True, role="beaten")])
    st.put("radetzky", at=VERONA, mlabel="Radetzky's army")
    st.put("radetzky", move="attack", at=CUSTOZA, conjectural=True)
    spread(10)

    # 12 ── Sept-Oct
    st.step("vienna-october", "Jelačić invades; Vienna taken", "September–October 1848", """
        Conservatives at the Habsburg court sent Josip Jelačić, Ban of Croatia, into Hungary, and the war of
        independence began on 11 September. In October the radicals of Vienna rose again and held the city for
        three weeks, until Jelačić and Windisch-Grätz crushed them on 31 October. The Reichstag moved to
        Kroměříž in Moravia. Robert Blum, a deputy of the Frankfurt Assembly who had taken part in the fighting,
        was executed in Vienna, which shook that Assembly's claim to speak for all Germany.""",
        date=when(1848, 9, 11, end=(1848, 10, 31)), camera={"center": [17.0, 47.8], "zoom": 5.4},
        entities=[ent("Vienna Uprising", "Q19021", role="crushed 31 October"), ent("Josip Jelačić", "Q154418", role="Ban of Croatia"),
                  ent("Robert Blum", "Q214977", role="executed in Vienna"), ent("Kingdom of Hungary", "Q171150", show=True, role="invaded")])
    st.hide("radetzky")
    st.put("jelacic", at=ZAGREB, mlabel="Jelačić's army")
    st.put("jelacic", move="march", via=[[16.8, 46.9], [18.3, 47.4], [17.2, 47.8]], at=list(P["vienna"]), mlabel="to Vienna")
    conj()
    spread(11)

    # 13 ── Dec
    st.step("december", "Counter-revolution wins", "November–December 1848", """
        By the end of 1848 the springtime of peoples was effectively over. In Prussia Frederick William IV, backed
        by the army, dismissed his liberal ministers and imposed a conservative constitution. In Austria
        Ferdinand I was made to abdicate in favour of his nephew Franz Joseph, who owed nothing to the spring's
        promises. In France, Louis Napoleon Bonaparte was elected president with conservative backing. The big
        capitals were quiet where they had begun, but provincial radicals were organising.""",
        date=when(1848, 11, 1, end=(1848, 12, 31)), camera={"center": [10.0, 49.5], "zoom": 3.9},
        entities=[ent("Kingdom of Prussia", "Q27306", show=True, role="king's coup"), ent("Austrian Empire", "Q131964", show=True, role="Franz Joseph"),
                  ent("French Second Republic", "Q58326", show=True, role="Bonaparte elected")])
    st.hide("jelacic")
    spread(12)

    # 14 ── Feb-Mar 1849
    st.step("rome-novara", "Rome's republic; Piedmont beaten again", "February–March 1849", """
        The revolutions revived where they had been weakest. On 9 February 1849, after Pope Pius IX left for
        Gaeta, a Roman Republic was declared, led by a triumvirate of Armellini, Mazzini and Saffi, with a
        constitution that abolished the death penalty and guaranteed religious freedom. Piedmont–Sardinia then
        resumed the war, but on 23 March the Austrians decisively beat it at Novara, and King Charles Albert
        abdicated. On 7 March Austria had dissolved the Reichstag and issued the March Constitution.""",
        date=when(1849, 2, 9, end=(1849, 3, 23)), camera={"center": [11.0, 44.0], "zoom": 4.9},
        entities=[ent("Roman Republic (1849)", "Q1072140", role="declared 9 February", show=True), ent("Battle of Novara 1849", "Q837787", role="Austrian victory"),
                  ent("Papal States", "Q170174", role="Pius IX in exile"), ent("Rome", "Q220", role="Republic")])
    st.put("radetzky", at=VERONA)
    st.put("radetzky", move="march", at=NOVARA, via=[(9.9, 45.4)], mlabel="Radetzky's army")
    conj()
    spread(13)

    # 15 ── Hungary & Germany in 1849
    st.step("second-wave", "Independence in Hungary; the crown refused", "March–July 1849", """
        The March Constitution ended Hungary's autonomy, so Hungary declared full independence and dethroned
        Franz Joseph as its king. In the spring it recovered almost all its territory. In March the Frankfurt
        Assembly offered the imperial crown to Frederick William IV, who refused it. Risings to enforce the
        Frankfurt Constitution followed from May to July and were beaten by regular armies; Baden, where many
        soldiers joined the rebels, held out longest and capitulated on 23 July.""",
        date=when(1849, 3, 24, end=(1849, 7, 23)), camera={"center": [13.0, 48.5], "zoom": 4.2},
        entities=[ent("Frankfurt Parliament", "Q157638", role="offers the crown"), ent("Frederick William IV", "Q57180", role="refuses it"),
                  ent("Kingdom of Hungary", "Q171150", show=True, role="declares independence")])
    st.hide("radetzky")
    spread(14)

    # 16 ── Rome and Venice
    st.step("rome-venice", "Rome and Venice fall", "July–August 1849", """
        By the summer only Rome, Venice and Hungary still stood. French troops intervened against the Roman
        Republic, which was defeated in July.
        Venice, isolated for more than a year, was besieged and surrendered in August; the Republic of San Marco
        is recorded as ending in July or August, depending on whether one counts the capitulation or the final
        entry of the Austrians, on 28 August.""",
        date=when(1849, 7, 1, end=(1849, 8, 28)), camera={"center": [12.3, 43.8], "zoom": 5.0},
        entities=[ent("Roman Republic (1849)", "Q1072140", role="falls to France", show=True),
                  ent("Republic of San Marco", "Q2037576", role="surrendered", show=True)])
    st.put("french", at=[5.93, 43.12], mlabel="French expedition")
    st.put("french", move="sail", via=[[8.5, 42.3], [11.79, 42.09]], at=list(P["rome"]), mlabel="Toulon to Rome")
    conj()
    spread(15)

    # 17 ── Világos
    st.step("vilagos", "Russia enters; Világos", "June–October 1849", """
        The Habsburgs asked Russia for help against anarchy, and Tsar Nicholas I sent his troops into Hungary,
        about 200,000 by one count, together with 175,000 Austrians against some 170,000 Hungarians who were
        short of equipment and tired. Numerous defeats followed from late June to August. On 13 August
        General Görgei surrendered the Hungarian army to a Russian general at Világos, and Haynau then took
        over to crush the country by martial law. The fortress of Komárom held out until 2–5 October.""",
        date=when(1849, 7, 1, end=(1849, 10, 5)), camera={"center": [20.0, 47.5], "zoom": 5.4},
        entities=[ent("Surrender at Világos", "Q1414361", role="13 August 1849"), ent("Artúr Görgei", "Q716001", role="surrendered the army"),
                  ent("Russian Empire", "Q34266", show=True, role="intervened"), ent("Kingdom of Hungary", "Q171150", show=True, role="defeated")])
    st.hide("french")
    st.put("russians", at=[21.7, 49.4], mlabel="Russian army")
    st.put("russians", move="march", via=[(20.6, 48.4), (20.0, 47.6)], at=[21.95, 46.4])
    conj()
    st.put("hungarians", at=[20.1, 47.3], mlabel="Hungarian army")
    st.put("hungarians", move="retreat", via=[(20.8, 46.9)], at=[21.45, 46.2])
    conj()
    spread(16)

    features = [
        {"id": "reached", "kind": "region", "region_kind": "spread", "label": "Revolution had broken out", "area": _hulls(REACHED[0], 130),
         "active": False, "conjectural": True},
        {"id": "rising", "kind": "region", "region_kind": "affected", "label": "Newly risen", "area": _hulls(REACHED[0], 90),
         "active": False, "conjectural": True},
        {"id": "crushed", "kind": "region", "region_kind": "front", "label": "Put down by force", "area": _hulls(["prague"], 70),
         "active": False, "conjectural": True},
        {"id": "news-paris-east", "kind": "route", "route_kind": "road", "label": "News from Paris", "line": route(P["paris"], P["karlsruhe"], P["munich"], P["vienna"]),
         "active": False, "conjectural": True},
        {"id": "news-vienna-pest", "kind": "route", "route_kind": "road", "label": "News to Pest", "line": route(P["vienna"], (17.5, 47.9), P["budapest"]),
         "active": False, "conjectural": True},
        {"id": "news-frankfurt-berlin", "kind": "route", "route_kind": "road", "label": "News to Berlin", "line": route(P["frankfurt"], (9.5, 51.3), P["berlin"]),
         "active": False, "conjectural": True},
        {"id": "news-vienna-italy", "kind": "route", "route_kind": "road", "label": "News to Italy", "line": route(P["vienna"], (13.58, 46.5), P["venice"], P["milan"]),
         "active": False, "conjectural": True},
    ]
    for key, (at, _cl, label) in PLACES.items():
        f = {"id": f"o-{key}", "kind": "outbreak", "label": label, "at": list(at), "active": False}
        if key in TOWN_QID:
            f["entity"] = ent(*TOWN_QID[key])
        features.append(f)

    return st.doc(
        schema=3,
        slug="revolutions-of-1848",
        kind="diffusion",
        entity={"name": "Revolutions of 1848", "wikidata": "Q3588"},
        title="The Springtime of Peoples, 1848–1849",
        date_label="January 1848 – October 1849",
        year=1848,
        period={"start": {"year": 1848, "month": 1}, "end": {"year": 1849, "month": 10}},
        camera={"center": [12.0, 47.0], "zoom": 3.8},
        intro=(
            "In 1848 a wave of revolutions swept across Europe, the widest in its history. It started in Palermo in January "
            "and took off with the fall of the French monarchy in February. Within weeks Vienna, Budapest, Berlin, Milan and "
            "Venice had risen, and governments that had held for decades gave way with little resistance. The demands "
            "were alike: a parliament, a free press, a national guard and, in many places, national self-rule. Then the "
            "movement divided over class and nationality. The June Days in Paris, the Habsburg army's victories at Prague, "
            "Custoza and Vienna, and Russia's entry into Hungary reversed it. This map follows the outbreaks as a shaded area "
            "that grows and the places where force put them down."
        ),
        outcome="By October 1849 every revolutionary regime had fallen; the monarchies kept power, but serfdom had ended in the Habsburg lands and ideas of nation and constitution had spread.",
        uncertainty=(
            "The shaded regions are schematic hulls around the cities the sources name, not areas of control; large parts inside them did not rise at all. "
            "The news routes and all army routes except their endpoints are inferred, and the unit positions at Verona, Zagreb, Toulon "
            "and the Hungarian lines are conjectural. Sources differ on the end of Venice's republic (July, August or 28 August 1849) and on "
            "Russian and Hungarian troop numbers. Whether the Palermo rising or the Paris rising 'began' the wave depends on the definition."
        ),
        legend=[
            {"swatch": "#b45309", "label": "Revolution had broken out (schematic)", "style": "fill"},
            {"swatch": "#dc2626", "label": "Newly risen", "style": "fill"},
            {"swatch": "#334155", "label": "Put down by force", "style": "fill"},
            {"swatch": "#b91c1c", "label": "City of revolution", "style": "dot"},
        ],
        sources=[
            {"title": "Revolutions of 1848 — Wikipedia", "url": "https://en.wikipedia.org/wiki/Revolutions_of_1848", "kind": "web"},
            {"title": "Revolutions of 1848 (Q3588) — Wikidata", "url": "https://www.wikidata.org/wiki/Q3588", "kind": "web"},
        ],
        sides=[],
        units=[
            {"id": "radetzky", "kind": "army", "label": "Radetzky's army"},
            {"id": "jelacic", "kind": "army", "label": "Jelačić's army"},
            {"id": "french", "kind": "army", "label": "French expedition"},
            {"id": "russians", "kind": "army", "label": "Russian army"},
            {"id": "hungarians", "kind": "army", "label": "Hungarian army"},
        ],
        features=features,
    )
