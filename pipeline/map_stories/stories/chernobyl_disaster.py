"""Chernobyl disaster, 1986-2000 — map story builder (schema 3, event).
Sources: the Wikipedia article "Chernobyl disaster", read through `brief` and `research`
(sections: Safety test, Explosions, Fire containment, Evacuation, Official announcement, Effects,
Construction of the sarcophagus, Area cleanup).
Anchors: the plant, Pripyat, Kyiv, Forsmark from their P625 or OSM points; reconstructed: the plume
regions (the article names Ukraine, Belarus, Russia, Sweden and 'much of Europe' only), the evacuation
road and the zone outlines."""
import math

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

EVAC = [PRIPYAT, (30.20, 51.05), (30.30, 50.85)]   # conjectural road line south into Kyiv oblast (the towns are not named)
USSR = ("Soviet Union", "Q15180")
UKR = ("Ukrainian SSR", "Q133356")
PLANT_E = ("Chernobyl Nuclear Power Plant", "Q215419")
PRIP_E = ("Pripyat", "Q170456")

def _disc(radius_m: float) -> list:
    """A round zone: 16 points on a circle round the plant, buffered by 2 km."""
    return hull(*[offset(PLANT, east=radius_m * math.cos(i * math.pi / 8), north=radius_m * math.sin(i * math.pi / 8))
                  for i in range(16)], km=2)


ZONE10 = _disc(8000)
ZONE30 = _disc(28000)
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
            """The reactor had been brought down to an unstable, low power. When the test ran and the operators pressed the emergency shutdown, a design flaw sent power up instead, to around ten times the normal level on the last reading. Steam explosions tore off the upper shield and ripped through the roof of the building. Burning graphite and fuel were thrown across the site. The explosions killed two engineers. Instruments could not read the true radiation, and the shift chief assumed the core was still intact.""",
            date=when(1986, 4, 26), camera={"center": [30.09, 51.39], "zoom": 12.5},
            entities=[ussr(), ent(*PLANT_E, role="reactor 4 destroyed")])
    st.state("plant", state="destroyed")
    st.note(offset(PLANT, east=800, north=900), "Reactor 4 destroyed, about 01:23", "event")

    st.step("fire", "Firefighters on the roof", "26 April 1986, night",
            """Ejected debris started at least five fires on the roof of reactor 3, which was still running. The plant's own fire brigade under Lieutenant Volodymyr Pravyk arrived shortly after, and the roof fires were out by 05:00. The men were not told how radioactive the smoke and debris were, though one fireman, Anatoli Zakharov, later said they knew; many received high doses, and Pravyk died of radiation sickness two weeks later. The fire inside reactor 4 itself went on burning until 10 May. By evening two people were dead and 52 hospitalised.""",
            date=when(1986, 4, 26), camera={"center": [30.09, 51.39], "zoom": 12.5},
            entities=[ussr(), ent(*PLANT_E, role="fires on the roofs")])
    st.state("plant", state="burning")
    st.put("crew", at=offset(PLANT, east=300, north=300), move="advance")
    st.note(offset(PLANT, east=-1500, north=-1100), "Reactor 4 fire burns until 10 May", "event")

    st.step("evacuation", "Pripyat is emptied", "27 April 1986",
            """Pripyat was not alerted overnight, and since the plant was run from Moscow, the Ukrainian government in Kyiv got no prompt word of the accident. While a state commission under Boris Shcherbina was expected, a commission headed by the scientist Valery Legasov, with Evgeny Velikhov among its members, reached the plant on the evening of the 26th, saw the damage and early on the 27th ordered the town evacuated. Buses came from 14:00 and by 15:00 some 53,000 people had left for the Kyiv region. Residents were told to take documents and food and that they would be away about three days; they never returned to live there.""",
            date=when(1986, 4, 27), camera={"center": [30.3, 50.95], "zoom": 8.2},
            entities=[ussr(), ent(*PRIP_E, role="evacuated", show=True), ent("Valery Legasov", "Q377461", role="head of the investigating commission"),
                      ent("Kyiv", "Q1899", role="seat of the Ukrainian government"),
                      ent("Evgeny Velikhov", "Q4106859", role="commission member")])
    st.state("plant", state="burning")
    st.state("kyiv", active=True)
    st.state("evacroad", active=True, line=chain(EVAC))
    st.hide("crew")
    st.put("evacuees", start=list(PRIPYAT), at=list(EVAC[-1]), move="migrate", via=EVAC[1:-1])
    conj(st)
    st.note(offset(EVAC[1], east=-30_000, north=0), "53,000 leave by 15:00", "event")

    st.step("sweden", "Alarms in Sweden", "28 April 1986",
            """Soviet authorities said nothing, but on the morning of the 28th radiation set off alarms at the Forsmark power plant in Sweden, more than 1,000 km away. Workers reported it to the Swedish Radiation Safety Authority, which judged that the radiation came from elsewhere. Sweden asked Moscow whether there had been an accident and was denied, until it hinted it would alert the International Atomic Energy Agency. Wind dispersed the fallout over Belarus as well as much of Europe.""",
            date=when(1986, 4, 28), camera={"center": [24.0, 55.5], "zoom": 4.3},
            entities=[ent("Sweden", "Q34", role="first to detect the fallout abroad", show=True), ent("Forsmark Nuclear Power Plant", "Q1575435", role="alarm raised"),
                      ent("Byelorussian SSR", "Q2895", role="downwind"), ussr()])
    st.state("forsmark", active=True)
    st.state("plumenear", active=True, state="infected", area=FALLOUT_NEAR)
    st.state("plumeeu", active=True, state="infected", area=hull(PLANT, FORSMARK, MINSK, WARSAW, km=60))
    st.note(offset(FORSMARK, east=-300_000, north=-120_000), "Forsmark alarms, 28 April", "event")

    st.step("announcement", "Moscow admits an accident", "28–30 April 1986",
            """At 21:02 on 28 April the Soviet evening news read a twenty-second statement: an accident had occurred at Chernobyl, one reactor was damaged, a commission was at work. It was the first time the Soviet Union had publicly acknowledged a nuclear accident. Evacuation had been under way for a day and a half. Moscow still said the May Day celebrations in Kyiv need not be postponed; on 30 April the Politburo only shortened the celebration to under two hours, while scientists reported normal background in Kyiv.""",
            date=when(1986, 4, 28, end=(1986, 4, 30)), camera={"center": [30.4, 50.8], "zoom": 7.0},
            entities=[ussr(), ent("Kyiv", "Q1899", role="held its May Day celebration"), ent(*UKR, role="republic", show=True)])
    st.state("kyiv", state="held")
    st.state("plumeeu", area=FALLOUT_EU)

    st.step("plume", "Fallout over Europe", "late April – May 1986",
            """The release is estimated at about 400 times the radioactive material of the Hiroshima and Nagasaki bombings combined. Wind dispersed it over Ukraine, Belarus, Russia and much of Europe, contaminating roughly 100,000 square kilometres of land, mostly in those three countries. The forest immediately downwind of the plant, since known as the Red Forest, was killed outright by acute radiation.""",
            date=when(1986, 4, 29, end=(1986, 5, 10)), camera={"center": [22.0, 53.0], "zoom": 3.9},
            entities=[ent(*USSR, role="source of the release", show=True), ent("Byelorussian SSR", "Q2895", role="heavily contaminated republic", show=True),
                      ent(*UKR, role="republic of the plant")])
    st.state("plumeeu", state="peak", area=hull(PLANT, STOCKHOLM, WARSAW, VIENNA, MINSK, km=120))
    st.state("plumenear", state="peak")
    st.state("forsmark", active=True)

    st.step("zone", "Helicopters, sand and a 30 km zone", "May 1986",
            """Talks on clearing a 10 km zone began the day after the Pripyat evacuation, and ten days after the accident the evacuation area was widened to 30 km; an exclusion zone has remained ever since. Around 600 pilots flew thousands of sorties dropping more than 5,000 tonnes of sand, lead, clay and boron on the burning reactor, though it was later found that virtually none of it reached the core. The fire inside burned until 10 May. Molten fuel pooling beneath the reactor raised fears that, on reaching the water of the bubbler pools below, it would spread more contamination or even cause another explosion; instead it dripped harmlessly into the flooded pools before they could be drained.""",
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
            """More than 500,000 people took part in the response; the clean-up workers, known as liquidators, got a special medal and worked under poor conditions, uninformed and with little protection. Helicopters sprayed contaminated land with a sticky fluid to trap dust, and contaminated vehicles were buried in trenches or left standing in a field. Design of a concrete and steel shelter began on 20 May, and construction ran from June to late November, with crane drivers in lead-lined cabs and a thick shielding wall to protect the workers in reactor 3 next door. The shelter was meant to last only thirty years.""",
            date=when(1986, 6, end=(1986, 11)), camera={"center": [30.1, 51.39], "zoom": 11.0},
            entities=[ussr(), ent(*PLANT_E, role="entombed in the sarcophagus")])
    st.state("plant", state="recovered")
    st.hide("helicopters")
    st.put("liquidators", start=list(CHORNOBYL), at=offset(PLANT, east=400, north=-200), move="march")
    conj(st)

    st.step("resettle", "Hotspots and resettlement", "1986–1990",
            """Surveys over the following year found isolated fallout hotspots outside the zone, which eventually brought the long-term evacuees to 135,000 in all. From 1986 to 2000 the number of people permanently resettled from the worst-contaminated areas almost tripled, to about 350,000. Within fifteen months three quarters of the land was under cultivation, although only a third of the evacuated villages were resettled. The cost of the disaster added to the economic strain that hastened the dissolution of the Soviet Union, and the government's cover-up became a catalyst for glasnost.""",
            date=when(1986, 12, end=(1990, 12)), camera={"center": [30.5, 52.3], "zoom": 5.4},
            entities=[ent(*USSR, role="governing authority", show=True), ent("Byelorussian SSR", "Q2895", role="heavily contaminated", show=True),
                      ent(*UKR, role="contaminated and resettled")])
    st.state("hotspots", active=True, state="disrupted", area=HOTSPOTS)
    st.state("plumeeu", active=False)
    st.state("plumenear", active=False)
    st.state("slavutych", active=True, state="founded")
    st.hide("liquidators")
    st.put("evacuees", start=list(EVAC[-1]), at=list(SLAVUTYCH), move="migrate", via=[(30.55, 51.05)])
    conj(st)

    st.step("legacy", "Shelter fund and closure", "1997–2000",
            """In 1997 the international Chernobyl Shelter Fund was founded at the G8 summit in Denver to design and build a more permanent cover for the unstable sarcophagus, which had never been meant to last long. Slavutych, a new town across the Dnieper marshes with a direct rail link to the plant, took over from Pripyat as home for the staff. Chernobyl's last working reactor was shut on 15 December 2000. Effects on the wider population remain contested: the Chernobyl Forum in 2005 projected up to 4,000 eventual deaths among the roughly 600,000 people most exposed, while other assessments range from a few thousand to tens of thousands of cancer deaths.""",
            date=when(1997, 1, end=(2000, 12)), camera={"center": [30.4, 51.4], "zoom": 8.4},
            entities=[ent("Ukraine", "Q212", role="independent owner of the site", show=True),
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
        intro="""On 26 April 1986 reactor 4 of the Chernobyl power plant, next to Pripyat in the Ukrainian SSR, exploded during a safety test. A reactor-design flaw let power surge out of control, and a fire in the graphite core burned for days, throwing radioactive material over the Soviet Union and Europe. This story follows the night of the explosion, the firefighters, the evacuation of Pripyat, the cloud that set off alarms in Sweden before Moscow admitted anything, the sealing of the reactor, the resettlement of hundreds of thousands, and the closing of the plant in 2000. Plume and zone outlines are reconstructions.""",
        outcome="Reactor 4 was sealed in a shelter meant to last only thirty years, an exclusion zone has remained round the plant ever since, and about 350,000 people had been permanently resettled by 2000.",
        uncertainty="The plume regions, the Pripyat evacuation road, the 10 km and 30 km zone outlines and the hotspot belt are conjectural reconstructions, not traced paths or surveyed borders. The precise sequence that destroyed the reactor cannot be reconstructed, and the second, larger explosion is variously explained as burning hydrogen, a thermal explosion (Konstantin Checherov, 1998) or a brief nuclear fizzle (Sergei Pakhomov and Yuri Dubasov, 2009); De Geer, Persson and Rodhe (2017) judged a fizzle the more probable cause of the first explosion. Accounts of the first evacuation differ: a 10 km zone set up 36 hours after the accident with about 49,000 people evacuated at first, or 53,000 people evacuated to the Kyiv region by 15:00 on 27 April, with talks on clearing the 10 km zone only the next day. The sarcophagus is said to have been built from June to late November 1986, and also to have been completed in December 1986. The only undisputed direct deaths are two engineers killed by the explosions and 28 workers and responders who died of acute radiation syndrome within three months. Long-term estimates range from up to 4,000 deaths in Ukraine, Belarus and Russia, the United Nations figure, to 16,000 across Europe; the Chernobyl Forum (2005) projects up to 4,000 among the roughly 600,000 people most exposed, other assessments a few thousand to tens of thousands of cancer deaths, and a few widely disputed studies hundreds of thousands.",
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
