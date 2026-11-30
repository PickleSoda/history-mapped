"""Printing press, 1450-1500 - map story builder (schema 3, diffusion).
Sources: Wikipedia articles Printing press, History of printing, Johannes Gutenberg, Gutenberg Bible,
Mainz Psalter, Incunable, William Caxton, Johannes Mentelin, read through `brief` and `research`.
Anchors: town points from `places` (OSM/Wikidata). Reconstructed: the printer routes and the spread regions
(hulls around towns where printing is documented; they are not territories)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import city, conj, hull, march, region, chain

MAINZ = (8.2736, 49.9995)
STRAS = (7.7507, 48.5846)
BAMBERG = (10.8869, 49.8916)
COLOGNE = (6.9600, 50.9384)
VENICE = (12.3346, 45.4372)
PARIS = (2.3484, 48.8535)
KRAKOW = (19.9369, 50.0620)
AALST = (4.0392, 50.9383)
BRUGES = (3.2268, 51.2086)
WESTMIN = (-0.1265, 51.5004)
LYON = (4.8320, 45.7578)
NUREMBERG = (11.0773, 49.4539)
BASEL = (7.5878, 47.5581)
CONSTANT = (28.9759, 41.0064)
SEVILLE = (-5.9953, 37.3886)
LEIPZIG = (12.3747, 51.3406)
MILAN = (9.1896, 45.4642)
FLORENCE = (11.2556, 43.7698)

HRE = ("Holy Roman Empire", "Q12548")
OTT = ("Ottoman Empire", "Q12560")
PRESS = ("Printing press", "Q144334")

R1 = chain([MAINZ, (8.0, 49.3), STRAS])
R2 = chain([MAINZ, (7.9, 50.4), COLOGNE])
R3 = chain([STRAS, (8.5, 47.5), (9.2, 46.3), VENICE])
R4 = chain([STRAS, (5.0, 48.8), PARIS])
R5 = chain([COLOGNE, AALST, BRUGES])
R6 = chain([MAINZ, (15.0, 50.3), KRAKOW])
R7 = chain([MAINZ, (9.5, 50.0), BAMBERG])


def build() -> dict:
    st = Story()

    st.step("mainz", "A press at work in Mainz", "About 1450",
            """Johannes Gutenberg had spent years in Strasbourg and Mainz perfecting type cast from a lead, tin and antimony alloy
            in a special matrix, and an oil-based ink. By 1450 his press was running in Mainz, and a German poem had been printed,
            possibly its first item. He won a loan of 800 guilders from the wealthy moneylender Johann Fust. Peter Schöffer, a scribe who had
            worked in Paris, joined the enterprise. At this point it is the only printing shop in Europe, in a city of the
            Holy Roman Empire on the Rhine.""",
            date=when(1450), camera={"center": [8.3, 49.9], "zoom": 5.6},
            entities=[ent(*PRESS, role="the technology", show=False), ent(*HRE, role="home of the first press", show=True),
                      ent("Johannes Gutenberg", "Q8958", role="inventor"), ent("Johann Fust", "Q64390", role="financier"),
                      ent("Peter Schöffer", "Q62560", role="associate"), ent("Mainz", "Q1720", role="first press")])
    st.state("mainz", active=True, state="founded")
    st.put("printers", start=list(MAINZ), at=list(MAINZ), move="spread")

    st.step("bible", "The 42-line Bible", "1452 to 1455",
            """Work on the Bible began in 1452, backed by a second 800 guilders from Fust, while the press kept earning from
            indulgences and other more lucrative jobs. The Bible was completed in 1455, about three quarters of the copies on paper
            and the rest on vellum. In March 1455 the future Pius II described pages shown at Frankfurt to advertise the edition.
            Some copies sold for 30 florins, about three years' wages for a clerk, yet that was much cheaper than a manuscript
            Bible, which could take a single scribe over a year. Unlike manuscripts, printed copies left no room for a copyist's
            slips, though some early pages exist in two settings and some copies were decorated by hand.""",
            date=when(1452, end=(1455, 12)), camera={"center": [8.3, 49.9], "zoom": 5.6},
            entities=[ent(*HRE, role="home of the first press", show=True), ent("Johannes Gutenberg", "Q8958", role="printer"),
                      ent("Gutenberg Bible", "Q158075", role="the 42-line Bible")])

    st.step("split", "Fust and Schöffer print the Psalter", "1456 to 1457",
            """In 1456 Fust demanded his money back and sued Gutenberg at the archbishop's court. With the debt at 2,026 guilders
            the court found for Fust, who took the Bible workshop. In August 1457 Fust and Schöffer issued the Mainz Psalter, the
            first European book with a printed date, the first with a printed colophon, printed decorative initials and a
            printer's mark, and the first printed in three colours; it made no mention of Gutenberg. With Gutenberg's monopoly
            broken and the technology no longer secret, printing began to spread.""",
            date=when(1456, end=(1457, 8)), camera={"center": [8.3, 49.9], "zoom": 5.6},
            entities=[ent("Johann Fust", "Q64390", role="won the workshop"), ent("Peter Schöffer", "Q62560", role="printer"),
                      ent("Johannes Gutenberg", "Q8958", role="bankrupted"), ent(*HRE, show=True)])

    st.step("bamberg", "Bamberg and the sack of Mainz", "1458 to 1462",
            """A 36-line Bible, probably printed at Bamberg in 1458 to 1460, was largely set from a copy of Gutenberg's Bible, and
            Gutenberg seems at least to have supplied its type, though this is not certain. At Bamberg in 1461 Albrecht Pfister
            printed the first incunable with woodcut illustrations. At the end of the 1450s Johannes Mentelin founded a press at
            Strasbourg; the first volume of his Latin Bible is dated 1460. In 1462 Archbishop Adolph von Nassau sacked Mainz in
            the Diocesan Feud, driving many printers into exile. Printing spread from Germany with emigrating German printers
            and with foreign apprentices who went home.""",
            date=when(1458, end=(1462, 12)), camera={"center": [9.3, 49.4], "zoom": 5.8},
            entities=[ent(*HRE, show=True), ent("Mainz", "Q1720", role="sacked 1462")])
    st.state("bamberg", active=True)
    st.state("route7", active=True, line=R7)
    st.state("route1", active=True, line=R1)
    st.state("strasbourg", active=True)
    st.put("printers", at=list(STRAS), move="spread", via=[(8.0, 49.3)])
    conj(st)

    st.step("rhine", "Strasbourg and Cologne", "1466",
            """Johannes Mentelin, born at Schlettstadt and later buried in Strasbourg, printed the first Bible in German in 1466.
            Cologne had a press by 1466, and Ulrich Zell was its first printer; William Caxton, travelling
            on business, watched its new printing industry before he started a press of his own. The equipment was portable, so
            when religious or government authorities tried to curb printing in one city, printers moved to neighbouring cities,
            which made censorship difficult and sped the spread.""",
            date=when(1466),
            entities=[ent(*HRE, show=True), ent("Johannes Mentelin", "Q735685", role="first German Bible")])
    st.state("spread1", active=True, state="new", area=hull(MAINZ, BAMBERG, COLOGNE, STRAS, km=40))
    st.state("route2", active=True, line=R2)
    st.state("cologne", active=True)

    st.step("venice", "Printing reaches Venice", "1469",
            """Printing had reached Rome in 1467. A press was built in Venice in 1469, and the capital of European printing
            shifted there; by 1500 the city had 417 printers. Nicolas Jenson, a Frenchman, opened a shop there in 1470 and is
            credited with one of the finest early roman typefaces; in the 1470s his skill helped make Venice Italy's publishing
            capital. Italy as a whole had print shops in 77 cities and towns by 1500, and over the fifteenth and sixteenth
            centuries about a third of Italy's printers published in Venice.""",
            date=when(1469),
            camera={"center": [10.0, 47.0], "zoom": 4.6},
            entities=[ent("Venice", "Q641", role="print capital"), ent("Nicolas Jenson", "Q965340", role="printer")])
    st.state("venice", active=True)
    st.state("basel", active=True)
    st.state("route3", active=True, line=R3)
    st.put("printers", at=list(VENICE), move="spread", via=[(7.6, 47.6), (9.2, 46.3)])
    conj(st)

    st.step("paris", "Paris, 1470", "1470",
            """In 1470 Johann Heynlin set up a press in Paris, where Peter Schöffer had once worked as a scribe. France became
            the third producer of incunabula by number of editions, after Italy and Germany. Printing houses of the time were run
            by master printers who selected and edited texts, raised capital and sold the books; journeymen, free to change
            employers once their apprenticeships ended, carried the craft to places where printing was rarer.""",
            date=when(1470),
            entities=[ent("Kingdom of France", "Q70972", role="Paris press", show=True)])
    st.state("paris", active=True)
    st.state("route4", active=True, line=R4)
    st.state("spread1", active=False)
    st.state("spread2", active=True, state="new", area=hull(COLOGNE, PARIS, VENICE, BAMBERG, STRAS, km=60))
    st.put("printers", at=list(PARIS), move="spread", via=[(5.0, 48.8)], start=list(STRAS))
    conj(st)

    st.step("east", "Kraków and Aalst, 1473", "1473",
            """In 1473 Kasper Straube published an almanac for the year 1474 at Kraków. In the same year Dirk Martens set up a
            press at Aalst in Flanders, where he printed a book about two lovers by Enea Piccolomini, who became Pope Pius II,
            and Buda too had a press. Printing now reached from Flanders to Poland.""",
            date=when(1473),
            camera={"center": [11.0, 49.5], "zoom": 4.2},
            entities=[ent("Kingdom of Poland", "Q1649871", role="Kraków press", show=True)])
    st.state("krakow", active=True)
    st.state("aalst", active=True)
    st.state("route6", active=True, line=R6)
    st.state("route5", active=True, line=R5)
    st.state("bruges", active=True)
    st.put("printers", at=list(KRAKOW), move="spread", via=[(15.0, 50.3)], start=list(MAINZ))
    conj(st)

    st.step("caxton", "Caxton brings the press to England", "1476",
            """William Caxton, an English merchant and diplomat who had settled in Bruges, saw printing at Cologne on his travels
            and began a press at Bruges with Colard Mansion. He finished his translation of the Troy romance in 1471, and in 1473
            it became the first book printed in English. Back in England he set up a press at Westminster in 1476, and went on to
            print chivalric romances, classical works and histories. He is credited with helping make the London dialect the
            standard throughout England.""",
            date=when(1476),
            camera={"center": [4.0, 50.5], "zoom": 5.0},
            entities=[ent("Kingdom of England", "Q179876", role="Westminster press", show=False),
                      ent("William Caxton", "Q94608", role="printer")])
    st.state("westminster", active=True)
    st.put("printers", at=list(WESTMIN), move="spread", via=[(3.2, 51.2), (1.5, 51.4)], start=list(COLOGNE))
    conj(st)

    st.step("eighty", "A book trade across Europe", "1480",
            """By 1480 printers were active in 110 places across Germany, Italy, France, Spain, the Netherlands, Belgium, Switzerland,
            England, Bohemia and Poland. Lucien Febvre and Henri-Jean Martin conclude that the printed book was used all over
            Europe by this date. In 1481 the Netherlands had printing shops in 21 towns and cities, and Italy and Germany each
            in about 40. Lyon became a key centre of book publishing in the late 1400s.""",
            date=when(1480),
            camera={"center": [10.0, 47.0], "zoom": 3.6},
            entities=[ent(*HRE, show=True)])
    st.state("spread2", active=False)
    st.state("spread3", active=True, state="new", area=hull(PARIS, KRAKOW, VENICE, BASEL, COLOGNE, AALST, WESTMIN, km=80))
    st.state("lyon", active=True)

    st.step("constantinople", "A Hebrew press in the Ottoman capital", "1493",
            """In 1493 Sephardi Jews in the Ottoman Empire established a Hebrew press at Constantinople. An Armenian press
            followed in the empire in 1567 and a Greek press in 1627. In the same year Anton Koberger printed Hartmann Schedel's
            Nuremberg Chronicle, the most heavily illustrated incunable, of which about 1,250 copies survive. Printing had now
            reached the Ottoman capital.""",
            date=when(1493),
            camera={"center": [20.0, 45.0], "zoom": 3.4},
            entities=[ent(*OTT, role="home of the Hebrew press", show=True), ent("Sephardi Jews", "Q102251", role="founders"),
                      ent("Constantinople", "Q16869", role="Hebrew press")])
    st.state("constantinople", active=True)
    st.state("nuremberg", active=True)

    st.step("1500", "About 270 printing cities", "1499 to 1500",
            """The earliest known image of a European, Gutenberg-style print shop, a Dance of Death by Matthias Huss, was made at
            Lyon in 1499. Around 270 European cities had taken part in printing by the end of the century, and presses in Western
            Europe had produced over 20 million copies. Incunabula, books printed up to 1500, number about 30,000 known editions.
            Latin led, followed by German, Italian and French, and as books grew cheaper, vernacular works had begun to
            appear.""",
            date=when(1499, end=(1500, 12)),
            camera={"center": [10.0, 46.0], "zoom": 3.4},
            entities=[ent(*PRESS, role="the technology"), ent(*HRE, show=True)])
    st.state("spread3", active=False)
    st.state("spread4", active=True, state="new",
             area=hull(SEVILLE, LYON, PARIS, KRAKOW, VENICE, LEIPZIG, WESTMIN, FLORENCE, km=70))
    st.state("milan", active=True)
    st.state("florence", active=True)

    features = [
        city("mainz", MAINZ, "Mainz", name="Mainz", qid="Q1720", kind="city"),
        city("strasbourg", STRAS, "Strasbourg", name="Strasbourg", kind="city"),
        city("bamberg", BAMBERG, "Bamberg", name="Bamberg", kind="city"),
        city("cologne", COLOGNE, "Cologne", name="Cologne", kind="city"),
        city("venice", VENICE, "Venice", name="Venice", qid="Q641", kind="city"),
        city("basel", BASEL, "Basel", name="Basel", kind="city"),
        city("paris", PARIS, "Paris", name="Paris", kind="city"),
        city("krakow", KRAKOW, "Kraków", name="Kraków", kind="city"),
        city("aalst", AALST, "Aalst", name="Aalst", kind="city"),
        city("bruges", BRUGES, "Bruges", name="Bruges", kind="city"),
        city("westminster", WESTMIN, "Westminster", name="Westminster", kind="city"),
        city("lyon", LYON, "Lyon", name="Lyon", kind="city"),
        city("nuremberg", NUREMBERG, "Nuremberg", name="Nuremberg", kind="city"),
        city("constantinople", CONSTANT, "Constantinople", name="Constantinople", qid="Q16869", kind="city"),
        city("milan", MILAN, "Milan", name="Milan", kind="city"),
        city("florence", FLORENCE, "Florence", name="Florence", kind="city"),
        march("route1", "Mainz to Strasbourg", R1, route_kind="migration"),
        march("route2", "Mainz to Cologne", R2, route_kind="migration"),
        march("route3", "Rhine to Venice", R3, route_kind="migration"),
        march("route4", "Strasbourg to Paris", R4, route_kind="migration"),
        march("route5", "Cologne to Bruges", R5, route_kind="migration"),
        march("route6", "Mainz to Kraków", R6, route_kind="migration"),
        march("route7", "Mainz to Bamberg", R7, route_kind="migration"),
        region("spread1", "spread", "Rhine and Main, to 1466", hull(MAINZ, BAMBERG, COLOGNE, STRAS, km=40), side="p"),
        region("spread2", "spread", "Central Europe, to 1473", hull(COLOGNE, PARIS, VENICE, BAMBERG, STRAS, km=60), side="p"),
        region("spread3", "spread", "Main printing places, 1480",
               hull(PARIS, KRAKOW, VENICE, BASEL, COLOGNE, AALST, WESTMIN, km=80), side="p"),
        region("spread4", "spread", "Printing towns, 1500",
               hull(SEVILLE, LYON, PARIS, KRAKOW, VENICE, LEIPZIG, WESTMIN, FLORENCE, km=70), side="p"),
    ]
    return st.doc(
        schema=3, slug="printing-press", kind="diffusion",
        entity={"name": "Printing press", "wikidata": "Q144334"},
        title="The spread of the printing press, 1450 to 1500", date_label="1450–1500", year=1450,
        period={"start": {"year": 1450}, "end": {"year": 1500}},
        camera={"center": [10.0, 47.0], "zoom": 4.0},
        intro="""In the middle of the fifteenth century Johannes Gutenberg's movable-type press began to work in Mainz, then the only
        print shop in Europe. Within fifty years around 270 European cities had taken part in printing, and Western presses had
        produced more than 20 million copies. This story follows the spread along its recorded dates, from the Gutenberg
        Bible and the Fust and Schöffer Psalter through Strasbourg, Venice, Paris, Kraków, Aalst, Westminster and the Hebrew
        press of Constantinople. The equipment was portable, which made the press hard to censor and is much of why it spread
        so fast.""",
        outcome="By 1500 printing was a pan-European trade: about 270 towns, over 20 million copies and some 30,000 known editions.",
        uncertainty="""Which printers travelled where is largely unrecorded, so the printers' routes between towns are reconstructions,
        and the areas of spread are envelopes around towns with presses, not territories. Counts of printing towns by 1500 vary:
        around 270 European cities in one count, 236 towns in another, and 282 towns and cities in the Incunabula Short-Title
        Catalogue. The Gutenberg Bible's print run is uncertain: a 1455 letter cites both 158 and 180 copies, and study of
        surviving copies suggests 160 to 185. Fust's suit is placed in 1456, though a
        legal document of November 1455 already records his complaint that Gutenberg had used the partnership's funds for
        other purposes. The Mainz Psalter's colophon is dated 14 August 1457; another account dates the Psalter to 1453 and
        holds that Gutenberg likely designed it. Whether Gutenberg cast his type from punch-made matrices is debated: in 2001
        Blaise Agüera y Arcas and Paul Needham argued from irregularities in his type for a different method, which others have
        not wholly accepted. The 36-line Bible's date (probably 1458 to 1460) and printer are uncertain. Others in Europe were
        experimenting with movable type at the time: quires found in 2015 may have been printed in 1444 to 1446, possibly by
        Procopius Waldvogel of Avignon, and Laurens Janszoon Coster of the Netherlands was once credited with the invention, a
        claim now regarded as legend.""",
        legend=[{"swatch": "#b45309", "label": "Printers' routes (reconstructed)", "style": "line"},
                {"swatch": "#fbbf24", "label": "Towns with presses (approximate area)", "style": "fill"}],
        sources=[{"title": "Printing press - Wikipedia", "url": "https://en.wikipedia.org/wiki/Printing_press", "kind": "web"},
                 {"title": "History of printing - Wikipedia", "url": "https://en.wikipedia.org/wiki/History_of_printing", "kind": "web"},
                 {"title": "Incunable - Wikipedia", "url": "https://en.wikipedia.org/wiki/Incunable", "kind": "web"},
                 {"title": "Global spread of the printing press - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Global_spread_of_the_printing_press", "kind": "web"},
                 {"title": "Johannes Gutenberg - Wikipedia", "url": "https://en.wikipedia.org/wiki/Johannes_Gutenberg", "kind": "web"},
                 {"title": "Gutenberg Bible - Wikipedia", "url": "https://en.wikipedia.org/wiki/Gutenberg_Bible", "kind": "web"},
                 {"title": "Mainz Psalter - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mainz_Psalter", "kind": "web"},
                 {"title": "Johannes Mentelin - Wikipedia", "url": "https://en.wikipedia.org/wiki/Johannes_Mentelin", "kind": "web"},
                 {"title": "Nicolas Jenson - Wikipedia", "url": "https://en.wikipedia.org/wiki/Nicolas_Jenson", "kind": "web"},
                 {"title": "William Caxton - Wikipedia", "url": "https://en.wikipedia.org/wiki/William_Caxton", "kind": "web"},
                 {"title": "Basel - Wikipedia", "url": "https://en.wikipedia.org/wiki/Basel", "kind": "web"},
                 {"title": "Lyon - Wikipedia", "url": "https://en.wikipedia.org/wiki/Lyon", "kind": "web"}],
        sides=[{"id": "p", "name": "Printing", "color": "#b45309"}],
        units=[{"id": "printers", "side": "p", "kind": "group", "label": "Printers carrying the craft"}],
        features=features,
    )
