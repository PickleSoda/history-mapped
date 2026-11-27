"""Revolutions of 1989, 1989-1991 — map story builder (schema 3, diffusion).

Anchors: dates, figures and sequence from the Wikipedia "Revolutions of 1989" article (Poland, Hungary,
East Germany, Czechoslovakia, Bulgaria, Romania, Baltic states, China, Dissolution of the Soviet Union),
plus the Baltic Way and Pan-European Picnic articles, all read through the cached `research` command.
City points are the usual city-centre coordinates; the picnic point is the event's own Wikidata P625;
Belovezha is the P625 of the Belovezha Accords item. The shaded regions are schematic hulls around the
places where the sources date an outbreak, not mapped extents, so they are `conjectural`; so are the
exodus and human-chain lines, which join named cities with straight legs.
"""

from pipeline.map_stories.geo import hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, when

# key: ((lon, lat), cluster, label, (name, qid) or None)
PLACES = {
    "warsaw": ((21.0122, 52.2297), "central", "Warsaw", ("Warsaw", "Q270")),
    "gdansk": ((18.6466, 54.3520), "central", "Gdańsk", ("Gdańsk", "Q1792")),
    "budapest": ((19.0402, 47.4979), "central", "Budapest", ("Budapest", "Q1781")),
    "sopron": ((16.62234, 47.7571), "central", "Sopron border", None),
    "leipzig": ((12.3731, 51.3397), "central", "Leipzig", ("Leipzig", "Q2079")),
    "berlin": ((13.4050, 52.5200), "central", "Berlin", ("Berlin", "Q64")),
    "prague": ((14.4378, 50.0755), "central", "Prague", ("Prague", "Q1085")),
    "sofia": ((23.3219, 42.6977), "balkan", "Sofia", ("Sofia", "Q472")),
    "timisoara": ((21.2300, 45.7596), "balkan", "Timișoara", ("Timișoara", "Q83404")),
    "bucharest": ((26.1025, 44.4268), "balkan", "Bucharest", ("Bucharest", "Q19660")),
    "tallinn": ((24.7536, 59.4370), "baltic", "Tallinn", ("Tallinn", "Q1770")),
    "riga": ((24.1052, 56.9496), "baltic", "Riga", ("Riga", "Q1773")),
    "vilnius": ((25.2797, 54.6872), "baltic", "Vilnius", ("Vilnius", "Q216")),
    "moscow": ((37.6173, 55.7558), "ussr", "Moscow", ("Moscow", "Q649")),
    "belovezha": ((23.9554, 52.6231), "ussr", "Belovezha", None),
    "beijing": ((116.4074, 39.9042), "china", "Beijing", ("Beijing", "Q956")),
}
P = {k: v[0] for k, v in PLACES.items()}

#: Places first marked at each step (index = step order below).
REACHED = [
    ["warsaw", "gdansk"],  # 0 round table
    [],  # 1 Tiananmen (counter-example)
    ["budapest"],  # 2 Hungary
    [],  # 3 Polish election
    ["sopron"],  # 4 picnic
    ["tallinn", "riga", "vilnius"],  # 5 Baltic Way
    ["leipzig"],  # 6 Mondays
    ["berlin"],  # 7 Wall
    ["sofia"],  # 8 Bulgaria
    ["prague"],  # 9 Velvet
    ["timisoara", "bucharest"],  # 10 Romania
    [],  # 11 reunification
    [],  # 12 Baltic independence
    ["moscow", "belovezha"],  # 13 USSR
]
INTENSITY = [0.35, 0.35, 0.45, 0.55, 0.6, 0.65, 0.75, 0.9, 0.8, 0.85, 0.9, 0.7, 0.75, 0.8]

#: step index -> place -> (value_n, label), only where the sources give a figure.
VALUES = {
    5: {"vilnius": (2_000_000, "about 2 million in a 675 km chain")},
    6: {"leipzig": (300_000, "70,000 on 9 Oct; 300,000 on 23 Oct")},
    7: {"berlin": (500_000, "about 500,000 at Alexanderplatz, 4 Nov")},
    9: {"prague": (800_000, "about 800,000 at Letná")},
    10: {"bucharest": (1_000, "over 1,000 died")},
}


def _hulls(places: list[str], buffer_km: float):
    clusters: dict[str, list] = {}
    for p in places:
        if PLACES[p][1] == "china":
            continue
        clusters.setdefault(PLACES[p][1], []).append(P[p])
    rings = [hull_region(pts, buffer_km if len(pts) > 1 else buffer_km * 0.8, max_points=20) for pts in clusters.values()]
    return merge_rings(*rings)


def build() -> dict:
    st = Story()
    seen: list[str] = []
    old: dict[int, list[str]] = {}

    def spread(i: int) -> None:
        new = REACHED[i]
        for p in new:
            st.state(f"o-{p}", active=True, state="new")
        for p in (REACHED[i - 1] if i >= 1 else []):
            st.state(f"o-{p}", state="held")
        for p, (n, label) in VALUES.get(i, {}).items():
            st.state(f"o-{p}", state="peak", value_n=n, value_label=label)
        seen.extend(new)
        st.state("reached", active=True, area=_hulls(seen, 110), intensity=INTENSITY[i])
        if new:
            st.state("fresh", active=True, area=_hulls(new, 90), intensity=min(1.0, INTENSITY[i] + 0.1))
        else:
            st.state("fresh", active=False)

    def conj() -> None:
        st.s["moves"][-1]["conjectural"] = True

    def chips(i: int) -> list[dict]:
        return [ent(*PLACES[p][3], role="outbreak") for p in REACHED[i] if PLACES[p][3]]

    # 0 ── Poland
    st.step("poland-round-table", "Poland: the Round Table", "February–April 1989", """
        Strikes in 1988 had forced Poland's rulers to the table. Round Table talks opened in Warsaw's Hall of
        Columns on 6 February 1989 after General Jaruzelski threatened his own party leadership with
        resignation to win its backing. The agreement of 4 April legalised Solidarity again and set partly
        free parliamentary elections for 4 June. It was the first deal of its kind in the Eastern Bloc and
        the pattern other countries would copy.""",
        date=when(1989, 2, end=(1989, 4)), camera={"center": [19.5, 51.5], "zoom": 5.0},
        entities=chips(0) + [ent("Poland", "Q36", role="first round table", show=True), ent("Soviet Union", "Q15180", show=True)])
    spread(0)

    # 1 ── Tiananmen
    st.step("tiananmen", "Tiananmen: the counter-example", "April–June 1989", """
        In the same weeks a student movement filled Beijing's Tiananmen Square after the death of Hu Yaobang
        on 15 April. It lasted seven weeks, and Gorbachev's visit on 15 May drew foreign cameras that
        sympathetic Eastern Europeans watched. Tanks and troops cleared the square on the night of 3 to 4 June,
        the eve of the Polish vote. Communist rule held in China, which shows that the wave was not automatic:
        what mattered in Europe was a Soviet leadership that would not send troops.""",
        date=when(1989, 4, 15, end=(1989, 6, 4)), camera={"center": [105.0, 45.0], "zoom": 2.4},
        entities=[ent("1989 Tiananmen Square protests and massacre", "Q99717", role="crushed on 4 June"),
                  ent("Beijing", "Q956", role="site of the protests"), ent("People's Republic of China", "Q148", show=True)])
    st.state("o-beijing", active=True, state="disrupted")
    spread(1)

    # 2 ── Hungary
    st.step("hungary-opens", "Hungary opens its fence", "May–June 1989", """
        Hungary followed Poland. Its own Round Table opened on 22 April and ran until 18 September, and on
        2 May the government began taking down its 240 km border fence with Austria, the first visible
        crack in the Iron Curtain. On 16 June more than 100,000 people attended the reburial of Imre Nagy,
        hanged after 1956. The fence came down while East Germans were holidaying in Hungary in growing
        numbers.""",
        date=when(1989, 5, end=(1989, 6)), camera={"center": [19.0, 48.0], "zoom": 5.4},
        entities=chips(2) + [ent("Hungary", "Q28", role="dismantled its Austrian fence", show=True), ent("Poland", "Q36", show=True)])
    st.state("o-beijing", active=False)
    spread(2)

    # 3 ── Polish election
    st.step("polish-election", "Solidarity wins in Poland", "June–September 1989", """
        On 4 June Solidarity took every Sejm seat it was allowed to contest and 99 of the 100 Senate seats,
        while many leading communists failed to reach even the minimum vote for their reserved places. The
        old party's allies deserted it in August, and on 24 August Tadeusz Mazowiecki became the first
        non-communist prime minister in the Eastern Bloc, with 378 votes in parliament. The Soviet Union
        voiced no protest, and a new government was approved on 13 September.""",
        date=when(1989, 6, 4, end=(1989, 9, 13)), camera={"center": [19.5, 51.5], "zoom": 5.0},
        entities=[ent("1989 Polish legislative election", "Q2355470", role="4 June 1989"), ent("Warsaw", "Q270", role="Mazowiecki's government"),
                  ent("Poland", "Q36", show=True)])
    st.state("o-warsaw", state="peak", value_label="Mazowiecki elected PM, 24 Aug")
    spread(3)

    # 4 ── Picnic
    st.step("picnic", "The Pan-European Picnic", "19 August–September 1989", """
        On 19 August a border gate near Sopron was to open for three hours at a picnic meant to test how
        Moscow would react. Several hundred East Germans who had come as holidaymakers rushed the old wooden
        gate and crossed into Austria unhindered, the largest exodus since the Wall went up in 1961.
        Hungary opened its borders fully on 11 September, and by the end of that month over 30,000 East
        Germans had left through Hungary. The route drawn is a schematic line through the cities they used.""",
        date=when(1989, 8, 19, end=(1989, 9, 30)), camera={"center": [16.5, 48.8], "zoom": 5.6},
        entities=[ent("Pan-European Picnic", "Q160056", role="19 August 1989"), ent("Hungary", "Q28", show=True), ent("East Germany", "Q16957", show=True)])
    st.put("holidaymakers", at=P["budapest"])
    st.put("holidaymakers", move="migrate", via=[(18.0, 47.6)], at=offset(P["sopron"], east=-3_000, north=500), mlabel="East Germans to Austria")
    conj()
    st.state("exodus", active=True, line=_line(*[P["berlin"], P["leipzig"], P["prague"], P["budapest"], P["sopron"]]))
    spread(4)

    # 5 ── Baltic Way
    st.step("baltic-way", "The Baltic Way", "23 August 1989", """
        On the fiftieth anniversary of the Molotov-Ribbentrop Pact, about two million people joined hands in
        a chain 675 km long linking Vilnius, Riga and Tallinn. The Estonian, Latvian and Lithuanian popular
        fronts organised it to show the world a shared wish for independence. Moscow answered with angry
        words but no constructive step, and seven months later Lithuania became the first Soviet republic to
        declare independence. The chain is drawn between the three capitals, not along its exact road.""",
        date=when(1989, 8, 23), camera={"center": [24.8, 57.0], "zoom": 5.4},
        entities=[ent("Baltic Way", "Q389646", role="23 August 1989")] + chips(5) + [ent("Soviet Union", "Q15180", show=True)])
    st.hide("holidaymakers")
    st.state("exodus", active=False)
    st.state("chain", active=True, line=_line(P["tallinn"], P["riga"], P["vilnius"]))
    spread(5)

    # 6 ── Leipzig
    st.step("leipzig", "Monday nights in Leipzig", "September–October 1989", """
        With the Hungarian route open and the Czechoslovak border shut on 3 October, East Germans who stayed
        turned to the streets. Leipzig's Monday demonstrations drew 1,200 to 1,500 people in early September,
        10,000 on 2 October and 70,000 on 9 October, when a feared massacre did not come and the security
        forces held fire. By 23 October there were 300,000. The party removed Honecker on 18 October, but
        the crowds kept growing.""",
        date=when(1989, 9, 4, end=(1989, 10, 23)), camera={"center": [13.0, 51.8], "zoom": 5.6},
        entities=[ent("Monday demonstrations in East Germany", "Q263047", role="from 4 September")] + chips(6) + [ent("East Germany", "Q16957", show=True)])
    st.state("chain", active=False)
    spread(6)

    # 7 ── Wall
    st.step("berlin-wall", "The Berlin Wall falls", "November 1989", """
        On 4 November half a million people filled Alexanderplatz in East Berlin, the biggest protest the
        republic ever saw. On 9 November a spokesman, Günter Schabowski, said new travel rules took effect
        'immediately', without having briefed the border guards. Crowds gathered at the crossings, the guards
        gave way and people began chipping at the Wall. The Soviet troops in the country stayed in their
        barracks.""",
        date=when(1989, 11, 4, end=(1989, 11, 9)), camera={"center": [14.0, 51.8], "zoom": 5.8},
        entities=[ent("Fall of the Berlin Wall", "Q69163529", role="9 November 1989")] + chips(7) + [ent("East Germany", "Q16957", show=True), ent("West Germany", "Q713750", show=True)])
    spread(7)

    # 8 ── Bulgaria
    st.step("bulgaria", "Bulgaria: Zhivkov removed", "November–December 1989", """
        Ecological demonstrations had been put down in Sofia that autumn, but the day after the Wall opened,
        on 10 November, the Politburo ousted the long-serving Todor Zhivkov and chose Petar Mladenov, who
        was seen as approved by Moscow. The first mass demonstration followed on 17 November, and nine
        opposition groups united as the Union of Democratic Forces on 7 December. On 11 December the party
        gave up its monopoly of power.""",
        date=when(1989, 11, 10, end=(1989, 12, 11)), camera={"center": [24.0, 43.0], "zoom": 5.6},
        entities=chips(8) + [ent("Bulgaria", "Q219", show=True)])
    spread(8)

    # 9 ── Velvet
    st.step("velvet", "Czechoslovakia: the Velvet Revolution", "17 November–29 December 1989", """
        Riot police broke up a student demonstration in Prague on 17 November. Crowds of 200,000, then half a
        million, then 800,000 at Letná followed, and the whole party leadership resigned on 24 November. A
        two-hour general strike on 27 November led to the party giving up its monopoly the next day. On 10
        December President Husák appointed the first largely non-communist government since 1948, and on 29
        December Václav Havel became president.""",
        date=when(1989, 11, 17, end=(1989, 12, 29)), camera={"center": [16.0, 49.5], "zoom": 5.6},
        entities=[ent("Velvet Revolution", "Q182817", role="17 November to 29 December")] + chips(9) + [ent("Czechoslovakia", "Q33946", show=True)])
    spread(9)

    # 10 ── Romania
    st.step("romania", "Romania: the violent end", "16–25 December 1989", """
        Romania was the one country where the regime fell by force. Unrest began in Timișoara on 16 December
        when the Securitate tried to seize a pastor, László Tőkés. On 21 December a rally in Bucharest turned
        on Ceaușescu, and on the 22nd the army changed sides. He and his wife fled by helicopter, were tried
        in haste and shot on Christmas Day. Over 1,000 people died in what proved the bloodiest of the
        revolutions.""",
        date=when(1989, 12, 16, end=(1989, 12, 25)), camera={"center": [24.5, 45.5], "zoom": 5.6},
        entities=[ent("Romanian Revolution (1989)", "Q204213", role="15 to 27 December")] + chips(10) + [ent("Romania", "Q218", show=True)])
    spread(10)

    # 11 ── German reunification
    st.step("reunification", "One Germany", "January–October 1990", """
        On 15 January 1990 protesters stormed the Stasi headquarters. East Germany held its first free election on 18 March, and the renamed communists were heavily
        beaten. Lothar de Maizière, who promised swift unity, became prime minister in April. A treaty
        among the two Germanys and the four wartime Allies signed on 12 September gave Germany full
        sovereignty, and the two states united on 3 October 1990. The last Russian troops left the former
        GDR on 1 September 1994.""",
        date=when(1990, 1, 15, end=(1990, 10, 3)), camera={"center": [13.0, 51.5], "zoom": 5.6},
        entities=[ent("German reunification", "Q56039", role="3 October 1990"), ent("East Germany", "Q16957", show=True), ent("West Germany", "Q713750", show=True)])
    spread(11)

    # 12 ── Baltic independence
    st.step("baltic-independence", "The Baltic states break away", "March 1990–September 1991", """
        Lithuania declared full independence on 11 March 1990, Estonia and Latvia began transitions in March
        and May. Moscow answered with force in January 1991, sending troops into Vilnius, where 14 people
        died, and in the Barricades in Latvia. After the August coup failed, Estonia and Latvia declared full
        independence, and the Soviet Union recognised all three Baltic states on 6 September 1991.""",
        date=when(1990, 3, 11, end=(1991, 9, 6)), camera={"center": [24.8, 57.0], "zoom": 5.4},
        entities=[ent("Singing Revolution", "Q595321", role="1987 to 1991")] + [ent(*PLACES[p][3], role="declared independence") for p in ("vilnius", "riga", "tallinn")] + [ent("Soviet Union", "Q15180", show=True)])
    st.state("o-vilnius", state="peak", value_n=14, value_label="14 killed, January 1991")
    st.state("chain", active=True, line=_line(P["tallinn"], P["riga"], P["vilnius"]))
    spread(12)

    # 13 ── USSR
    st.step("ussr-ends", "The Soviet Union dissolves", "August–December 1991", """
        Hard-liners tried to overthrow Gorbachev in August 1991, but Boris Yeltsin rallied the crowds and
        much of the army, and the coup collapsed. Republic after republic then declared independence. Ukraine
        voted to leave on 1 December, and on 8 December Russia, Ukraine and Belarus signed the Belovezha
        Accords, declaring the Union ended. Gorbachev resigned on 25 December. The Warsaw Pact had already
        dissolved on 1 July, and the Supreme Soviet disbanded the USSR on the 26th.""",
        date=when(1991, 8, end=(1991, 12, 26)), camera={"center": [32.0, 55.0], "zoom": 4.4},
        entities=[ent("Dissolution of the Soviet Union", "Q5167679", role="26 December 1991"), ent("Belovezha Accords", "Q76986", role="8 December 1991"),
                  ent("Moscow", "Q649", role="where Gorbachev resigned"), ent("Soviet Union", "Q15180", show=True)])
    st.state("chain", active=False)
    spread(13)

    features = [
        {"id": "reached", "kind": "region", "region_kind": "spread", "label": "Communist rule had fallen or been challenged", "area": _hulls(REACHED[0], 110), "active": False, "conjectural": True},
        {"id": "fresh", "kind": "region", "region_kind": "affected", "label": "Newly in revolt", "area": _hulls(REACHED[0], 90), "active": False, "conjectural": True},
        {"id": "exodus", "kind": "route", "route_kind": "migration", "label": "East German exodus", "line": _line(P["berlin"], P["leipzig"]), "active": False, "conjectural": True},
        {"id": "chain", "kind": "route", "route_kind": "road", "label": "Baltic Way (schematic)", "line": _line(P["tallinn"], P["riga"], P["vilnius"]), "active": False, "conjectural": True},
    ]
    for key, (at, _c, label, town) in PLACES.items():
        f = {"id": f"o-{key}", "kind": "outbreak", "label": label, "at": list(at), "active": False}
        if town:
            f["entity"] = ent(*town)
        features.append(f)

    return st.doc(
        schema=3,
        slug="revolutions-of-1989",
        kind="diffusion",
        entity={"name": "Revolutions of 1989", "wikidata": "Q382861"},
        title="The Revolutions of 1989, 1989–1991",
        date_label="1989–1991",
        year=1989,
        period={"start": {"year": 1989}, "end": {"year": 1991}},
        camera={"center": [22.0, 50.0], "zoom": 3.9},
        intro=(
            "In less than three years the communist governments of Central and Eastern Europe fell, and with them "
            "the Soviet Union itself. The wave began in Poland, where strikes in 1988 forced the rulers into Round "
            "Table talks and a partly free election in June 1989. It passed through Hungary, where the border fence "
            "came down, and East Germany, where Leipzig's Monday crowds and the opening of the Berlin Wall followed, "
            "then Bulgaria, Czechoslovakia and Romania, and finally the Baltic republics and the USSR in 1991. This "
            "map follows each outbreak in date order, with China's Tiananmen crackdown as the case where the regime "
            "held. The shaded areas are schematic outlines around the places where outbreaks are dated."
        ),
        outcome="Communist rule ended across the Warsaw Pact states, Germany reunited in 1990 and the Soviet Union dissolved on 26 December 1991.",
        uncertainty=(
            "The shaded regions are hulls around the cities where the sources date a protest or a change of power, not "
            "mapped extents, and the whole story is simplified to a sequence of capitals; Yugoslavia, Albania and "
            "Mongolia are not drawn. The East German exodus line and the Baltic Way line join named cities with "
            "straight legs: the real routes and the chain's road differ. Counts of crowds are those the sources give "
            "and are estimates; whether anyone died in Prague on 17 November remains disputed, and the death toll in "
            "Romania is given only as over 1,000. The picnic point is Wikidata's, and the Belovezha point is its "
            "Wikidata coordinate."
        ),
        legend=[
            {"swatch": "#b91c1c", "label": "Where communist rule had been challenged (schematic)", "style": "fill"},
            {"swatch": "#ea580c", "label": "Newly in revolt this step", "style": "fill"},
            {"swatch": "#7f1d1d", "label": "City with a dated event", "style": "dot"},
            {"swatch": "#2563eb", "label": "Exodus or human chain (schematic)", "style": "line"},
        ],
        sources=[
            {"title": "Revolutions of 1989 — Wikipedia", "url": "https://en.wikipedia.org/wiki/Revolutions_of_1989", "kind": "web"},
            {"title": "Baltic Way — Wikipedia", "url": "https://en.wikipedia.org/wiki/Baltic_Way", "kind": "web"},
            {"title": "Pan-European Picnic — Wikipedia", "url": "https://en.wikipedia.org/wiki/Pan-European_Picnic", "kind": "web"},
        ],
        sides=[],
        units=[{"id": "holidaymakers", "kind": "group", "label": "East German holidaymakers"}],
        features=features,
    )


def _line(*pts):
    return [list(p) for p in pts]
