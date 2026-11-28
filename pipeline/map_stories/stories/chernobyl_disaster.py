"""Chernobyl disaster, 1986-2000 — map story builder (schema 3, event).
Sources: the Wikipedia article "Chernobyl disaster", read through `brief` and `research`
(sections: Safety test, Explosions, Fire containment, Evacuation, Official announcement, Effects,
Construction of the sarcophagus, Area cleanup).
Anchors: the plant, Pripyat, Kyiv, Forsmark from their P625 or OSM points; reconstructed: the plume
regions (the article names Ukraine, Belarus, Russia, Sweden and 'much of Europe' only), the evacuation
road and the zone outlines."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

PLANT = (30.09915, 51.38955)      # P625 Chernobyl NPP
PRIPYAT = (30.05722, 51.40611)    # P625
CHORNOBYL = (30.21956, 51.27055)  # OSM town
KYIV = (30.52361, 50.45)          # P625
SLAVUTYCH = (30.75623, 51.52014)  # OSM town
FORSMARK = (18.16667, 60.40333)   # P625
GOMEL = (31.01317, 52.42389)
MINSK = (27.56182, 53.90247)
BRYANSK = (34.36591, 53.2789)
WARSAW = (21.00672, 52.23196)
VIENNA = (16.3725, 48.20835)
STOCKHOLM = (18.07109, 59.32512)

EVAC = [PRIPYAT, (30.20, 51.05), (30.40, 50.75), (30.52, 50.55)]   # conjectural road line towards Kyiv oblast
USSR = ("Soviet Union", "Q15180")
UKR = ("Ukrainian SSR", "Q133356")
PLANT_E = ("Chernobyl Nuclear Power Plant", "Q215419")
PRIP_E = ("Pripyat", "Q170456")

ZONE10 = hull(PLANT, offset(PLANT, east=9000, north=0), offset(PLANT, east=-9000, north=0),
              offset(PLANT, east=0, north=9000), offset(PLANT, east=0, north=-9000), km=2)
ZONE30 = hull(offset(PLANT, east=28000, north=0), offset(PLANT, east=-28000, north=0),
              offset(PLANT, east=0, north=28000), offset(PLANT, east=0, north=-28000), km=2)
FALLOUT_NEAR = hull(PLANT, GOMEL, BRYANSK, offset(PLANT, east=-40000, north=60000), km=40)
FALLOUT_EU = hull(PLANT, STOCKHOLM, WARSAW, VIENNA, MINSK, km=60)
HOTSPOTS = hull(PLANT, GOMEL, MINSK, BRYANSK, KYIV, km=50)


def build() -> dict:
    st = Story()
    ussr = lambda show=True: ent(*USSR, role="ran the plant", show=show)

    st.step("test", "A safety test planned", "25 April 1986",
            """Reactor 4 of the Chernobyl plant, beside the new town of Pripyat in the Ukrainian SSR, was due to stop for maintenance. Operators meant to use the pause for a test of how long a coasting turbine could power the cooling pumps during a blackout. Earlier tries in 1982, 1984 and 1985 had failed. The programme was treated as a purely electrical exercise, needed no sign-off from the reactor's designers, and required the emergency core cooling to be switched off. A delay and a shift change pushed the test into the night.""",
            date=when(1986, 4, 25), camera={"center": [30.08, 51.395], "zoom": 10.5},
            entities=[ussr(), ent(*UKR, role="republic of the plant", show=True), ent(*PLANT_E, role="site of the test"),
                      ent(*PRIP_E, role="plant town")])
    st.state("plant", active=True)
    st.state("pripyat", active=True)
    st.put("crew", start=list(PLANT), at=list(PLANT))

    st.step("explosion", "The reactor explodes", "26 April 1986, 01:23",
            """The reactor had been brought down to an unstable, low power. When the test ran and the operators pressed the emergency shutdown, a design flaw sent power up instead, to around ten times the normal level on the last reading. Steam explosions tore off the upper shield and ripped through the roof of the building. Burning graphite and fuel were thrown across the site. Two engineers died at once. Instruments could not read the true radiation, and the shift chief assumed the core was still intact.""",
            date=when(1986, 4, 26), camera={"center": [30.09, 51.39], "zoom": 12.5},
            entities=[ussr(), ent(*PLANT_E, role="reactor 4 destroyed")])
    st.state("plant", state="destroyed")
    st.note(offset(PLANT, east=800, north=900), "Reactor 4 destroyed, about 01:23", "event")

    st.step("fire", "Firefighters on the roof", "26 April 1986, night",
            """Ejected debris started at least five fires on the roof of reactor 3, which was still running. The plant's own fire brigade under Lieutenant Volodymyr Pravyk arrived within minutes and had the roof fires out by about 05:00. The men were not told how radioactive the smoke and graphite were, and many received huge doses; Pravyk died two weeks later. The fire inside reactor 4 itself went on burning until 10 May. By evening two people were dead and 52 hospitalised.""",
            date=when(1986, 4, 26), camera={"center": [30.09, 51.39], "zoom": 12.5},
            entities=[ussr(), ent(*PLANT_E, role="fires on the roofs")])
    st.state("plant", state="burning")
    st.put("crew", at=offset(PLANT, east=300, north=300), move="advance")
    st.note(offset(PLANT, east=-1500, north=-1100), "Reactor 4 fire burns until 10 May", "event")

    st.step("evacuation", "Pripyat is emptied", "27 April 1986",
            """Pripyat was not alerted overnight, and Moscow, which ran the plant, told Kyiv little. A government commission led by Boris Shcherbina, with the scientist Valery Legasov, flew in on the evening of the 26th, saw the damage and early in the 27th ordered the town evacuated. Buses came from 14:00 and by 15:00 some 53,000 people had left for the Kyiv region. Residents were told to take documents and food and that they would be away about three days; they never returned to live there.""",
            date=when(1986, 4, 27), camera={"center": [30.3, 50.95], "zoom": 8.2},
            entities=[ussr(), ent(*PRIP_E, role="evacuated", show=True), ent("Valery Legasov", "Q377461", role="head of the investigating commission"),
                      ent("Kyiv", "Q1899", role="reception area")])
    st.state("plant", state="burning")
    st.state("kyiv", active=True)
    st.state("evacroad", active=True, line=chain(EVAC))
    st.hide("crew")
    st.put("evacuees", start=list(PRIPYAT), at=list(EVAC[-1]), move="migrate", via=EVAC[1:-1])
    conj(st)
    st.note(offset(PRIPYAT, east=-150_000, north=40_000), "53,000 leave by 15:00", "event")

    st.step("sweden", "Alarms in Sweden", "28 April 1986",
            """Soviet authorities said nothing, but on the morning of the 28th radiation set off alarms at the Forsmark power plant in Sweden, more than 1,000 km away. Staff first suspected their own reactor; the Swedish radiation authority then judged that the source lay elsewhere. Sweden asked Moscow whether there had been an accident and was denied, until it hinted it would alert the International Atomic Energy Agency. The wind had carried the cloud north-west over Belarus and the Baltic within two days.""",
            date=when(1986, 4, 28), camera={"center": [24.0, 55.5], "zoom": 4.3},
            entities=[ent("Sweden", "Q34", role="first to detect the fallout abroad", show=True), ent("Forsmark Nuclear Power Plant", "Q1575435", role="alarm raised"),
                      ent("Byelorussian SSR", "Q2895", role="downwind"), ussr()])
    st.state("forsmark", active=True)
    st.state("plumenear", active=True, state="infected", area=FALLOUT_NEAR)
    st.state("plumeeu", active=True, state="infected", area=hull(PLANT, FORSMARK, MINSK, WARSAW, km=60))
    st.note(offset(FORSMARK, east=-300_000, north=-120_000), "Forsmark alarms, 28 April", "event")

    st.step("announcement", "Moscow admits an accident", "28–30 April 1986",
            """At 21:02 on 28 April the Soviet evening news read a twenty-second statement: an accident had occurred at Chernobyl, one reactor was damaged, a commission was at work. It was the first time the Soviet Union had publicly acknowledged a nuclear accident. Evacuation had been under way for a day and a half. Moscow still said the May Day parade in Kyiv need not be postponed; on 30 April the Politburo only shortened the celebration to under two hours, while scientists reported normal background in Kyiv.""",
            date=when(1986, 4, 28, end=(1986, 4, 30)), camera={"center": [30.4, 50.8], "zoom": 7.0},
            entities=[ussr(), ent("Kyiv", "Q1899", role="held its May Day celebration"), ent(*UKR, role="republic", show=True)])
    st.state("kyiv", state="held")
    st.state("plumeeu", area=FALLOUT_EU)

    st.step("plume", "Fallout over Europe", "late April – May 1986",
            """The release is put at several hundred times that of the Hiroshima and Nagasaki bombs together. Wind and rain scattered it unevenly over Ukraine, Belarus, western Russia and much of Europe, leaving some 100,000 square kilometres contaminated, mostly in those three countries. The forest just downwind of the plant, the Red Forest, was killed outright. The shaded plume here is a broad reconstruction: the sources trace no exact path, and real deposition was patchy, with isolated hotspots.""",
            date=when(1986, 4, 29, end=(1986, 5, 10)), camera={"center": [22.0, 53.0], "zoom": 3.9},
            entities=[ent(*USSR, role="source of the release", show=True), ent("Byelorussian SSR", "Q2895", role="worst-hit republic", show=True),
                      ent("Ukraine", "Q212", role="site of the plant")])
    st.state("plumeeu", state="peak", area=hull(PLANT, STOCKHOLM, WARSAW, VIENNA, MINSK, km=120))
    st.state("plumenear", state="peak")
    st.state("forsmark", active=True)

    st.step("zone", "Helicopters, sand and a 30 km zone", "May 1986",
            """The evacuation area was widened ten days after the accident, first to a 10 km ring and then to 30 km, and a zone has remained closed ever since. Around 600 pilots flew thousands of sorties dropping more than 5,000 tonnes of sand, lead, clay and boron on the burning core, though later checks found hardly any of it reached the fuel. The fire inside was finally out on 10 May. Molten fuel dripped into the flooded bubbler pools beneath, which spared the site a feared second explosion.""",
            date=when(1986, 5, end=(1986, 5, 10)), camera={"center": [30.1, 51.39], "zoom": 8.6},
            entities=[ussr(), ent(*PLANT_E, role="the stricken plant"), ent(*PRIP_E, role="inside the zone")])
    st.state("zone30", active=True, state="disrupted", area=ZONE30)
    st.state("zone10", active=True, state="disrupted", area=ZONE10)
    st.state("plant", state="held")
    st.hide("evacuees")
    st.put("helicopters", start=list(KYIV), at=offset(PLANT, east=200, north=200), move="advance",
           via=[(30.3, 50.9)])
    conj(st)

    st.step("liquidators", "Liquidators and the sarcophagus", "June–November 1986",
            """More than half a million people worked on the response, many of them conscripted liquidators who got a clean-up medal and often little protection. Land was scraped and sprayed with a sticky fluid to trap dust, and contaminated vehicles were buried or left standing in fields. Design of a concrete and steel shelter began on 20 May, and construction ran from June to late November, with crane drivers in lead-lined cabs. Unit 3 kept working beside it. The shelter was meant to last thirty years.""",
            date=when(1986, 6, end=(1986, 11)), camera={"center": [30.1, 51.39], "zoom": 11.0},
            entities=[ussr(), ent(*PLANT_E, role="entombed in the sarcophagus"), ent("Evgeny Velikhov", "Q4106859", role="commission scientist")])
    st.state("plant", state="recovered")
    st.hide("helicopters")
    st.put("liquidators", start=list(CHORNOBYL), at=offset(PLANT, east=400, north=-200), move="march")
    conj(st)

    st.step("resettle", "Hotspots and resettlement", "1986–1990",
            """Surveys over the following year found isolated fallout hotspots far outside the 30 km zone, mostly in Belarus, Ukraine and Russia, and brought long-term evacuees to 135,000. From 1986 to 2000 the number of people permanently resettled from the worst-contaminated areas almost tripled, to about 350,000. Within fifteen months three quarters of the cleaned land was back under cultivation, although only a third of the emptied villages were resettled. The ruling in Moscow was weakened by the cost and the secrecy; the article links the strain to the Union's end.""",
            date=when(1986, 12, end=(1990, 12)), camera={"center": [30.5, 52.3], "zoom": 5.4},
            entities=[ent(*USSR, role="governing authority", show=True), ent("Byelorussian SSR", "Q2895", role="heavily contaminated", show=True),
                      ent("Ukraine", "Q212", role="contaminated and resettled")])
    st.state("hotspots", active=True, state="disrupted", area=HOTSPOTS)
    st.state("plumeeu", active=False)
    st.state("plumenear", active=False)
    st.state("slavutych", active=True, state="founded")
    st.hide("liquidators")
    st.put("evacuees", start=list(EVAC[-1]), at=list(SLAVUTYCH), move="migrate", via=[(30.55, 51.05)])
    conj(st)

    st.step("legacy", "Shelter fund and closure", "1997–2000",
            """In 1997 an international Chernobyl Shelter Fund was founded to design and pay for a more durable cover for the unstable sarcophagus, which had never been built for long. Slavutych, a new town on the Dnieper marshes with a direct rail link to the plant, took over from Pripyat as home for the staff. Chernobyl's last working reactor was shut on 15 December 2000. Effects on the wider population remain contested: the 2005 Chernobyl Forum projects up to 4,000 eventual deaths, while other studies give far larger figures.""",
            date=when(1997, 1, end=(2000, 12)), camera={"center": [30.4, 51.4], "zoom": 8.4},
            entities=[ent(*UKR, role="state of the closed plant"), ent("Ukraine", "Q212", role="independent owner of the site", show=True),
                      ent("United Nations", "Q1065", role="international assessment")])
    st.state("slavutych", state="held")
    st.state("zone30", state="recovered")
    st.state("plant", state="abandoned")
    st.hide("evacuees")

    features = [
        city("plant", PLANT, "Chernobyl Nuclear Power Plant", name="Chernobyl Nuclear Power Plant", qid="Q215419", kind="site"),
        city("pripyat", PRIPYAT, "Pripyat", name="Pripyat", qid="Q170456", kind="city"),
        city("kyiv", KYIV, "Kyiv", name="Kyiv", qid="Q1899", kind="city"),
        city("forsmark", FORSMARK, "Forsmark", name="Forsmark Nuclear Power Plant", qid="Q1575435", kind="site"),
        city("slavutych", SLAVUTYCH, "Slavutych", name="Slavutych", kind="town"),
        march("evacroad", "Pripyat evacuation, 27 April 1986 (reconstructed)", chain(EVAC), route_kind="road"),
        region("plumenear", "spread", "Plume over Belarus and Ukraine (reconstructed)", FALLOUT_NEAR, side="ussr"),
        region("plumeeu", "spread", "Fallout over Europe (reconstructed)", FALLOUT_EU, side="ussr"),
        region("zone10", "affected", "10 km zone", ZONE10, side="ussr"),
        region("zone30", "affected", "30 km exclusion zone (approximate)", ZONE30, side="ussr"),
        region("hotspots", "affected", "Contaminated hotspot belt (reconstructed)", HOTSPOTS, side="ussr"),
    ]
    return st.doc(
        schema=3, slug="chernobyl-disaster", kind="event",
        entity={"name": "Chernobyl disaster", "wikidata": "Q486"},
        title="The Chernobyl disaster, 1986–2000", date_label="1986–2000", year=1986,
        period={"start": {"year": 1986, "month": 4, "day": 25}, "end": {"year": 2000, "month": 12}},
        camera={"center": [28.0, 52.0], "zoom": 4.6},
        intro="""On 26 April 1986 reactor 4 of the Chernobyl power plant, next to Pripyat in the Ukrainian SSR, exploded during a badly planned safety test. A reactor-design flaw let power surge out of control, and a fire in the graphite core burned for days, throwing radioactive material over the Soviet Union and Europe. This story follows the night of the explosion, the firefighters, the evacuation of Pripyat, the cloud that set off alarms in Sweden before Moscow admitted anything, the sealing of the reactor, the resettlement of hundreds of thousands, and the closing of the plant in 2000. Plume and zone outlines are reconstructions.""",
        outcome="Reactor 4 was sealed in a short-lived shelter, a 30 km zone was closed for good, and about 350,000 people were resettled by 2000.",
        uncertainty="The plume regions, the Pripyat evacuation road, the 10 km and 30 km zone outlines and the hotspot belt are conjectural reconstructions; the sources name countries and the Forsmark alarm but trace no exact paths or borders. Events within the night of 26 April are given to the sources' precision. The full sequence of the second explosion is not reconstructable. Death toll estimates differ widely: 30 undisputed direct deaths, up to 4,000 projected by the Chernobyl Forum, far more in other studies.",
        legend=[{"swatch": "#b91c1c", "label": "Fallout (reconstructed)", "style": "fill"},
                {"swatch": "#d97706", "label": "Exclusion zones and hotspots", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Evacuation road (reconstructed)", "style": "line"}],
        sources=[{"title": "Chernobyl disaster — Wikipedia", "url": "https://en.wikipedia.org/wiki/Chernobyl_disaster", "kind": "web"}],
        sides=[{"id": "ussr", "name": "Soviet Union", "color": "#b91c1c", "polity": {"name": USSR[0], "wikidata": USSR[1]}}],
        units=[{"id": "crew", "side": "ussr", "kind": "group", "label": "Plant crew and firefighters"},
               {"id": "evacuees", "side": "ussr", "kind": "group", "label": "Evacuees from Pripyat"},
               {"id": "helicopters", "side": "ussr", "kind": "group", "label": "Helicopter crews"},
               {"id": "liquidators", "side": "ussr", "kind": "group", "label": "Liquidators"}],
        features=features,
    )
