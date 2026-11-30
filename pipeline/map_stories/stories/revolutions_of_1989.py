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
    "warsaw": ((21.0122, 52.2297), "poland", "Warsaw", ("Warsaw", "Q270")),
    "gdansk": ((18.6466, 54.3520), "poland", "Gdańsk", ("Gdańsk", "Q1792")),
    "budapest": ((19.0402, 47.4979), "hungary", "Budapest", ("Budapest", "Q1781")),
    "sopron": ((16.62234, 47.7571), "hungary", "Sopron border", None),
    "leipzig": ((12.3731, 51.3397), "gdr", "Leipzig", ("Leipzig", "Q2079")),
    "berlin": ((13.4050, 52.5200), "gdr", "Berlin", ("Berlin", "Q64")),
    "prague": ((14.4378, 50.0755), "czechoslovakia", "Prague", ("Prague", "Q1085")),
    "sofia": ((23.3219, 42.6977), "bulgaria", "Sofia", ("Sofia", "Q472")),
    "timisoara": ((21.2300, 45.7596), "romania", "Timișoara", ("Timișoara", "Q83404")),
    "bucharest": ((26.1025, 44.4268), "romania", "Bucharest", ("Bucharest", "Q19660")),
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
    5: {"vilnius": (2_000_000, "1 to 2 million in a 675 km chain")},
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
        Strikes in 1988 had forced Poland's rulers to the table. On 18 January 1989 General Jaruzelski won
        his party's backing for negotiations with Solidarity, but only by threatening the resignation of the
        entire party leadership, and Round Table talks opened in Warsaw's Hall of Columns on 6 February. The
        agreement of 4 April legalised Solidarity again and set partly free parliamentary elections for 4
        June. Hungary, influenced by Poland, and later Bulgaria held round-table talks of their own.""",
        date=when(1989, 2, end=(1989, 4)), camera={"center": [19.5, 51.5], "zoom": 5.0},
        entities=chips(0) + [ent("Polish People's Republic", "Q211274", role="first round table", show=True), ent("Soviet Union", "Q15180", show=True)])
    spread(0)

    # 1 ── Tiananmen
    st.step("tiananmen", "Tiananmen: the counter-example", "April–June 1989", """
        In the same weeks a student movement filled Beijing's Tiananmen Square after the death of Hu Yaobang
        on 15 April. It lasted seven weeks. Gorbachev's visit on 15 May brought foreign news agencies to
        Beijing, and their sympathetic portrayals of the protesters helped galvanise the Central and Eastern
        Europeans who were watching. Tanks and troops moved into Beijing to suppress the protests in the late
        night and early morning of 3 to 4 June, and Communist rule held in China; Poland voted the following
        day.
        In Europe, Gorbachev's abandonment of the Brezhnev Doctrine was perhaps the key factor: once it was
        clear that the Soviet Army would not intervene, the regimes there were exposed.""",
        date=when(1989, 4, 15, end=(1989, 6, 4)), camera={"center": [105.0, 45.0], "zoom": 2.4},
        entities=[ent("1989 Tiananmen Square protests and massacre", "Q99717", role="crushed on 4 June"),
                  ent("Beijing", "Q956", role="site of the protests"), ent("People's Republic of China", "Q148", show=True)])
    st.state("o-beijing", active=True, state="disrupted")
    spread(1)

    # 2 ── Hungary
    st.step("hungary-opens", "Hungary opens its fence", "May–June 1989", """
        Hungary followed Poland. Its own Round Table opened on 22 April and ran until 18 September, and on
        2 May the government began taking down its 240 km border fence with Austria, the first visible
        crack in the Iron Curtain. On 16 June crowds of at least 100,000 attended the solemn funeral in
        Budapest of Imre Nagy, hanged for his role in the 1956 uprising. East Germans holidaying in Hungary
        stayed on through the summer, and over the summer and autumn thousands of East Germans and
        Czechoslovaks crossed illegally to the West through the Hungarian-Austrian border.""",
        date=when(1989, 5, end=(1989, 6)), camera={"center": [19.0, 48.0], "zoom": 5.4},
        entities=chips(2) + [ent("Hungarian People's Republic", "Q16410", role="dismantled its Austrian fence", show=True), ent("Polish People's Republic", "Q211274", show=True)])
    st.state("o-beijing", active=False)
    spread(2)

    # 3 ── Polish election
    st.step("polish-election", "Solidarity wins in Poland", "June–September 1989", """
        On 4 June Solidarity took every Sejm seat it was allowed to contest and 99 of the 100 Senate seats,
        while many leading communists failed to reach even the minimum vote for their reserved places. The
        old party's allies deserted it on 15 August. The Soviet Union voiced no protest when Tadeusz
        Mazowiecki was nominated on 19 August, and on 24 August he became Poland's first non-communist prime
        minister since the early postwar years, with 378 votes in parliament. On 13 September parliament
        approved a non-communist government, the first of its kind in the Eastern Bloc.""",
        date=when(1989, 6, 4, end=(1989, 9, 13)), camera={"center": [19.5, 51.5], "zoom": 5.0},
        entities=[ent("1989 Polish legislative election", "Q2355470", role="4 June 1989"), ent("Warsaw", "Q270", role="Mazowiecki's government"),
                  ent("Polish People's Republic", "Q211274", show=True)])
    st.state("o-warsaw", state="peak", value_label="Mazowiecki elected PM, 24 Aug")
    spread(3)

    # 4 ── Picnic
    st.step("picnic", "The Pan-European Picnic", "19 August–September 1989", """
        On 19 August a border gate near Sopron was to open for three hours at a picnic meant to test how
        Moscow would react. Several hundred East Germans who had come as holidaymakers rushed the old wooden
        gate and crossed into Austria unhindered, the largest exodus since the Wall went up in 1961.
        Hungary opened its border on 11 September, and by the end of that month more than 30,000 East
        Germans had escaped to the West.""",
        date=when(1989, 8, 19, end=(1989, 9, 30)), camera={"center": [16.5, 48.8], "zoom": 5.6},
        entities=[ent("Pan-European Picnic", "Q160056", role="19 August 1989"), ent("Hungarian People's Republic", "Q16410", show=True), ent("East Germany", "Q16957", show=True)])
    st.put("holidaymakers", at=P["budapest"])
    st.put("holidaymakers", move="migrate", via=[(18.0, 47.6)], at=offset(P["sopron"], east=-3_000, north=500), mlabel="East Germans to Austria")
    conj()
    st.state("exodus", active=True, line=_line(*[P["berlin"], P["leipzig"], P["prague"], P["budapest"], P["sopron"]]))
    spread(4)

    # 5 ── Baltic Way
    st.step("baltic-way", "The Baltic Way", "23 August 1989", """
        On the fiftieth anniversary of the Molotov-Ribbentrop Pact, between one and two million people, by
        the most reliable Western estimates, joined hands in a chain 675 km long linking Vilnius, Riga and
        Tallinn. The pro-independence movements of Estonia, Latvia and Lithuania organised it to draw world
        attention to an overwhelming popular desire for independence. Moscow answered with angry words but no
        constructive step, and seven months later Lithuania became the first Soviet republic to declare
        independence.""",
        date=when(1989, 8, 23), camera={"center": [24.8, 57.0], "zoom": 5.4},
        entities=[ent("Baltic Way", "Q389646", role="23 August 1989")] + chips(5) + [ent("Soviet Union", "Q15180", show=True)])
    st.hide("holidaymakers")
    st.state("exodus", active=False)
    st.state("chain", active=True, line=_line(P["tallinn"], P["riga"], P["vilnius"]))
    spread(5)

    # 6 ── Leipzig
    st.step("leipzig", "Monday nights in Leipzig", "September–October 1989", """
        With travel to Hungary barred and the Czechoslovak border shut on 3 October, East Germans who stayed
        turned to the streets. Leipzig's Monday demonstrations drew 1,200 to 1,500 people on each of 4, 11 and
        18 September, 10,000 on 2 October and 70,000 on 9 October, when a feared massacre did not come and the security
        forces held fire. By 23 October there were 300,000. The party removed Honecker on 18 October, but
        the crowds kept growing.""",
        date=when(1989, 9, 4, end=(1989, 10, 23)), camera={"center": [13.0, 51.8], "zoom": 5.6},
        entities=[ent("Monday demonstrations in East Germany", "Q263047", role="from 4 September")] + chips(6) + [ent("East Germany", "Q16957", show=True)])
    st.state("chain", active=False)
    spread(6)

    # 7 ── Wall
    st.step("berlin-wall", "The Berlin Wall falls", "November 1989", """
        On 4 November half a million people filled Alexanderplatz in East Berlin, the biggest protest the
        republic ever saw. On 9 November the regime's spokesman, Günter Schabowski, told a TV press conference
        that new travel rules took effect 'immediately, without delay'; the border guards had not been
        properly briefed. Crowds gathered at the crossings, the guards
        gave way and people began chipping at the Wall. The Soviet troops in the country stayed in their
        barracks.""",
        date=when(1989, 11, 4, end=(1989, 11, 9)), camera={"center": [14.0, 51.8], "zoom": 5.8},
        entities=[ent("Fall of the Berlin Wall", "Q69163529", role="9 November 1989")] + chips(7) + [ent("East Germany", "Q16957", show=True), ent("West Germany", "Q713750", show=True)])
    spread(7)

    # 8 ── Bulgaria
    st.step("bulgaria", "Bulgaria: Zhivkov removed", "November–December 1989", """
        Ecological demonstrations had been put down in Sofia that autumn, but the day after the Wall opened,
        on 10 November, the Politburo ousted the long-serving Todor Zhivkov, who had opposed Gorbachev's
        policies, and Petar Mladenov succeeded him; Moscow apparently approved the change. The first mass
        demonstration followed on 17 November, and nine opposition groups united as the Union of Democratic
        Forces on 7 December. On 11 December Mladenov announced that the party would give up its monopoly of
        power.""",
        date=when(1989, 11, 10, end=(1989, 12, 11)), camera={"center": [24.0, 43.0], "zoom": 5.6},
        entities=chips(8) + [ent("People's Republic of Bulgaria", "Q121932", show=True)])
    spread(8)

    # 9 ── Velvet
    st.step("velvet", "Czechoslovakia: the Velvet Revolution", "17 November–29 December 1989", """
        Riot police broke up a student demonstration in Prague on 17 November. By 20 November the crowds in
        Prague had swelled from 200,000 the day before to an estimated half-million, and on 24 November the
        whole party leadership resigned. Five days after the half-million crowd, the Letná Square protest held
        800,000. A two-hour general strike was held on 27 November, and the next day the party announced that it would
        give up power and dismantle the single-party state. On 10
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
        entities=[ent("Romanian Revolution (1989)", "Q204213", role="16 to 25 December")] + chips(10) + [ent("Socialist Republic of Romania", "Q842794", show=True)])
    spread(10)

    # 11 ── German reunification
    st.step("reunification", "One Germany", "January–October 1990", """
        On 15 January 1990 protesters stormed the Stasi headquarters. East Germany held its first free election on 18 March, and the renamed communists were heavily
        beaten. Lothar de Maizière, who promised swift unity, became prime minister in April. On 12 September
        the two Germanys and the four wartime Allies signed a treaty to return full sovereignty to Germany,
        and the two states united on 3 October 1990; full sovereignty was granted on 15 March 1991. The last
        Russian troops left the former GDR in 1994.""",
        date=when(1990, 1, 15, end=(1990, 10, 3)), camera={"center": [13.0, 51.5], "zoom": 5.6},
        entities=[ent("German reunification", "Q56039", role="3 October 1990"), ent("East Germany", "Q16957", show=True), ent("West Germany", "Q713750", show=True)])
    spread(11)

    # 12 ── Baltic independence
    st.step("baltic-independence", "The Baltic states break away", "March 1990–September 1991", """
        Lithuania declared full independence on 11 March 1990, and Estonia and Latvia announced transitions
        to independence on 30 March and 4 May. Moscow answered with force in January 1991: troops sent into
        Vilnius caused the deaths of 14 people, and Latvia saw the confrontations known as the Barricades.
        Soon after the August 1991 coup was launched, Estonia and Latvia declared full independence; by the
        time it failed the USSR could no longer mount a forceful resistance, and it recognised all three
        Baltic states on 6 September 1991.""",
        date=when(1990, 3, 11, end=(1991, 9, 6)), camera={"center": [24.8, 57.0], "zoom": 5.4},
        entities=[ent("Singing Revolution", "Q595321", role="1987 to 1991")] + [ent(*PLACES[p][3], role="Baltic capital") for p in ("vilnius", "riga", "tallinn")] + [ent("Soviet Union", "Q15180", show=True)])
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
                  ent("Moscow", "Q649", role="Gorbachev's last seat of power"), ent("Soviet Union", "Q15180", show=True)])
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
            "then Bulgaria, Czechoslovakia and Romania, and finally the Baltic republics and the USSR in 1991. The "
            "outbreaks follow in date order, with China's Tiananmen crackdown as the case where the regime held."
        ),
        outcome="Communist rule ended across the Warsaw Pact states, Germany reunited in 1990 and the Soviet Union dissolved on 26 December 1991.",
        uncertainty=(
            "The shaded regions are hulls drawn around the cities where a protest or a change of power is dated, one "
            "per country (one for the three Baltic republics and one for the Soviet Union), not mapped extents, and the whole story is simplified to a sequence of capitals; "
            "Yugoslavia, Albania and Mongolia are not drawn. The East German exodus line is schematic, joining "
            "Berlin, Leipzig, Prague, Budapest and the Sopron border with straight legs, not a recorded route; the "
            "Baltic Way line joins the three capitals, while the chain itself ran by road through towns such as "
            "Panevėžys, Bauska, Cēsis, Valmiera and Viljandi. Crowd counts are estimates. The Baltic Way is given as "
            "about two million people, while the most reliable Western estimates range from one to two million and "
            "the official Soviet figures (TASS) were 300,000 in Estonia and nearly 500,000 in Lithuania. Honecker's "
            "fall is dated 18 October, when the SED deposed him, and also 17 October, when he was relieved as head "
            "of state. Estonia's step towards independence is dated 30 March 1990, when it announced a transitional "
            "period, but Latvia's and Estonia's declarations are also both placed in May 1990. The last Russian "
            "troops' departure from the former GDR is dated both 31 August and 1 September 1994. Whether anyone "
            "died in Prague on 17 November remains disputed, and the Romanian death toll is estimated only as over "
            "1,000. The picnic and Belovezha points are the recorded coordinates of those two events."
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
