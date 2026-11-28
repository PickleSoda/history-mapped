"""Charlemagne's wars of expansion, 768-814 — map story builder (schema 3, expansion).
Sources: the Wikipedia article on Charlemagne (Q3044), read through `brief` and `research`; Saxon Wars,
Massacre of Verden and Battle of Roncevaux Pass for the Saxon regions, the massacre site and the rearguard.
Anchors: towns and passes from their OSM/Wikidata points (places tool). Reconstructed: every march line,
the extent hulls (Lombard kingdom, Saxony, Bavaria, Avar march, Danish kingdom) and the unit positions
between named places."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

AACHEN = (6.084, 50.776)
WORMS = (8.362, 49.630)
SUSA = (7.049, 45.138)
PAVIA = (9.155, 45.186)
VERONA = (10.986, 45.443)
ROME = (12.483, 41.893)
CIVIDALE = (13.439, 46.073)
SALERNO = (14.759, 40.680)
BENEVENTO = (14.782, 41.130)
MARSBERG = (8.855, 51.460)
PADERBORN = (8.753, 51.718)
VERDEN = (9.236, 52.940)
MAGDEBURG = (11.640, 52.131)
RONCE = (-1.324, 43.020)
PAMPLONA = (-1.652, 42.816)
BARCELONA = (2.177, 41.383)
GIRONA = (2.820, 41.979)
REGENSBURG = (12.097, 49.020)
BOLZANO = (11.355, 46.498)
VIENNA = (16.373, 48.208)
FRANKFURT = (8.682, 50.111)
SCHLESWIG = (9.40, 54.50)       # conjectural centre of Gudfred's Danes
HALT810 = (9.30, 53.05)         # conjectural: where the 810 march stopped, short of the Danes
LIPPE = (8.40, 51.70)           # conjectural mid-Westphalia
THURINGIA = (10.90, 51.00)      # conjectural
MONT_CENIS = (6.90, 45.25)      # assumed Alpine crossing to Susa (the source says only "crossed the Alps")

FRANCIA = ("Frankish kingdom", "Q146246")
LOMBARDS = ("Kingdom of the Lombards", "Q854415")
EMPIRE = ("Carolingian Empire", "Q31929")
BYZ = ("Byzantine Empire", "Q12544")

ITALY1 = [AACHEN, WORMS, (7.6, 47.55), (6.15, 46.2), (6.3, 45.6), (6.35, 45.28), MONT_CENIS, SUSA, PAVIA]
ITALY2 = [PAVIA, VERONA, PAVIA, (10.5, 44.0), ROME]
SAX1 = [AACHEN, (7.5, 51.3), MARSBERG]
SAX2 = [MARSBERG, PADERBORN, LIPPE, VERDEN]
SPAIN = [PADERBORN, FRANKFURT, (3.0, 47.0), (-0.5, 45.0), RONCE]
SPAIN2 = [RONCE, PAMPLONA]
IT786 = [ROME, (13.8, 41.2), BENEVENTO]
BAV = [WORMS, (10.0, 49.0), REGENSBURG]
AVAR = [REGENSBURG, (14.2, 48.3), VIENNA]
DANE = [AACHEN, (7.5, 51.6), (8.6, 52.4), HALT810]

# Saxon lands: Westphalia (west, nearest the Franks), Engria, Eastphalia to the Elbe, Nordalbingia below Jutland.
SAXON_HULL = hull((7.3, 51.8), (7.3, 52.4), (8.3, 53.1), (9.7, 54.0), (10.6, 53.3), MAGDEBURG,
                  (10.6, 51.75), MARSBERG, PADERBORN, VERDEN, km=25)
# Agilolfing Bavaria: west edge on the Lech, south to Bolzano, north to the Nordgau.
BAV_HULL = hull(REGENSBURG, BOLZANO, (11.0, 47.6), (11.1, 48.7), (13.5, 47.8), (12.7, 49.7), km=20)
# Danish kingdom north of the Eider (Nordalbingia below it was Saxon, then Obotrite).
DANISH_HULL = hull(SCHLESWIG, (9.0, 55.5), (10.5, 55.0), (9.9, 54.6), km=20)


def mv(st, uid, at, via=(), start=None, move="march", c=True):
    kw = {"start": list(start)} if start else {}
    st.put(uid, at=list(at), move=move, via=[list(p) for p in via], **kw)
    if c:
        conj(st)


def build() -> dict:
    st = Story()

    st.step("accession", "A king of the Franks", "768-771", """Charlemagne became king of the Franks in 768 on the death of his father Pepin the Short, sharing the realm with his brother Carloman I; the annals give Charlemagne Austrasia and Carloman Burgundy, Provence, Aquitaine and Alamannia. Carloman died in December 771 and Charlemagne ruled alone over a kingdom that covered nearly all of present-day France and Switzerland and parts of Germany and the Low Countries. He continued his father's policy of protecting the papacy, and that role, with Saxon raids on the eastern frontier, drew him into his first wars. The map shows the Frankish kingdom as it stood before the conquests began.""",
            date=when(768, end=(771, 12)), camera={"center": [8.0, 48.5], "zoom": 4.2},
            entities=[ent(*FRANCIA, role="the realm he inherited", show=True),
                      ent("Charlemagne", "Q3044", role="king of the Franks"),
                      ent("Carloman I", "Q191003", role="co-ruler until 771")])
    st.state("aachen", active=True)

    st.step("eresburg", "The first Saxon war", "772", """In his first campaigning season as sole king, Charlemagne answered Saxon border raids by marching into their country and destroying the pagan Irminsul at Eresburg, taking its gold and silver. The success fixed his standing among his brother's former supporters and paid for later campaigns. It was the opening of more than thirty years of almost continuous warfare against the Saxons, a people of four regions: Westphalia nearest the Franks, then Engria, Eastphalia farthest, and Nordalbingia to the north at the base of the Jutland peninsula.""",
            date=when(772), camera={"center": [8.0, 51.5], "zoom": 5.4},
            entities=[ent(*FRANCIA, show=True), ent("Saxon Wars", "Q499909", role="the war this campaign opened")])
    st.state("saxon-route", active=True, line=chain(SAX1))
    st.state("eresburg", active=True, state="captured", by="f")
    st.put("king", start=list(AACHEN), at=list(MARSBERG), move="march", via=[list(p) for p in SAX1[1:-1]])
    conj(st)

    st.step("pavia", "Over the Alps to Pavia", "Late 773-June 774", """Pope Adrian I asked Charlemagne to win back papal cities taken by the Lombard king Desiderius. A gift of gold for their return was refused, so the Frankish army crossed the Alps in late 773 and besieged the Lombard capital Pavia. Leaving his uncle Bernard at the siege, Charlemagne took Verona, where Desiderius's son Adalgis held Carloman's sons; the boys vanish from the record. At Easter 774 he visited Rome and swore oaths with the pope, then returned to Pavia, where disease struck the defenders; the city surrendered by June.""",
            date=when(773, 10, end=(774, 6)), camera={"center": [10.0, 45.0], "zoom": 5.4},
            entities=[ent(*LOMBARDS, role="the defeated kingdom", show=True), ent(*FRANCIA, show=True),
                      ent("Desiderius", "Q297520", role="last Lombard king"),
                      ent("Leo III", "Q132086", role="pope in 800")] [:3])
    st.state("italy-route", active=True, line=chain(ITALY1, ITALY2))
    st.state("pavia", active=True, state="captured", by="f")
    st.state("verona", active=True, state="captured", by="f")
    st.state("rome", active=True)
    st.state("lombard-land", active=True, area=hull(PAVIA, VERONA, SUSA, CIVIDALE, (11.0, 44.2), km=40))
    st.put("king", start=list(MARSBERG), at=list(PAVIA), move="march", via=[list(p) for p in ITALY1[1:-1]])
    conj(st)

    st.step("friuli", "Rebels and raiders", "775-776", """While Charlemagne was in Italy the Saxons raided the Frankish border, drawing a counter-raid in autumn 774 and a reprisal campaign in 775. Then Duke Hrodgaud of Friuli rebelled and drew Charlemagne back to Italy. He crushed the rising quickly, shared out Hrodgaud's lands among Franks to secure Lombardy, and wintered in Italy issuing charters and taking Lombard hostages. In 776 he turned north again for a brief and destructive Saxon campaign, after which many Saxons gave up captives and lands and accepted baptism.""",
            date=when(775, end=(776, 12)), camera={"center": [10.0, 48.0], "zoom": 4.6},
            entities=[ent(*FRANCIA, show=True)])
    st.state("cividale", active=True)
    mv(st, "king", MARSBERG, via=[VERONA, CIVIDALE, (10.5, 47.0), (9.0, 49.5), (8.6, 50.6)])

    st.step("spain", "Paderborn and the Pyrenees", "777-778", """At an assembly at Paderborn in 777 many Saxons submitted, though the magnate Widukind fled to Denmark. Envoys from dissident factions in al-Andalus also came, among them Sulayman al-Arabi, governor of Barcelona and Girona, who sought Frankish protection against Cordoba. Charlemagne saw a chance to secure his southern frontier and crossed the Pyrenees in 778. He met little resistance until, on the way back, Basque forces ambushed his rearguard at Roncevaux Pass; the Franks lost the battle but withdrew with most of the army intact.""",
            date=when(777, end=(778, 12)), camera={"center": [3.0, 46.0], "zoom": 4.8},
            entities=[ent(*FRANCIA, show=True),
                      ent("Abbasid Caliphate", "Q12536", role="the wider Muslim world, whose western emirate ruled Cordoba")][:1])
    st.state("spain-route", active=True, line=chain(SPAIN, SPAIN2))
    st.state("roncevaux", active=True, state="contested")
    st.state("barcelona", active=True)
    st.state("girona", active=True)
    mv(st, "king", PAMPLONA, via=SPAIN[1:-1] + [RONCE])

    st.step("verden", "Widukind returns: Verden", "782", """In summer 782 Widukind came back from Denmark and defeated a Frankish army in Saxony, possibly because of rivalry among its counts. Charlemagne came to Verden on hearing of the defeat, but Widukind had fled. He made the Saxon magnates hand over prisoners, and the annals record that 4,500 of them were beheaded; the historian Johannes Fried writes that the figure may be exaggerated but the event itself is not in doubt. The harsh law code known as the Capitulatio de partibus Saxoniae, with death for pagan practice, was probably issued just after the massacre or just before it.""",
            date=when(782), camera={"center": [8.5, 52.0], "zoom": 5.6},
            entities=[ent(*FRANCIA, show=True), ent("Massacre of Verden", "Q820211", role="the executions the annals record"),
                      ent("Widukind", "Q320348", role="Saxon leader")])
    st.state("saxon-route", line=chain(SAX1, SAX2))
    st.state("verden", active=True)
    st.state("saxony", active=True, state="contested", area=SAXON_HULL)
    mv(st, "king", VERDEN, via=[(7.5, 50.5), MARSBERG, PADERBORN, LIPPE], start=PAMPLONA)

    st.step("saxon-end", "Westphalia, Thuringia and Widukind's baptism", "783-785", """For the next years Charlemagne tried to finish the Saxon conquest. He pressed into Westphalia in 783 and Thuringia in 784, while his son Charles the Younger kept up operations in the west. The armies took wealth and carried off captives as slaves, and unusually the king campaigned through the winter. By 785 resistance was broken and Westphalia fully commanded. That summer he persuaded Widukind to stop fighting, and Widukind was baptised with Charlemagne as godfather, closing this phase of the Saxon Wars.""",
            date=when(783, end=(785, 12)), camera={"center": [9.5, 51.8], "zoom": 5.4},
            entities=[ent(*FRANCIA, show=True)])
    st.state("saxony", state="held")
    mv(st, "king", THURINGIA, via=[LIPPE, (9.5, 51.4)])

    st.step("benevento", "South to Benevento", "786-787", """Charlemagne reached Italy by Christmas 786 and marched into the duchy of Benevento to extend his reach into the south. Duke Arechis withdrew to the fortified position at Salerno and offered his fealty, giving hostages that included his son Grimoald. Envoys from Constantinople also met the king, and he broke his daughter Rotrude's betrothal to Constantine VI, probably in anger at being left out of the Council of Nicaea. After Arechis died, Grimoald was sent back as duke, and a Byzantine force that invaded was repulsed.""",
            date=when(786, 12, end=(787, 12)), camera={"center": [12.5, 42.5], "zoom": 5.4},
            entities=[ent(*FRANCIA, show=True), ent(*BYZ, role="its envoys met Charlemagne", show=True),
                      ent("Pepin of Italy", "Q299645", role="Charlemagne's son, king of the Lombards since 781")])
    st.state("italy-route", line=chain(ITALY1, ITALY2, IT786))
    st.state("salerno", active=True)
    st.state("benevento", active=True)
    mv(st, "king", BENEVENTO, via=[(11.0, 47.0), VERONA, ROME, (13.8, 41.2)], start=THURINGIA)

    st.step("bavaria", "Bavaria absorbed", "787-788", """Bavaria was ruled by Duke Tassilo, Charlemagne's first cousin, whose sons were grandsons of Desiderius and so a possible danger in Lombardy. In 787 Charlemagne divided his army for a three-pronged advance; Tassilo saw his weak position and submitted as vassal. The next year he was accused of plotting with the Avars, deposed and sent to a monastery, and Bavaria was taken into the kingdom. Charlemagne then spent several years at Regensburg, consolidating rule and fighting the Avars.""",
            date=when(787, end=(788, 12)), camera={"center": [11.5, 48.5], "zoom": 5.6},
            entities=[ent(*FRANCIA, show=True)])
    st.state("bavaria-route", active=True, line=chain(BAV))
    st.state("regensburg", active=True)
    st.state("bavaria", active=True, state="held", area=BAV_HULL)
    mv(st, "king", REGENSBURG, via=[(8.5, 47.8), (10.5, 48.7)], start=BENEVENTO)

    st.step("avars", "Against the Avars", "788-792", """From Bavaria and from Italy the Franks struck the Avars in 788, and Charlemagne led his own campaigns in 791 and 792. In 792, while the court was at Regensburg, his eldest son Pepin the Hunchback, set aside from the succession, plotted with Bavarian nobles to kill the king and his brothers. The plot was betrayed, Pepin went to a monastery and many co-conspirators were executed. A council at Regensburg that year also condemned the adoptionist teaching of the Spanish church.""",
            date=when(788, end=(792, 12)), camera={"center": [14.0, 48.2], "zoom": 5.6},
            entities=[ent(*FRANCIA, show=True), ent("Pepin the Hunchback", "Q302212", role="plotted against his father in 792")])
    st.state("bavaria-route", line=chain(BAV, AVAR))
    st.state("avar-march", active=True, state="contested", area=hull(VIENNA, (17.5, 47.2), (15.5, 47.0), (14.5, 47.8), km=35))
    mv(st, "king", VIENNA, via=[(14.2, 48.3)])

    st.step("saxon-790s", "Annual Saxon campaigns", "794-799", """After the Council of Frankfurt in 794, Charlemagne launched annual campaigns into Saxony through 799. The annals speak of burning, ravaging and laying waste, and large numbers of Saxons were removed to Francia while Frankish nobles and soldiers took their places. The long Saxon war drew the court to Aachen, where he built a palace and the chapel that is now part of the cathedral. Meanwhile his son Pepin of Italy fought the Avars from the south, and their kingdom collapsed, opening the east to Frankish rule.""",
            date=when(794, end=(799, 12)), camera={"center": [9.5, 50.8], "zoom": 5.0},
            entities=[ent(*FRANCIA, show=True), ent("Aachen", "Q1017", role="court from the 790s"),
                      ent("Pepin of Italy", "Q299645", role="fought the Avars")])
    st.state("saxon-route", line=chain(SAX1, SAX2, [VERDEN, MAGDEBURG]))
    st.state("saxony", state="captured", by="f")
    st.state("avar-march", state="captured", by="f")
    st.state("frankfurt", active=True)
    mv(st, "king", MAGDEBURG, via=[FRANKFURT, (9.8, 51.5)], start=VIENNA)

    st.step("empire", "Emperor in Rome", "December 800", """On Christmas Day 800 Pope Leo III crowned Charlemagne emperor in Rome, making him the first recognised emperor to rule from the west since the fall of the Western Roman Empire about three centuries earlier. The crowning followed years of acting as the papacy's defender and came after the subjugation of Lombardy, Bavaria and much of Saxony. Historians still differ over what the coronation was meant to achieve and how far Charlemagne planned it; his realm is now known as the Carolingian Empire.""",
            date=when(800, 12), camera={"center": [9.5, 46.5], "zoom": 4.2},
            entities=[ent(*EMPIRE, show=True), ent("Leo III", "Q132086", role="crowned him emperor")])
    st.state("rome", state="held")
    mv(st, "king", ROME, via=[AACHEN, (8.0, 46.5), (10.5, 44.0)], start=MAGDEBURG)

    st.step("danes", "Saxon lands and Danish frontier", "804-811", """In 804 Charlemagne made his last Saxon campaign, seizing land east of the Elbe, removing its Saxon population and giving it to his Obotrite allies. Danish raids began around 800, and King Gudfred, uneasy at Frankish power, sought talks that failed. In 808 Gudfred's incursion into Obotrite lands drew an army under Charles the Younger. In 810 Charlemagne marched against Gudfred, who was murdered before he arrived. His successor Hemming made peace, settled by a commission under Wala in 811.""",
            date=when(804, end=(811, 12)), camera={"center": [10.0, 53.0], "zoom": 5.2},
            entities=[ent(*EMPIRE, show=True)])
    st.state("danish-route", active=True, line=chain(DANE))
    st.state("danish-zone", active=True, state="contested", area=DANISH_HULL)
    mv(st, "king", HALT810, via=DANE[1:-1], start=ROME)
    st.put("danes", start=list(SCHLESWIG), at=list(SCHLESWIG), state="ready")

    st.step("death", "The realm at his death", "January 814", """Charlemagne died at Aachen on 28 January 814, aged 65 if, as most scholars now accept, he was born in April 748. By then the Lombard kingdom had been annexed, the Saxons forced under Frankish rule and faith, Bavaria absorbed and the Avar kingdom broken, and campaigns led by his son Louis had extended the Spanish March beyond the Pyrenees, taking Barcelona in 801. The Danes posed no threat for the rest of his reign, though that war and the earlier contest over Saxony helped set the stage for the Viking raids of the later ninth century.""",
            date=when(814, 1), camera={"center": [8.0, 47.5], "zoom": 3.9},
            entities=[ent(*EMPIRE, show=True), ent("Louis the Pious", "Q43974", role="his successor")])
    st.state("aachen", state="held")
    st.hide("danes")
    mv(st, "king", AACHEN, via=[(8.0, 52.3), (7.0, 51.6)], start=HALT810)

    features = [
        city("aachen", AACHEN, "Aachen", name="Aachen", qid="Q1017", kind="city"),
        city("pavia", PAVIA, "Pavia", name="Pavia", kind="city"),
        city("verona", VERONA, "Verona", name="Verona", kind="city"),
        city("rome", ROME, "Rome", name="Rome", kind="city"),
        city("cividale", CIVIDALE, "Cividale (Friuli)", name="Cividale del Friuli", kind="town"),
        city("salerno", SALERNO, "Salerno", name="Salerno", kind="town"),
        city("benevento", BENEVENTO, "Benevento", name="Benevento", kind="town"),
        city("regensburg", REGENSBURG, "Regensburg", name="Regensburg", kind="city"),
        city("barcelona", BARCELONA, "Barcelona", name="Barcelona", kind="city"),
        city("girona", GIRONA, "Girona", name="Girona", kind="town"),
        city("frankfurt", FRANKFURT, "Frankfurt", name="Frankfurt", kind="town"),
        city("verden", VERDEN, "Verden", name="Verden", kind="town"),
        city("eresburg", MARSBERG, "Eresburg (Marsberg)", name="Eresburg", kind="site"),
        city("roncevaux", RONCE, "Roncevaux Pass, 778", name="Roncevaux Pass", kind="pass"),
        march("saxon-route", "Saxon campaigns (reconstructed)", chain(SAX1, SAX2, [VERDEN, MAGDEBURG]), route_kind="campaign"),
        march("italy-route", "Italian campaigns (reconstructed)", chain(ITALY1, ITALY2, IT786), route_kind="campaign"),
        march("spain-route", "Spanish expedition, 778 (reconstructed)", chain(SPAIN, SPAIN2), route_kind="campaign"),
        march("bavaria-route", "Bavaria and Avar march (reconstructed)", chain(BAV, AVAR), route_kind="campaign"),
        march("danish-route", "March against Gudfred, 810 (reconstructed)", chain(DANE), route_kind="campaign"),
        region("lombard-land", "extent", "Lombard kingdom taken, 774", hull(PAVIA, VERONA, SUSA, CIVIDALE, (11.0, 44.2), km=40), side="f"),
        region("saxony", "extent", "Saxon lands", SAXON_HULL, side="f"),
        region("bavaria", "extent", "Duchy of Bavaria", BAV_HULL, side="f"),
        region("avar-march", "extent", "Avar frontier lands", hull(VIENNA, (17.5, 47.2), (15.5, 47.0), (14.5, 47.8), km=35), side="f"),
        region("danish-zone", "front", "Danish kingdom (approximate)", DANISH_HULL, side="o"),
    ]
    return st.doc(
        schema=3, slug="charlemagne", kind="expansion",
        entity={"name": "Charlemagne", "wikidata": "Q3044"},
        title="Charlemagne's wars of expansion, 768-814", date_label="768-814", year=768,
        period={"start": {"year": 768}, "end": {"year": 814, "month": 1}},
        camera={"center": [9.0, 48.0], "zoom": 4.0},
        intro="""Charlemagne became king of the Franks in 768 and died as emperor in 814, and war filled most of the years between. He overthrew the Lombard kingdom of northern Italy in 774 at the pope's request, spent more than thirty years subduing the pagan Saxons of what is now northern Germany, crossed the Pyrenees in a Spanish expedition that ended in defeat at Roncevaux, absorbed the duchy of Bavaria, and broke the Avar kingdom with his son Pepin of Italy. In 800 he was crowned emperor in Rome; after that his wars mostly secured the frontiers, and he rarely led armies himself. This replay follows the main wars in date order, with the marches of the king's own army and the lands each war added to the Frankish realm.""",
        outcome="""The Frankish realm grew into an empire spanning most of western and central Europe, but the war with the Danes and the long contest over Saxony helped set the stage for the Viking raids of the later ninth century.""",
        uncertainty="""The march lines for Italy, Saxony, the Pyrenees, Bavaria, the Avars and the 810 march against the Danes, and the extent hulls for the Lombard kingdom, Saxony, Bavaria, the Avar lands and the Danish kingdom, are reconstructions: the sources name places but not roads or borders, and the Alpine crossing by Mont Cenis is assumed. Positions of the king between named places are conjectural; Cividale, Vienna and Magdeburg are stand-ins the source does not name, for Friuli, the Avar frontier and eastern Saxony, and the Danish point and where the 810 march stopped are approximate. The Saxon hull includes Nordalbingia, which was given to the Obotrites in 804. The massacre is placed at Verden town, where a memorial marks only a possible site; some scholars regard the figure of 4,500 as exaggerated. The strength of his armies is not given in the sources.""",
        legend=[{"swatch": "#1d4ed8", "label": "Frankish march (reconstructed)", "style": "line"},
                {"swatch": "#93c5fd", "label": "Land taken (approximate)", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Opponents' ground", "style": "fill"}],
        sources=[{"title": "Charlemagne - Wikipedia", "url": "https://en.wikipedia.org/wiki/Charlemagne", "kind": "web"},
                 {"title": "Saxon Wars - Wikipedia", "url": "https://en.wikipedia.org/wiki/Saxon_Wars", "kind": "web"},
                 {"title": "Massacre of Verden - Wikipedia", "url": "https://en.wikipedia.org/wiki/Massacre_of_Verden", "kind": "web"},
                 {"title": "Battle of Roncevaux Pass - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Roncevaux_Pass", "kind": "web"}],
        sides=[{"id": "f", "name": "Franks", "color": "#1d4ed8", "polity": {"name": FRANCIA[0], "wikidata": FRANCIA[1]}},
               {"id": "o", "name": "Opponents", "color": "#b91c1c"}],
        units=[{"id": "king", "side": "f", "kind": "army", "label": "Charlemagne's army"},
               {"id": "danes", "side": "o", "kind": "group", "label": "Gudfred's Danes"}],
        features=features,
    )
