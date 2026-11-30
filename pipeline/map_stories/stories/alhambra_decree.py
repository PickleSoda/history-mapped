"""The Alhambra Decree and the dispersal of Spain's Jews, 1492-1500 (with the later revocation) - map story builder (schema 3, migration).
Sources: Wikipedia "Alhambra Decree" (lead, Ferdinand and Isabella, Dispersal, Conversions, Modern Spanish policy, European context)
and "Manuel I of Portugal" (Religious policy), read through `brief` and `research`.
Anchors: city points from Wikidata P625. Reconstructed: every exile route, the four refuge areas, the paths of the groups.
Left out: any emigration to the Americas or across the Pacific; story ends 1992."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region

# places (lon, lat) from Wikidata P625 (research)
GRANADA = (-3.6, 37.175)
TOLEDO = (-4.033, 39.867)
SEVILLE = (-5.995, 37.389)
ZARAGOZA = (-0.883, 41.65)
VALENCIA = (-0.376, 39.47)
BARCELONA = (2.177, 41.383)
CADIZ = (-6.298, 36.535)
ELVAS = (-7.163, 38.88)
LISBON = (-9.139, 38.708)
ASILAH = (-6.038, 35.462)
FEZ = (-5.003, 34.043)
TLEMCEN = (-1.317, 34.883)
ORAN = (-0.633, 35.697)
TANGIER = (-5.804, 35.769)
NAPLES = (14.249, 40.836)
ROME = (12.483, 41.893)
FERRARA = (11.618, 44.839)
SALONICA = (22.936, 40.640)
IZMIR = (27.138, 38.413)
CONSTANTINOPLE = (28.976, 41.012)

R_PORT = [TOLEDO, (-5.6, 39.4), ELVAS]
R_PORT2 = [ELVAS, (-8.2, 38.95), (-9.0, 38.95), LISBON]
R_MAGH_SEA = [CADIZ, (-6.3, 35.9), ASILAH]
R_MAGH_LAND = [ASILAH, (-5.6, 34.8), FEZ]
R_ORAN = [VALENCIA, (0.8, 38.6), (0.2, 37.0), ORAN]
R_ITALY = [BARCELONA, (3.6, 40.6), (6.5, 39.8), (9.2, 38.4), (12.0, 39.2), (13.8, 40.5), NAPLES]
R_ROME = [NAPLES, (13.3, 41.3), ROME]
R_OTT = [BARCELONA, (3.6, 40.6), (6.5, 39.8), (9.2, 38.4), (12.3, 37.0), (14.5, 35.3), (18.0, 36.3),
         (22.5, 35.9), (23.3, 35.95), (23.75, 36.9), (24.05, 37.45), (24.3, 37.85), (24.7, 38.1),
         (24.6, 38.6), (24.15, 38.95), (24.45, 39.45), (23.3, 39.75), (22.75, 40.4), (22.8, 40.55), SALONICA]
R_BACK = [FEZ, (-5.6, 34.8), ASILAH, (-6.3, 35.9), CADIZ]

CASTILE = ("Crown of Castile", "Q217196")
ARAGON = ("Crown of Aragon", "Q204920")
PORTUGAL = ("Kingdom of Portugal", "Q45670")
OTTOMAN = ("Ottoman Empire", "Q12560")


def build() -> dict:
    st = Story()
    mon = [ent(*CASTILE, role="issued the decree", show=True), ent(*ARAGON, role="issued the decree", show=True)]

    st.step("granada", "Granada falls", "January 1492", """The decree has a long fuse. Ferdinand and Isabella asked Rome in 1478 for an Inquisition to test whether Jewish converts were sincere; they named the first inquisitors on 27 September 1480, and the first auto de fé was held in Seville in February 1481. Jews and conversos helped raise money and weapons for the last war on the emirate of Granada, and the Jewish population emerged from it more hated by the populace and less useful to the crown. On 2 January 1492 the emir surrendered the city and the Alhambra, ending Muslim rule on the peninsula, and the monarchs quickly moved to expel the Jews.""",
            date=when(1492, 1), camera={"center": [-4.5, 38.5], "zoom": 5.0},
            entities=mon + [ent("Isabella I of Castile", "Q45859", role="queen of Castile"),
                            ent("Ferdinand II of Aragon", "Q12860", role="king of Aragon"),
                            ent("Spanish Inquisition", "Q184725", role="tribunal seeking false converts")])
    st.state("granada", active=True, state="captured", by="crowns")
    st.state("toledo", active=True)
    st.note(GRANADA, "Granada taken, January 1492", "event")

    st.step("decree", "The edict of 31 March", "31 March 1492", """Issued from the Alhambra, the edict ordered every unconverted Jew out of the Crowns of Castile and Aragon and their possessions by 31 July. Its primary purpose was to curb the influence of the remaining Jews on the large converso population, so that converts would be less able to practise their former faith in secret. Earlier expulsions in Europe, from England in 1290 and from France, had mostly been about money and were often reversed; this one was the largest and, officially, the longest lasting in western Europe.""",
            date=when(1492, 3), camera={"center": [-3.0, 39.5], "zoom": 5.0},
            entities=mon + [ent("Sephardic Jews", "Q102251", role="ordered to leave or convert")])
    st.state("zaragoza", active=True)
    st.state("seville", active=True)
    st.state("valencia", active=True)
    st.state("barcelona", active=True)

    st.step("choice", "Convert or leave", "April-July 1492", """The edict forced a choice. Of an estimated 300,000 people of Jewish origin, about 200,000 by Joseph Pérez's count had already become Christians in the persecutions since the 1391 pogroms, and more now converted rather than face expulsion. Those who stayed Jewish were expelled; how many they were is disputed, and scholars' estimates differ widely. Converts came under Inquisition suspicion, and blood-purity statutes, first passed in the mid-15th century, discriminated against their descendants, barring them from certain positions and from emigrating to the Americas.""",
            date=when(1492, 4, end=(1492, 7)), camera={"center": [-3.5, 39.0], "zoom": 5.2},
            entities=mon + [ent("Spanish Inquisition", "Q184725", role="watched the converts"),
                            ent("Sephardic Jews", "Q102251", role="deciding to stay as converts or leave")])
    st.put("exilesport", start=list(TOLEDO), at=list(TOLEDO))

    st.step("portugal", "To Portugal", "Spring-summer 1492", """Most of those who left went to Portugal, where they gained only a few years of respite from persecution. About 600 Jewish families were allowed to stay on after paying an exorbitant bribe.""",
            date=when(1492, 4, end=(1492, 8)), camera={"center": [-6.5, 39.0], "zoom": 5.6},
            entities=[ent(*PORTUGAL, role="main refuge", show=True), ent(*CASTILE, role="country of departure", show=True)])
    st.state("routeport", active=True, line=chain(R_PORT, R_PORT2))
    st.state("areaport", active=True)
    st.state("elvas", active=True)
    st.state("lisbon", active=True)
    st.put("exilesport", at=list(LISBON), move="migrate", via=R_PORT[1:] + R_PORT2[1:-1])
    conj(st)

    st.step("maghreb", "By sea to the Maghreb", "Summer 1492", """Others crossed to North Africa and dispersed through the Maghreb, where earlier Sephardic immigrants had already reinvigorated the Jewish communities. The welcome was uneven: Morocco was suffering severe famine, and a number of its cities refused to let the exiles in. Those who stayed often intermingled with the existing Arabic- and Berber-speaking Jewish communities and became the ancestors of the Moroccan, Algerian, Tunisian and Libyan Jewish communities.""",
            date=when(1492, 5, end=(1492, 9)), camera={"center": [-3.0, 36.5], "zoom": 5.4},
            entities=[ent("Sephardic Jews", "Q102251", role="exiles crossing to the Maghreb")])
    st.state("routemagh", active=True, line=chain(R_MAGH_SEA, R_MAGH_LAND))
    st.state("routeoran", active=True, line=chain(R_ORAN))
    st.state("areamagh", active=True)
    st.state("fez", active=True)
    st.state("oran", active=True)
    st.put("exilesmagh", start=list(CADIZ), at=list(FEZ), move="migrate", via=R_MAGH_SEA[1:] + R_MAGH_LAND[1:-1])
    conj(st)
    st.put("exilesoran", start=list(VALENCIA), at=list(ORAN), move="sail", via=R_ORAN[1:-1])
    conj(st)

    st.step("italy", "To Naples, Rome and Ferrara", "1492", """About 9,000 Jews reached Italy in 1492, mainly the kingdom of Naples, the duchy of Ferrara and the Papal States. Pope Alexander VI let the refugees settle in Rome even though the city's own Jewish community objected and Ferdinand urged him to expel them as well.""",
            date=when(1492, 6, end=(1492, 12)), camera={"center": [10.0, 40.5], "zoom": 4.6},
            entities=[ent("Sephardic Jews", "Q102251", role="refugees to Italy")])
    st.hide("exilesport")
    st.state("routeitaly", active=True, line=chain(R_ITALY, R_ROME))
    st.state("areaitaly", active=True)
    st.state("naples", active=True)
    st.state("rome", active=True)
    st.state("ferrara", active=True)
    st.put("exilesitaly", start=list(BARCELONA), at=list(ROME), move="sail", via=R_ITALY[1:] + R_ROME[1:-1])
    conj(st)

    st.step("ottoman", "Refuge under the sultan", "1492", """Many exiles found refuge in the Ottoman Empire. Sultan Bayezid II sent the Ottoman navy under admiral Kemal Reis to bring them safely to Ottoman lands, mainly to Salonica and Izmir, and ordered the governors of his European provinces to give them a friendly reception. Many settled elsewhere in the Balkans, in what are now Bulgaria, Serbia and Bosnia. He is said to have mocked those who called Ferdinand wise, since Ferdinand had impoverished his own country and enriched the sultan's. Within a few generations these communities became the heart of the Sephardic world; census figures show that Salonica had over 16,500 Jews by 1519, and the Jewish population of Constantinople grew fivefold to about 40,000 between 1477 and 1535.""",
            date=when(1492, 7, end=(1492, 12)), camera={"center": [18.0, 38.5], "zoom": 4.0},
            entities=[ent(*OTTOMAN, role="gave refuge", show=True), ent("Bayezid II", "Q165983", role="sultan")])
    st.hide("exilesport")
    st.state("routeott", active=True, line=chain(R_OTT))
    st.state("areaott", active=True)
    st.state("salonica", active=True)
    st.state("izmir", active=True)
    st.state("constantinople", active=True)
    st.put("exilesott", start=list(BARCELONA), at=list(SALONICA), move="sail", via=R_OTT[1:-1])
    conj(st)

    st.step("returns", "Hardship and return", "August 1492-1499", """Refuge was not always safe. Morocco's famine left many refugees starving and open to slave dealers, though the regional ruler cancelled many of the sales within a few years. A good number went back to Spain and took baptism, driven by the hostile reception in their places of refuge, notably Fez. The Ordinance of 10 November 1492 set out how returnees' baptisms had to be witnessed and let them recover their property at the price they had sold it for. Returnees are recorded as late as 1499; estimates that put the expelled below 100,000 leave them out.""",
            date=when(1492, 8, end=(1499, 12)), camera={"center": [-5.5, 36.0], "zoom": 5.6},
            entities=mon + [ent("Sephardic Jews", "Q102251", role="some returning and converting")])
    st.hide("exilesitaly")
    st.hide("exilesott")
    st.state("routeback", active=True, line=chain(R_BACK))
    st.hide("exilesoran")
    st.put("returnees", start=list(FEZ), at=list(CADIZ), move="migrate", via=R_BACK[1:-1])
    conj(st)

    st.step("portugal1496", "Portugal closes its door", "1496-1497", """Portugal's welcome ended within a few years. Manuel I had eased conditions for Jews at the start of his reign, but he was caught between his economic reliance on them, perhaps then some 10% of Portugal's population, and his wish for an alliance with Spain. In 1496, while seeking to marry a daughter of Ferdinand and Isabella, he gave way to their pressure and decreed that Jews who refused baptism must leave. Before the deadline, in 1497, he converted them all by royal decree instead, and Jews who tried to depart were seized and forcibly baptised after being separated from their children. Portugal's Jews, and the 1492 arrivals, became New Christians. It was years before they were allowed to emigrate; when the ban was lifted, many went to the Low Countries and Italy.""",
            date=when(1496, 1, end=(1497, 12)), camera={"center": [-7.0, 38.8], "zoom": 5.8},
            entities=[ent(*PORTUGAL, role="ordered its Jews out, then forcibly baptised them", show=True),
                      ent("Manuel I of Portugal", "Q191231", role="king of Portugal")])
    st.hide("exilesmagh")
    st.hide("exilesitaly")
    st.hide("exilesott")
    st.state("lisbon", state="held")
    st.state("elvas", active=True)

    st.step("revoked", "Revocation and citizenship", "1924-1968", """The decree stayed on the books for centuries. In 1924 the regime of Primo de Rivera allowed some Sephardic Jews to claim Spanish citizenship, though few benefited. On 16 December 1968 the Franco regime formally revoked the edict, after the Second Vatican Council had rejected the old charge of deicide against the Jews. By then Jews had been worshipping openly in Spain, and synagogues had been legal, for about a century.""",
            date=when(1924, 1, end=(1968, 12)), camera={"center": [-3.7, 40.0], "zoom": 5.0},
            entities=[ent("Miguel Primo de Rivera", "Q192894", role="granted citizenship rights in 1924"),
                      ent("Francoist Spain", "Q13474305", role="revoked the edict in 1968", show=True)])
    st.hide("exilesport")
    st.hide("exilesmagh")
    st.hide("exilesitaly")
    st.hide("exilesott")
    st.hide("returnees")

    st.step("commemoration", "Five hundred years on", "1992", """In 1992, at a ceremony for the 500th anniversary of the edict, King Juan Carlos prayed in the Beth Yaacov synagogue alongside Israeli president Chaim Herzog and members of the Jewish community. He said that Sefarad, the Hebrew name for Spain, was no longer a nostalgic memory but a place where Hispano-Jews are at home. Scholars still give widely differing numbers for those expelled.""",
            date=when(1992), camera={"center": [-3.7, 40.0], "zoom": 5.0},
            entities=[ent("Sephardic Jews", "Q102251", role="descendants honoured by Spain")])

    features = [
        city("granada", GRANADA, "Granada", name="Granada", qid="Q8810", kind="city"),
        city("toledo", TOLEDO, "Toledo", name="Toledo", qid="Q5836", kind="city"),
        city("zaragoza", ZARAGOZA, "Zaragoza", name="Zaragoza", qid="Q10305", kind="city"),
        city("seville", SEVILLE, "Seville", name="Seville", qid="Q8717", kind="city"),
        city("valencia", VALENCIA, "Valencia", name="Valencia", qid="Q8818", kind="port"),
        city("barcelona", BARCELONA, "Barcelona", name="Barcelona", qid="Q1492", kind="port"),
        city("elvas", ELVAS, "Elvas", name="Elvas", qid="Q243849", kind="town"),
        city("lisbon", LISBON, "Lisbon", name="Lisbon", qid="Q597", kind="city"),
        city("fez", FEZ, "Fez", name="Fez", qid="Q80985", kind="city"),
        city("oran", ORAN, "Oran", name="Oran", qid="Q131818", kind="port"),
        city("naples", NAPLES, "Naples", name="Naples", qid="Q2634", kind="port"),
        city("rome", ROME, "Rome", name="Rome", qid="Q220", kind="city"),
        city("ferrara", FERRARA, "Ferrara", name="Ferrara", qid="Q13362", kind="city"),
        city("salonica", SALONICA, "Salonica", name="Thessaloniki", qid="Q17151", kind="port"),
        city("izmir", IZMIR, "Izmir", name="Izmir", qid="Q35997", kind="port"),
        city("constantinople", CONSTANTINOPLE, "Constantinople", name="Constantinople", qid="Q16869", kind="city"),
        march("routeport", "Overland to Portugal (reconstructed)", chain(R_PORT[:2]), route_kind="migration"),
        march("routemagh", "Cadiz to Fez (reconstructed)", chain(R_MAGH_SEA[:2]), route_kind="migration"),
        march("routeoran", "Valencia to Oran (reconstructed)", chain(R_ORAN[:2]), route_kind="migration"),
        march("routeitaly", "Barcelona to Naples and Rome (reconstructed)", chain(R_ITALY[:2]), route_kind="migration"),
        march("routeott", "Barcelona to Salonica (reconstructed)", chain(R_OTT[:2]), route_kind="migration"),
        march("routeback", "Return from Fez to Cadiz (reconstructed)", chain(R_BACK[:2]), route_kind="migration"),
        region("areaport", "influence", "Refuge in Portugal", hull(ELVAS, LISBON, (-7.9, 38.57), km=35), side="jews", conjectural=True),
        region("areamagh", "influence", "Refuge in the Maghreb", hull(ASILAH, FEZ, TLEMCEN, ORAN, km=25), side="jews", conjectural=True),
        region("areaitaly", "influence", "Refuge in Italy", hull(NAPLES, ROME, FERRARA, km=30), side="jews", conjectural=True),
        region("areaott", "influence", "Refuge in Ottoman lands", hull(SALONICA, IZMIR, CONSTANTINOPLE, km=30), side="jews", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="alhambra-decree", kind="migration",
        entity={"name": "Alhambra Decree", "wikidata": "Q1061030"},
        title="The Alhambra Decree and the exile of Spain's Jews", date_label="1492-1992", year=1492,
        period={"start": {"year": 1492, "month": 1}, "end": {"year": 1992, "month": 12}},
        camera={"center": [5.0, 38.5], "zoom": 3.6},
        intro="""On 31 March 1492 Ferdinand and Isabella, from the Alhambra in newly conquered Granada, ordered every Jew who had not been baptised to leave the crowns of Castile and Aragon by 31 July. The edict capped a century of pogroms, forced conversions and Inquisition suspicion. Most of Spain's estimated 300,000 people of Jewish origin had already converted, and more converted to stay; those who remained Jewish were expelled, in numbers scholars still dispute. They dispersed to Portugal, North Africa, Italy and the Ottoman Empire, met famine, slavers and a short-lived Portuguese welcome, and some came home as converts. The story follows the exile routes and then the edict's revocation in 1968 and the ceremony of 1992.""",
        outcome="Spain's remaining Jewish communities were expelled and scattered to Portugal, North Africa, Italy and the Ottoman Empire; the edict was formally revoked in 1968.",
        uncertainty="Scholars give widely differing numbers for the expelled. One reckoning puts those who stayed Jewish and were expelled at between 40,000 and 100,000, likely below 100,000 and possibly as low as 40,000, not counting the significant number who later returned to Spain; wider estimates run from a few tens of thousands to about 200,000. Joseph Pérez counts 200,000 converts before the decree; with those who converted to avoid expulsion, over 200,000 of an estimated 300,000 people of Jewish origin became Christians. Accounts date the Inquisition's tribunals in Castile differently: a first tribunal set up in Seville in 1480, permanent tribunals at Seville and Córdoba from 1482, or Ferdinand promoting the tribunals in Castile in 1487. The exile routes, the ports on them (Cadiz, Asilah, Valencia, Oran, Barcelona), the road from Toledo by Elvas to Lisbon and the extent of the four refuge areas are reconstructed from the destinations alone; the Italian and Ottoman arrivals are dated only to 1492, and the exile groups and their paths are symbolic. The figures of some 9,000 exiles reaching Italy and about 600 families allowed to stay in Portugal are unattributed estimates. Later emigration to the Americas is left out.",
        legend=[{"swatch": "#7c3aed", "label": "Exile route (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Refuge area (conjectural)", "style": "fill"}],
        sources=[{"title": "Alhambra Decree - Wikipedia", "url": "https://en.wikipedia.org/wiki/Alhambra_Decree", "kind": "web"},
                 {"title": "Manuel I of Portugal - Wikipedia", "url": "https://en.wikipedia.org/wiki/Manuel_I_of_Portugal", "kind": "web"},
                 {"title": "Sephardic Jews - Wikipedia", "url": "https://en.wikipedia.org/wiki/Sephardic_Jews", "kind": "web"},
                 {"title": "Bayezid II - Wikipedia", "url": "https://en.wikipedia.org/wiki/Bayezid_II", "kind": "web"},
                 {"title": "Granada War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Granada_War", "kind": "web"},
                 {"title": "Spanish Inquisition - Wikipedia", "url": "https://en.wikipedia.org/wiki/Spanish_Inquisition", "kind": "web"}],
        sides=[{"id": "jews", "name": "Sephardic Jews", "color": "#7c3aed", "polity": {"name": "Sephardi Jews", "wikidata": "Q102251"}},
               {"id": "crowns", "name": "Catholic Monarchs", "color": "#b91c1c", "polity": {"name": CASTILE[0], "wikidata": CASTILE[1]}}],
        units=[{"id": "exilesport", "side": "jews", "kind": "group", "label": "Exiles to Portugal"},
               {"id": "exilesmagh", "side": "jews", "kind": "group", "label": "Exiles to Fez"},
               {"id": "exilesoran", "side": "jews", "kind": "group", "label": "Exiles to Oran"},
               {"id": "exilesitaly", "side": "jews", "kind": "group", "label": "Exiles to Italy"},
               {"id": "exilesott", "side": "jews", "kind": "group", "label": "Exiles to Salonica"},
               {"id": "returnees", "side": "jews", "kind": "group", "label": "Returnees to Spain"}],
        features=features,
    )
