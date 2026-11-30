"""The Jesuits, 1540-1773 (and on to 2000) — map story builder (schema 3, expansion).
Sources: the Wikipedia article "Jesuits" (sections Foundation, Expansion of the order, China, Canada, Paraguay,
Philippines, Colonial Brazil, Northern Spanish America, Mexico, Suppression and restoration, Statistics,
Post-Vatican II) and the lead and missionary sections of "Francis Xavier", plus "Manuel da Nóbrega", "Matteo Ricci",
"António de Andrade" and "Johann Grueber", read through `brief` and `research`.
Anchors: city points from Wikidata P625 (brief) or well-known city centres; reconstructed: every sea and land
route, the mission regions (hulls round named places) and the placing of missions the sources do not locate."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
PARIS = (2.3522, 48.8566)
VENICE = (12.3155, 45.4408)
ROME = (12.4828, 41.8929)            # P625 (brief)
LISBON = (-9.139, 38.722)
CADIZ = (-6.30, 36.53)
LE_HAVRE = (0.11, 49.49)
GOA = (73.91, 15.50)
MALACCA = (102.25, 2.19)
KAGOSHIMA = (130.56, 31.60)
SHANGCHUAN = (112.78, 21.60)
MACAU = (113.54, 22.19)
BEIJING = (116.40, 39.90)
NAGASAKI = (129.87, 32.75)
MANILA = (120.98, 14.60)
LHASA = (91.11, 29.65)
TSAPARANG = (79.67, 31.47)           # P625 of Tsaparang, capital of Guge (Andrade article)
AGRA = (78.01, 27.18)
DELHI = (77.21, 28.61)
MANA_PASS = (79.42, 31.07)           # P625 of Mana Pass
SALVADOR = (-38.51, -12.97)
SAO_PAULO = (-46.63, -23.55)         # P625 (brief)
RIO = (-43.21, -22.91)               # P625 (brief)
LIMA = (-77.04, -12.05)
CARTAGENA = (-75.55, 10.40)
MEXICO_CITY = (-99.13, 19.43)
QUITO = (-78.51, -0.22)              # P625 (brief)
BELEM = (-48.50, -1.46)
QUEBEC = (-71.21, 46.81)             # P625 (brief)
STE_MARIE = (-79.88, 44.74)          # Sainte-Marie among the Hurons, near Midland (approximate)
ASUNCION = (-57.64, -25.28)
SAN_IGNACIO = (-57.05, -26.90)
GUAYRA = (-52.40, -23.90)            # Guayra missions (present-day Parana), conjectural centre ~500 km NE of REDUCTIONS
REDUCTIONS = (-55.60, -27.30)        # three-borders region, conjectural centre
MADRID = (-3.70, 40.42)
NAPLES = (14.27, 40.85)
PARMA = (10.33, 44.80)
POLISH_PROV = (18.80, 53.70)         # Polish provinces annexed by Prussia (Royal Prussia), conjectural point
SAN_SALVADOR = (-89.22, 13.70)

# ── route segments ──
INDIA = [(-9.5, 38.5), (-14.5, 32.0), (-22.0, 12.0), (-17.0, -10.0), (-4.0, -30.0), (18.5, -35.5), (21.0, -35.3),
         (26.0, -34.6), (30.0, -32.6), (33.0, -30.0), (43.0, -15.0), (50.0, -4.0), (62.0, 9.0), (73.5, 15.4)]
JAPAN = [(73.5, 15.4), (76.0, 8.0), (80.5, 5.5), (90.0, 6.0), (98.0, 5.5), (101.2, 2.8), (102.0, 2.0), (102.9, 1.6), (103.45, 1.2),
         (103.8, 1.2), (104.1, 1.27), (104.5, 1.33),
         (108.0, 6.0), (113.0, 15.0), (120.0, 21.0), (125.0, 27.0), (129.0, 30.5), (130.6, 31.3)]
SHANG = [(73.5, 15.4), (76.0, 8.0), (80.5, 5.5), (90.0, 6.0), (98.0, 5.5), (101.2, 2.8), (102.0, 2.0), (102.9, 1.6), (103.45, 1.2),
         (103.8, 1.2), (104.1, 1.27), (104.5, 1.33),
         (108.0, 6.0), (110.5, 12.0), (112.5, 18.0), (112.9, 21.4)]
BRAZIL = [(-9.5, 38.5), (-14.5, 32.0), (-20.0, 15.0), (-27.0, 0.0), (-33.0, -8.0), (-38.4, -13.05)]
NEWSPAIN = [(-6.4, 36.4), (-15.0, 30.0), (-40.0, 22.0), (-60.0, 15.5), (-61.5, 15.0), (-70.5, 13.3), (-73.0, 12.1),
            (-74.6, 11.4), (-75.2, 11.1), (-75.7, 10.5)]
CANADA = [(0.0, 49.6), (-1.2, 49.85), (-2.2, 49.9), (-5.0, 48.8), (-30.0, 46.5), (-50.0, 44.0), (-57.0, 45.5),
          (-59.8, 47.4), (-63.9, 49.05), (-65.0, 49.45), (-66.5, 49.45), (-67.5, 49.05)]
# up the St Lawrence estuary to Quebec, then the inland route to Huronia
STLAW = [(-67.5, 49.05), (-68.5, 48.65), (-69.35, 48.15), (-69.9, 47.7), (-70.4, 47.25), (-70.75, 46.95), (-70.95, 46.865),
         (-71.12, 46.825), QUEBEC, (-75.5, 45.5), STE_MARIE]
AMAZON = [QUITO, (-77.8, -0.9), (-75.5, -1.1), (-73.4, -3.4), (-70.0, -4.2), (-64.0, -3.4), (-60.0, -3.1),
          (-54.7, -2.4), (-52.0, -1.9), (-50.5, -1.75), (-49.8, -1.9), (-49.1, -1.68), BELEM]
TIBET1 = [AGRA, DELHI, (78.2, 29.9), (79.49, 30.74), MANA_PASS, TSAPARANG]
TIBET2 = [BEIJING, (108.0, 36.0), (101.8, 36.6), (96.0, 33.0), LHASA]
CHINA = [MACAU, (112.5, 23.1), (115.9, 28.7), (118.8, 32.0), BEIJING]
GUAYRA_TREK = [GUAYRA, (-53.6, -25.0), (-54.7, -26.3), REDUCTIONS]
ASU_SIG = [ASUNCION, (-57.3, -26.1), SAN_IGNACIO]

PORTUGAL = ("Kingdom of Portugal", "Q45670")
FRANCE = ("Kingdom of France", "Q70972")
SPAIN = ("Spanish Empire", "Q80702")
MING = ("Ming Dynasty", "Q9903")
QING = ("Qing dynasty", "Q8733")
NEWSPAIN_E = ("New Spain", "Q170603")
NEWFRANCE_E = ("New France", "Q170604")
PLC = ("Polish-Lithuanian Commonwealth", "Q172107")
CHURCH = ("Catholic Church", "Q9592")
JESUITS = ("Jesuits", "Q36380")


VISIBLE: set = set()


def solo(st, *keep):
    """Hide every placed unit that is not in play in this step."""
    for uid in list(VISIBLE):
        if uid not in keep:
            st.hide(uid)
            VISIBLE.discard(uid)
    VISIBLE.update(keep)


def build() -> dict:
    st = Story()
    VISIBLE.clear()

    st.step("founding", "Seven friends become an order", "September 1540",
            """Ignatius of Loyola and six companions, students at the University of Paris, made vows of poverty,
            chastity and obedience together at Montmartre in 1534. In 1537 they travelled to Italy to seek papal approval
            for their order and were ordained at Venice, while the Italian War of 1536-1538 made the pilgrimage to
            Jerusalem they had vowed impossible. On 27 September 1540 Paul III confirmed the Society of Jesus by the bull
            Regimini militantis ecclesiae, capping membership at sixty. Ignatius became the first Superior General, and
            Rome became the order's headquarters.""",
            date=when(1540, 9), camera={"center": [10.0, 45.0], "zoom": 4.6},
            entities=[ent(*JESUITS, role="the new order"),
                      ent("Ignatius of Loyola", "Q44281", role="founder, first Superior General"),
                      ent("Peter Faber", "Q454814", role="one of the six companions"),
                      ent(*CHURCH, role="approved the order", show=True)])
    for fid in ("paris", "venice", "rome"):
        st.state(fid, active=True)
    solo(st, "founders")
    st.put("founders", start=list(PARIS), at=list(ROME), move="march", via=[VENICE])
    conj(st)

    st.step("xavier-india", "Xavier sails for Portuguese India", "1541-1546",
            """Francis Xavier, one of the original seven, went east at the request of King John III of Portugal. He left
            Lisbon on 7 April 1541, stayed in Portuguese Mozambique from August until March, and reached Goa, capital of
            Portuguese India, on 6 May 1542, thirteen months after sailing. Under Portuguese royal patronage the Jesuits
            thrived in Goa, spreading into education and healthcare, until 1759. Xavier's letter to John III on the faith
            in Goa, of 1545 or 1546, is read by some historians as a request for an Inquisition there and by others as a
            call for a minister to promote Christianity.""",
            date=when(1541, 4, end=(1546, 12)), camera={"center": [34.0, 3.0], "zoom": 2.4},
            entities=[ent(*PORTUGAL, role="royal patron of the mission", show=True),
                      ent("Francis Xavier", "Q163900", role="first Jesuit in the Indies")])
    solo(st, "xavier")
    st.state("lisbon", active=True)
    st.state("goa", active=True)
    st.state("india-route", active=True, line=sea_chain(INDIA))
    st.put("xavier", start=list(LISBON), at=list(GOA), move="sail", via=INDIA[1:-1])
    conj(st)

    st.step("japan", "Japan, and the road to China", "1549-1552",
            """Xavier left Goa in April 1549, stopped at Malacca and reached Japan in July, going ashore at Kagoshima on
            15 August. He worked there for more than two years, but struggling with the language and facing opposition,
            he had less success than in India. Back in Goa by early 1552, he sailed for China in April and in late August
            reached Shangchuan, an island 14 km off the coast of Ming China. He fell ill there while waiting to be taken to
            the mainland and died early in December 1552. Later Jesuits entered China through the Portuguese settlement
            at Macau.""",
            date=when(1549, end=(1552, 12)), camera={"center": [108.0, 18.0], "zoom": 3.0},
            entities=[ent(*MING, role="empire Xavier never entered", show=True),
                      ent("Japan", "Q17", role="where Xavier led the first Christian mission"),
                      ent("Francis Xavier", "Q163900", role="died on Shangchuan, 1552")])
    solo(st, "xavier")
    st.state("japan-route", active=True, line=sea_chain(JAPAN))
    st.state("shang-route", active=True, line=sea_chain(SHANG))
    st.state("kagoshima", active=True)
    st.state("shangchuan", active=True)
    # out to Kagoshima (1549), back to Goa (by early 1552), then out to Shangchuan (1552)
    st.put("xavier", at=list(SHANGCHUAN), move="sail", via=JAPAN[1:] + JAPAN[-2::-1] + SHANG[1:-1])
    conj(st)

    st.step("brazil", "Brazil: the first Jesuits at Salvador", "1549-1565",
            """Brazil's first governor general, Tome de Sousa, brought the first group of Jesuits, led by Manuel da Nobrega,
            to the colony, with royal instructions to support them. They set up missions at Salvador and at the
            Piratininga plain, the settlement that became Sao Paulo, and took part in founding Rio de Janeiro in 1565.
            Jose de Anchieta wrote the first Tupi grammar, printed in 1595. Gathering native peoples into reductions shielded
            them from enslavement, yet also helped spread disease.""",
            date=when(1549, end=(1565, 12)), camera={"center": [-30.0, -10.0], "zoom": 3.4},
            entities=[ent(*PORTUGAL, role="colonial crown", show=True),
                      ent("Manuel da Nobrega", "Q734274", role="leader of the first group"),
                      ent("José de Anchieta", "Q317126", role="missionary and linguist")])
    for fid in ("salvador", "sao-paulo", "rio"):
        st.state(fid, active=True)
    solo(st, "brazil")
    st.state("brazil-route", active=True, line=sea_chain(BRAZIL))
    st.state("brazil-reach", active=True)
    st.put("brazil", start=list(LISBON), at=list(SALVADOR), move="sail", via=BRAZIL[1:-1])
    conj(st)

    st.step("andes", "Peru, New Spain and the Colegios", "1571-1603",
            """The Jesuits reached the Viceroyalty of Peru in 1571, a key part of the empire thanks to silver and a large
            native population. Jose de Acosta, who spent fifteen years there, published his natural history of the Indies
            in 1590. In Peru they chose to educate elite men rather than run native parishes under bishops. In New Spain
            their rigorous colleges drew elite families, their haciendas funded the work, and by 1603 there were 345
            Jesuit priests in Mexico alone.""",
            date=when(1571, 1, end=(1603, 12)), camera={"center": [-80.0, 5.0], "zoom": 2.9},
            entities=[ent(*SPAIN, role="crown of the Indies", show=True),
                      ent(*NEWSPAIN_E, role="viceroyalty with colleges and haciendas", show=True),
                      ent("José de Acosta", "Q555476", role="Jesuit in Peru, author of 1590 Historia")])
    for fid in ("lima", "mexico-city", "cartagena", "quito"):
        st.state(fid, active=True)
    solo(st, "andes")
    st.state("newspain-route", active=True, line=sea_chain(NEWSPAIN))
    st.put("andes", start=list(CADIZ), at=list(LIMA), move="sail",
           via=NEWSPAIN[1:] + [(-79.8, 9.3), (-79.9, 4.0), (-81.2, -1.0), (-81.6, -3.0), (-81.7, -4.7), (-81.4, -6.0),
                                (-79.3, -8.3), (-78.8, -9.2), (-78.4, -10.2), (-77.8, -11.2)])
    conj(st)

    st.step("china", "Macau, Manila and the scholars of Beijing", "1580-1601",
            """In Japan the order was granted the fief of Nagasaki in 1580, but lost it in 1587 over fears of its growing
            influence. Matteo Ricci reached Macau in 1582, mastered Chinese and in 1601 became the first European to enter
            the Forbidden City in Beijing, invited by the Wanli Emperor. With scholars such as Xu Guangqi he translated
            Euclid into Chinese. In 1594 Alessandro Valignano founded St Paul's College at Macau, the first Roman-style
            academy in the East. Jesuits also made the first modern maps in China. In the Philippines they worked
            alongside the other orders of Spanish colonization.""",
            date=when(1580, 1, end=(1601, 12)), camera={"center": [118.0, 28.0], "zoom": 3.3},
            entities=[ent(*MING, role="empire of the court missions", show=True),
                      ent("Matteo Ricci", "Q233340", role="first European in the Forbidden City, 1601"),
                      ent("Xu Guangqi", "Q420427", role="Ricci's collaborator on Euclid")])
    for fid in ("macau", "beijing", "nagasaki", "manila"):
        st.state(fid, active=True)
    solo(st, "china")
    st.state("china-route", active=True, line=chain(CHINA))
    st.put("china", start=list(MACAU), at=list(BEIJING), move="march", via=CHINA[1:-1])
    conj(st)

    st.step("paraguay", "Guarani reductions begin", "1588-1609",
            """The first Jesuits reached Asuncion in 1588. In the early seventeenth century the Guarani were in crisis:
            epidemics had cut their numbers by up to half, and forced labour under the encomiendas left many as virtual
            slaves. In 1609 the Jesuits founded their first reduction, San Ignacio Guazu. The aim was to make Christians of
            the Guarani, to impose European habits and to shield them from colonists and slavers. Slave-raiding
            bandeirantes from Brazil, having depleted the native peoples near Sao Paulo, then found the populous
            missions.""",
            date=when(1588, 1, end=(1609, 12)), camera={"center": [-55.0, -25.0], "zoom": 5.0},
            entities=[ent(*SPAIN, role="colonial crown", show=True),
                      ent("Antonio Ruiz de Montoya", "Q172256", role="Jesuit who fought the enslavement of natives")])
    solo(st, "paraguay")
    st.state("asuncion", active=True)
    st.state("san-ignacio", active=True)
    st.state("paraguay-route", active=True, line=chain(ASU_SIG))
    st.put("paraguay", start=list(ASUNCION), at=list(SAN_IGNACIO), move="march", via=[(-57.3, -26.1)])
    conj(st)

    st.step("amazon", "Up the Napo and down the Amazon", "1602-1639",
            """From Quito, Rafael Ferrer explored the Aguarico, Napo and Maranon rivers between 1602 and 1610, founding
            missions among the Cofane people before being killed by an apostate native. In 1639 the Audiencia of Quito
            sent another expedition down the Napo, which included the Jesuit Cristobal de Acuna. It reached the banks of
            the Amazon in what is now Para, Brazil, in December that year. The routes are traced only roughly.""",
            date=when(1602, 1, end=(1639, 12)), camera={"center": [-64.0, -2.5], "zoom": 4.0},
            entities=[ent(*SPAIN, role="crown of the Audiencia of Quito", show=True)])
    solo(st, "amazon")
    st.state("belem", active=True)
    st.state("amazon-route", active=True, line=chain(AMAZON))
    st.put("amazon", start=list(QUITO), at=list(BELEM), move="explore", via=AMAZON[1:-1])
    conj(st)

    st.step("tibet", "Tibet and the high Himalaya", "1624-1721",
            """In 1624 the Portuguese Jesuit Antonio de Andrade left Agra, crossed the Mana Pass and reached Tsaparang,
            capital of the Western Tibetan kingdom of Guge, founding the first Catholic mission in Tibet. In 1661 Johann
            Grueber and Albert Dorville, sent overland from Peking, went by way of Xining to Lhasa. From 1716 to 1721 the
            Italian Ippolito Desideri worked in Lhasa and central Tibet, mastering Tibetan and writing both a detailed
            account of the country and treatises trying to refute key Buddhist ideas. The roads shown are reconstructed
            from these named places.""",
            date=when(1624, 1, end=(1721, 12)), camera={"center": [92.0, 30.0], "zoom": 3.6},
            entities=[ent(*QING, role="China on the route of 1661", show=True),
                      ent("António de Andrade", "Q602090", role="founder of the Tsaparang mission"),
                      ent("Johann Grueber", "Q45112", role="reached Lhasa from Peking, 1661")])
    solo(st, "tibet")
    st.state("agra", active=True)
    st.state("lhasa", active=True)
    st.state("tsaparang", active=True)
    st.state("tibet-route-a", active=True, line=chain(TIBET1))
    st.state("tibet-route-b", active=True, line=chain(TIBET2))
    st.put("tibet", start=list(AGRA), at=list(LHASA), move="march",
           via=TIBET1[1:] + [(81.3, 30.9), (84.5, 29.7), (88.5, 29.3)])
    conj(st)

    st.step("new-france", "Huronia and New France", "1625-1648",
            """Jesuits Jean de Brebeuf, Enemond Masse and Charles Lalemant reached Quebec in 1625 at the Recollects' invitation
            and soon lived among the Wendat. English capture of Quebec forced them out in 1629; they returned in 1632. In
            1639 Jerome Lalemant founded Sainte-Marie near Midland, a model of European society. After epidemics and distrust
            came the Haudenosaunee raids of 1648, which destroyed villages and killed missionaries, Brebeuf and Gabriel
            Lalemant among them. The Wendat scattered.""",
            date=when(1625, 1, end=(1648, 12)), camera={"center": [-70.0, 47.0], "zoom": 4.0},
            entities=[ent(*FRANCE, role="home kingdom", show=True),
                      ent(*NEWFRANCE_E, role="colony of the Huron mission", show=True)])
    solo(st, "canada")
    st.state("quebec", active=True)
    st.state("ste-marie", active=True)
    st.state("canada-route", active=True, line=sea_chain(CANADA) + chain(STLAW))
    st.state("huronia", active=True)
    st.put("canada", start=list(LE_HAVRE), at=list(STE_MARIE), move="sail",
           via=CANADA[1:] + STLAW[1:-1])
    conj(st)

    st.step("guayra-exodus", "The Guayra exodus and the peak of the reductions", "1631-1732",
            """From 1631 the Jesuits moved their missions about 500 km south-west out of the Guayra province to the region
            where Paraguay, Argentina and Brazil meet. About 10,000 of the 30,000 Guarani in the missions went with them. In
            1641 and 1642, armed by the Jesuits, Guarani forces defeated the bandeirantes and ended the worst of the slave
            trade there. By 1732 the order presided over 141,000 Guarani in about thirty missions. Historians still argue
            whether this was a utopia or an imposition.""",
            date=when(1631, 1, end=(1732, 12)), camera={"center": [-55.0, -26.0], "zoom": 5.2},
            entities=[ent(*SPAIN, role="colonial crown", show=True),
                      ent("São Paulo", "Q174", role="home of the slave-raiding bandeirantes")])
    solo(st, "paraguay")
    st.state("guayra-trek", active=True, line=chain(GUAYRA_TREK))
    st.state("reductions", active=True)
    st.hide("paraguay")
    st.put("paraguay", start=list(GUAYRA), at=list(REDUCTIONS), move="migrate", via=GUAYRA_TREK[1:-1])
    conj(st)
    st.note(offset_pt(GUAYRA, 0.8, 0.9), "Guayra abandoned, 1631", "event")

    st.step("rites", "The Chinese Rites controversy", "1704-1721",
            """Once the Franciscans and other orders arrived, Jesuit accommodation of Chinese ritual led to the long
            Chinese Rites controversy. The Kangxi Emperor himself and many converts testified that honouring ancestors
            and Confucius was a nonreligious token of respect, but in 1704 Pope Clement XI ruled such practices idolatry
            and superstition. After his legate Tournon presented the ruling, the emperor ordered the expulsion of
            missionaries who would not abide by Ricci's Chinese catechism. The 1715 bull Ex Illa Die upheld the decree,
            the China missions swiftly collapsed, and the last Jesuits were expelled after 1721.""",
            date=when(1704, 1, end=(1721, 12)), camera={"center": [112.0, 30.0], "zoom": 3.8},
            entities=[ent(*QING, role="empire that expelled the missionaries", show=True),
                      ent("Matteo Ricci", "Q233340", role="author of the catechism at issue")])
    st.state("beijing", state="disrupted")
    st.state("macau", state="disrupted")
    solo(st)

    st.step("expulsion", "Expulsion from the Portuguese and Spanish empires", "1759-1767",
            """In 1759 the Marquis of Pombal expelled the Jesuits from Portuguese territories, ending their long work at
            Goa, Brazil and the east. By 1767 Portugal, France, the Two Sicilies, Parma and the Spanish Empire had all
            suppressed them. Pope Clement XIII, the order's defender, was deeply troubled. Missions such as the Paraguay
            reductions were seized by royal authorities, and the loss of the Jesuits alienated colonial subjects.""",
            date=when(1759, 1, end=(1767, 12)), camera={"center": [-30.0, 35.0], "zoom": 2.4},
            entities=[ent(*PORTUGAL, role="expelled the order in 1759", show=True),
                      ent(*FRANCE, role="suppressed the order", show=True),
                      ent(*SPAIN, role="suppressed the order in 1767", show=True),
                      ent("Pope Clement XIII", "Q133121", role="the order's defender")])
    for fid in ("goa", "salvador", "lisbon", "madrid", "naples", "parma"):
        st.state(fid, active=True, state="disrupted")
    solo(st)

    st.step("suppression", "Dominus ac Redemptor", "21 July 1773",
            """On 21 July 1773 Clement XIV issued the brief Dominus ac Redemptor, which abolished the Society of Jesus
            outright. The suppression was carried out on political grounds everywhere except Prussia for a time and
            Russia, where Catherine the Great had forbidden its promulgation. Because many Catholics, Jesuits among them,
            lived in the Polish provinces recently annexed in part by Prussia, the society kept its continuity, and Pius VI
            later allowed it to continue in Russia and Poland.""",
            date=when(1773, 7), camera={"center": [20.0, 48.0], "zoom": 4.0},
            entities=[ent("Pope Clement XIV", "Q131587", role="abolished the order"),
                      ent(*PLC, role="refuge of the surviving Jesuits", show=True),
                      ent(*CHURCH, role="issuer of the brief", show=True)])
    st.state("rome", state="disrupted")
    st.state("polish-provinces", active=True)
    solo(st, "survivors")
    st.put("survivors", start=list(ROME), at=list(POLISH_PROV), move="march", via=[(14.0, 46.5), (16.5, 50.5)])
    conj(st)

    st.step("restoration", "Restoration and the rise of the schools", "7 August 1814",
            """Pope Pius VII had resolved during his captivity in France to restore the Jesuits, and on his return to Rome
            he did so: on 7 August 1814 the bull Sollicitudo omnium ecclesiarum reversed the suppression. Tremendous
            growth followed, with many new colleges and universities in the nineteenth century. In the twentieth the order
            faced new bans, as in the Republican Spain of the 1930s, and Nazi persecution: 152 Jesuits were murdered
            across Europe, and Jesuits were the largest group of clergy held in the priest barracks at Dachau.""",
            date=when(1814, 8), camera={"center": [15.0, 47.0], "zoom": 4.0},
            entities=[ent(*CHURCH, role="restored the order", show=True)])
    st.state("rome", state="recovered")
    st.put("survivors", at=list(ROME), move="march", via=[(16.5, 50.5), (14.0, 46.5)])
    conj(st)

    st.step("vatican-ii", "The Council, and numbers past their peak", "1965-1984",
            """At the time of the Second Vatican Council the society had 36,038 members, of whom 20,301 were priests, after
            numbers peaked in the 1950s and began to decline. The number of institutions grew meanwhile, in part through a
            post-council focus on inner-city secondary schools. Jesuits such as John Courtney Murray helped shape the
            council's statement on religious freedom. In Latin America the order was influential in developing liberation
            theology, a movement John Paul II assessed negatively in 1984.""",
            date=when(1965, 1, end=(1984, 12)), camera={"center": [-20.0, 25.0], "zoom": 1.9},
            entities=[ent(*CHURCH, role="host of the council", show=True)])
    st.state("rome", state="recovered", active=True)

    st.step("san-salvador", "Martyrs of the Central American University", "16 November 1989",
            """On 16 November 1989 the Salvadoran military murdered six Jesuit priests, among them Ignacio Ellacuria,
            Segundo Montes and Ignacio Martin-Baro, together with their housekeeper Elba Ramos and her daughter Celia
            Marisela, on the campus of the University of Central America in San Salvador. They had been labelled
            subversives. The killings galvanized the society's peace and justice movements, including annual protests
            at Fort Benning, Georgia.""",
            date=when(1989, 11), camera={"center": [-89.0, 14.0], "zoom": 5.5},
            entities=[ent(*JESUITS, role="the order's peace and justice work")])
    solo(st)
    st.state("san-salvador", active=True, state="destroyed")

    features = [
        city("paris", PARIS, "Paris", name="Paris", qid="Q90"),
        city("venice", VENICE, "Venice", name="Venice", qid="Q641"),
        city("rome", ROME, "Rome", name="Rome", qid="Q220"),
        city("lisbon", LISBON, "Lisbon", name="Lisbon", qid="Q597", kind="port"),
        city("goa", GOA, "Goa", name="Goa", qid="Q553907", kind="port"),
        city("kagoshima", KAGOSHIMA, "Kagoshima", name="Kagoshima", kind="port"),
        site("shangchuan", SHANGCHUAN, "Shangchuan Island (Xavier's death, 1552)", "Shangchuan Island", None),
        city("macau", MACAU, "Macau", name="Macau", qid="Q3916279", kind="port"),
        city("beijing", BEIJING, "Beijing", name="Beijing", qid="Q956"),
        city("nagasaki", NAGASAKI, "Nagasaki", name="Nagasaki", kind="port"),
        city("manila", MANILA, "Manila", name="Manila", qid="Q1461", kind="port"),
        city("salvador", SALVADOR, "Salvador", name="Salvador", qid="Q36947", kind="port"),
        city("sao-paulo", SAO_PAULO, "Sao Paulo", name="Sao Paulo", qid="Q174"),
        city("rio", RIO, "Rio de Janeiro", name="Rio de Janeiro", qid="Q8678", kind="port"),
        city("lima", LIMA, "Lima", name="Lima"),
        city("cartagena", CARTAGENA, "Cartagena", name="Cartagena", kind="port"),
        city("mexico-city", MEXICO_CITY, "Mexico City", name="Mexico City"),
        city("quito", QUITO, "Quito", name="Quito", qid="Q2900"),
        city("belem", BELEM, "Para (Belem)", name="Belem", kind="port"),
        city("lhasa", LHASA, "Lhasa", name="Lhasa"),
        city("agra", AGRA, "Agra", name="Agra"),
        site("tsaparang", TSAPARANG, "Tsaparang mission, 1624", "Tsaparang", "Q2658740"),
        city("quebec", QUEBEC, "Quebec", name="Quebec", qid="Q2145"),
        site("ste-marie", STE_MARIE, "Sainte-Marie, 1639", "Sainte-Marie among the Hurons", None),
        city("asuncion", ASUNCION, "Asuncion", name="Asuncion", qid="Q2933"),
        site("san-ignacio", SAN_IGNACIO, "San Ignacio Guazu, 1609", "San Ignacio Guazu", None),
        city("madrid", MADRID, "Madrid", name="Madrid"),
        city("naples", NAPLES, "Naples", name="Naples"),
        city("parma", PARMA, "Parma", name="Parma"),
        site("polish-provinces", POLISH_PROV, "Polish provinces annexed by Prussia", "Royal Prussia", None,
             conjectural=True),
        city("san-salvador", SAN_SALVADOR, "San Salvador", name="San Salvador"),
        march("india-route", "To Goa, 1541", sea_chain(INDIA), route_kind="voyage"),
        march("japan-route", "Goa to Kagoshima, 1549", sea_chain(JAPAN), route_kind="voyage"),
        march("shang-route", "Goa to Shangchuan, 1552", sea_chain(SHANG), route_kind="voyage"),
        march("brazil-route", "To Salvador, 1549", sea_chain(BRAZIL), route_kind="voyage"),
        march("newspain-route", "To the Indies, 1571", sea_chain(NEWSPAIN), route_kind="voyage"),
        march("china-route", "Macau to Beijing, 1582-1601", chain(CHINA), route_kind="road"),
        march("paraguay-route", "Asuncion to San Ignacio", chain(ASU_SIG), route_kind="road"),
        march("amazon-route", "Quito to Para, 1639", chain(AMAZON), route_kind="voyage"),
        march("tibet-route-a", "Agra to Tsaparang, 1624", chain(TIBET1), route_kind="road"),
        march("tibet-route-b", "Beijing to Lhasa, 1661", chain(TIBET2), route_kind="road"),
        march("canada-route", "To New France", sea_chain(CANADA) + chain(STLAW), route_kind="voyage"),
        march("guayra-trek", "Guayra exodus, 1631", chain(GUAYRA_TREK), route_kind="migration"),
        region("brazil-reach", "spread", "Early Jesuit Brazil", hull(SAO_PAULO, RIO, (-46.0, -23.0), km=45),
               side="society", conjectural=True),
        region("huronia", "spread", "Huronia", hull(STE_MARIE, (-79.8, 44.9), (-80.1, 44.6), km=35),
               side="society", conjectural=True),
        region("reductions", "spread", "The Guarani reductions", hull(SAN_IGNACIO, REDUCTIONS, (-54.7, -27.8), km=70),
               side="society", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="jesuits", kind="expansion",
        entity={"name": "Jesuits", "wikidata": "Q36380"},
        title="The Jesuits: an order goes round the world, 1540-1773",
        date_label="1540-1773, with a coda to 1989", year=1540,
        period={"start": {"year": 1540, "month": 9}, "end": {"year": 1989, "month": 11}},
        camera={"center": [10.0, 20.0], "zoom": 1.6},
        intro="""The Society of Jesus was founded in 1540 by Ignatius of Loyola and six companions and approved by Pope
        Paul III. It was not meant to stay in Rome. Within a year Francis Xavier was sailing for Portuguese India, and
        by about 1600 Jesuits were in Brazil, Japan, Peru, Mexico and China, and in the seventeenth century on the
        St Lawrence, the Napo and the Paraguay frontier, where they built reductions for the Guarani. This story follows
        that spread step by step, through the order's suppression in 1773, to its restoration in 1814 and a coda in
        the twentieth century.""",
        outcome="By 1773 the order founded by seven companions had become a global network of missions and colleges, then was abolished by the pope; it was restored in 1814.",
        uncertainty="""Every sea voyage, land road and mission region is reconstructed from named places, not traced by the
        sources; the regions are hulls round named sites. The Jesuits article puts Xavier's arrival in Goa in 1541 and
        his letter on an Inquisition in 1545; the Francis Xavier article gives 6 May 1542 and 1546, and says historians
        disagree on what the letter asked for. The story follows the Xavier article for the voyage. The Guayra move is
        given as about 500 km south-west; its start is a conjectural centre in the Guayra region, and the point for the
        Polish provinces annexed by Prussia is also conjectural. The Amazon course and the Peru route via Panama are
        approximate. The story is a selection: Ireland, Britain, Ecuador and others are not drawn.""",
        legend=[{"swatch": "#7c3aed", "label": "Voyage or road (reconstructed)", "style": "line"},
                {"swatch": "#7c3aed", "label": "Mission region (reconstructed)", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Place hit by expulsion or violence", "style": "dot"}],
        sources=[{"title": "Jesuits - Wikipedia", "url": "https://en.wikipedia.org/wiki/Jesuits", "kind": "web"},
                 {"title": "Francis Xavier - Wikipedia", "url": "https://en.wikipedia.org/wiki/Francis_Xavier", "kind": "web"},
                 {"title": "Manuel da Nóbrega - Wikipedia", "url": "https://en.wikipedia.org/wiki/Manuel_da_N%C3%B3brega", "kind": "web"},
                 {"title": "Matteo Ricci - Wikipedia", "url": "https://en.wikipedia.org/wiki/Matteo_Ricci", "kind": "web"},
                 {"title": "António de Andrade - Wikipedia", "url": "https://en.wikipedia.org/wiki/Ant%C3%B3nio_de_Andrade", "kind": "web"},
                 {"title": "Johann Grueber - Wikipedia", "url": "https://en.wikipedia.org/wiki/Johann_Grueber", "kind": "web"}],
        sides=[{"id": "society", "name": "Society of Jesus", "color": "#7c3aed"}],
        units=[{"id": "founders", "side": "society", "kind": "group", "label": "Ignatius and his companions"},
               {"id": "xavier", "side": "society", "kind": "expedition", "label": "Francis Xavier"},
               {"id": "brazil", "side": "society", "kind": "expedition", "label": "First Jesuits in Brazil"},
               {"id": "andes", "side": "society", "kind": "expedition", "label": "Jesuits to Peru"},
               {"id": "china", "side": "society", "kind": "group", "label": "China mission"},
               {"id": "paraguay", "side": "society", "kind": "group", "label": "Guarani missions"},
               {"id": "amazon", "side": "society", "kind": "expedition", "label": "Amazon expedition"},
               {"id": "tibet", "side": "society", "kind": "expedition", "label": "Tibet missions"},
               {"id": "canada", "side": "society", "kind": "expedition", "label": "Huron mission"},
               {"id": "survivors", "side": "society", "kind": "group", "label": "Jesuits kept in Russia and Poland"}],
        features=features,
    )


def offset_pt(p, dlon, dlat):
    return [p[0] + dlon, p[1] + dlat]
