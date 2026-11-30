"""Asian flu (1957-1958 influenza pandemic), map story builder (schema 3, epidemic).
Sources: the Wikipedia article '1957-1958 influenza pandemic' (Q1434550), read through brief and research.
Anchors: Guiyang, Qujing, Hong Kong, Singapore, Madras, Bombay, Calcutta, Tokyo, Ankara, Erzurum, London, Bussum, Newport
from P625 or places; Kyoto, Katowice, Tashkent, Novosibirsk, Moscow are well-known city points.
Reconstructed: the spread routes and every shaded area (hulls around named places, not measured extents)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

GUIYANG = (106.709, 26.588)
QUJING = (103.803, 25.510)
HONGKONG = (114.159, 22.278)
SINGAPORE = (103.8, 1.3)
TOKYO = (139.692, 35.689)
KYOTO = (135.768, 35.012)
TAIWAN = (121.0, 24.0)
MADRAS = (80.281, 13.080)
BOMBAY = (72.832, 18.939)
CALCUTTA = (88.37, 22.568)
TASHKENT = (69.279, 41.312)
NOVOSIBIRSK = (82.952, 54.968)
OMSK = (73.383, 54.967)
MOSCOW = (37.617, 55.751)
ANKARA = (32.839, 39.936)
ERZURUM = (41.276, 39.910)
LONDON = (-0.128, 51.507)
BUSSUM = (5.163, 52.277)
ROTTERDAM = (4.48, 51.92)
KATOWICE = (19.02, 50.26)
NEWPORT = (-71.314, 41.490)

LEG_CN = [GUIYANG, (110.5, 24.5), HONGKONG]
# Offshore of the Vietnamese coast, then in through the Singapore Strait
LEG_SEA = [HONGKONG, (110.0, 15.0), (109.8, 11.5), (106.0, 7.0), (104.5, 1.3), SINGAPORE]
# Down the Strait of Malacca and through the Six Degree Channel south of the Nicobars
LEG_IN = [SINGAPORE, (103.5, 1.18), (102.2, 1.85), (101.3, 2.55), (100.3, 3.4), (99.0, 4.8), (97.0, 6.2), (93.0, 6.3),
          (92.0, 8.5), (84.5, 11.5), MADRAS]
LEG_CA = [TASHKENT, (76.0, 48.0), NOVOSIBIRSK]
# Trans-Siberian main line west: Omsk, Tyumen, Yekaterinburg, Perm, Kirov, Yaroslavl
LEG_RU = [NOVOSIBIRSK, OMSK, (65.53, 57.15), (60.61, 56.84), (56.25, 58.01), (49.67, 58.60), (39.89, 57.63), MOSCOW]
CHINA = ("People's Republic of China", "Q148")
GUIZHOU = ("Guizhou", "Q47097")
UK = ("United Kingdom", "Q145")
USA = ("United States", "Q30")
JAPAN = ("Japan", "Q17")
INDIA = ("India", "Q668")
NL = ("Netherlands", "Q55")


def build() -> dict:
    st = Story()

    st.step("guizhou", "Guizhou, early 1957", "February to March 1957", """A new influenza virus, subtype H2N2, appears in
        western Guizhou in southern China. Observers inside China placed the first epidemic in the third week of February 1957 between the
        provincial capital Guiyang and Qujing across the border in Yunnan. Some accounts reach back to 1956. By late February or early
        March it was reported in Yunnan too, and by the middle of March it had spread across the country. China was not then a member of
        the World Health Organization and did not inform other countries. The virus, a recombination of avian and human strains, was
        new, so almost nobody had immunity to it.""",
            date=when(1957, 2, end=(1957, 3)), camera={"center": [108.0, 27.0], "zoom": 4.6},
            entities=[ent(*CHINA, role="where the pandemic began", show=True), ent(*GUIZHOU, role="first reported cases")])
    st.state("guiyang", active=True, state="infected")
    st.state("qujing", active=True, state="infected")
    st.state("a-china", active=True, state="infected", area=hull(GUIYANG, QUJING, km=90))

    st.step("hongkong", "Hong Kong and Singapore", "April to May 1957", """The outbreak leaves the mainland's silence behind. On
        17 April The Times reported thousands ill in Hong Kong, and local press counted at least 250,000 people under treatment out of
        about 2.5 million residents, among them many of the 700,000 recent refugees from the mainland. Singapore had an outbreak by the
        end of April, peaking in mid-May with 680 deaths. As its national influenza centre was the only one in southeast Asia
        reporting to the WHO, Singapore alerted the organisation on 4 May and described the disease as introduced from Hong Kong.""",
            date=when(1957, 4, end=(1957, 5)), camera={"center": [110.0, 15.0], "zoom": 3.4},
            entities=[ent(*CHINA, show=True), ent("British Hong Kong", "Q1054923", role="first widely reported outbreak"),
                      ent("Colony of Singapore", "Q4373718", role="notified the WHO")])
    st.state("route-asia", active=True, line=chain(LEG_CN, LEG_SEA))
    st.state("hongkong", active=True, state="peak")
    st.state("singapore", active=True, state="infected")
    st.state("a-china", state="peak", area=hull(GUIYANG, QUJING, HONGKONG, km=120))
    st.state("a-seasia", active=True, state="infected", area=hull(SINGAPORE, km=200))

    st.step("seasia", "Across southeast Asia and Japan", "May 1957", """By the end of May the flu had run across mainland
        Southeast Asia and into Indonesia, the Philippines and Japan. In Taiwan 100,000 people were affected by mid-May. Japan, which
        had a mixed type A and B epidemic over the winter, saw influenza return suddenly in early May, first in Tokyo and Kyoto,
        and by the end of the month it covered the country. The new virus was confirmed, and the epidemic peaked in
        mid-June before ebbing in July.""",
            date=when(1957, 5), camera={"center": [118.0, 18.0], "zoom": 3.1},
            entities=[ent(*JAPAN, role="national epidemic from May", show=True), ent("Taiwan", "Q865"),
                      ent("Indonesia", "Q252"), ent("Philippines", "Q928")])
    st.state("tokyo", active=True, state="peak")
    st.state("taiwan", active=True, state="infected")
    st.state("a-seasia", state="peak", area=hull(SINGAPORE, km=450))
    st.state("a-japan", active=True, state="infected", area=hull(TOKYO, KYOTO, km=130))

    st.step("india", "Madras, Bombay, Calcutta", "May to June 1957", """India learned of the danger on 11 May and watched its
        ports. On 15 May the steamer Rajula, out of Singapore, reported influenza aboard and was sent to Madras, where 44 sick were found
        on 16 May. The ship was quarantined at sea, and two days later four nurses who had boarded it fell ill; the epidemic in India was dated from then. Bombay reported cases on 21 May
        and Calcutta the same week; whether Madras really came first is unclear, since all three may have been infected independently.
        The flu crossed the whole country within six weeks and by June India had counted a million cases.""",
            date=when(1957, 5, end=(1957, 6)), camera={"center": [86.0, 14.0], "zoom": 3.6},
            entities=[ent(*INDIA, role="reached by sea from Singapore", show=True), ent("Chennai", "Q1352", role="first cases, SS Rajula"),
                      ent("Mumbai", "Q1156"), ent("Kolkata", "Q1348")])
    st.state("route-asia", line=chain(LEG_CN, LEG_SEA, LEG_IN))
    st.state("madras", active=True, state="peak")
    st.state("bombay", active=True, state="infected")
    st.state("calcutta", active=True, state="infected")
    st.state("a-india", active=True, state="infected", area=hull(MADRAS, BOMBAY, CALCUTTA, km=120))

    st.step("ussr", "Central Asia and Siberia", "May to July 1957", """Soviet influenza began in the first ten days of May with a rise
        in Tashkent, Stalinabad, Ashgabat and other Central Asian cities. In the middle and later part of May it increased in Omsk and
        Novosibirsk. Through May and June it moved as limited outbreaks along the Trans-Siberian Railway and into parts of
        European Russia, among them Moscow and Leningrad, and then declined through the summer. How the virus reached Central Asia is not
        recorded; the spread lines are a reconstruction that only links the named cities, the western leg along the railway.""",
            date=when(1957, 5, end=(1957, 7)), camera={"center": [62.0, 47.0], "zoom": 3.3},
            entities=[ent("Soviet Union", "Q15180", role="spring wave", show=True)])
    st.state("route-ussr", active=True, line=chain(LEG_CA, LEG_RU))
    st.state("tashkent", active=True, state="peak")
    st.state("novosibirsk", active=True, state="infected")
    st.state("omsk", active=True, state="infected")
    st.state("moscow", active=True, state="infected")
    st.state("a-ussr", active=True, state="infected", area=hull(TASHKENT, NOVOSIBIRSK, MOSCOW, km=150))
    st.state("a-india", state="peak")

    st.step("uk-nl", "Britain and the Netherlands", "June to September 1957", """Europe's west was reached in June. The first British
        case came on 6 June by importation and on 17 June London recognised an outbreak among Pakistani seamen who had flown in. From July
        outbreaks hit troops returning from the East and Scouts arriving for the 9th World Scout Jamboree, and in late August schoolchildren
        in Colne showed the general population was involved. In the Netherlands the first focus was a school in Bussum from 14 June, with
        Rotterdam close behind; the nationwide outbreak began between 20 August and 7 September, and reopened boarding schools spread it.""",
            date=when(1957, 6, end=(1957, 9)), camera={"center": [2.0, 52.0], "zoom": 5.4},
            entities=[ent(*UK, role="first case 6 June", show=True), ent(*NL, role="school outbreaks from June", show=True),
                      ent("Rotterdam", "Q34370")])
    st.state("london", active=True, state="infected")
    st.state("bussum", active=True, state="infected")
    st.state("rotterdam", active=True, state="infected")
    st.state("a-uk", active=True, state="infected", area=hull(LONDON, km=150))
    st.state("a-nl", active=True, state="infected", area=hull(BUSSUM, ROTTERDAM, km=40))

    st.step("usa", "The United States", "June to October 1957", """In the United States the virus at first caused few infections. Early cases included
        Navy personnel on destroyers at Newport, Rhode Island, and new recruits elsewhere. Maurice Hilleman had already obtained
        virus samples from the Far East and his team reported on 22 May that the virus was antigenically new, predicting an epidemic
        once schools reopened. Vaccine was in production by June, and the first wave peaked in October, mainly among children
        returned from summer break.""",
            date=when(1957, 6, end=(1957, 10)), camera={"center": [-90.0, 40.0], "zoom": 3.4},
            entities=[ent(*USA, role="vaccine drive; peak in October", show=True), ent("United States Navy", "Q11220", role="early cases at Newport")])
    st.state("newport", active=True, state="peak")
    st.state("a-us", active=True, state="peak", area=hull(NEWPORT, km=250))

    st.step("turkey", "Iran, Turkey and the pilgrims", "July to September 1957", """Influenza reached Iran, Iraq and Syria in July. Turkey,
        tied to them by trade and traffic, screened air and sea arrivals and pilgrims returning from Mecca overland, and in late
        July sent specialists to the southeast. Cases were found in Erzurum and Ankara in the first week of August and nearly
        every part of the country within a week more. With schools shut and farmers in the fields, the flu stayed mostly in larger
        cities, factories and army units until schools opened in October.""",
            date=when(1957, 7, end=(1957, 9)), camera={"center": [38.0, 38.0], "zoom": 4.6},
            entities=[ent("Ankara", "Q3640"), ent("Erzurum", "Q122803"), ent("Mecca", "Q5806", role="pilgrims returning")])
    st.state("ankara", active=True, state="infected")
    st.state("erzurum", active=True, state="infected")
    st.state("a-turkey", active=True, state="infected", area=hull(ANKARA, ERZURUM, km=120))
    st.state("a-ussr", state="recovered")

    st.step("poland", "Eastern Europe in autumn", "July to November 1957", """Poland saw foci in three southern provinces in the week of 7 to
        13 July, but no real rise until August, when Katowice Province was hit. The rest of the country stayed near normal levels until
        7 to 13 October, and the national peak came from 28 October to 3 November before the epidemic ended that month. The USSR
        had a second, wider wave from late September, peaking in the latter half of October and falling to ordinary levels by
        December, with the cities hit hardest in spring more mildly touched.""",
            date=when(1957, 7, end=(1957, 11)), camera={"center": [28.0, 52.0], "zoom": 4.2},
            entities=[ent("Soviet Union", "Q15180", show=True)])
    st.state("katowice", active=True, state="peak")
    st.state("a-poland", active=True, state="peak", area=hull(KATOWICE, km=130))
    st.state("a-ussr", state="peak")

    st.step("japan2", "A second wave in Japan", "September 1957 to February 1958", """Japan was one of the few countries with a widespread
        second wave. Schools reopened in early September and outbreaks followed; on 22 November the epidemic was reported to
        have again spread over the whole country, though still mild. Over a million cases had been counted in school settings by
        mid-December, with a small peak in early 1958. Areas less affected in the first wave were hit harder in the second,
        and mortality in the second wave was comparable to the first.""",
            date=when(1957, 9, end=(1958, 2)), camera={"center": [136.0, 35.5], "zoom": 5.0},
            entities=[ent(*JAPAN, show=True), ent("Tokyo", "Q1490")])
    st.state("a-japan", state="peak", area=hull(TOKYO, KYOTO, km=190))

    st.step("recrudescence", "Winter 1958", "January to April 1958", """Some countries had another rise. In the United States a second wave
        in January and February 1958 fell more on elderly people and so was more fatal, and Britain had a second wave of deaths that peaked
        about mid-January. In the Netherlands clinical influenza and mortality returned from January, peaking in late February and
        declining into April, with older people now more seriously affected. Northern China, especially its countryside, had a second
        wave in late 1957, and China founded its National Influenza Center that year.""",
            date=when(1958, 1, end=(1958, 4)), camera={"center": [40.0, 40.0], "zoom": 2.4},
            entities=[ent(*USA, role="second wave, January to February 1958", show=True), ent(*UK), ent(*NL, show=True),
                      ent(*CHINA, show=True)])
    st.state("a-nl", state="peak")
    st.state("a-china", state="recovered")
    st.state("a-seasia", state="recovered")
    st.state("a-india", state="recovered")
    st.state("a-uk", state="infected")
    st.state("a-turkey", state="recovered")
    st.state("a-us", state="infected")
    st.state("a-poland", state="recovered")

    st.step("toll", "The reckoning", "1958 onward", """Mortality was low per case, but cases ran into the millions. In October
        1957 US Surgeon General Leroy Burney put the case fatality below two-thirds of one percent. A Kolkata family survey recorded 1,055
        deaths in 1,496,000 cases, and the WHO has more recently put the rate below 0.2 percent. Most estimates of excess deaths run from 1
        to 4 million; a 2016 NIH study gave 1.1 million including 1959, a figure since adopted by the WHO and the CDC. Vaccine, released in
        the United States from August and in Britain in October 1957, is believed to have saved hundreds of thousands of lives.""",
            date=when(1958, 5), camera={"center": [50.0, 30.0], "zoom": 1.9},
            entities=[ent("Influenza", "Q2840", role="the disease")])
    st.state("a-nl", state="recovered")
    st.state("a-japan", state="recovered")
    st.state("a-ussr", state="recovered")
    st.state("a-us", state="recovered")
    st.state("a-uk", state="recovered")

    st.step("h3n2", "From H2N2 to H3N2", "1968", """The H2N2 virus kept circulating until 1968. Then, through antigenic shift, in which
        genes from several subtypes are reassorted, it gave rise to influenza A subtype H3N2. The new strain caused the Hong Kong flu of
        1968 to 1970, first recorded in British Hong Kong on 13 July 1968, though it may have begun in mainland China. Hong Kong was
        where the Asian flu had first been widely reported eleven years before. The new pandemic is estimated to have killed between one
        and four million people.""",
            date=when(1968, 7, end=(1970, 12)), camera={"center": [114.0, 22.3], "zoom": 5.0},
            entities=[ent("Hong Kong flu", "Q1069785", role="successor pandemic"), ent("British Hong Kong", "Q1054923")])
    st.state("hongkong", state="new")

    features = [
        city("guiyang", GUIYANG, "Guiyang", name="Guiyang", qid=None),
        city("qujing", QUJING, "Qujing", name="Qujing", qid=None),
        city("hongkong", HONGKONG, "Hong Kong", name="British Hong Kong", qid="Q1054923", kind="port"),
        city("singapore", SINGAPORE, "Singapore", name="Singapore", qid="Q334", kind="port"),
        city("tokyo", TOKYO, "Tokyo", name="Tokyo", qid="Q1490"),
        city("taiwan", TAIWAN, "Taiwan", name="Taiwan", qid="Q865", kind="label"),
        city("madras", MADRAS, "Madras", name="Chennai", qid="Q1352", kind="port"),
        city("bombay", BOMBAY, "Bombay", name="Mumbai", qid="Q1156", kind="port"),
        city("calcutta", CALCUTTA, "Calcutta", name="Kolkata", qid="Q1348", kind="port"),
        city("tashkent", TASHKENT, "Tashkent", name="Tashkent", qid=None),
        city("novosibirsk", NOVOSIBIRSK, "Novosibirsk", name="Novosibirsk", qid=None),
        city("omsk", OMSK, "Omsk", name="Omsk", qid=None),
        city("moscow", MOSCOW, "Moscow", name="Moscow", qid=None),
        city("ankara", ANKARA, "Ankara", name="Ankara", qid="Q3640"),
        city("erzurum", ERZURUM, "Erzurum", name="Erzurum", qid="Q122803"),
        city("london", LONDON, "London", name="London", qid=None),
        city("bussum", BUSSUM, "Bussum", name="Bussum", qid=None),
        city("rotterdam", ROTTERDAM, "Rotterdam", name="Rotterdam", qid="Q34370", kind="port"),
        city("katowice", KATOWICE, "Katowice", name="Katowice", qid=None),
        city("newport", NEWPORT, "Newport, Rhode Island", name="Newport", qid=None, kind="port"),
        march("route-asia", "Spread to Hong Kong, Singapore and Madras (reconstructed)", chain(LEG_CN, LEG_SEA, LEG_IN),
              route_kind="migration", conjectural=True),
        march("route-ussr", "Central Asia to Siberia and Moscow (links named cities)", chain(LEG_CA, LEG_RU),
              route_kind="migration", conjectural=True),
    ]
    for fid, label, area in [
        ("a-china", "Southern China", hull(GUIYANG, QUJING, km=90)),
        ("a-seasia", "Southeast Asia", hull(SINGAPORE, km=200)),
        ("a-japan", "Japan", hull(TOKYO, KYOTO, km=130)),
        ("a-india", "India", hull(MADRAS, BOMBAY, CALCUTTA, km=120)),
        ("a-ussr", "USSR", hull(TASHKENT, NOVOSIBIRSK, MOSCOW, km=150)),
        ("a-uk", "Britain", hull(LONDON, km=150)),
        ("a-nl", "Netherlands", hull(BUSSUM, ROTTERDAM, km=40)),
        ("a-turkey", "Turkey", hull(ANKARA, ERZURUM, km=120)),
        ("a-us", "Eastern United States", hull(NEWPORT, km=250)),
        ("a-poland", "Poland", hull(KATOWICE, km=130)),
    ]:
        features.append(region(fid, "spread", label + " (reconstructed)", area, conjectural=True))

    return st.doc(
        schema=3, slug="asian-flu", kind="epidemic",
        entity={"name": "1957–1958 influenza pandemic", "wikidata": "Q1434550"},
        title="Asian flu, 1957–1958", date_label="1957–1958", year=1957,
        period={"start": {"year": 1957, "month": 2}, "end": {"year": 1970, "month": 12}},
        camera={"center": [80.0, 30.0], "zoom": 2.2},
        intro="""The Asian flu was a pandemic of influenza A subtype H2N2, a recombination of avian and human viruses; as a new strain it
            met a population with minimal immunity. It was first reported in Guizhou in southern China in early 1957, though some accounts
            reach back to 1956. China was not then in the World Health Organization and did not inform other countries, so the world met it
            first in Hong Kong and Singapore in April and May. By June it had reached India by sea, Central Asia and Siberia, Britain, the
            Netherlands and the United States; by August it was in Turkey, and the reopening of schools in the autumn drove much of its
            spread. This story follows it step by step.""",
        outcome="Most estimates give 1 to 4 million excess deaths worldwide; vaccine is credited with saving many lives, and in 1968 H2N2 shifted into H3N2.",
        uncertainty="""Every shaded area and spread line is a reconstruction: hulls around named cities, not measured extents, and the routes only
            join named places, the Siberian leg following the Trans-Siberian Railway. The start is given as February 1957 inside China, with some accounts reaching to 1956, and the US
            CDC states the first report came from Singapore in February 1957, contradicting most records. Whether Madras, Bombay and Calcutta
            were infected in sequence or independently is unclear. Excess-death estimates range from 1 to 4 million, and how much the US vaccine campaign changed the epidemic's course is questioned.""",
        legend=[{"swatch": "#dc2626", "label": "Area affected (reconstructed)", "style": "fill"},
                {"swatch": "#7c3aed", "label": "Spread route (reconstructed)", "style": "line"}],
        sources=[{"title": "1957–1958 influenza pandemic — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/1957%E2%80%931958_influenza_pandemic", "kind": "web"}],
        sides=[{"id": "flu", "name": "Asian flu", "color": "#dc2626"}],
        units=[],
        features=features,
    )
