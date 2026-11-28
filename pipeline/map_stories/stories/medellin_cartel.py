"""The Medellín Cartel, 1976–1993 — map story builder (schema 3, trade_route, no ambient).

Sources: the Wikipedia articles "Medellín Cartel", "Pablo Escobar", "Carlos Lehder", "Norman's Cay",
"Rodrigo Lara Bonilla", "Luis Carlos Galán", "Avianca Flight 203", "Los Pepes" and "Search Bloc", read
through `brief` and `research`. Anchors: Medellín, Nassau, Miami, Panama (P625 / places); Norman's Cay and
the Avianca crash site from Wikidata P625; Soacha, Envigado, Puerto Boyacá, Puerto Triunfo, Bogotá from places.
Reconstructed: every flight and sea lane (the sources name only the endpoints and the stopovers), the
cartel heartland hull, the La Catedral point (only "near Medellín"), the Los Olivos house point.
"""

from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

MEDELLIN = (-75.5676, 6.2502)
ENVIGADO = (-75.5874, 6.1701)
PUERTO_BOYACA = (-74.5883, 5.9756)
PUERTO_TRIUNFO = (-74.6408, 5.8689)
BOGOTA = (-74.0836, 4.6534)
SOACHA = (-74.2118, 4.5827)
AVIANCA_SITE = (-74.2626, 4.5583)
NORMANS_CAY = (-76.8167, 24.6167)
NASSAU = (-77.3383, 25.0782)
MIAMI = (-80.1936, 25.7742)
PANAMA_CITY = (-79.5342, 8.9715)
MANAGUA = (-86.25, 12.11)
CARTAGENA = (-75.5442, 10.4266)
CALI = (-76.5325, 3.4520)
LA_CATEDRAL = (-75.55, 6.16)        # conjectural: only "near Medellín" in the sources
LOS_OLIVOS = (-75.5882, 6.2541)     # conjectural: neighbourhood centroid, not the house
PERU = (-76.0, -9.4)
BOLIVIA = (-65.0, -17.06)

# Flight and sea lanes: waypoints reconstructed, endpoints from the sources.
ANDES = [(-70.0, -14.0), (-74.0, -5.0), (-75.7, 1.5), MEDELLIN]
CARIB = [MEDELLIN, (-75.9, 8.5), (-75.9, 11.5), (-75.5, 16.0), (-74.9, 18.6), (-73.8, 20.1), (-74.6, 22.2), NORMANS_CAY]
TO_FLORIDA = [NORMANS_CAY, (-78.6, 25.2), MIAMI]
CENTRAL = [MEDELLIN, (-76.6, 8.0), PANAMA_CITY, (-83.0, 11.5), MANAGUA]
CENTRAL_N = [MANAGUA, (-86.0, 18.5), (-85.0, 23.5), (-83.0, 25.5), MIAMI]

COLOMBIA = ("Colombia", "Q739")
PANAMA = ("Panama", "Q804")


def build() -> dict:
    st = Story()

    # 1 ── 1976
    st.step("paste", "From contraband to cocaine", "1976", """
        In the mid-1970s Colombian smugglers who had lived off cigarettes and marijuana turned to cocaine.
        Coca paste came north from Peru and Bolivia to be refined in Colombia, and after the 1973 coup in
        Chile its traffickers, driven out of their own country, looked to Colombia as well. In May 1976 the
        security service arrested Pablo Escobar, back from Ecuador, with 39 kilograms of cocaine in a spare
        tyre; he bribed his way out of the case. In Medellín a loose circle of traffickers began to
        cooperate.""",
        date=when(1976, 5, end=(1977, 12)), camera={"center": [-72.0, -2.0], "zoom": 3.4},
        entities=[ent(*COLOMBIA, role="home of the trade", show=True), ent("Pablo Escobar", "Q187447", role="arrested May 1976"),
                  ent("Medellín", "Q48278", role="base of the network")])
    for fid in ("medellin", "andes-lane"):
        st.state(fid, active=True)
    st.put("paste", start=[-70.0, -14.0], at=list(MEDELLIN), move="trade", via=ANDES[1:-1], mlabel="coca paste north")
    conj(st)
    st.state("andes-lane", line=chain(ANDES))

    # 2 ── 1978
    st.step("normans", "Norman's Cay", "1978–1982", """
        Carlos Lehder, who had met the pilot George Jung in a US prison, bought up land on Norman's Cay in
        the Bahamas from 1978 and made its airstrip a transhipment point. Aircraft flew cocaine in from
        Colombia, and smaller planes carried it on to Florida, Georgia and the Carolinas; Lehder was said to
        keep one kilo in four. Escobar's brother says the island was Lehder's alone. In July 1982, after
        a DEA and Bahamian police intervention, Lehder left the island.""",
        date=when(1978, end=(1982, 7)), camera={"center": [-77.0, 17.0], "zoom": 3.7},
        entities=[ent("Carlos Lehder", "Q302061", role="ran the Norman's Cay hub"),
                  ent("Norman's Cay", "Q1999825", role="transhipment island, 1978–82"),
                  ent("Miami", "Q8652", role="US landfall")])
    for fid in ("normans-cay", "miami", "carib-lane", "florida-lane"):
        st.state(fid, active=True)
    st.state("carib-lane", line=chain(CARIB))
    st.state("florida-lane", line=chain(TO_FLORIDA))
    st.hide("paste")
    st.put("flights", start=list(MEDELLIN), at=list(NORMANS_CAY), move="trade", via=CARIB[1:-1], mlabel="cocaine flights")
    conj(st)
    st.note(offset(NORMANS_CAY, east=-300_000, north=-160_000), "Up to 300 kg a day at the peak", "event")

    # 3 ── 1981–82
    st.step("heartland", "Money in Medellín", "1981–1982", """
        By 1982 cocaine had passed coffee as Colombia's chief export. Escobar spent on housing and
        stadiums in Medellín's poorer districts, bought land in Antioquia for the Hacienda Nápoles and in
        1982 was elected an alternate member of Congress, which gave him immunity. After guerrillas
        kidnapped Lehder and an Ochoa sister, traffickers, ranchers and army officers formed Muerte a
        Secuestradores at Puerto Boyacá, a paramilitary group with hundreds of political killings by 1983.""",
        date=when(1981, end=(1982, 12)), camera={"center": [-75.1, 6.1], "zoom": 8.0},
        entities=[ent(*COLOMBIA, show=True), ent("Medellín", "Q48278", role="where the money was spent"),
                  ent("Pablo Escobar", "Q187447", role="elected alternate to Congress, 1982")])
    for fid in ("heartland", "envigado", "puerto-boyaca", "puerto-triunfo"):
        st.state(fid, active=True)
    st.hide("flights")
    st.note(offset(PUERTO_BOYACA, east=18_000, north=14_000), "MAS founded here, 1981–82", "event")

    # 4 ── 1982 central america
    st.step("central", "Through Panama and Nicaragua", "1982–1986", """
        With Norman's Cay closed, the sources say the cartel turned to Central America. Manuel Noriega is
        reported to have let Panama serve as a stopover and refuge in exchange for bribes. In 1985 the
        pilot Barry Seal, a DEA informant, photographed cartel airstrips in Nicaragua; he was murdered in
        February 1986, and on 16 March Ronald Reagan showed the photographs in a national address. The
        Sandinista government's role is described as protection by US investigators.""",
        date=when(1982, 8, end=(1986, 3)), camera={"center": [-80.0, 14.0], "zoom": 4.0},
        entities=[ent(*PANAMA, role="stopover under Noriega", show=True), ent("Manuel Noriega", "Q192667", role="reported to take bribes"),
                  ent("Barry Seals", "Q326239", role="DEA informant, killed Feb 1986"), ent("Miami", "Q8652", role="US landfall")])
    for fid in ("panama-city", "managua", "central-lane", "central-north"):
        st.state(fid, active=True)
    st.state("central-lane", line=chain(CENTRAL))
    st.state("central-north", line=chain(CENTRAL_N))
    st.state("carib-lane", state="disrupted")
    st.put("flights2", start=list(MEDELLIN), at=list(MANAGUA), move="trade", via=CENTRAL[1:-1], mlabel="routes via Panama and Nicaragua")
    conj(st)

    # 5 ── 30 April 1984
    st.step("lara", "The Justice Minister is shot", "30 April 1984", """
        Rodrigo Lara Bonilla, justice minister under President Betancur, had denounced Escobar in Congress
        and pressed the case against the traffickers. On 30 April 1984 he was shot dead in his car on the
        north side of Bogotá by two men on a motorcycle, one of whom was killed by his bodyguards. Escobar
        and his family left for Panama within days. The government approved extradition at once, and
        Escobar was later indicted for the murder.""",
        date=when(1984, 4, 30), camera={"center": [-77.0, 7.0], "zoom": 5.4},
        entities=[ent("Rodrigo Lara Bonilla", "Q116059", role="justice minister, shot 30 April 1984"),
                  ent("Pablo Escobar", "Q187447", role="ordered the killing"), ent(*COLOMBIA, show=True), ent(*PANAMA, role="Escobar's refuge", show=True)])
    st.state("heartland", active=False)
    for fid in ("bogota",):
        st.state(fid, active=True)
    st.hide("flights2")
    st.put("escobar", start=list(MEDELLIN), at=list(PANAMA_CITY), move="march", via=[(-76.2, 7.4)], mlabel="flees to Panama")
    conj(st)
    st.note(offset(BOGOTA, east=-90_000, north=70_000), "Lara Bonilla killed, 30 April 1984", "death")

    # 6 ── 1985–86
    st.step("extraditables", "The Extraditables", "1985–1986", """
        Extradition became the cartel's main fear. After the government rejected his offer of a surrender
        without extradition, Escobar founded and backed the Extraditables, a campaign of kidnapping and
        killing against judges and officials. In November 1985 guerrillas stormed the Palace of Justice in
        Bogotá, and 98 people died, nearly half the Supreme Court. In late 1986 the court voided the old
        treaty, but President Barco renewed it, and that year he formed the Search Bloc to hunt Escobar.""",
        date=when(1985, end=(1986, 12)), camera={"center": [-74.8, 5.5], "zoom": 6.2},
        entities=[ent("Search Bloc", "Q7441623", role="police unit formed in 1986 to find Escobar"),
                  ent("Pablo Escobar", "Q187447", role="founded the Extraditables"), ent(*COLOMBIA, show=True)])
    st.state("bogota", active=True, state="contested")
    st.state("medellin", active=True)
    st.put("escobar", start=list(PANAMA_CITY), at=list(MEDELLIN), move="march", via=[(-76.6, 8.0)])
    conj(st)
    st.put("searchbloc", start=list(BOGOTA), at=offset(MEDELLIN, east=-6_000, north=4_000), move="march", via=[(-74.9, 5.4)], mlabel="Search Bloc deploys")
    conj(st)

    # 7 ── 18 Aug 1989
    st.step("galan", "Galán is shot at Soacha", "18 August 1989", """
        Luis Carlos Galán, founder of New Liberalism, had denounced Escobar, backed the extradition treaty
        and led the polls for the 1990 presidential election. On 18 August 1989 hired gunmen shot him dead
        at a campaign rally in Soacha, south of Bogotá. The government under Virgilio Barco answered with
        new measures against the cartels, and the investigation into those who ordered the killing remains
        unfinished in the sources.""",
        date=when(1989, 8, 18), camera={"center": [-74.15, 4.6], "zoom": 9.5},
        entities=[ent("Luis Carlos Galán", "Q3046401", role="presidential candidate, killed 18 August 1989"), ent(*COLOMBIA, show=True)])
    for fid in ("soacha", "bogota"):
        st.state(fid, active=True)
    st.hide("searchbloc")
    st.hide("escobar")
    st.note(offset(SOACHA, east=-14_000, north=12_000), "Galán killed at a rally", "death")

    # 8 ── 27 Nov 1989
    st.step("avianca", "Avianca Flight 203", "27 November 1989", """
        On 27 November 1989 a bomb destroyed an Avianca Boeing 727 over Soacha minutes after it left Bogotá
        for Cali. All 107 people on board and three on the ground died. The bomb is said to have been aimed
        at César Gaviria, Galán's successor as candidate, who was not on the plane. Two Americans were
        among the dead, and the US government began to intervene directly. The bombing was ordered by the
        Medellín cartel.""",
        date=when(1989, 11, 27), camera={"center": [-75.0, 4.2], "zoom": 8.0},
        entities=[ent("Avianca Flight 203", "Q2697152", role="airliner bombed 27 November 1989"), ent(*COLOMBIA, show=True)])
    st.state("avianca-site", active=True, state="destroyed")
    st.state("cali", active=True)
    st.note(offset(AVIANCA_SITE, east=-60_000, north=-50_000), "110 dead, 107 aboard", "death")

    # 9 ── 1991
    st.step("catedral", "Surrender to La Catedral", "1991", """
        President Gaviria's government moved against the cartel and then negotiated. The new constitution
        of 1991 prohibited extraditing Colombians, a ban suspected to have been influenced by the traffickers.
        Escobar surrendered that year and was held in La Catedral, a private prison he was said to have
        built to his taste with a football pitch and a waterfall. Reports of his continued crimes from it
        soon reached the press.""",
        date=when(1991), camera={"center": [-75.57, 6.2], "zoom": 10.5},
        entities=[ent("Pablo Escobar", "Q187447", role="surrendered in 1991"), ent("Medellín", "Q48278", role="near the prison"), ent(*COLOMBIA, show=True)])
    st.state("la-catedral", active=True)
    st.put("escobar", start=list(MEDELLIN), at=list(LA_CATEDRAL), move="march")
    conj(st)

    # 10 ── 22 July 1992
    st.step("escape", "The escape", "22 July 1992", """
        On 22 July 1992 the government tried to move Escobar to an ordinary prison. He learned of the plan
        in advance and escaped, and spent the rest of his life evading the police. The Search Bloc,
        trained with US help and numbering over 600 officers selected to resist bribery, renewed its search
        around Medellín, where Escobar still commanded loyal men and the Oficina de Envigado collected his
        debts.""",
        date=when(1992, 7, 22), camera={"center": [-75.57, 6.2], "zoom": 10.5},
        entities=[ent("Search Bloc", "Q7441623", role="renewed the hunt"), ent("Pablo Escobar", "Q187447", role="escaped 22 July 1992")])
    st.state("la-catedral", state="abandoned")
    st.put("escobar", at=offset(LA_CATEDRAL, east=6_000, north=4_000), move="march")
    conj(st)
    st.put("searchbloc", start=offset(MEDELLIN, east=-6_000, north=4_000), at=offset(MEDELLIN, east=-3_000, north=2_000), move="march")

    # 11 ── 1993
    st.step("pepes", "Los Pepes and the manhunt", "January–November 1993", """
        In 1993 a group calling itself Los Pepes, the persecuted by Pablo Escobar, began killing his
        associates and destroying his family's properties; it was financed by the Cali cartel and led by
        the Castaño brothers. Reports describe contacts between it and the Search Bloc, which the police
        director has acknowledged in part. Escobar's family tried to fly to Germany, was turned back and
        stayed in a Bogotá hotel under protection.""",
        date=when(1993, 1, end=(1993, 11)), camera={"center": [-75.2, 5.2], "zoom": 6.4},
        entities=[ent("Los Pepes", "Q1758113", role="anti-Escobar vigilantes, 1993"), ent("Search Bloc", "Q7441623", role="police hunt"),
                  ent(*COLOMBIA, show=True)])
    st.state("cali", active=True)
    st.state("bogota", state="held")
    st.put("searchbloc", at=offset(MEDELLIN, east=0, north=-3_000), move="march")
    conj(st)

    # 12 ── 2 Dec 1993
    st.step("death", "Escobar is killed in Medellín", "2 December 1993", """
        On 1 December, his 44th birthday, Escobar phoned his family in Bogotá from a hiding place; the call
        let police trace him. On 2 December 1993 special forces found him in a house in the Los Olivos
        district of Medellín. A gunfight followed in which he and a bodyguard were killed on a rooftop;
        whether he was shot by the police or took his own life is still argued. Lehder, jailed in the US,
        later served decades there.""",
        date=when(1993, 12, 2), camera={"center": [-75.57, 6.25], "zoom": 11.0},
        entities=[ent("Pablo Escobar", "Q187447", role="killed 2 December 1993"), ent("Search Bloc", "Q7441623", role="found him"),
                  ent("Medellín", "Q48278", role="where he died")])
    st.state("los-olivos", active=True, state="destroyed")
    st.put("escobar", at=list(LOS_OLIVOS), move="march", state="killed")
    st.put("searchbloc", at=offset(LOS_OLIVOS, east=-1_500, north=-1_000), move="attack")

    features = [
        city("medellin", MEDELLIN, "Medellín", name="Medellín", qid="Q48278", kind="city"),
        city("bogota", BOGOTA, "Bogotá", name="Bogotá", kind="city"),
        city("cali", CALI, "Cali", name="Cali", kind="city"),
        city("miami", MIAMI, "Miami", name="Miami", qid="Q8652", kind="port"),
        city("panama-city", PANAMA_CITY, "Panama City", name="Panama City", kind="port"),
        city("managua", MANAGUA, "Managua", name="Managua", kind="city"),
        city("envigado", ENVIGADO, "Envigado", name="Envigado", kind="town"),
        city("puerto-boyaca", PUERTO_BOYACA, "Puerto Boyacá", name="Puerto Boyacá", kind="town"),
        city("puerto-triunfo", PUERTO_TRIUNFO, "Hacienda Nápoles area", name="Puerto Triunfo", kind="town"),
        city("soacha", SOACHA, "Soacha", name="Soacha", kind="town"),
        site("normans-cay", NORMANS_CAY, "Norman's Cay", "Norman's Cay", "Q1999825"),
        site("avianca-site", AVIANCA_SITE, "Avianca 203 crash, 1989", "Avianca Flight 203", "Q2697152"),
        site("la-catedral", LA_CATEDRAL, "La Catedral (site approximate)", "La Catedral", None),
        site("los-olivos", LOS_OLIVOS, "Escobar's last hiding place (approximate)", "Los Olivos, Medellín", None),
        march("andes-lane", "Coca paste from the Andes (reconstructed)", chain(ANDES), route_kind="trade"),
        march("carib-lane", "Colombia to Norman's Cay, 1978–82 (reconstructed)", chain(CARIB), route_kind="trade"),
        march("florida-lane", "Norman's Cay to Florida (reconstructed)", chain(TO_FLORIDA), route_kind="trade"),
        march("central-lane", "Via Panama to Nicaragua (reconstructed)", chain(CENTRAL), route_kind="trade"),
        march("central-north", "Central America to Florida (reconstructed)", chain(CENTRAL_N), route_kind="trade"),
        region("heartland", "extent", "Cartel heartland around Medellín",
               hull(MEDELLIN, ENVIGADO, PUERTO_BOYACA, PUERTO_TRIUNFO, km=12), side="cartel"),
    ]
    return st.doc(
        schema=3, slug="medellin-cartel", kind="trade_route",
        entity={"name": "Pablo Escobar", "wikidata": "Q187447"},  # the cartel (Q1046933) is not in the atlas
        title="The Medellín Cartel, 1976–1993", date_label="1976–1993", year=1976,
        period={"start": {"year": 1976, "month": 5}, "end": {"year": 1993, "month": 12}},
        camera={"center": [-76.0, 14.0], "zoom": 3.3},
        intro="""The Medellín Cartel was a loose confederation of Colombian traffickers based in Medellín, among them
        Pablo Escobar, Carlos Lehder, Gonzalo Rodríguez Gacha and the Ochoa brothers, who scaled up the cocaine
        trade to the United States in the late 1970s and 1980s. This story follows the supply and smuggling
        lanes the sources describe, from Andean coca paste to Norman's Cay in the Bahamas and the Florida
        coast, later through Panama and Nicaragua, and the war the cartel fought with the Colombian state
        over extradition, from the killing of Rodrigo Lara Bonilla in 1984 to Escobar's death in Medellín
        on 2 December 1993. It does not describe methods.""",
        outcome="With Escobar dead and others jailed or killed, the Medellín organisation dissolved by 1993; the trade passed to others.",
        uncertainty="""Every flight and sea lane is a reconstruction: the sources give only endpoints and stopovers (Norman's Cay,
        Panama, Nicaragua, Florida), not tracks. The cartel heartland hull is drawn round named towns. La Catedral and the
        Los Olivos hiding place are approximate points. Sources differ on whether Escobar or Lehder alone bought Norman's Cay,
        on who ordered some killings, and on whether Escobar was shot or killed himself. Lehder's arrest date is not mapped.""",
        legend=[{"swatch": "#7c3aed", "label": "Smuggling lane (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Killing or bombing", "style": "dot"},
                {"swatch": "#7c3aed", "label": "Cartel heartland (approximate)", "style": "fill"}],
        sources=[{"title": "Medellín Cartel — Wikipedia", "url": "https://en.wikipedia.org/wiki/Medell%C3%ADn_Cartel", "kind": "web"},
                 {"title": "Pablo Escobar — Wikipedia", "url": "https://en.wikipedia.org/wiki/Pablo_Escobar", "kind": "web"},
                 {"title": "Carlos Lehder — Wikipedia", "url": "https://en.wikipedia.org/wiki/Carlos_Lehder", "kind": "web"}],
        sides=[{"id": "cartel", "name": "Medellín Cartel", "color": "#7c3aed"},
               {"id": "state", "name": "Colombian state", "color": "#1d4ed8", "polity": {"name": "Colombia", "wikidata": "Q739"}}],
        units=[{"id": "paste", "side": "cartel", "kind": "caravan", "label": "Coca paste"},
               {"id": "flights", "side": "cartel", "kind": "caravan", "label": "Cocaine flights"},
               {"id": "flights2", "side": "cartel", "kind": "caravan", "label": "Central American route"},
               {"id": "escobar", "side": "cartel", "kind": "group", "label": "Pablo Escobar"},
               {"id": "searchbloc", "side": "state", "kind": "army", "label": "Search Bloc"}],
        features=features,
    )
