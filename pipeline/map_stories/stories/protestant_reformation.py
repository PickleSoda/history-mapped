"""The Protestant Reformation, 1517-1648 - map story builder (schema 3, diffusion).
Sources: Wikipedia 'Reformation' (Q12562), read through `brief` and `research`: Luther and the Ninety-five Theses,
Zwingli, Princely Reformation, Royal Reformation in Scandinavia, English reformation, Calvin, Munster, Schmalkaldic
Wars, Council of Trent, French Wars of Religion, Revolt in the Netherlands, Scotland, Stalemate in Switzerland.
Anchors: city points from OSM/Wikidata P625 (places). Reconstructed: every spread route and every region hull
(schematic confessional zones, not borders). No trans-Pacific legs: the story stays in Europe."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

WITTENBERG = (12.643, 51.866)
WORMS = (8.362, 49.630)
ERFURT = (11.03, 50.98)
ZURICH = (8.541, 47.374)
BASEL = (7.588, 47.558)
GENEVA = (6.15, 46.2)
STRASBOURG = (7.751, 48.585)
MARBURG = (8.770, 50.809)
SPEYER = (8.434, 49.317)
KONIGSBERG = (20.51, 54.71)
COPENHAGEN = (12.570, 55.687)
VIBORG = (9.40, 56.45)
STOCKHOLM = (18.071, 59.325)
UPPSALA = (17.64, 59.86)
TRONDHEIM = (10.40, 63.43)
LONDON = (-0.128, 51.507)
EDINBURGH = (-3.188, 55.953)
PARIS = (2.35, 48.86)
NOYON = (3.00, 49.58)
MUNSTER = (7.625, 51.963)
ANTWERP = (4.400, 51.221)
TRENT = (11.126, 46.066)
ROME = (12.483, 41.893)
AUGSBURG = (10.898, 48.369)
PRAGUE = (14.421, 50.087)
SIBIU = (24.15, 45.80)
LEIPZIG = (12.37, 51.34)
KAPPEL = (8.527, 47.232)
BREMEN = (8.80, 53.08)
HAMBURG = (9.99, 53.55)
CAMBRIDGE = (0.12, 52.20)
LYON = (4.84, 45.76)
LA_ROCHELLE = (-1.15, 46.16)
NIDAROS = TRONDHEIM

HRE = ("Holy Roman Empire", "Q12548")
LUTHER = ("Martin Luther", "Q9554")
ZWINGLI = ("Huldrych Zwingli", "Q123034")
CALVIN = ("John Calvin", "Q37577")
CRANMER = ("Thomas Cranmer", "Q199894")
KNOX = ("John Knox", "Q189937")
CHARLES = ("Charles V, Holy Roman Emperor", "Q32500")
CHURCH = ("Catholic Church", "Q9592")
LUTHERANISM = ("Lutheranism", "Q75809")
REFORMED = ("Reformed Christianity", "Q101849")

LEG_WORMS = [WITTENBERG, (12.37, 51.34), ERFURT, (9.7, 50.55), WORMS]
LEG_CALVIN = [NOYON, (4.0, 48.9), (5.8, 48.3), (6.8, 47.8), BASEL]
SPREAD_ZURICH = [WITTENBERG, (11.0, 49.5), (9.5, 48.2), ZURICH]
SPREAD_GENEVA = [BASEL, (7.0, 47.0), GENEVA]
SPREAD_NORTH = [WITTENBERG, (11.0, 53.0), HAMBURG, (10.2, 55.0), COPENHAGEN]
SPREAD_SWEDEN = [COPENHAGEN, (14.0, 57.0), (16.0, 58.4), STOCKHOLM]
SPREAD_ENGLAND = [WITTENBERG, (9.0, 52.2), (5.0, 52.0), (1.8, 51.9), CAMBRIDGE]
SPREAD_PRUSSIA = [WITTENBERG, (16.0, 52.7), KONIGSBERG]
SPREAD_FRANCE = [GENEVA, (5.0, 46.2), (3.5, 47.2), PARIS]
SPREAD_SCOT = [GENEVA, (3.0, 48.0), (0.0, 52.0), EDINBURGH]
SPREAD_NL = [GENEVA, (5.5, 48.0), (5.0, 50.0), ANTWERP]
SPREAD_HUNGARY = [WITTENBERG, (15.5, 50.2), (19.0, 48.5), (22.5, 46.8), SIBIU]

def segs(*ls):
    return chain(*ls)

def build() -> dict:
    st = Story()

    st.step("theses", "Wittenberg, 1517", "Autumn 1517", """A theology professor at Wittenberg, Martin Luther, was shocked by the sale of indulgences to pay for St. Peter's in Rome, which the Dominican Johann Tetzel pushed with unusual zeal. In September 1517 he attacked the idea that people earn justification, and on 31 October he sent his Ninety-five Theses to Archbishop Albert of Brandenburg. Pope Leo X remained uninterested and called the case "a quarrel among friars".""",
            date=when(1517, 10, end=(1517, 12)), camera={"center": [11.0, 50.5], "zoom": 4.6},
            entities=[ent(*LUTHER, role="professor at Wittenberg"), ent(*HRE, role="the realm of Luther's Saxony", show=True),
                      ent(*CHURCH, role="the church he challenged")])
    st.state("wittenberg", active=True, state="founded")
    st.state("rome", active=True)
    st.put("luther", start=list(WITTENBERG), at=list(WITTENBERG), move="march")
    st.note((12.0, 52.2), "Ninety-five Theses, 31 Oct 1517", "event")

    st.step("worms", "A message in print", "1518-1522", """Print carried Luther's ideas: he wrote about one-fifth of all works printed in Germany in the first third of the century, and the presses, scattered across many towns, were beyond the control of central authorities. Luther's case went to the Roman Curia, and on 17 April 1521 he appeared before the Diet at Worms, a town on the Rhine, with Emperor Charles V presiding; his prince, Frederick III of Saxony, had obtained a safe conduct for him, and Luther refused to recant. The reformer's ideas had already reached preachers in the cities, and in the German-speaking south a second voice was rising: Zwingli, who claimed he had begun to preach the Gospel in 1516, became people's priest in Zurich in 1519 and broke the Lenten fast there in 1522.""",
            date=when(1518, 1, end=(1522, 12)), camera={"center": [10.0, 49.5], "zoom": 5.0},
            entities=[ent(*LUTHER, role="summoned before the Diet"), ent(*CHARLES, role="emperor"), ent(*ZWINGLI, role="preacher at Zurich"),
                      ent(*HRE, show=True)])
    st.state("worms", active=True)
    st.state("zurich", active=True)
    st.state("route-worms", active=True, line=chain(LEG_WORMS))
    st.state("route-zurich", active=True, line=chain(SPREAD_ZURICH))
    st.state("lutheran", active=True, area=hull(WITTENBERG, LEIPZIG, ERFURT, km=40))
    st.state("reformed", active=True, area=hull(ZURICH, BASEL, (8.9, 47.5), km=30))
    st.put("luther", at=list(WORMS), move="march", via=LEG_WORMS[1:-1]); conj(st)

    st.step("princes", "The princes take over", "1525-1527", """The first prince to leave Catholicism was Albert of Brandenburg-Ansbach, Grand Master of the Teutonic Knights, who made Prussia a hereditary duchy in April 1525 under an Evangelical state church. Electoral Saxony introduced the Reformation on Christmas Day 1525, and Hesse followed; Philip of Hesse founded the first Evangelical university at Marburg in 1527. At Speyer in 1526 the princes agreed to act as each could answer to God and the emperor, which in practice let them choose their subjects' religion.""",
            date=when(1525, 4, end=(1527, 12)), camera={"center": [13.0, 51.5], "zoom": 4.8},
            entities=[ent(*HRE, role="princes took charge of the church", show=True), ent(*LUTHER, role="the theologian they followed"),
                      ent(*CHARLES, role="busy with war against France")])
    st.state("konigsberg", active=True)
    st.state("marburg", active=True)
    st.state("speyer", active=True)
    st.state("route-prussia", active=True, line=chain(SPREAD_PRUSSIA))
    st.state("lutheran", area=hull(WITTENBERG, LEIPZIG, MARBURG, (9.5, 51.0), km=45))
    st.state("prussia", active=True)
    st.hide("luther")

    st.step("north", "The royal Reformation in the North", "1526-1538", """In Scandinavia the kings led. Denmark's parliament in 1526 barred bishops from seeking confirmation from the pope, and Hans Tausen preached Evangelical sermons at Viborg under royal protection. After Frederick I's death, a war known as the Count's Feud (1534-1536) ended in victory for his openly Protestant son Christian III, king from 1534, who was crowned by Bugenhagen; Bugenhagen also ordained seven superintendents to lead the Church of Denmark, and in 1538 Christian declared the Augsburg Confession the authoritative articles of faith. Norway and Iceland, Danish dependencies, needed vigorous government intervention: the last Catholic archbishop of Nidaros, Olav Engelbrektsson, opposed the changes and fled into exile in 1537, and the Evangelical Gjeble Pederssøn succeeded him. Sweden's Gustav I likewise appointed his own candidates to vacant bishoprics.""",
            date=when(1526, 1, end=(1538, 12)), camera={"center": [11.0, 57.5], "zoom": 4.2},
            entities=[ent(*LUTHERANISM, role="the faith adopted")])
    st.state("copenhagen", active=True)
    st.state("viborg", active=True)
    st.state("stockholm", active=True)
    st.state("nidaros", active=True)
    st.state("route-north", active=True, line=chain(SPREAD_NORTH, SPREAD_SWEDEN))
    st.state("nordic", active=True, area=hull(COPENHAGEN, VIBORG, (10.9, 55.2), km=35))
    st.state("sweden", active=True, area=hull(STOCKHOLM, UPPSALA, (16.5, 58.6), km=35))

    st.step("swiss", "Zurich, Kappel and the stalemate", "1524-1531", """Zurich's council backed Zwingli: images came out of the churches in 1524, and soon after a German communion service replaced the Latin Mass. In 1529 Protestant and Catholic cantons formed rival alliances, and after a bloodless confrontation each jointly ruled community could choose by majority vote. Zurich then blockaded the Catholic cantons, whose army routed Zurich's near Kappel on 11 October 1531; Zwingli was killed in the field and Heinrich Bullinger succeeded him. The defeat halted Protestant expansion in Switzerland.""",
            date=when(1529, 1, end=(1531, 12)), camera={"center": [8.3, 47.2], "zoom": 6.2},
            entities=[ent(*ZWINGLI, role="killed in the battle, 1531"), ent(*REFORMED, role="the Zurich church"), ent(*HRE, show=True)])
    st.state("kappel", active=True, state="contested")
    st.state("reformed", area=hull(ZURICH, BASEL, (8.9, 47.5), STRASBOURG, (9.4, 47.1), km=30))

    st.step("england", "Henry VIII breaks with Rome", "1530-1535", """In England, reformist clerics spread Luther's theology among Cambridge and Oxford scholars, and by around 1535 more than 15,000 copies of William Tyndale's English New Testament had been distributed in secret. The king's wish to annul his marriage to Catherine of Aragon was one of the causes of the break with Rome. Wolsey failed to get the annulment; Thomas Cranmer helped collect arguments that kings had always held authority over the clergy; in 1530 Parliament limited the church courts. Acts of Parliament severed the links with the papacy, and in 1534 the Act of Supremacy declared the king the "only supreme head of the Church of England". Under Henry, Cranmer made few radical changes in the church.""",
            date=when(1530, 1, end=(1535, 12)), camera={"center": [-1.5, 52.5], "zoom": 5.4},
            entities=[ent(*CRANMER, role="argued the king's case"), ent(*CHURCH, role="the authority repudiated")])
    st.state("london", active=True)
    st.state("cambridge", active=True)
    st.state("route-england", active=True, line=chain(SPREAD_ENGLAND))
    st.state("england-area", active=True, area=hull(LONDON, CAMBRIDGE, (-1.5, 51.4), (-1.0, 52.6), km=50))

    st.step("munster", "Anabaptist Munster", "1534-1535", """Radicals took a different road. Melchior Hoffman's followers gathered in Strasbourg expecting Christ's return in 1533; when it passed, many followed the Dutch baker Jan Matthijszoon, who declared Munster the New Jerusalem. The radicals took the town in February 1534 and held out against the bishop and his allies, among them Philip of Hesse. Matthijszoon died in a sortie and John of Leiden proclaimed himself king. Munster fell through treason on 25 June 1535; afterwards most Anabaptist groups took a pacifist approach under Menno Simons, and nearly all Anabaptist communities in Germany, Austria and Switzerland were destroyed. In France, meanwhile, placards attacking the Mass were posted in October 1534, and the persecution of French Protestants intensified.""",
            date=when(1534, 2, end=(1535, 6)), camera={"center": [7.8, 50.5], "zoom": 5.4},
            entities=[ent(*HRE, show=True)])
    st.state("munster", active=True, state="contested")
    st.state("strasbourg", active=True)
    st.state("noyon", active=True)
    st.put("calvin", start=list(NOYON), at=list(NOYON), move="march")

    st.step("calvin", "Calvin and Geneva", "1536", """Calvin, a French lawyer and humanist from Noyon, joined the Protestants and had to flee when the persecution grew after the Placards. He settled in Basel and in 1536 published the first version of the Institutes of the Christian Religion, which he went on rewriting until 1559. That year William Farel persuaded him to settle in Geneva; the two were later banished, but the magistrates called Calvin back in 1541, and Geneva became the centre from which his Reformed teaching reached France, the Netherlands and Scotland.""",
            date=when(1536, 1, end=(1536, 12)), camera={"center": [6.0, 47.6], "zoom": 5.8},
            entities=[ent(*CALVIN, role="author of the Institutes"), ent(*REFORMED, role="the Genevan model")])
    st.state("geneva", active=True)
    st.state("basel", active=True)
    st.state("route-calvin", active=True, line=chain(LEG_CALVIN))
    st.state("route-geneva", active=True, line=chain(SPREAD_GENEVA))
    st.put("calvin", at=list(BASEL), move="march", via=LEG_CALVIN[1:-1]); conj(st)

    st.step("empire", "War, interims and Trent", "1544-1555", """Charles V built a coalition against Hesse and Electoral Saxony and won the Schmalkaldic War; the Augsburg Interim then allowed clerical marriage and communion in both kinds but little more, and Maurice of Saxony got John Frederick's electoral title. Meanwhile Pope Paul III called the Council of Trent, which met in sessions between 1545 and 1563, reaffirmed tradition and good works, and took up the training of priests in diocesan seminaries. The Peace of Augsburg of 25 September 1555 let the Imperial Estates choose between Catholicism and the Augsburg Confession. In the east the Transylvanian Saxons took the Augsburg Confession in 1544.""",
            date=when(1544, 1, end=(1555, 9)), camera={"center": [13.0, 48.5], "zoom": 4.6},
            entities=[ent(*CHARLES, role="won the Schmalkaldic War"), ent("Peace of Augsburg", "Q154577", role="1555 settlement"),
                      ent(*HRE, show=True), ent(*CHURCH, role="answered through Trent")])
    st.hide("calvin")
    st.state("trent", active=True)
    st.state("augsburg", active=True)
    st.state("sibiu", active=True)
    st.state("prague", active=True)
    st.state("route-hungary", active=True, line=chain(SPREAD_HUNGARY))
    st.state("lutheran", area=hull(WITTENBERG, LEIPZIG, MARBURG, HAMBURG, AUGSBURG, (14.5, 51.0), km=60))
    st.state("catholic", active=True, area=hull(TRENT, (11.5, 48.1), (13.0, 47.6), (16.0, 48.2), km=50))
    st.state("hungary", active=True, area=hull(SIBIU, (23.5, 46.5), (22.9, 45.9), km=40))

    st.step("france", "The Huguenots and civil war", "1547-1562", """In France, Protestants were called Huguenots; the Waldensians of the Luberon were massacred in 1545, and in 1547 Henry II set up a special court for heresy cases, the chambre ardente. After about 1555 noble converts such as Jeanne d'Albret, Antoine de Bourbon and Admiral Coligny encouraged less distinguished Huguenots to express their faith in public, and in 1559 the first synod of the Reformed Church of France adopted a confession drafted by Calvin. Between 1555 and 1562 more than 100 ministers were sent from Calvin's Geneva to France. The first of the French Wars of Religion, a series of armed conflicts between Catholics and Huguenots, began after Guise's retainers massacred more than fifty Huguenots at Vassy on 1 March 1562.""",
            date=when(1547, 1, end=(1562, 12)), camera={"center": [2.5, 47.0], "zoom": 5.2},
            entities=[ent(*CALVIN, role="the Genevan source"), ent(*REFORMED, role="French Calvinists")])
    st.state("paris", active=True)
    st.state("route-france", active=True, line=chain(SPREAD_FRANCE))
    st.state("france-area", active=True, area=hull(LA_ROCHELLE, (1.5, 44.0), LYON, (3.5, 47.5), km=70))

    st.step("scotland", "Scotland and the Calvinist church", "1560", """The Reformation Parliament of 1560 repudiated the pope's authority, forbade the Mass and approved a Protestant confession. It followed a revolution against French influence under the regent Mary of Guise, who governed for her absent daughter Mary, Queen of Scots. John Knox is regarded as the leader of the Scottish reformation. Protestantism triumphed there comparatively easily, but its form, Presbyterian or episcopal, was settled only through a long struggle in the seventeenth century.""",
            date=when(1560, 8), camera={"center": [-3.0, 55.0], "zoom": 5.6},
            entities=[ent(*KNOX, role="leader of the Scottish reformation"), ent(*REFORMED, role="the Genevan model")])
    st.state("edinburgh", active=True)
    st.state("route-scot", active=True, line=chain(SPREAD_SCOT))
    st.state("scotland-area", active=True, area=hull(EDINBURGH, (-3.9, 56.0), (-2.5, 56.6), km=45))

    st.step("netherlands", "Iconoclasm in the Netherlands", "1566-1567", """In the seventeen provinces of the Habsburg Netherlands more Protestants were persecuted between 1523 and 1555 than in any other country. Reformed teaching spread among the Walloons through letters with Calvin and the Genevan academy. In August 1566 a mob sacked Antwerp Cathedral, and an iconoclastic movement ran across the provinces. In 1567 Philip II appointed the Duke of Alba to crush the riots; Alba arrived at the head of a 20,000-strong army and began a reign of terror that led to the execution of thousands, and the uprising that followed became the Dutch Revolt.""",
            date=when(1566, 8, end=(1567, 12)), camera={"center": [4.8, 51.0], "zoom": 6.2},
            entities=[ent(*REFORMED, role="Calvinist congregations"), ent(*CALVIN, role="correspondent of the Walloons")])
    st.state("antwerp", active=True, state="burning")
    st.state("route-nl", active=True, line=chain(SPREAD_NL))
    st.state("nl-area", active=True, area=hull(ANTWERP, (3.7, 50.8), (5.5, 51.2), (4.7, 52.2), km=40))

    st.step("thirty", "Thirty Years' War and Westphalia", "1618-1648", """Confessional rivalry inside the Holy Roman Empire ended in the Thirty Years' War, which began in 1618 in the Bohemian lands. The Peace of Westphalia, signed in October 1648 at Osnabrück and Munster, closed the war: all parties recognised the Peace of Augsburg, with Calvinism now added to Catholicism and Lutheranism as the options for each prince, and Christians whose denomination was not the established church were guaranteed the right to practise it in public during allotted hours and in private at will. The end of the war in 1648 is one of the end dates most often given for the Reformation era; others are the Peace of Augsburg in 1555 and the war's outbreak in 1618, and the era's end is disputed among modern scholars.""",
            date=when(1618, 5, end=(1648, 10)), camera={"center": [11.0, 50.5], "zoom": 4.6},
            entities=[ent("Thirty Years' War", "Q2487", role="the war of 1618-1648", show=False), ent("Peace of Westphalia", "Q150995", role="1648 settlement"),
                      ent(*HRE, show=True)])
    st.state("prague", active=True, state="contested")
    st.state("westphalia", active=True)
    st.state("catholic", area=hull(TRENT, AUGSBURG, (13.0, 47.6), (16.0, 48.2), (11.5, 48.5), km=60))

    features = [
        city("wittenberg", WITTENBERG, "Wittenberg", name="Wittenberg", kind="city"),
        city("rome", ROME, "Rome", name="Rome", kind="city"),
        city("worms", WORMS, "Worms", name="Worms", kind="city"),
        city("zurich", ZURICH, "Zurich", name="Zurich", kind="city"),
        city("konigsberg", KONIGSBERG, "Konigsberg", name="Konigsberg", kind="city"),
        city("marburg", MARBURG, "Marburg", name="Marburg", kind="city"),
        city("speyer", SPEYER, "Speyer", name="Speyer", kind="city"),
        city("copenhagen", COPENHAGEN, "Copenhagen", name="Copenhagen", kind="city"),
        city("viborg", VIBORG, "Viborg", name="Viborg", kind="city"),
        city("stockholm", STOCKHOLM, "Stockholm", name="Stockholm", kind="city"),
        city("nidaros", TRONDHEIM, "Nidaros", name="Nidaros", kind="city"),
        site("kappel", KAPPEL, "Battle of Kappel, 1531", "Battle of Kappel", "Q683526"),
        city("london", LONDON, "London", name="London", kind="city"),
        city("cambridge", CAMBRIDGE, "Cambridge", name="Cambridge", kind="city"),
        city("munster", MUNSTER, "Munster", name="Munster", kind="city"),
        city("strasbourg", STRASBOURG, "Strasbourg", name="Strasbourg", kind="city"),
        city("noyon", NOYON, "Noyon", name="Noyon", kind="city"),
        city("basel", BASEL, "Basel", name="Basel", kind="city"),
        city("geneva", GENEVA, "Geneva", name="Geneva", qid="Q71", kind="city"),
        city("trent", TRENT, "Trent", name="Trent", kind="city"),
        city("augsburg", AUGSBURG, "Augsburg", name="Augsburg", qid="Q2749", kind="city"),
        city("sibiu", SIBIU, "Hermannstadt (Sibiu)", name="Sibiu", kind="city"),
        city("prague", PRAGUE, "Prague", name="Prague", kind="city"),
        city("edinburgh", EDINBURGH, "Edinburgh", name="Edinburgh", kind="city"),
        city("paris", PARIS, "Paris", name="Paris", kind="city"),
        city("antwerp", ANTWERP, "Antwerp", name="Antwerp", kind="city"),
        site("westphalia", (7.628, 51.962), "Westphalia peace, 1648", "Peace of Westphalia", "Q150995"),
        march("route-worms", "Luther to Worms, 1521", chain(LEG_WORMS), route_kind="road"),
        march("route-zurich", "Wittenberg to Zurich", chain(SPREAD_ZURICH), route_kind="pilgrimage"),
        march("route-prussia", "Wittenberg to Prussia", chain(SPREAD_PRUSSIA), route_kind="pilgrimage"),
        march("route-north", "Wittenberg to Denmark and Sweden", chain(SPREAD_NORTH, SPREAD_SWEDEN), route_kind="pilgrimage"),
        march("route-england", "Luther's books to England", chain(SPREAD_ENGLAND), route_kind="pilgrimage"),
        march("route-calvin", "Calvin to Basel, 1534-35", chain(LEG_CALVIN), route_kind="road"),
        march("route-geneva", "Basel to Geneva", chain(SPREAD_GENEVA), route_kind="pilgrimage"),
        march("route-hungary", "Wittenberg to Transylvania", chain(SPREAD_HUNGARY), route_kind="pilgrimage"),
        march("route-scot", "Geneva to Scotland", chain(SPREAD_SCOT), route_kind="pilgrimage"),
        march("route-france", "Geneva to France", chain(SPREAD_FRANCE), route_kind="pilgrimage"),
        march("route-nl", "Geneva to the Netherlands", chain(SPREAD_NL), route_kind="pilgrimage"),
        region("lutheran", "spread", "Lutheran lands", hull(WITTENBERG, LEIPZIG, ERFURT, km=40), side="lu"),
        region("reformed", "spread", "Reformed lands", hull(ZURICH, BASEL, km=30), side="rf"),
        region("nordic", "spread", "Danish Lutheran church", hull(COPENHAGEN, VIBORG, (10.9, 55.2), km=35), side="lu"),
        region("sweden", "spread", "Swedish church", hull(STOCKHOLM, UPPSALA, (16.5, 58.6), km=35), side="lu"),
        region("england-area", "spread", "Church of England", hull(LONDON, CAMBRIDGE, (-1.5, 51.4), km=50), side="an"),
        region("scotland-area", "spread", "Scottish Reformation", hull(EDINBURGH, (-3.9, 56.0), (-2.5, 56.6), km=45), side="rf"),
        region("france-area", "spread", "Huguenot France (schematic)", hull(LA_ROCHELLE, LYON, (3.5, 47.5), km=70), side="rf"),
        region("nl-area", "spread", "Reformed Netherlands", hull(ANTWERP, (3.7, 50.8), (5.5, 51.2), km=40), side="rf"),
        region("prussia", "spread", "Duchy of Prussia", hull(KONIGSBERG, km=60), side="lu"),
        region("hungary", "spread", "Transylvanian Saxons", hull(SIBIU, (23.5, 46.5), km=40), side="lu"),
        region("catholic", "extent", "Catholic south (schematic)", hull(TRENT, (11.5, 48.1), km=50), side="ca"),
    ]
    return st.doc(
        schema=3, slug="protestant-reformation", kind="diffusion",
        entity={"name": "Reformation", "wikidata": "Q12562"},
        title="The Protestant Reformation, 1517-1648", date_label="1517-1648", year=1517,
        period={"start": {"year": 1517, "month": 10}, "end": {"year": 1648, "month": 10}},
        camera={"center": [10.0, 50.0], "zoom": 4.0},
        intro="""On 31 October 1517 a Saxon theology professor sent a letter against indulgences to Archbishop Albert of Brandenburg, and within a generation Western Christianity had split. This story follows how the movement travelled: from Wittenberg to the Rhine and the princes of the Empire, to Zurich and then Calvin's Geneva, up to Denmark and Sweden under their kings, across the Channel to England, and by Geneva's influence to France, the Netherlands and Scotland. It also marks the Catholic answer at Trent, the peace of Augsburg, and the Peace of Westphalia of 1648, one of the dates most often given for the end of the era.""",
        outcome="By 1648 Western Europe was divided into Catholic, Lutheran, Reformed and Anglican territories, and princes largely decided their subjects' religion.",
        uncertainty="Every spread route is a schematic line from a source city to a destination, not a travelled road, except Luther's trip to Worms and Calvin's flight to Basel, whose waypoints are reconstructed. All shaded regions are conjectural hulls around named towns, not borders. The Kappel battle point is approximate. Accounts differ on when the German communion service replaced the Mass in Zurich: one gives 1525, another two years after the images were removed in 1524. Scholars disagree on when the Reformation era ends; the dates most often given are 1555, 1618 and 1648. Overseas spread, such as to English North America, is left out of this story.",
        legend=[{"swatch": "#b45309", "label": "Lutheran", "style": "fill"}, {"swatch": "#1d4ed8", "label": "Reformed", "style": "fill"},
                {"swatch": "#7c3aed", "label": "Anglican", "style": "fill"}, {"swatch": "#6b7280", "label": "Catholic (schematic)", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Spread route (schematic)", "style": "line"}],
        sources=[{"title": "Reformation - Wikipedia", "url": "https://en.wikipedia.org/wiki/Reformation", "kind": "web"},
                 {"title": "Martin Luther - Wikipedia", "url": "https://en.wikipedia.org/wiki/Martin_Luther", "kind": "web"},
                 {"title": "Huldrych Zwingli - Wikipedia", "url": "https://en.wikipedia.org/wiki/Huldrych_Zwingli", "kind": "web"},
                 {"title": "John Calvin - Wikipedia", "url": "https://en.wikipedia.org/wiki/John_Calvin", "kind": "web"},
                 {"title": "Christian III of Denmark - Wikipedia", "url": "https://en.wikipedia.org/wiki/Christian_III_of_Denmark", "kind": "web"},
                 {"title": "Olav Engelbrektsson - Wikipedia", "url": "https://en.wikipedia.org/wiki/Olav_Engelbrektsson", "kind": "web"},
                 {"title": "Thomas Cranmer - Wikipedia", "url": "https://en.wikipedia.org/wiki/Thomas_Cranmer", "kind": "web"},
                 {"title": "Thirty Years' War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Thirty_Years%27_War", "kind": "web"},
                 {"title": "Peace of Westphalia - Wikipedia", "url": "https://en.wikipedia.org/wiki/Peace_of_Westphalia", "kind": "web"}],
        sides=[{"id": "lu", "name": "Lutheran", "color": "#b45309"}, {"id": "rf", "name": "Reformed", "color": "#1d4ed8"},
               {"id": "an", "name": "Anglican", "color": "#7c3aed"}, {"id": "ca", "name": "Catholic", "color": "#6b7280"}],
        units=[{"id": "luther", "side": "lu", "kind": "group", "label": "Luther"},
               {"id": "calvin", "side": "rf", "kind": "group", "label": "Calvin"}],
        features=features,
    )
