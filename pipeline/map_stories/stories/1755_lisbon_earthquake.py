"""1755 Lisbon earthquake — map story builder (schema 3, event).
Sources: the Wikipedia article 1755 Lisbon earthquake, read through `brief` and `research`.
Anchors: towns and the Ribeira Palace from their P625 or the places tool; the epicentre is the Wikidata point
(about 200 km WSW of Cape St Vincent). Reconstructed: the tsunami lines, the shaking and wave regions, the
Lisbon fire area (hulls around named places)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

EPI = (-11.0, 36.0)          # Wikidata P625; epicentre debated (Gorringe Ridge vs Cape St Vincent fault)
LISBON = (-9.139, 38.708)
RIBEIRA = (-9.137, 38.707)
AJUDA = (-9.200, 38.705)
FARO = (-7.935, 37.016)
LAGOS = (-8.673, 37.103)
SAGRES = (-8.942, 37.008)
SETUBAL = (-8.893, 38.524)
CADIZ = (-6.298, 36.535)
CEUTA = (-5.3, 35.887)
MAZAGAN = (-8.499, 33.230)
MEKNES = (-5.55, 33.883)    # DB point of Meknes (Q178663); (-5.0, 34.08) was the quake's P625, at Fez
FUNCHAL = (-16.909, 32.650)
PDELGADA = (-25.669, 37.739)
SALAMANCA = (-5.664, 40.965)
CORNWALL = (-5.0, 50.1)
KINSALE = (-8.523, 51.706)
GALWAY = (-9.049, 53.272)
BARBADOS = (-59.55, 13.17)
MARTINIQUE = (-61.0, 14.65)
PORTUGAL = ("Kingdom of Portugal", "Q45670")

TS_LISBON = [EPI, (-10.2, 37.6), (-9.6, 38.5), LISBON]
TS_CADIZ = [EPI, (-8.0, 35.9), CADIZ]
TS_MOROCCO = [EPI, (-9.8, 34.5), MAZAGAN]
TS_NORTH = [EPI, (-11.5, 42.0), (-10.5, 47.0), (-7.5, 50.0), CORNWALL]
TS_IRELAND = [(-10.5, 47.0), (-11.0, 51.0), KINSALE]
TS_WEST = [EPI, (-30.0, 30.0), (-45.0, 22.0), (-58.0, 14.5), BARBADOS]
TS_AZORES = [EPI, (-18.0, 36.5), PDELGADA]
# Hand-drawn rings (a convex hull here spread the waves over inland Alentejo and Galicia).
COAST_STRIP = [[-9.60, 38.82], [-9.45, 38.40], [-9.05, 37.95], [-8.98, 37.50], [-9.12, 36.95], [-8.60, 36.97],
               [-8.00, 36.90], [-7.40, 37.10], [-7.40, 37.25], [-7.95, 37.10], [-8.60, 37.18], [-8.78, 37.22],
               [-8.68, 37.45], [-8.72, 37.95], [-8.78, 38.55], [-9.08, 38.78], [-9.40, 38.85]]
ATLANTIC_BAND = [[-18.0, 32.2], [-16.2, 32.3], [-10.4, 35.5], [-9.9, 37.2], [-10.0, 42.9], [-9.0, 44.3],
                 [-5.8, 48.2], [-4.8, 49.9], [-4.9, 50.2], [-5.8, 50.3], [-8.4, 51.8], [-9.8, 51.42],
                 [-10.7, 51.8], [-10.7, 52.15], [-9.95, 52.6], [-9.0, 53.3], [-11.0, 53.6], [-12.5, 51.0],
                 [-13.2, 45.0], [-13.8, 38.5], [-18.5, 33.0]]


def build() -> dict:
    st = Story()
    ents = [ent(*PORTUGAL, role="the country whose capital was destroyed", show=True)]

    st.step("epicentre", "Morning of All Saints", "1 November 1755, about 09:40", """On the feast of All Saints
        a great earthquake struck from beneath the Atlantic off south-western Portugal. The epicentre is placed
        roughly 200 km west-south-west of Cape St Vincent, though its exact position has long been argued: early
        hypotheses favoured the Gorringe Ridge, until tsunami simulations required a location nearer the Portuguese
        shore, and a 1992 survey found a thrust fault south-west of Cape St Vincent that may have caused it.
        Seismologists put the magnitude at 7.7 or more. Contemporary reports say the shaking lasted three and a half
        to six minutes, and candles had been lit for the holiday in homes and churches across Lisbon.""",
            date=when(1755, 11, end=(1755, 11)), camera={"center": [-9.5, 37.5], "zoom": 5.0}, entities=ents)
    st.state("epicentre", active=True, state="peak")
    st.state("shaking", active=True, state="peak")

    st.step("lisbon-shock", "Lisbon shaken", "1 November 1755, morning", """Lisbon was a city of about
        200,000 people. Contemporary reports speak of fissures five metres wide in the centre, and survivors ran to
        the open space of the docks along the Tagus. In all, 85 percent of the city's buildings were destroyed,
        among them famous palaces and libraries and most examples of Portugal's Manueline architecture. The Royal Ribeira Palace
        beside the river fell to the earthquake and tsunami, and with it the royal library of 70,000 volumes; the
        royal archives, with the records of Vasco da Gama and other early navigators, disappeared too.""",
            date=when(1755, 11, end=(1755, 11)), camera={"center": [-9.14, 38.72], "zoom": 10.5}, entities=ents)
    st.state("lisbon", active=True, state="burning")
    st.state("shaking", active=False)
    st.state("ribeira", active=True, state="destroyed")

    st.step("tsunami-tagus", "The sea withdraws", "1 November 1755, some forty minutes after the shock",
            """From the docks the survivors watched the sea recede, laying bare a plain of mud littered with lost
        cargo and shipwrecks. About forty minutes after the shock a tsunami engulfed the harbour and the downtown
        area, rushing up the Tagus so fast that riders on horseback had to gallop to higher ground for fear of
        being carried away. Two more waves followed.""",
            date=when(1755, 11, end=(1755, 11)), camera={"center": [-10.0, 37.5], "zoom": 6.0}, entities=ents)
    st.state("ts-lisbon", active=True, line=chain(TS_LISBON))
    st.state("tsunami-iberia", active=True, state="flooded")

    st.step("fire", "Firestorm", "1 November 1755", """The candles lit for All Saints in homes and
        churches were knocked over, starting a fire that grew into a firestorm; it burned for hours in the city,
        asphyxiating people up to 30 metres from the blaze. Several buildings that had suffered little in the
        shock were destroyed by the fire. The new Tagus opera house, opened seven months earlier, burned to the
        ground, and the Royal Hospital of All Saints in the Rossio was consumed with hundreds of its patients.""",
            date=when(1755, 11, end=(1755, 11)), camera={"center": [-9.14, 38.72], "zoom": 11.0}, entities=ents)
    st.state("fire-area", active=True, state="burning",
             area=hull((-9.155, 38.705), (-9.125, 38.705), (-9.13, 38.725), (-9.15, 38.725), km=0.5))

    st.step("algarve", "Algarve and the Portuguese coast", "1 November 1755", """South of Lisbon the tsunami
        destroyed some coastal fortresses of the Algarve, and almost all its coastal towns and villages were
        heavily damaged. At Lagos the waves reached the top of the city walls. Faro was the exception, protected by
        the sandy banks of the Ria Formosa. Peniche, Cascais and Setúbal were affected too, and inland the shock
        destroyed part of the castle walls and towers of Covilhã and damaged buildings as far away as Salamanca in
        Spain.""",
            date=when(1755, 11, end=(1755, 11)), camera={"center": [-8.3, 38.0], "zoom": 6.3}, entities=ents)
    st.state("tsunami-iberia", active=False)
    st.state("fire-area", active=False)
    st.state("lagos", active=True, state="flooded")
    st.state("faro", active=True, state="held")
    st.state("setubal", active=True, state="disrupted")
    st.state("salamanca", active=True, state="disrupted")

    st.step("andalusia-morocco", "Cádiz, Ceuta and Morocco", "1 November 1755", """The waves swept the Atlantic coast
        of Andalusia and damaged Cádiz. Ceuta, ceded by Portugal to Spain in 1668, and Mazagan, then still
        Portuguese, saw the tsunami hit their coastal fortifications hard, in places going over them and flooding
        the harbour area. Accounts speak of waves as tall as 20 metres along the North African coast. Perhaps 10,000 people died in Morocco,
        though a 2009 study found the reports vague and hard to separate from other local tremors.""",
            date=when(1755, 11, end=(1755, 11)), camera={"center": [-7.0, 35.2], "zoom": 6.0}, entities=ents)
    st.state("ts-cadiz", active=True, line=chain(TS_CADIZ))
    st.state("ts-morocco", active=True, line=chain(TS_MOROCCO))
    st.state("cadiz", active=True, state="flooded")
    st.state("ceuta", active=True, state="flooded")
    st.state("mazagan", active=True, state="flooded")

    st.step("islands", "Madeira and the Azores", "1 November 1755", """Funchal and many smaller settlements on Madeira
        suffered significant damage. In the Azores almost all the ports took most of their damage from the
        tsunami, with the sea running about 150 metres inland.""",
            date=when(1755, 11, end=(1755, 11)), camera={"center": [-20.0, 35.5], "zoom": 4.2}, entities=ents)
    st.state("ts-azores", active=True, line=chain(TS_AZORES))
    st.state("funchal", active=True, state="flooded")
    st.state("pdelgada", active=True, state="flooded")

    st.step("north-atlantic", "Cornwall, Ireland and the Americas", "1 November 1755", """Far to the north a wave of
        about three metres struck Cornwall. At Galway part of the Spanish Arch in the city wall was destroyed,
        Aughinish Island in County Clare was cut off, and at Kinsale vessels spun in the harbour while water
        poured into the marketplace. Across the ocean the tsunami reached Martinique and Barbados, and a 2015
        finding places damaging waves on the coast of Brazil too. The shaking was felt as far as Finland.""",
            date=when(1755, 11, end=(1755, 11)), camera={"center": [-15.0, 42.0], "zoom": 3.4}, entities=ents)
    st.state("ts-north", active=True, line=chain(TS_NORTH))
    st.state("ts-ireland", active=True, line=chain(TS_IRELAND))
    st.state("cornwall", active=True, state="flooded")
    st.state("kinsale", active=True, state="flooded")
    st.state("galway", active=True, state="flooded")
    st.state("tsunami-atlantic", active=True, state="flooded")

    st.step("relief", "Bury the dead", "November 1755", """The royal family had left the city after dawn Mass and
        survived; King Joseph I afterwards feared walls and the court lived in tents on the hills of Ajuda. The
        minister later known as the Marquis of Pombal is reported to have answered, "Bury the dead and heal the
        living". Firefighters were sent against the flames, and teams of workers and citizens were ordered to
        remove the corpses before disease could spread; against custom and the wishes of the Church, many were
        buried at sea beyond the mouth of the Tagus. The army was deployed to keep order, gallows went up to deter
        looters and more than thirty people were publicly executed, and able-bodied residents were kept from
        fleeing and pressed into the relief work.""",
            date=when(1755, 11, end=(1755, 11)), camera={"center": [-9.17, 38.71], "zoom": 11.0},
            entities=ents + [ent("Marquis of Pombal", "Q319511", role="minister who ran the relief")])
    st.state("tsunami-atlantic", active=False)
    st.state("ajuda", active=True, state="founded")
    st.state("lisbon", state="disrupted")

    st.step("aftershocks", "Later quakes and Meknes", "18 to 27 November 1755", """Further tremors followed. A
        2009 study found contemporary reports of the 1 November event vague and hard to separate from reports of
        another local series of earthquakes on 18 and 19 November. On 27 November an earthquake of magnitude 6.5
        to 7.0 devastated Fez and Meknes in Morocco, killing at least 15,000 people in the two cities; once
        regarded as an aftershock, it probably ruptured a separate fault. For the 1 November earthquake and the
        fires and tsunami that followed, the economic historian Álvaro Pereira put the dead in Portugal, Spain and
        Morocco at 40,000 to 50,000.""",
            date=when(1755, 11, end=(1755, 11)),
            camera={"center": [-7.0, 36.0], "zoom": 5.0},
            entities=ents + [ent("1755 Meknes earthquake", "Q115809087", role="separate Moroccan quake", show=False)])
    st.state("meknes", active=True, state="destroyed")

    st.step("rebuild", "A new Baixa", "4 December 1755 and after", """On 4 December the chief engineer Manuel da Maia
        presented four options, from abandoning Lisbon to building a new city. The cheapest rebuilt the old streets
        from recycled materials; the boldest razed the whole Baixa quarter and laid out new streets freely. The king
        and his minister chose the last. Within a year the debris was cleared, and the ruins of the Carmo Convent
        were kept as a reminder.""",
            date=when(1755, 12, end=(1755, 12)), camera={"center": [-9.14, 38.72], "zoom": 11.5},
            entities=ents + [ent("Marquis of Pombal", "Q319511", role="drove the rebuilding")])
    st.state("lisbon", state="recovered")

    st.step("legacy", "A shock to Europe", "1755 onward", """The disaster was debated by Enlightenment thinkers,
        Voltaire among them, and fed arguments about theodicy. It sharpened political tensions in Portugal and
        profoundly disrupted its empire. Because it was the first earthquake studied scientifically for its effects over a
        wide area, it is counted as the birth of modern seismology and earthquake engineering.""",
            date=when(1755, 12, end=(1755, 12)), camera={"center": [-12.0, 40.0], "zoom": 3.6},
            entities=ents + [ent("Voltaire", "Q9068", role="philosophical response")])

    features = [
        site("epicentre", EPI, "Epicentre (approx.)", "Epicentre", None),
        city("lisbon", LISBON, "Lisbon", name="Lisbon", qid="Q597", kind="port"),
        site("ribeira", RIBEIRA, "Ribeira Palace", "Ribeira Palace", "Q1939953"),
        city("ajuda", AJUDA, "Ajuda", name="Ajuda", kind="site"),
        city("faro", FARO, "Faro", name="Faro", qid="Q159457", kind="port"),
        city("lagos", LAGOS, "Lagos", name="Lagos", kind="port"),
        city("setubal", SETUBAL, "Setúbal", name="Setúbal", kind="port"),
        city("salamanca", SALAMANCA, "Salamanca", name="Salamanca", qid="Q15695", kind="city"),
        city("cadiz", CADIZ, "Cádiz", name="Cádiz", qid="Q15682", kind="port"),
        city("ceuta", CEUTA, "Ceuta", name="Ceuta", qid="Q5823", kind="port"),
        city("mazagan", MAZAGAN, "Mazagan", name="Mazagan", kind="port"),
        city("meknes", MEKNES, "Meknes", name="Meknes", qid="Q178663", kind="city"),
        city("funchal", FUNCHAL, "Funchal", name="Funchal", kind="port"),
        city("pdelgada", PDELGADA, "Azores ports", name="Azores", qid="Q25263", kind="port"),
        city("cornwall", CORNWALL, "Cornwall", name="Cornwall", qid="Q23148", kind="port"),
        city("kinsale", KINSALE, "Kinsale", name="Kinsale", kind="port"),
        city("galway", GALWAY, "Galway", name="Galway", qid="Q129610", kind="port"),
        march("ts-lisbon", "Tsunami toward Lisbon", sea_chain(TS_LISBON), route_kind="voyage"),
        march("ts-cadiz", "Tsunami toward Cádiz", sea_chain(TS_CADIZ), route_kind="voyage"),
        march("ts-morocco", "Tsunami toward Morocco", sea_chain(TS_MOROCCO), route_kind="voyage"),
        march("ts-azores", "Tsunami toward the Azores", sea_chain(TS_AZORES), route_kind="voyage"),
        march("ts-north", "Tsunami toward Cornwall", sea_chain(TS_NORTH), route_kind="voyage"),
        march("ts-ireland", "Tsunami toward Ireland", sea_chain(TS_IRELAND), route_kind="voyage"),
        region("shaking", "affected", "Area of strong shaking",
               hull(EPI, (-8.0, 40.8), (-5.0, 38.0), (-6.0, 34.5), km=40), side="q"),
        region("fire-area", "front", "Lisbon fire area",
               hull((-9.155, 38.705), (-9.125, 38.705), (-9.13, 38.725), (-9.15, 38.725), km=0.5), side="q"),
        region("tsunami-iberia", "spread", "Tsunami on the Iberian coast", COAST_STRIP, side="q"),
        region("tsunami-atlantic", "affected", "Atlantic waves", ATLANTIC_BAND, side="q"),
    ]
    return st.doc(
        schema=3, slug="1755-lisbon-earthquake", kind="event",
        entity={"name": "1755 Lisbon earthquake", "wikidata": "Q191055"},
        title="The 1755 Lisbon earthquake, tsunami and fires", date_label="November 1755", year=1755,
        period={"start": {"year": 1755, "month": 11}, "end": {"year": 1755, "month": 12}},
        camera={"center": [-12.0, 38.0], "zoom": 4.0},
        intro="""On the morning of 1 November 1755, All Saints' Day, a great earthquake of magnitude 7.7 or more
            shook Iberia and north-west Africa from an epicentre in the Atlantic about 200 km west-south-west of
            Cape St Vincent. Some forty minutes later a tsunami entered the Tagus, and fires then burned much of
            Lisbon. Waves ran along the coasts of Portugal, Spain and Morocco and out across the Atlantic, from
            Cornwall and Ireland to Barbados. The economic historian Álvaro Pereira estimated that 30,000 to 40,000
            people died in Lisbon, and a further 10,000 may have died in Morocco. This story replays the shock, the
            waves, the fires and the rebuilding.""",
        outcome="""Lisbon lost 85 percent of its buildings and its royal archives and was rebuilt on a new plan,
            while the event shaped Enlightenment debate and early seismology.""",
        uncertainty="""The epicentre, the tsunami lines and the shaking and wave regions are reconstructions placed
            where the reported damage implies. The epicentre's exact position is debated: early hypotheses put it on
            the Gorringe Ridge, but tsunami simulations require a location nearer the Portuguese shore, and a
            thrust fault found south-west of Cape St Vincent in 1992 may have caused the quake. Death tolls are estimates, and a 2009 study
            found contemporary reports of the 1 November event vague and hard to separate from reports of a local
            series of earthquakes on 18 and 19 November. The Meknes earthquake of 27 November was once taken for an
            aftershock of 1 November and misdated to 18 November. Shaking in Greenland and the Caribbean is reported
            only by some sources, and the waves on the Brazilian coast rest on a 2015 finding. The fire area is a
            sketch.""",
        legend=[{"swatch": "#b91c1c", "label": "Shaking and fire", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Tsunami line (reconstructed)", "style": "line"}],
        sources=[{"title": "1755 Lisbon earthquake — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/1755_Lisbon_earthquake", "kind": "web"}],
        sides=[{"id": "q", "name": "The disaster", "color": "#b91c1c"}],
        units=[],
        features=features,
    )
