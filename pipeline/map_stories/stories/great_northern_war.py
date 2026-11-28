"""Great Northern War, 1700-1721 — map story builder (schema 3, war).
Sources: Wikipedia articles Great Northern War, Battle of Poltava and the battle articles, read through `brief` and `research`.
Anchors: battle sites and towns from their P625 (Narva, Poltava, Holowczyn, Lesnaya, Fraustadt, Helsingborg, Gadebusch, Napue,
Gangut, Grengam, Fredriksten) or the town's own OSM point. Reconstructed: Charles XII's march routes, the Baltic crossing of 1700,
the Russian galley routes, the flight to Bender and ride home, Perevolochna's exact spot, and all hand-made regions. Dates are
new style (Gregorian) where the sources give both."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

KARL = (15.586, 56.162)      # Karlskrona (OSM)
HUM = (12.531, 55.962)       # Humlebaek (OSM)
CPH = (12.570, 55.687)       # Copenhagen
TONN = (8.944, 54.319)       # Tonning
RIGA = (24.105, 56.949)
MITAU = (23.72, 56.652)     # Mitau (Jelgava), Lewenhaupt's base in Courland
NARVA = (28.18, 59.375)      # P625 of the battle
TALLINN = (24.757, 59.437)
DORPAT = (26.72, 58.378)     # Tartu, approximate
WARSAW = (21.01, 52.232)
KLISZOW = (20.52, 50.62)     # Q694... P625-near, OSM
PULTUSK = (21.084, 52.705)
GRODNO = (23.834, 53.683)
FRAUST = (16.317, 51.80)     # P625 of the battle
ALTR = (12.174, 51.314)
SCHLUSS = (31.035, 59.945)
STPETE = (30.316, 59.939)
KRON = (29.775, 59.991)
HOLOW = (28.913, 54.058)     # P625 of the battle
SMOLENSK = (32.047, 54.779)
LESNAYA = (30.915, 53.542)   # P625 of the battle
BATURYN = (32.33, 51.34)     # approximate
WINTER = (33.5, 50.6)        # winter quarters, region only (conjectural)
POLTAVA = (34.553, 49.631)   # P625 of the battle
CAMP = (34.45, 49.60)
PEREV = (34.50, 49.00)       # conjectural: confluence of Vorskla and Dnieper
BENDER = (29.482, 46.822)
STRAL = (13.082, 54.310)
GADEB = (11.112, 53.672)
RAA = (12.74, 56.00)         # landing south of Helsingborg
HELSB = (12.72, 56.078)
HELSINKI = (24.944, 60.167)
VYBORG = (28.744, 60.709)
NAPUE = (22.317, 63.00)
GANGUT = (23.082, 59.937)
ALAND = (20.0, 60.2)
FREDRIK = (11.396, 59.12)
STOCK = (18.069, 59.329)
STAKET = (17.795, 59.472)    # village point, approximate
GRENGAM = (20.3, 60.0)
NYSTAD = (21.409, 60.802)
FREDBORG = (12.301, 55.935)
WISMAR = (11.465, 53.891)
TURKU = (22.27, 60.45)

SEA_DEN = [KARL, (15.2, 55.6), (14.5, 55.35), (12.95, 55.3), (12.72, 55.5), (12.68, 55.78), HUM]
SEA_EAST = [HUM, (12.68, 55.78), (12.72, 55.5), (12.95, 55.3), (14.5, 55.35), (15.2, 55.6), (16.8, 55.9), (19.8, 56.8), (21.9, 57.85),
            (23.6, 58.1), (24.5, 58.3)]
L_NARVA = [(24.5, 58.3), (26.0, 58.8), NARVA]
L_DUNA = [NARVA, (26.7, 58.4), (25.2, 57.5), RIGA]
L_WARSAW = [RIGA, (23.0, 56.4), (22.5, 54.8), (21.5, 53.4), WARSAW]
L_KLISZ = [WARSAW, (20.8, 51.5), KLISZOW]
L_PULT = [KLISZOW, WARSAW, PULTUSK]
L_GRODNO = [PULTUSK, (22.5, 53.2), GRODNO]
L_SAXONY = [GRODNO, (21.5, 52.6), (18.5, 52.1), FRAUST, (14.5, 51.5), ALTR]
L_RUSSIA = [ALTR, (14.5, 51.5), FRAUST, (18.5, 52.1), WARSAW, GRODNO, (26.5, 54.0), HOLOW]
L_SOUTH = [HOLOW, (30.3, 53.9), (31.9, 52.8), (32.6, 51.9), (33.3, 51.0), WINTER]
L_POLT = [WINTER, (34.2, 50.0), CAMP]
L_LEW = [MITAU, (26.5, 55.8), (28.8, 54.6), LESNAYA]
L_FLIGHT = [CAMP, PEREV, (32.5, 47.8), (30.8, 47.2), BENDER]
L_HOME = [BENDER, (26.5, 46.9), (24.5, 46.5), (21.5, 47.6), (19.0, 48.1), (16.4, 48.2), (13.5, 50.0), (12.9, 52.2), STRAL]
G1 = [KRON, (27.0, 60.0), HELSINKI]
G2 = [HELSINKI, (24.0, 59.8), GANGUT, (21.3, 59.9), ALAND]
G3 = [ALAND, (19.6, 59.8), (19.2, 59.45)]
F1 = [KARL, (17.5, 56.2), (19.8, 57.0), (21.0, 58.2), (21.8, 59.3), (22.6, 59.7)]
NOR = [STRAL, (13.8, 55.4), (13.3, 56.7), (12.2, 58.2), FREDRIK]
DK1 = [(12.9, 55.9), (12.9, 55.1), STRAL, GADEB, TONN]

SW = ("Swedish Empire", "Q215443")
RU = ("Tsardom of Russia", "Q186096")
DK = ("Denmark-Norway", "Q62651")
SAX = ("Electorate of Saxony", "Q156199")
PL = ("Polish-Lithuanian Commonwealth", "Q172107")
CH = ("Charles XII of Sweden", "Q52934")
PE = ("Peter the Great", "Q8479")


def build() -> dict:
    st = Story()

    # 2 ── Denmark and Narva
    st.step("denmark-narva", "Copenhagen and Narva", "1700", """Three rulers struck Sweden in 1700: a Danish army besieged Tonning
        in Swedish-allied Holstein-Gottorp in March, Augustus II's forces advanced through Livonia and besieged Riga, and Peter's
        army laid siege to Narva in October. Charles XII answered first in the west. With an Anglo-Dutch fleet in support, the
        Swedes slipped past the Danish blockade of the Sound, shelled Copenhagen from 20 to 26 July and landed at Humlebaek.
        Denmark made peace at Travendal in August. Charles then crossed the Baltic and, on 30 November, routed the besieging
        Russians before Narva.""",
            date=when(1700, 2, end=(1700, 11)), camera={"center": [19.0, 57.5], "zoom": 4.6},
            entities=[ent(*SW, role="attacked on three fronts", show=True), ent(*DK, role="besieged Tonning, left the war", show=True),
                      ent(*RU, role="besieged Narva", show=True), ent(*SAX, role="besieged Riga"),
                      ent(*CH, role="Swedish king"), ent("Battle of Narva (1700)", "Q155726", role="decisive Swedish victory"),
                      ent(*PL)])
    for f in ("cph", "tonning", "riga", "narva", "r-charles"):
        st.state(f, active=True)
    st.state("r-charles", line=chain(SEA_DEN, SEA_EAST, L_NARVA))
    st.put("dk-army", at=list(TONN))
    st.put("saxon", at=list(RIGA))
    st.put("sw-fleet", start=list(KARL), at=list(HUM), move="sail", via=SEA_DEN[1:-1])
    st.put("charles", start=list(KARL), at=list(NARVA), move="sail", via=SEA_DEN[1:] + SEA_EAST[1:] + L_NARVA[:-1])
    conj(st)
    st.put("ru-main", at=list(NARVA))
    st.hide("dk-army")
    st.note(offset_pt(CPH, 0.4, 0.15), "Bombardment of Copenhagen, 20-26 July", "event")
    st.note(offset_pt(NARVA, 0.5, 0.3), "Narva, 30 Nov: Russian army routed", "clash")

    # 3 ── Duna to Kliszow
    st.step("poland1", "The Duna and Warsaw", "1701-1702", """With Russia beaten back, Charles turned on Augustus II. In 1701 his
        army crossed the Duna near Riga against Saxon and Russian forces, and it then occupied the Duchy of Courland.
        Ignoring Polish offers to negotiate, Charles marched into the Commonwealth, entered Warsaw in 1702 and beat the Saxon-Polish
        army at Kliszow the same year. Augustus held the Saxon base and the war settled into a long chase in which a clean
        decision stayed out of reach.""",
            date=when(1701, end=(1702, 12)), camera={"center": [23.0, 54.5], "zoom": 5.0},
            entities=[ent(*SW, role="occupied Courland and Warsaw", show=True), ent(*PL, role="formally neutral at first", show=True),
                      ent(*SAX, role="Augustus II's home state"), ent(*CH, role="Swedish king"), ent("Augustus II the Strong", "Q53437", role="king of Poland, elector of Saxony")])
    for f in ("warsaw", "kliszow", "r-charles"):
        st.state(f, active=True)
    st.state("r-charles", line=chain(SEA_DEN, SEA_EAST, L_NARVA, L_DUNA, L_WARSAW, L_KLISZ))
    st.put("charles", at=list(KLISZOW), move="march", via=(L_DUNA + L_WARSAW + L_KLISZ)[1:-1])
    conj(st)
    st.put("saxon", at=[20.6, 50.75], move="retreat", via=[[22.5, 54.8], [21.0, 52.4]])
    st.note(offset_pt(KLISZOW, 0.4, 0.15), "Kliszow, 1702", "clash")

    st.hide("ru-main")

    # 1 ── Petersburg
    st.step("neva", "Peter takes the Neva", "1703-1708", """After Narva, with Charles turned against Poland, Peter had the chance to regroup and push into
        Swedish Ingria. Russian victories at Erastfer and Noteborg (Shlisselburg) opened the province, and in 1703 Peter took the
        Swedish fortress of Nyen at the Neva mouth. He had Nyen razed and built a stronger fortress nearby, the start of Saint
        Petersburg; by 1704 forts stood on Kotlin island and the shoals to its south, later Kronstadt and Kronslot. Swedish attacks
        on the Neva in 1704 and 1705 failed, and Sweden turned to a blockade. In May 1708 Russian galleys raided Borga and slipped
        back to Kronslot a day before the Swedish fleet returned to the blockade.""",
            date=when(1703, end=(1708, 5)), camera={"center": [28.5, 59.8], "zoom": 6.0},
            entities=[ent(*RU, role="held Ingria and the Neva", show=True), ent(*SW, role="lost the Neva mouth", show=True),
                      ent(*PE, role="tsar, founder of Saint Petersburg")])
    st.state("ingria", active=True, state="captured", by="co")
    for f in ("schluss", "stpete", "kron", "narva-c"):
        st.state(f, active=True)
    st.put("ru-main", start=list(NARVA), at=list(SCHLUSS), move="march", via=[[30.0, 59.4]])
    conj(st)
    st.put("ru-galleys", at=list(KRON))

    st.hide("saxon")
    st.hide("sw-fleet")
    st.hide("charles")

    # 4 ── Poland
    st.step("poland2", "A new king in Poland", "1703-1706", """Charles won again at Pultusk in 1703. With the help of the new Swedish-led
        Warsaw Confederation he coerced the Polish diet into replacing Augustus with Stanislaw Leszczynski in 1704, and
        Augustus's partisans answered the same year with the Sandomierz Confederation. Leszczynski was crowned in 1705, after
        which a Swedish-Polish treaty bound the Commonwealth to Sweden. The Grodno campaign, from July 1705 to May 1706, ended in
        a key Swedish victory: the Russian army left Poland in the spring of 1706, abandoning its artillery, and escaped the
        pursuing Swedes, who stopped at Pinsk.""",
            date=when(1703, 4, end=(1706, 5)), camera={"center": [22.5, 53.0], "zoom": 5.4},
            entities=[ent(*SW, role="sponsor of the Warsaw Confederation", show=True), ent(*PL, role="split between two kings", show=True),
                      ent("Stanislaw Leszczynski", "Q54022", role="Swedish-backed king"), ent(*CH, role="Swedish king")])
    for f in ("pultusk", "grodno", "r-charles"):
        st.state(f, active=True)
    st.state("r-charles", line=chain(SEA_DEN, SEA_EAST, L_NARVA, L_DUNA, L_WARSAW, L_KLISZ, L_PULT, L_GRODNO))
    st.put("charles", start=list(KLISZOW), at=list(GRODNO), move="march", via=(L_PULT + L_GRODNO)[1:-1])
    conj(st)

    st.hide("ru-main")
    st.hide("ru-galleys")

    # 5 ── Fraustadt and Altranstadt
    st.step("saxony", "Fraustadt and Altranstadt", "Feb-Sept 1706", """On 13 February 1706 a Swedish army under Rehnskiold, outnumbered more
        than two to one, crushed Schulenburg's Saxon and Russian force at Fraustadt in a double envelopment that has been
        compared with Cannae. In September Charles himself invaded Saxony, and Augustus signed the Treaty of Altranstadt: he
        gave up the Polish crown, accepted Leszczynski and ended his alliance with Peter. Patkul, architect of the anti-Swedish alliance,
        was handed over to Sweden and broken on the wheel in 1707, which, given his diplomatic immunity, turned opinion against
        the Swedish king.""",
            date=when(1706, 2, end=(1706, 9)), camera={"center": [16.5, 52.0], "zoom": 5.8},
            entities=[ent(*SW, role="victor in Saxony", show=True), ent(*SAX, role="forced out of the war", show=True),
                      ent("Battle of Fraustadt", "Q694068", role="Swedish double envelopment"), ent("Carl Gustav Rehnskiold", "Q434380", role="Swedish commander"),
                      ent(*CH, role="Swedish king")])
    for f in ("fraustadt", "altranstadt", "r-charles"):
        st.state(f, active=True)
    st.state("r-charles", line=chain(SEA_DEN, SEA_EAST, L_NARVA, L_DUNA, L_WARSAW, L_KLISZ, L_PULT, L_GRODNO, L_SAXONY))
    st.put("charles", at=list(ALTR), move="march", via=L_SAXONY[1:-1])
    conj(st)
    st.note(offset_pt(ALTR, 0.4, 0.2), "Treaty of Altranstadt, 1706", "event")

    # 6 ── into Russia
    st.step("russia", "Into Russia", "Aug 1707-July 1708", """Peter offered in 1707 to give back everything he had taken except Saint
        Petersburg and the Neva line, and Charles refused. His army left Saxony on 22 August 1707, crossed the Vistula on 25
        December, took Grodno in January 1708 and wintered around Smorgon and Minsk. In July 1708 it beat Sheremetev's forces
        at Holowczyn. Peter fell back before him with scorched-earth tactics and surprise attacks. Lewenhaupt, ordered to bring
        about 12,000 men and the army's supplies from Courland, left Mitau only in late June.""",
            date=when(1707, 8, end=(1708, 7)), camera={"center": [22.0, 54.5], "zoom": 4.8},
            entities=[ent(*SW, role="invading Russia", show=True), ent(*RU, role="trading space for time", show=True),
                      ent("Battle of Holowczyn", "Q663359", role="Swedish victory, July 1708"), ent(*CH, role="Swedish king"), ent(*PE, role="tsar")])
    for f in ("holowczyn", "r-charles", "smolensk"):
        st.state(f, active=True)
    st.state("r-charles", line=chain(SEA_DEN, SEA_EAST, L_NARVA, L_DUNA, L_WARSAW, L_KLISZ, L_PULT, L_GRODNO, L_SAXONY, L_RUSSIA))
    st.put("charles", at=list(HOLOW), move="march", via=L_RUSSIA[1:-1])
    conj(st)
    st.put("lewen", at=list(MITAU))
    st.put("ru-main", start=list(SCHLUSS), at=[31.5, 54.5], move="retreat", via=[[30.5, 58.0], [31.0, 56.0]])
    conj(st)

    # 7 ── Lesnaya
    st.step("lesnaya", "Lesnaya and the turn south", "Aug-Dec 1708", """Charles did not press on to Moscow. He turned south into Ukraine to join the
        hetman Ivan Mazepa, who had decided to rebel against Peter. Lewenhaupt's column with the army's supplies and
        reinforcements followed south and, on 9 October, was caught at Lesnaya by a flying corps under Peter as it crossed a
        stream; it lost its supply train and about half its men. Menshikov reached Mazepa's seat at Baturyn first, razed it and
        took or destroyed its stores. The Swedes wintered in Ukraine short of supplies, and the Great Frost of 1708-09 wore the
        army down further.""",
            date=when(1708, 8, end=(1708, 12)), camera={"center": [31.5, 52.5], "zoom": 5.0},
            entities=[ent(*SW, role="supply column destroyed", show=True), ent(*RU, role="victor at Lesnaya", show=True),
                      ent("Ivan Mazepa", "Q165419", role="Cossack hetman, joined Charles"), ent("Cossack Hetmanate", "Q212439", role="split by Mazepa's change of side"),
                      ent("Battle of Lesnaya", "Q166015", role="Russian victory over Lewenhaupt"), ent("Adam Ludwig Lewenhaupt", "Q350346", role="Swedish commander")])
    for f in ("lesnaya", "baturyn", "r-charles", "r-lewen"):
        st.state(f, active=True)
    st.state("r-charles", line=chain(SEA_DEN, SEA_EAST, L_NARVA, L_DUNA, L_WARSAW, L_KLISZ, L_PULT, L_GRODNO, L_SAXONY, L_RUSSIA, L_SOUTH))
    st.state("r-lewen", line=chain(L_LEW))
    st.put("charles", at=list(WINTER), move="march", via=L_SOUTH[1:-1])
    conj(st)
    st.put("lewen", at=list(LESNAYA), move="march", via=L_LEW[1:-1], state="wavering")
    conj(st)
    st.put("mazepa", start=list(BATURYN), at=[33.2, 50.9], move="march")
    st.put("ru-main", at=[33.6, 51.5], move="pursuit", via=[[32.5, 53.0]])
    conj(st)

    # 8 ── Poltava
    st.step("poltava", "Poltava", "8 July 1709", """In spring 1709 the weakened Swedes besieged Poltava, a depot town on the Vorskla.
        Peter came up to relieve it with a far larger army, which one estimate puts at 75,000 to 80,000 men. On 8 July the
        Swedish attack, led by Rehnskiold, broke against the redoubts and the Russian line and the army
        collapsed. It was the largest battle of the war and the worst defeat in Swedish history. Charles and Mazepa fled
        south with about 1,500 men.""",
            date=when(1709, 7, 8), camera={"center": [34.5, 49.6], "zoom": 8.0},
            entities=[ent(*RU, role="victor", show=True), ent(*SW, role="army destroyed", show=True),
                      ent("Battle of Poltava", "Q152486", role="decisive Russian victory"), ent(*PE, role="tsar, field commander"),
                      ent("Carl Gustav Rehnskiold", "Q434380", role="Swedish field commander"), ent(*CH, role="Swedish king")])
    for f in ("poltava", "r-charles"):
        st.state(f, active=True)
    st.state("r-charles", line=chain(SEA_DEN, SEA_EAST, L_NARVA, L_DUNA, L_WARSAW, L_KLISZ, L_PULT, L_GRODNO, L_SAXONY, L_RUSSIA, L_SOUTH, L_POLT))
    st.put("charles", at=list(CAMP), move="march", via=L_POLT[1:-1])
    conj(st)
    st.put("ru-main", at=[34.68, 49.62], move="advance", via=[[34.2, 50.4]])
    conj(st)
    st.hide("lewen")
    st.hide("mazepa")
    st.note(offset_pt(POLTAVA, 0.12, 0.1), "Poltava, 8 July 1709", "clash")

    # 9 ── Perevolochna
    st.step("perevolochna", "Perevolochna", "11 July 1709", """The beaten army fell back south to the Dnieper at Perevolochna, pursued by
        Russian regular cavalry and some 3,000 Kalmyk auxiliaries. Charles and Mazepa crossed the river with their 1,500 men and
        made for Ottoman territory. The rest, led by Lewenhaupt, were forced to surrender there on 11 July, three days after the
        battle, and Peter sent many of the captured Swedes to Siberia. The shattered continental army could give little help
        in the years that followed, and the anti-Swedish coalition revived.""",
            date=when(1709, 7, 11), camera={"center": [32.0, 48.2], "zoom": 5.6},
            entities=[ent(*RU, role="took the surrender", show=True), ent(*SW, role="army captured", show=True),
                      ent(*CH, role="escaped to Ottoman lands"), ent("Ivan Mazepa", "Q165419", role="fled with Charles")])
    for f in ("perev", "r-flight"):
        st.state(f, active=True)
    st.state("r-flight", line=chain(L_FLIGHT))
    st.put("charles", at=list(PEREV), move="retreat", via=[[34.5, 49.3]], state="captured", by="co")
    st.put("party", start=list(CAMP), at=list(BENDER), move="retreat", via=L_FLIGHT[1:-1])
    conj(st)
    st.note(offset_pt(PEREV, 0.15, 0.1), "11 July: Swedish army surrenders", "capture")

    # 10 ── Bender
    st.step("bender", "Exile at Bender", "July 1709-Nov 1714", """Charles settled at Bender in Ottoman Moldavia, set up a court there and for
        years urged the sultan to attack Russia. When Peter demanded his eviction and was refused, he invaded; in July 1711 his
        army was trapped on the Pruth but bought its withdrawal with concessions, which also allowed Charles's return home,
        terms set out in the treaty of Adrianople in 1713. Charles had no wish to leave. In the Kalabalik of 1713 the sultan had
        him arrested and confined at Timurtash and Demotika. At last he gave up hope of an Ottoman front and rode home in about
        fourteen days, reaching Stralsund in November 1714.""",
            date=when(1709, 7, 12, end=(1714, 11)), camera={"center": [22.0, 49.5], "zoom": 4.6},
            entities=[ent("Ottoman Empire", "Q12560", role="hosted, then arrested Charles", show=True), ent(*SW, role="king in exile", show=True),
                      ent("Crimean Khanate", "Q160440", role="Ottoman vassal"), ent(*CH, role="Swedish king")])
    for f in ("bender", "stralsund", "r-home"):
        st.state(f, active=True)
    st.state("r-home", line=chain(L_HOME))
    st.put("party", at=list(STRAL), move="march", via=L_HOME[1:-1])
    conj(st)
    st.hide("charles")

    # 11 ── Denmark again
    st.step("scania", "Denmark returns: Scania", "Oct 1709-1713", """After Poltava, Denmark-Norway re-entered the war. In November 1709 a Danish army landed at Raa near
        Helsingborg and occupied much of Scania, besieging Malmo and Landskrona. Magnus Stenbock rallied around 16,000 men and, on
        10 March 1710, beat the Danes at Helsingborg; they left Scania. Stenbock later went to Pomerania, won at Gadebusch on 20
        December 1712 and was then trapped and forced to surrender at Tonning in 1713.""",
            date=when(1709, 10, end=(1713, 5)), camera={"center": [12.0, 55.0], "zoom": 5.8},
            entities=[ent(*DK, role="renewed the war", show=True), ent(*SW, role="defended Scania", show=True), ent(*SAX, role="rejoined the coalition"),
                      ent("Magnus Stenbock", "Q449530", role="Swedish field commander"), ent("Battle of Helsingborg", "Q705409", role="Swedish victory, 1710"),
                      ent("Battle of Gadebusch", "Q708866", role="Swedish victory, 1712")])
    for f in ("scania", "helsingborg", "gadebusch", "tonning", "cph"):
        st.state(f, active=True)
    st.state("scania", active=True, state="contested", area=hull(RAA, (13.19, 55.70), (13.0, 55.6), (12.83, 55.87), km=8))
    st.put("dk-army", start=list(CPH), at=list(RAA), move="landing", via=[[12.7, 55.85]])
    st.hide("party")
    st.put("stenbock", at=list(HELSB))
    st.put("stenbock", at=list(TONN), move="march", via=DK1[:-1])
    conj(st)
    st.note(offset_pt(HELSB, 0.25, 0.1), "Helsingborg, 10 March 1710", "clash")

    st.hide("ru-main")

    # 12 ── Baltic provinces
    st.step("baltic", "The Baltic provinces fall", "1710", """In 1710 Russian armies took Riga, the most populous city of the Swedish
        realm, and Tallinn. Estonia and Livonia capitulated and were incorporated into the tsardom, and Viborg fell the same
        year and held against a Swedish attempt to retake it in 1711. The last Swedish forces in these plague-stricken
        provinces were evicted within a year of Poltava: Tallinn, the last city to fall, was taken in the autumn of 1710.""",
            date=when(1710, end=(1711, 12)), camera={"center": [26.0, 58.5], "zoom": 5.4},
            entities=[ent(*RU, role="conquered Livonia and Estonia", show=True), ent(*SW, role="lost the Baltic provinces", show=True)])
    for f in ("riga", "tallinn", "vyborg", "ru-baltic"):
        st.state(f, active=True)
    st.state("ru-baltic", active=True, state="captured", by="co", area=hull(NARVA, TALLINN, RIGA, DORPAT, (24.5, 58.3), km=12))
    st.state("vyborg", active=True, state="captured", by="co")
    st.state("riga", active=True, state="captured", by="co")
    st.state("tallinn", active=True, state="captured", by="co")
    st.hide("stenbock")
    st.hide("dk-army")

    st.hide("party")

    # 13 ── Finland
    st.step("finland", "Finland and Gangut", "Aug 1712-Aug 1714", """Peter shifted his Finnish campaign to the coast. The thrust of 1712 under Apraksin stalled
        at the Kymijoki. In May 1713 a galley fleet carrying 12,000 men sailed from Kronstadt and took Helsinki, while the Swedes
        retreated inland; on 2 March 1714 the Russians won at Napue. In 1714 a Swedish squadron held the cape at Hango until
        Peter's galleys ran the blockade in calm weather and beat a small Swedish detachment at Gangut on 7 August. Russian
        troops went on to take the Aland islands, and the harsh occupation of Finland from 1714 to 1721 is remembered as the
        Great Wrath.""",
            date=when(1712, 8, end=(1714, 8)), camera={"center": [24.5, 61.4], "zoom": 5.4},
            entities=[ent(*RU, role="conquered Finland", show=True), ent(*SW, role="lost Finland", show=True),
                      ent("Battle of Gangut", "Q681712", role="first major Russian naval victory"), ent("Battle of Napue", "Q694122", role="Russian victory, 1714")])
    for f in ("helsinki", "napue", "gangut", "r-galleys", "fin-occ", "vyborg"):
        st.state(f, active=True)
    st.state("fin-occ", active=True, state="captured", by="co", area=hull(VYBORG, HELSINKI, TURKU, NAPUE, (25.8, 64.0), km=12))
    st.state("r-galleys", line=sea_chain(G1, G2))
    st.put("ru-galleys", at=list(ALAND), move="sail", via=(G1 + G2)[1:-1])
    conj(st)
    st.put("sw-fleet", start=list(HUM), at=[22.6, 59.7], move="sail", via=[[12.7, 55.5], *F1[:-1]])
    conj(st)
    st.note(offset_pt(NAPUE, 0.3, 0.1), "Napue, 2 March 1714", "clash")
    st.note(offset_pt(GANGUT, -0.2, -0.3), "Gangut, 7 Aug 1714", "clash")

    # 14 ── Stralsund
    st.step("stralsund", "Stralsund falls", "Nov 1714-Dec 1715", """Charles reached Stralsund in November 1714. Hanover had allied with Russia in 1710, and
        Brandenburg-Prussia, formally neutral until then, declared war on Sweden in the summer of 1715. Charles was now at war
        with much of northern Europe and Stralsund was doomed: he held it until December 1715 and escaped only days before it
        fell. When Wismar surrendered in 1716, all of Sweden's Baltic and German possessions were lost.""",
            date=when(1714, 11, end=(1715, 12)), camera={"center": [12.5, 54.2], "zoom": 6.4},
            entities=[ent(*SW, role="lost its German lands", show=True), ent("Electorate of Hanover", "Q706018", role="joined the coalition", show=True),
                      ent("Kingdom of Prussia", "Q27306", role="joined 1715"), ent("Kingdom of Great Britain", "Q161885", role="George I joined 1717")])
    for f in ("stralsund", "wismar"):
        st.state(f, active=True)
    st.state("stralsund", active=True, state="captured", by="co")
    st.state("wismar", active=True)
    st.put("party", at=list(STRAL))

    st.hide("ru-galleys")
    st.hide("sw-fleet")

    # 15 ── Norway
    st.step("norway", "Norway and the death of Charles", "Feb 1716-Nov 1718", """Back in Sweden, Charles launched two Norwegian campaigns, the first in February 1716, to force Frederick
        IV into a separate peace and keep Britain out of the Baltic. A joint Russian-Danish invasion of Scania mustered in
        September 1716 was called off two days before the descent. Charles was shot dead while besieging Fredriksten on 30 November
        1718 (old style); Norwegian operations ended and his sister Ulrika Eleonora succeeded him.""",
            date=when(1716, 2, end=(1718, 12)), camera={"center": [13.0, 57.5], "zoom": 5.2},
            entities=[ent(*SW, role="invading Norway", show=True), ent(*DK, role="held Norway", show=True),
                      ent("Siege of Fredriksten", "Q2815407", role="Charles XII killed"), ent(*CH, role="Swedish king, killed")])
    for f in ("fredriksten", "cph"):
        st.state(f, active=True)
    st.put("party", start=list(STRAL), at=list(FREDRIK), move="march", via=NOR[1:-1], state="killed")
    conj(st)
    st.note(offset_pt(FREDRIK, -0.4, 0.3), "Charles XII killed, 30 Nov 1718 (OS)", "death")

    # 16 ── Raids
    st.step("raids", "Raids on the Swedish coast", "July 1719-1721", """With Charles dead, Sweden still would not accept Peter's terms. In July 1719 a Russian fleet sailed
        for the east coast and its galleys carried nearly 30,000 men ashore, burning Norrtalje, Sodertalje, Nykoping and Norrkoping and
        most of the Stockholm archipelago; a thrust at the capital was stopped at Staket on 13 August. In Denmark's quarrel,
        Tordenskjold took Marstrand in 1719, and Frederiksborg ended it in 1720. On 7 August 1720 the Swedes fought the galleys at
        Grengam, ending that year's raids. Selanger in May 1721 was the war's last battle.""",
            date=when(1719, 7, end=(1721, 5)), camera={"center": [19.0, 59.7], "zoom": 6.2},
            entities=[ent(*RU, role="raided the Swedish coast", show=True), ent(*SW, role="forced to defend its heartland", show=True),
                      ent("Battle of Grengam", "Q338370", role="Swedish squadron against the galleys, 1720"), ent("Treaty of Frederiksborg", "Q699753", role="peace with Denmark, 1720"),
                      ent("Kingdom of Great Britain", "Q161885", role="allied fleet joined Sweden")])
    for f in ("stockholm", "staket", "grengam", "raid-coast", "frederiksborg", "r-galleys"):
        st.state(f, active=True)
    st.state("raid-coast", active=True, state="contested", area=hull(STOCK, (18.7, 59.76), (17.627, 59.196), (17.007, 58.753), (16.19, 58.594), km=10))
    st.state("r-galleys", line=sea_chain(G1, G2, G3))
    st.put("ru-galleys", start=list(ALAND), at=[19.2, 59.45], move="sail", via=G3[1:-1])
    conj(st)
    st.put("sw-fleet", start=[22.6, 59.7], at=list(GRENGAM), move="sail", via=[[21.8, 59.9]])
    conj(st)
    st.note(offset_pt(GRENGAM, 0.3, 0.2), "Grengam, 7 Aug 1720", "clash")
    st.hide("party")

    # 17 ── Nystad
    st.step("nystad", "Peace of Nystad", "10 Sept 1721", """Sweden and Russia made peace at Nystad, signed on 30 August 1721 old style, 10 September new
        style. Russia kept Estonia, Livonia and Ingria and part of Kexholm and Viborg and gave Finland back. Earlier treaties of
        Stockholm gave Bremen-Verden to Hanover and part of Swedish Pomerania to Prussia, and the treaty of Frederiksborg had
        cost Holstein-Gottorp its share of Schleswig, which passed to Denmark. Russia now ranked among the great powers; Sweden
        did not.""",
            date=when(1721, 9, 10), camera={"center": [22.0, 59.0], "zoom": 4.8},
            entities=[ent(*RU, role="victor, gained the Baltic provinces", show=True), ent(*SW, role="lost its empire", show=True),
                      ent("Treaty of Nystad", "Q153286", role="ended the war"), ent("Peter the Great", "Q8479", role="first emperor")])
    for f in ("nystad", "tallinn", "riga", "stockholm"):
        st.state(f, active=True)
    st.state("ru-baltic", active=True, state="captured", by="co", area=hull(NARVA, TALLINN, RIGA, DORPAT, (24.5, 58.3), VYBORG, km=12))
    st.hide("ru-galleys")
    st.hide("sw-fleet")

    features = [
        city("cph", CPH, "Copenhagen", name="Copenhagen", qid="Q1748", kind="port"),
        city("stockholm", STOCK, "Stockholm", name="Stockholm", qid="Q1754", kind="port"),
        city("tonning", TONN, "Tonning", name="Tonning", kind="town"),
        city("riga", RIGA, "Riga", name="Riga", kind="port"),
        city("tallinn", TALLINN, "Tallinn", name="Tallinn", kind="port"),
        city("warsaw", WARSAW, "Warsaw", name="Warsaw"),
        city("grodno", GRODNO, "Grodno", name="Grodno", kind="town"),
        city("pultusk", PULTUSK, "Pultusk", name="Pultusk", kind="town"),
        city("kliszow", KLISZOW, "Kliszow", name="Kliszow", kind="village"),
        city("altranstadt", ALTR, "Altranstadt", name="Altranstadt", kind="village"),
        city("schluss", SCHLUSS, "Noteborg", name="Shlisselburg", kind="town"),
        city("stpete", STPETE, "Saint Petersburg", name="Saint Petersburg", kind="port"),
        city("kron", KRON, "Kronstadt", name="Kronstadt", kind="port"),
        city("narva-c", (28.19, 59.38), "Narva", name="Narva", kind="town"),
        city("smolensk", SMOLENSK, "Smolensk", name="Smolensk"),
        city("baturyn", BATURYN, "Baturyn", name="Baturyn", kind="town", conjectural=True),
        city("bender", BENDER, "Bender", name="Bender", kind="town"),
        city("stralsund", STRAL, "Stralsund", name="Stralsund", kind="port"),
        city("wismar", WISMAR, "Wismar", name="Wismar", kind="port"),
        city("vyborg", VYBORG, "Viborg", name="Vyborg", kind="town"),
        city("helsinki", HELSINKI, "Helsingfors", name="Helsinki", kind="port"),
        city("staket", STAKET, "Staket", name="Staket", kind="village", conjectural=True),
        site("narva", NARVA, "Battle of Narva, 1700", "Battle of Narva (1700)", "Q155726"),
        site("fraustadt", FRAUST, "Fraustadt, 1706", "Battle of Fraustadt", "Q694068"),
        site("holowczyn", HOLOW, "Holowczyn, 1708", "Battle of Holowczyn", "Q663359"),
        site("lesnaya", LESNAYA, "Lesnaya, 1708", "Battle of Lesnaya", "Q166015"),
        site("poltava", POLTAVA, "Battle of Poltava, 1709", "Battle of Poltava", "Q152486"),
        site("perev", PEREV, "Perevolochna, 1709", "Perevolochna", None, conjectural=True),
        site("helsingborg", HELSB, "Helsingborg, 1710", "Battle of Helsingborg", "Q705409"),
        site("gadebusch", GADEB, "Gadebusch, 1712", "Battle of Gadebusch", "Q708866"),
        site("napue", NAPUE, "Napue, 1714", "Battle of Napue", "Q694122"),
        site("gangut", GANGUT, "Gangut, 1714", "Battle of Gangut", "Q681712"),
        site("fredriksten", FREDRIK, "Fredriksten, 1718", "Siege of Fredriksten", "Q2815407"),
        site("grengam", GRENGAM, "Grengam, 1720", "Battle of Grengam", "Q338370"),
        site("frederiksborg", FREDBORG, "Frederiksborg, 1720", "Treaty of Frederiksborg", "Q699753"),
        site("nystad", NYSTAD, "Nystad, 1721", "Treaty of Nystad", "Q153286"),
        march("r-charles", "Charles XII's march, 1700-1709", sea_chain(SEA_DEN, SEA_EAST) + chain(L_NARVA, L_DUNA, L_WARSAW, L_KLISZ, L_PULT, L_GRODNO, L_SAXONY, L_RUSSIA, L_SOUTH, L_POLT), side="sw", conjectural=True),
        march("r-lewen", "Lewenhaupt's column, 1708", chain(L_LEW), side="sw", conjectural=True),
        march("r-flight", "Flight to the Ottoman border, 1709", chain(L_FLIGHT), side="sw", conjectural=True),
        march("r-home", "Charles's ride home, 1714", chain(L_HOME), side="sw", conjectural=True),
        march("r-galleys", "Russian galley routes, 1713-1719", sea_chain(G1, G2, G3), side="co", route_kind="voyage", conjectural=True),
        region("ingria", "extent", "Ingria taken, 1703", hull(NARVA, SCHLUSS, KRON, (29.5, 59.4), km=12), side="co", conjectural=True),
        region("scania", "front", "Danish occupation of Scania, 1709-10", hull(RAA, (13.19, 55.70), (13.0, 55.6), km=8), side="co", conjectural=True),
        region("ru-baltic", "extent", "Livonia and Estonia, 1710", hull(NARVA, TALLINN, RIGA, km=12), side="co", conjectural=True),
        region("fin-occ", "extent", "Russian-occupied Finland, 1714", hull(VYBORG, HELSINKI, TURKU, km=12), side="co", conjectural=True),
        region("raid-coast", "affected", "Coast raided in 1719", hull(STOCK, (17.0, 58.75), km=10), side="co", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="great-northern-war", kind="war",
        entity={"name": "Great Northern War", "wikidata": "Q151616"},
        title="Great Northern War, 1700-1721", date_label="1700-1721", year=1700,
        period={"start": {"year": 1700, "month": 2}, "end": {"year": 1721, "month": 9}},
        camera={"center": [22.0, 57.5], "zoom": 3.9},
        intro="""In 1700 Denmark-Norway, Saxony-Poland and Russia attacked the Swedish Empire, counting on its young king, Charles XII, being easy prey. He was not: he forced Denmark out within months, destroyed
        the Russian army at Narva and spent six years overthrowing Augustus II. His invasion of Russia then bled his army white, and at Poltava in 1709 and Perevolochna three days
        later the Swedish field army was lost. The coalition re-formed. Russia took the Baltic provinces and Finland, the Swedish king fell at Fredriksten in 1718, Russian galleys burned the Swedish
        coast, and the Peace of Nystad in 1721 made Russia the Baltic's leading power.""",
        outcome="Anti-Swedish coalition victory: Russia gained Estonia, Livonia and Ingria at Nystad; Hanover and Prussia took Swedish lands in Germany.",
        uncertainty="""All of Charles XII's routes, the 1700 Baltic crossing, the flight to Bender, the ride home and the Russian galley tracks are reconstructed from the
        sources' place names and marked conjectural. Perevolochna's exact spot, Baturyn, Staket and every shaded region (Ingria, Scania, Livonia and Estonia, Finland, the raided coast) are approximate.
        Dates are new style, except Charles XII's death, given as 30 November 1718 old style, and Nystad, given in both styles.
        Lesnaya is 9 October in its article, while Wikidata gives 28 September, eleven days earlier; Gangut is 27 July old style,
        7 August new.""",
        legend=[{"swatch": "#1d4ed8", "label": "Sweden and allies, Charles's marches (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Russia and the coalition", "style": "line"},
                {"swatch": "#b91c1c", "label": "Land taken (approximate)", "style": "fill"},
                {"swatch": "#111827", "label": "Battle or treaty site", "style": "dot"}],
        sources=[{"title": "Great Northern War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Great_Northern_War", "kind": "web"},
                 {"title": "Battle of Poltava - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Poltava", "kind": "web"}],
        sides=[{"id": "sw", "name": "Sweden and allies", "color": "#1d4ed8", "polity": {"name": SW[0], "wikidata": SW[1]}},
               {"id": "co", "name": "Anti-Swedish coalition", "color": "#b91c1c", "polity": {"name": RU[0], "wikidata": RU[1]}}],
        units=[{"id": "charles", "side": "sw", "kind": "army", "label": "Charles XII's army"},
               {"id": "party", "side": "sw", "kind": "group", "label": "Charles XII and his escort"},
               {"id": "lewen", "side": "sw", "kind": "army", "label": "Lewenhaupt's corps"},
               {"id": "mazepa", "side": "sw", "kind": "group", "label": "Mazepa's Cossacks"},
               {"id": "stenbock", "side": "sw", "kind": "army", "label": "Stenbock's army"},
               {"id": "sw-fleet", "side": "sw", "kind": "fleet", "label": "Swedish fleet"},
               {"id": "dk-army", "side": "co", "kind": "army", "label": "Danish army"},
               {"id": "saxon", "side": "co", "kind": "army", "label": "Saxon-Polish army"},
               {"id": "ru-main", "side": "co", "kind": "army", "label": "Peter's army"},
               {"id": "ru-galleys", "side": "co", "kind": "fleet", "label": "Russian galley fleet"}],
        features=features,
    )


def offset_pt(p, dlon, dlat):
    return [p[0] + dlon, p[1] + dlat]
