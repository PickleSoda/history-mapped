"""Ostsiedlung, 1100-1350 — map story builder (schema 3, expansion).
Sources: the Wikipedia article Ostsiedlung (sections on the marches, north-eastern Germany, Bohemia,
Prussia, Transylvania, settlers, city laws, end of migration), read through `brief` and `research`.
Anchors: towns from their own P625 or OSM centroids checked by `places`; Verchen's battle site is the village.
Reconstructed: settler routes, the extent regions (hulls around named towns), the sea lane to Riga."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

MAGDEBURG = (11.640, 52.132)
RENDSBURG = (9.665, 54.300)
NEUMUNSTER = (9.988, 54.070)
SEGEBERG = (10.304, 53.937)
LUBECK = (10.686, 53.870)
HAVELBERG = (12.074, 52.825)
DEMMIN = (13.033, 53.907)
SZCZECIN = (14.555, 53.425)
JUTERBOG = (13.075, 51.996)
BRANDENBURG = (12.550, 52.411)
SCHWERIN = (11.415, 53.629)
VERCHEN = (12.907, 53.849)
MEISSEN = (13.484, 51.161)
PRAGUE = (14.421, 50.088)
CHEB = (12.370, 50.079)
CHOMUTOV = (13.418, 50.461)
DECIN = (14.215, 50.782)
LIBEREC = (15.058, 50.770)
TRUTNOV = (15.913, 50.561)
KLATOVY = (13.294, 49.395)
KRUMLOV = (14.315, 48.811)
WROCLAW = (17.033, 51.110)
KRAKOW = (19.937, 50.061)
POZNAN = (16.934, 52.408)
GRUDZIADZ = (18.756, 53.488)
ELBING = (19.404, 54.156)
KONIGSBERG = (20.509, 54.711)
RIGA = (24.105, 56.949)
SIBIU = (24.15, 45.80)
BISTRITA = (24.49, 47.13)
COLOGNE = (6.960, 50.938)

POL_HRE = ("Holy Roman Empire", "Q12548")
POL_BRA = ("Margraviate of Brandenburg", "Q148499")
POL_BOH = ("Bohemia", "Q39193")
POL_HUN = ("Kingdom of Hungary", "Q171150")
POL_ORD = ("Teutonic Order", "Q48189")

BALTIC = [LUBECK, (10.79, 53.893), (10.865, 53.935), (10.95, 54.02), (11.45, 54.25), (12.25, 54.58), (13.7, 54.85), (16.6, 54.9), (18.6, 56.0), (21.0, 57.35), (22.3, 57.8), (23.6, 57.3), RIGA]
CRUSADE = [MAGDEBURG, HAVELBERG, DEMMIN, SZCZECIN]
RHINE = [COLOGNE, MAGDEBURG, POZNAN, GRUDZIADZ, ELBING, KONIGSBERG]


def build() -> dict:
    st = Story()

    st.step("call", "A call that nobody answers", "1108", """In 1108 a call for a crusade against the Wends, probably from a Flemish clerk in the circle of the archbishop of Magdeburg, held out the prospect of profitable land to new settlers. It had no noticeable effect: neither an army nor settlers moved. East of the Elbe the Polabian tribes had ruled since their revolt of 983 against the Empire, and the land stayed uncolonized and unchristianized into the twelfth century. In the west the population was rising: the kingdom of Germany grew from about four to twelve million people between the eleventh and thirteenth centuries, and clearing forest at home could not absorb the demand.""",
            date=when(1108), camera={"center": [13.0, 52.5], "zoom": 5.2},
            entities=[ent(*POL_HRE, role="the settling frontier", show=True)])
    st.put("elbe", at=list(MAGDEBURG))
    st.state("magdeburg", active=True)

    st.step("eider", "Flemish and Dutch south of the Eider", "1124", """The first settlers arrived in 1124. They were mostly Flemish and Dutch, and they took land south of the river Eider. Skilled hydraulic engineers, they drained wet ground with networks of small ditches feeding main ditches, and they were in high demand in the undeveloped lands east of the Elbe. Their homelands were already largely developed and had suffered flood disasters and famines. Dutch settlers were especially numerous around the middle Elbe in the early twelfth century.""",
            date=when(1124, end=(1138, 12)), camera={"center": [10.5, 53.9], "zoom": 6.3},
            entities=[ent(*POL_HRE, show=True)])
    st.hide("elbe")
    st.put("flemish", at=list(RENDSBURG))
    st.state("rendsburg", active=True)

    st.step("lubeck", "Wagria taken, Lübeck founded", "1139-1143", """In 1139 the land of the Wagri in eastern Holstein was conquered. In 1143 Lübeck was founded, and in the same year Count Adolf II of Schauenburg called on settlers to come to eastern Holstein. Linking them to the earlier settlers on the Eider, and their route from there, is a reconstruction. Lübeck would become the model for a legal family of towns: its law, granted in 1188, later served around a hundred cities on the Baltic. The extent of settled Holstein is reconstructed around the named places.""",
            date=when(1139, end=(1143, 12)), camera={"center": [10.4, 54.0], "zoom": 6.8},
            entities=[ent("Lübeck", "Q2843", role="founded 1143", show=False)])
    st.put("flemish", at=list(LUBECK), move="migrate")
    conj(st)
    st.state("lubeck", active=True)
    st.state("holstein", active=True, state="new")
    st.state("route-holstein", active=True)

    st.step("wendish", "The Wendish Crusade", "1147", """In 1147, as part of the Northern Crusades, a crusade was raised in the Duchy of Saxony to retake the marches lost in 983. The crusaders also went against Pomeranian Demmin and Szczecin, although those lands had already been successfully Christianized, and the campaign brought widespread devastation and slaughter. Weakened by internal conflict and constant warfare, the independent Wendish territories finally lost the capacity for effective military resistance. The crusaders' path from Magdeburg by Havelberg and Demmin to Szczecin is a reconstruction.""",
            date=when(1147, end=(1147, 12)), camera={"center": [12.8, 53.2], "zoom": 6.0},
            entities=[ent("Wendish Crusade", "Q683635", role="aimed to retake the marches", show=False),
                      ent("Wends", "Q158281", role="the opponents"),
                      ent("Pomerania", "Q104520", role="crusade target")])
    st.put("crusade", start=list(MAGDEBURG), at=list(SZCZECIN), move="attack", via=CRUSADE[1:-1])
    conj(st)
    st.state("demmin", active=True)
    st.state("szczecin", active=True)
    st.state("route-crusade", active=True)

    st.step("transylvania", "Géza II invites settlers to Transylvania", "1149", """Far to the south-east, King Géza II of Hungary invited German settlers to southern Transylvania in 1149. Written records at first call them Flemings, Teutons and Latins. The word Saxons appears in 1206 and became the official name in 1231, as a term of legal status more than of origin. They had diverse homelands, and their pottery, art and liturgy were not uniform. Hungary was never conquered by the Empire nor a focus of German settlement, yet it gained a sizable German population. The count of Hermannstadt, now Sibiu, would later share jurisdiction over their land with the king.""",
            date=when(1149), camera={"center": [24.5, 46.5], "zoom": 6.0},
            entities=[ent(*POL_HUN, role="host kingdom", show=True),
                      ent("Transylvania", "Q39473", role="settlement area")])
    st.hide("crusade"); st.hide("flemish")
    st.put("saxons", at=list(SIBIU))
    st.state("sibiu", active=True)

    st.step("flaming", "Fläming and the Margraviate of Brandenburg", "1152-1157", """In 1152 large numbers of Flemish and Dutch were brought to uncultivated marshland east of Magdeburg near the Havel, where Jüterbog and the Fläming took shape. Henry the Lion settled Mecklenburg with many Flemish people as well. After the Wendish Crusade, Albert the Bear established the Margraviate of Brandenburg in 1157 on roughly the old Northern March, and the bishopric of Havelberg, seized by rebellious Lutici, was restored. The Brandenburg block is a reconstructed hull, not a surveyed frontier.""",
            date=when(1152, end=(1157, 12)), camera={"center": [12.6, 52.5], "zoom": 6.4},
            entities=[ent(*POL_BRA, role="founded 1157", show=True),
                      ent("Albert the Bear", "Q156041", role="first margrave"),
                      ent("Henry the Lion", "Q105378", role="settled Mecklenburg")])
    st.hide("saxons")
    st.put("fleming2", start=list(MAGDEBURG), at=list(JUTERBOG), move="migrate")
    conj(st)
    st.state("juterbog", active=True)
    st.state("havelberg", active=True)
    st.state("brandenburg-land", active=True, state="new")

    st.step("verchen", "Verchen and Mecklenburg", "1164-1181", """In 1164 Henry the Lion defeated rebellious Obotrites and Pomeranian dukes at Verchen. The Pomeranian duchies of Demmin and Stettin became Saxon fiefs, and the Obotrite lands became Mecklenburg, named for their chief castle. When Henry lost his struggle with Emperor Frederick I, Mecklenburg and Pomerania became imperial fiefs in 1181, Pomerania only briefly, since it passed under Danish overlordship in 1185 and came back under the Empire only in the thirteenth century.""",
            date=when(1164, end=(1181, 12)), camera={"center": [12.3, 53.7], "zoom": 6.5},
            entities=[ent("Obotrites", "Q156108", role="defeated at Verchen"),
                      ent("Pomerania", "Q104520", role="made a fief", show=True),
                      ent(*POL_HRE, show=True)])
    st.hide("fleming2")
    st.state("verchen-site", active=True)
    st.state("schwerin", active=True)
    st.state("mecklenburg", active=True, state="new")

    st.step("bohemia", "German miners and townsmen in Bohemia", "late 12th-early 13th century", """German influence in Bohemia was old. Duke Spytihněv I did homage to King Arnulf at Regensburg in 895, Prague's bishopric of 973 answered to Mainz, and Bretislav II granted Germans in Prague self-government under their own law. Traders, miners, farmers and monks came, and Germans made up almost a quarter of Prague. In the late twelfth and early thirteenth centuries settlement climbed into the mountain borderland later called the Sudetenland, a spill-over from the north-east. The Eger valley was settled first, and the first German villages, Penerit and Neudorf, date from 1196. Bavarians and Austrians took the southern edge, East Franks the middle edge and Saxon miners the northern edge.""",
            date=when(1180, end=(1230, 12)), camera={"center": [14.2, 49.9], "zoom": 6.4},
            entities=[ent(*POL_BOH, role="host kingdom", show=True),
                      ent("Sudetenland", "Q194242", role="borderland settled")])
    st.put("bohemians", at=list(CHEB))
    st.state("prague", active=True)
    st.state("cheb", active=True)
    st.state("sudeten", active=True, state="new")

    st.step("lubeck-law", "Lübeck law and the Hanseatic coast", "from 1188", """Lübeck law, granted in 1188, was the model for about a hundred cities around the Baltic in the thirteenth and fourteenth centuries, and about 350,000 people lived under it in the early fifteenth. The rise of the Hanseatic League, dominant in the Baltic and North Seas, allowed further settlement in coastal towns. In Livonia the Germans were mainly Order officials and Hanseatic merchants in coastal towns; no one tried to settle the interior. The sea lane to Riga is reconstructed.""",
            date=when(1188, end=(1300, 12)), camera={"center": [16.0, 55.4], "zoom": 4.6},
            entities=[ent("Lübeck", "Q2843", role="model city law", show=False)])
    st.put("hanse", start=list(LUBECK), at=list(RIGA), move="sail", via=BALTIC[1:-1])
    conj(st)
    st.state("riga", active=True)
    st.state("route-hanse", active=True)

    st.step("poland", "Magdeburg law in Poland and Silesia", "from about 1200", """Newcomers also came to Pomerania and the Polish lands, where Szczecin, Kraków and Wrocław were already large towns. They grew substantially from the end of the twelfth century through new settlers and the locatio civitatis, the planned foundation of a chartered town by a hired locator. Magdeburg law spread first into Brandenburg, Saxony and Lusatia and was then used, in forms such as the law of Środa, in Poland, Silesia, Bohemia and Moravia. Rulers here held large territories of which only small parts were arable, earning them little, so they offered settlers land and a better legal status. The extent of Magdeburg law's reach is reconstructed.""",
            date=when(1200, end=(1250, 12)), camera={"center": [16.0, 52.0], "zoom": 5.4},
            entities=[ent("Wrocław", "Q1799", role="grew with new settlers", show=False)])
    st.hide("hanse")
    st.put("silesians", start=list(MAGDEBURG), at=list(WROCLAW), move="migrate", via=[MEISSEN])
    conj(st)
    st.state("wroclaw", active=True)
    st.state("krakow", active=True)
    st.state("law-reach", active=True, state="new")

    st.step("andrew", "Andrew II's charter of 1224", "1224 and after", """In 1224 King Andrew II of Hungary issued a charter that set out the duties and rights of the Germans in his realm: they paid tax, served militarily and housed the king and his officials, but chose their own priests and officials, and their merchants paid no customs. No outsider could hold villages or estates on their land, which lay under the king and the Count of Hermannstadt. By the mid-thirteenth century their trade in Pozsony, Pest and Nagyszombat and their mining at Beszterce and Radna had become significant. The path from Sibiu north is conjectural.""",
            date=when(1224, end=(1250, 12)), camera={"center": [24.5, 46.6], "zoom": 6.2},
            entities=[ent(*POL_HUN, show=True),
                      ent("Transylvania", "Q39473", role="Saxon land")])
    st.hide("silesians"); st.hide("bohemians")
    st.put("saxons", start=list(SIBIU), at=list(BISTRITA), move="migrate", via=[(24.35, 46.16), (24.79, 46.22)])
    conj(st)
    st.state("bistrita", active=True)
    st.state("konigsboden", active=True, state="new")

    st.step("order", "The Teutonic State in Prussia", "1226-1255", """In 1226 Duke Konrad I of Masovia called the Teutonic Knights against the pagan Old Prussians and let them use Chełmno Land as a base. The Teutonic State, born of the Prussian, Livonian and wider Northern Crusades, built a full administration and set out to bring Germans into a sparsely populated land. Most settlers came from the Rhineland. They went mainly into towns such as Graudenz, Elbing and, in Livonia, Riga, and founded many rural estates known as Vorwerke. The Order built castles near populated places such as Königsberg, founded in 1255. East Prussia was heavily settled, but locals were Germanized too.""",
            date=when(1226, end=(1255, 12)), camera={"center": [20.0, 53.9], "zoom": 5.6},
            entities=[ent(*POL_ORD, role="ruled the settlement", show=True),
                      ent("Königsberg", "Q4120832", role="founded 1255"),
                      ent("State of the Teutonic Order", "Q156020", role="the Order's polity in Prussia")])
    st.put("rhineland", start=list(COLOGNE), at=list(KONIGSBERG), move="migrate", via=RHINE[1:-1])
    conj(st)
    st.state("grudziadz", active=True)
    st.state("elbing", active=True)
    st.state("konigsberg", active=True)
    st.state("prussia", active=True, state="new")
    st.state("route-rhine", active=True)

    st.step("slowdown", "Settlement slows", "after 1300", """After about 1300 the movement slowed, and in the fourteenth century only a few new settlements with German-speaking participants were founded. There is no clear cause and no definite end point, and any explanation must combine several factors that cannot be clearly weighed against each other. They include the worsening climate from around 1300, the start of the Little Ice Age, and the agricultural crisis that began in the mid-fourteenth century. Yet the Ostsiedlung is also considered a purely medieval event that ended at the beginning of the fourteenth century.""",
            date=when(1300, end=(1346, 12)), camera={"center": [16.0, 52.5], "zoom": 4.4},
            entities=[ent(*POL_HRE, show=True), ent(*POL_ORD, show=True)])

    st.step("plague", "The Black Death and the slowdown", "1347 and after", """In the wake of the demographic slump caused by the plague of 1347, profound devastation followed; if a clear link could be shown, the end of the Ostsiedlung would be part of the crisis of the fourteenth century. The migration slowed considerably in the mid-fourteenth century as a result of the Black Death, and economically marginal settlements were abandoned, especially on the coast of Pomerania and in western Prussia. In Bohemia settlement slowed with the plague and, in the early fifteenth century, the Hussite Wars, and Czech culture survived to flourish in the national revival. The German presence in many of these lands ended only after 1945.""",
            date=when(1347, end=(1350, 12)), camera={"center": [15.0, 51.5], "zoom": 4.2},
            entities=[ent("Black Death", "Q42005", role="slowed the migration"),
                      ent(*POL_HRE, show=True)])

    features = [
        city("magdeburg", MAGDEBURG, "Magdeburg", name="Magdeburg", qid="Q1733", kind="city"),
        city("rendsburg", RENDSBURG, "Eider country", name="Rendsburg", kind="town"),
        city("lubeck", LUBECK, "Lübeck", name="Lübeck", qid="Q2843", kind="port"),
        city("demmin", DEMMIN, "Demmin", name="Demmin", kind="town"),
        city("szczecin", SZCZECIN, "Szczecin (Stettin)", name="Szczecin", qid="Q393", kind="city"),
        city("sibiu", SIBIU, "Hermannstadt (Sibiu)", name="Sibiu", qid="Q83324", kind="city"),
        city("juterbog", JUTERBOG, "Jüterbog", name="Jüterbog", kind="town"),
        city("havelberg", HAVELBERG, "Havelberg", name="Havelberg", kind="town"),
        city("schwerin", SCHWERIN, "Schwerin", name="Schwerin", kind="town"),
        city("prague", PRAGUE, "Prague", name="Prague", qid="Q1085", kind="city"),
        city("cheb", CHEB, "Eger valley (Cheb)", name="Cheb", kind="town"),
        city("riga", RIGA, "Riga", name="Riga", kind="port"),
        city("wroclaw", WROCLAW, "Wrocław (Breslau)", name="Wrocław", qid="Q1799", kind="city"),
        city("krakow", KRAKOW, "Kraków", name="Kraków", qid="Q31487", kind="city"),
        city("poznan", POZNAN, "Poznań", name="Poznań", qid="Q268", kind="city"),
        city("grudziadz", GRUDZIADZ, "Graudenz (Grudziądz)", name="Grudziądz", kind="town"),
        city("elbing", ELBING, "Elbing (Elbląg)", name="Elbląg", kind="town"),
        city("konigsberg", KONIGSBERG, "Königsberg", name="Königsberg", qid="Q4120832", kind="city"),
        city("bistrita", BISTRITA, "Beszterce (Bistrița)", name="Bistrița", kind="town"),
        site("verchen-site", VERCHEN, "Verchen, 1164", "Battle of Verchen", None),
        march("route-holstein", "Settlers into eastern Holstein (reconstructed)", chain([RENDSBURG, NEUMUNSTER, SEGEBERG, LUBECK]), route_kind="migration"),
        march("route-crusade", "Wendish Crusade, 1147 (reconstructed)", chain(CRUSADE), route_kind="campaign"),
        march("route-hanse", "Lübeck to Riga (reconstructed)", sea_chain(BALTIC), route_kind="trade"),
        march("route-rhine", "Rhineland settlers to Prussia (reconstructed)", chain(RHINE), route_kind="migration"),
        region("holstein", "extent", "Eastern Holstein settled", hull(LUBECK, (10.42, 54.16), (10.31, 53.94), km=12), side="empire"),
        region("brandenburg-land", "extent", "Brandenburg and Fläming", hull(HAVELBERG, BRANDENBURG, JUTERBOG, MAGDEBURG, km=20), side="empire"),
        region("mecklenburg", "extent", "Mecklenburg and western Pomerania", hull(SCHWERIN, VERCHEN, DEMMIN, LUBECK, km=15), side="empire"),
        region("sudeten", "extent", "Sudeten rim settled", merge_rings(
            hull(CHEB, (12.92, 50.41), CHOMUTOV, km=15), hull(CHOMUTOV, DECIN, km=15), hull(DECIN, LIBEREC, km=15),
            hull(LIBEREC, TRUTNOV, km=15), hull(KLATOVY, KRUMLOV, km=15)), side="bohemia"),
        region("law-reach", "influence", "Magdeburg law in the east", hull(MAGDEBURG, MEISSEN, WROCLAW, KRAKOW, POZNAN, km=30), side="empire"),
        region("prussia", "extent", "Order's Prussian settlements", hull(GRUDZIADZ, ELBING, KONIGSBERG, (21.0, 53.8), km=25), side="order"),
        region("konigsboden", "extent", "Saxon land in Transylvania", hull(SIBIU, BISTRITA, (25.6, 46.0), km=20), side="hungary"),
    ]
    return st.doc(
        schema=3, slug="ostsiedlung", kind="expansion",
        entity={"name": "Ostsiedlung", "wikidata": "Q170346"},
        title="Ostsiedlung: German settlement eastwards, 1100-1350", date_label="1100-1350", year=1100,
        period={"start": {"year": 1100}, "end": {"year": 1350}},
        camera={"center": [16.0, 52.5], "zoom": 4.4},
        intro="""Ostsiedlung, the East Settlement, is the name for the medieval movement of German-speaking settlers, with Flemish, Dutch and other newcomers among them, into lands east of the Elbe and Saale that Slavic, Baltic and other peoples had held. It was less a single migration than a stream of individual arrivals, invited by dukes, counts, margraves and the Teutonic Order, who needed settlers for under-used land and offered legal privileges and ownership. Locators laid out villages and chartered towns under Magdeburg and Lübeck law. This story follows the stream from the Elbe marches and Holstein through Brandenburg, Mecklenburg, Bohemia, Poland, Prussia and the Baltic coast to Hungarian Transylvania, until the movement slowed in the fourteenth century.""",
        outcome="""A belt of towns and villages under German town law spread from the Elbe to the Baltic and into Bohemia and Transylvania. After 1945 it was reversed east of the Oder and in the Czech lands; only areas settled in the twelfth and partly the thirteenth century stayed German.""",
        uncertainty="""The Eider-Lübeck, Magdeburg-Jüterbog, Magdeburg-Wrocław, Rhineland-Prussia, Sibiu-Bistrița and Lübeck-Riga routes and the crusade's Magdeburg-Szczecin route are reconstructions along known towns and a sea lane, and the Sibiu-Bistrița path by way of Mediaș and Sighișoara is assumed. The extents of settlement in Holstein, Brandenburg, Mecklenburg, the reach of Magdeburg law, Prussia and the Saxon land are reconstructed around named places, and the Sudeten rim follows the border ranges, not surveyed borders. The Teutonic State is dated to 2 February 1207, when it was established as a principality of the Holy Roman Empire; Duke Konrad I of Masovia's call to the Knights against the Prussians came in 1226, the year from which the settlement of Prussia is followed here. An unattributed estimate puts 80% of German-speaking East Prussians in 1910 as having Baltic or Slavic paternal origins. The movement has no definite end point, though it is also described as a purely medieval event that ended at the beginning of the fourteenth century; it slowed after 1300, and climate, agrarian crisis and plague cannot be clearly weighed against each other. Accounts differ on the plague: one says that, in contrast to Western Europe, the increased population of Central and Eastern Europe was largely spared by the fourteenth-century Black Death; another that the migration slowed considerably in the mid-fourteenth century as a result of it.""",
        legend=[{"swatch": "#b45309", "label": "Settler route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Settled area (reconstructed)", "style": "fill"}],
        sources=[{"title": "Ostsiedlung - Wikipedia", "url": "https://en.wikipedia.org/wiki/Ostsiedlung", "kind": "web"},
                 {"title": "Teutonic Order - Wikipedia", "url": "https://en.wikipedia.org/wiki/Teutonic_Order", "kind": "web"},
                 {"title": "Königsberg - Wikipedia", "url": "https://en.wikipedia.org/wiki/K%C3%B6nigsberg", "kind": "web"}],
        sides=[{"id": "empire", "name": "Empire and German settlers", "color": "#b45309", "polity": {"name": POL_HRE[0], "wikidata": POL_HRE[1]}},
               {"id": "bohemia", "name": "Bohemia", "color": "#be123c", "polity": {"name": POL_BOH[0], "wikidata": POL_BOH[1]}},
               {"id": "hungary", "name": "Kingdom of Hungary", "color": "#15803d", "polity": {"name": POL_HUN[0], "wikidata": POL_HUN[1]}},
               {"id": "order", "name": "Teutonic Order", "color": "#1e293b", "polity": {"name": POL_ORD[0], "wikidata": POL_ORD[1]}}],
        units=[{"id": "elbe", "side": "empire", "kind": "group", "label": "Elbe frontier"},
               {"id": "flemish", "side": "empire", "kind": "group", "label": "Flemish and Dutch settlers"},
               {"id": "crusade", "side": "empire", "kind": "army", "label": "Wendish Crusade"},
               {"id": "saxons", "side": "hungary", "kind": "group", "label": "Transylvanian Saxons"},
               {"id": "fleming2", "side": "empire", "kind": "group", "label": "Settlers of the Fläming"},
               {"id": "bohemians", "side": "bohemia", "kind": "group", "label": "German settlers, Sudetenland"},
               {"id": "hanse", "side": "empire", "kind": "merchant_ship", "label": "Hanseatic merchants"},
               {"id": "silesians", "side": "empire", "kind": "group", "label": "Settlers under Magdeburg law"},
               {"id": "rhineland", "side": "order", "kind": "group", "label": "Rhineland settlers"}],
        features=features,
    )
