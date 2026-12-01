"""HIV/AIDS, 1920-2000 — map story builder (schema 3, epidemic).
Sources: the Wikipedia articles HIV/AIDS, History of HIV/AIDS and Epidemiology of HIV/AIDS, read through `brief` and `research`.
Anchors: city points from P625 or `places`; reconstructed: every spread area and route (the sources give origins and
introductions as inferences, not traced journeys), the Cameroon spillover point and the Denmark marker.

SUPPORT:
spillover: HIV/AIDS > Origins; History of HIV/AIDS > Origin and epidemic emergence; Epidemiology of HIV/AIDS > lead
first-case: HIV/AIDS > Origins; History of HIV/AIDS > Origin and epidemic emergence
independence: HIV/AIDS > Origins
haiti: HIV/AIDS > Origins; History of HIV/AIDS > Spread to the Western Hemisphere
us: HIV/AIDS > Origins; History of HIV/AIDS > Spread to the Western Hemisphere
retrospective: History of HIV/AIDS > 1973: Ugandan children; 1976: Arvid Noe; 1977: Grethe Rask; Arvid Noe > Illness and death; Later investigations
coasts: History of HIV/AIDS > Spread to the Western Hemisphere; Canadian flight attendant theory; Homeless people and intravenous drug users in New York; HIV/AIDS > Origins
june-1981: HIV/AIDS > Discovery; History of HIV/AIDS > 1981-1982: From GRID to AIDS
naming: HIV/AIDS > Discovery; History of HIV/AIDS > 1981-1982: From GRID to AIDS
virus: HIV/AIDS > Discovery; HIV/AIDS > Society and culture > Stigma; History of HIV/AIDS > Identification of the virus; NAMES Project AIDS Memorial Quilt > History and structure
east-europe: Epidemiology of HIV/AIDS > Eastern Europe and Central Asia
peak: Epidemiology of HIV/AIDS > lead
africa-2000: Epidemiology of HIV/AIDS > Sub-Saharan Africa
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region

# ── places (lon, lat) ──
CAMEROON = (13.5, 3.0)             # conjectural: "southern Cameroon" is the only locator
KINSHASA = (15.312, -4.322)        # P625 (brief), Kinshasa Q3838
PORT_AU_PRINCE = (-72.34, 18.547)  # places
NEW_YORK = (-74.006, 40.713)       # P625 (brief)
SAN_FRANCISCO = (-122.419, 37.775)  # P625 (brief)
LOS_ANGELES = (-118.243, 34.054)   # places
COPENHAGEN = (12.570, 55.687)      # places (conjectural marker for Denmark)
MOSCOW = (37.617, 55.751)          # places
KAMPALA = (32.581, 0.318)          # places
LUSAKA = (28.282, -15.416)         # places
DAKAR = (-17.448, 14.693)          # places
JOHANNESBURG = (28.050, -26.205)   # places
UKRAINE = (32.0, 49.0)             # P625 (brief)

R_CONGO = [CAMEROON, (13.5, -2.0), KINSHASA]
R_HAITI = [KINSHASA, (11.0, -6.5), (-30.0, 8.0), (-60.0, 15.5), (-68.0, 18.2), (-72.0, 17.6), (-74.8, 17.9), (-74.9, 18.8), PORT_AU_PRINCE]
R_US = [PORT_AU_PRINCE, (-72.7, 18.85), (-73.55, 19.35), (-73.6, 20.0), (-73.5, 25.0), (-72.5, 36.0), (-73.4, 40.35), NEW_YORK]
R_WEST = [NEW_YORK, (-100.0, 39.5), SAN_FRANCISCO]
R_EUROPE = [KINSHASA, (10.0, 12.0), (5.0, 40.0), COPENHAGEN]

BC = ("Belgian Congo", "Q213510")
DRC = ("Democratic Republic of the Congo", "Q974")
HAITI = ("Haiti", "Q790")
USA = ("United States", "Q30")


def build() -> dict:
    st = Story()

    st.step("spillover", "From chimpanzees to the Congo cities", "About 1910 to 1930s",
        """HIV-1 is thought to have begun in southern Cameroon, where a virus of wild chimpanzees (SIVcpz) crossed to humans, probably through the hunting and butchering of bushmeat. Genetic dating in a 2008 study placed the common ancestor of HIV-1 group M in Léopoldville, today's Kinshasa, about 1910; another reconstruction gives about 1920. Proponents of the 1910 dating link the spread to the growth of colonial cities, where labour recruitment, prostitution and genital ulcer disease such as syphilis were common. In 1928 as many as 45 percent of women in eastern Kinshasa were thought to be prostitutes, and in 1933 about 15 percent of residents had syphilis.""",
        date=when(1920, 1, end=(1933, 12)), camera={"center": [16.0, 0.0], "zoom": 4.4},
        entities=[ent(*BC, role="colony in which the group M ancestor is dated", show=True),
                  ent("Kinshasa", "Q3838", role="where the group M ancestor is dated")])
    st.state("cameroon", active=True, state="infected")
    st.state("kinshasa", active=True, state="infected")
    st.state("congo-area", active=True, state="infected", area=hull(KINSHASA, (14.0, -2.5), (17.5, -3.0), km=110))
    st.state("route-congo", active=True, line=chain(R_CONGO))

    st.step("first-case", "The earliest documented case, Kinshasa", "1959",
        """The earliest well-documented human infection dates from 1959 in the Congo: a preserved plasma sample from an adult man in Kinshasa, known as LEO70. Several explanations of how it became an epidemic are debated. One stresses the growth of Kinshasa, its railways and its sex trade. Another holds that unsterilised, reused syringes in mass vaccination and treatment campaigns after the Second World War gave it the chance to adapt to humans. A 2014 study suggested that about a million people a year passed through Kinshasa.""",
        date=when(1959), camera={"center": [16.0, -2.0], "zoom": 4.6},
        entities=[ent(*BC, role="colony in 1959", show=True), ent("Kinshasa", "Q3838", role="LEO70 sample")])
    st.state("kinshasa", state="infected")
    st.state("congo-area", state="infected")

    st.step("independence", "Independence and the arrival of experts", "July 1960 to 1962",
        """The Congo became independent on 30 June 1960. Belgium had left no African elite to run the administration, so in July 1960 the United Nations recruited French-speaking experts and technicians from many countries. By 1962 Haitians made up the second-largest of the 48 national groups recruited, among experts who totalled about 4,500 in the country. The Canadian author Jacques Pépin argues in The Origins of AIDS that Haiti was one of the routes by which HIV reached the United States, and that a Haitian may have carried it back across the Atlantic in the 1960s.""",
        date=when(1960, 7, end=(1962, 12)), camera={"center": [-20.0, 10.0], "zoom": 2.4},
        entities=[ent(*HAITI, role="supplied experts", show=True),
                  ent("Belgium", "Q31", role="former colonial power"), ent("United Nations", "Q1065", role="recruited the experts")])

    st.step("haiti", "HIV reaches Haiti", "About 1966",
        """The present consensus is that HIV was introduced to Haiti by one or more people who contracted it while working in the Democratic Republic of the Congo around 1966; another account puts its arrival from central Africa about 1967. A small epidemic followed. The carriers are unknown; Pépin holds that a Haitian teacher returning home from the Congo brought the virus to the Americas in the 1960s. Retrospective studies also point to isolated early infections elsewhere: the Norwegian sailor traced to West African ports, and a young man in the United States, Robert Rayford, who fell ill in 1966, though the only published evidence of his infection comes from early antibody tests on tissue samples that were lost in 2005.""",
        date=when(1966), camera={"center": [-30.0, 10.0], "zoom": 2.6},
        entities=[ent(*HAITI, role="reached about 1966", show=True)])
    st.state("route-haiti", active=True, line=chain(R_HAITI))
    st.state("port-au-prince", active=True, state="infected")
    st.state("haiti-area", active=True, state="infected", area=hull(PORT_AU_PRINCE, (-72.0, 19.5), (-73.5, 18.5), km=60))

    st.step("us", "From Haiti to the United States", "About 1969 to 1972",
        """Around 1969 another unknown person carried HIV from Haiti to the United States. The great majority of cases outside sub-Saharan Africa are traced to that one infection. An older view put the arrival in New York City about 1971. From 1971 a Miami company exported plasma from Port-au-Prince to the United States and Europe; at its peak it sent up to 6,000 litres a month to the United States. In 1972 HIV had not been identified and donated plasma was not tested for it. Pépin proposes that reused tubing in plasma centres passed the infection between donors, though no one can now test that.""",
        date=when(1969, 1, end=(1972, 12)), camera={"center": [-72.0, 28.0], "zoom": 3.4},
        entities=[ent(*USA, role="destination", show=True), ent(*HAITI, role="source of the introduction", show=True),
                  ent("New York", "Q60", role="early focus")])
    st.state("route-us", active=True, line=chain(R_US))
    st.state("new-york", active=True, state="infected")
    st.state("us-east", active=True, state="infected", area=hull(NEW_YORK, (-77.0, 38.9), (-71.1, 42.4), km=90))

    st.step("retrospective", "Cases found in hindsight", "1972 to 1977",
        """Several cases were recognised only years later by testing stored samples. Blood drawn from 75 Ugandan children in 1972 and 1973 as controls for a study of Burkitt's lymphoma was tested in 1985, and 50 of them (67 percent) had antibodies to a virus related to HIV. A Norwegian sailor, known in medical literature as Arvid Noe, died in April 1976; his young daughter had died that January and his wife died that December. Tissue samples from him and his wife, tested in 1988, held HIV-1 group O. He had sailed along the West African coast to Douala, Cameroon, in 1961 and 1962, and is believed to have been infected there. The Danish surgeon Grethe Rask worked in the Congo, later Zaire, in 1964 and again in 1972, fell ill in 1974, went home in 1977 and died that December. Her tissues tested positive in 1987.""",
        date=when(1972, 1, end=(1977, 12)), camera={"center": [16.0, 26.0], "zoom": 2.4},
        entities=[ent("Denmark", "Q35", role="surgeon returned home", show=True), ent("Norway", "Q20", role="sailor's home country"),
                  ent("Arne Vidar Røed", "Q4272060", role="the Norwegian sailor, known as Arvid Noe"),
                  ent("Uganda", "Q1036", role="serum samples 1972-73")])
    st.state("route-europe", active=True, line=chain(R_EUROPE))
    st.state("copenhagen", active=True, state="infected")
    st.note(KAMPALA, "Uganda: children's sera, 1972-73", "label")

    st.step("coasts", "The United States coasts", "About 1976 to 1978",
        """HIV-1 is thought to have spread from New York City to San Francisco around 1976. By 1978 the prevalence among gay men living in the two cities was estimated at 5 percent, suggesting that several thousand people in the country had been infected. Accounts of 'junkie pneumonia' among heroin users in New York from about 1977 are now read as probable early AIDS. The Canadian flight attendant Gaëtan Dugas, labelled 'Patient O' in an early CDC study, was later wrongly called 'Patient Zero'. He began working for Air Canada in 1974, after HIV had reached New York.""",
        date=when(1976, 1, end=(1978, 12)), camera={"center": [-98.0, 38.5], "zoom": 3.4},
        entities=[ent(*USA, role="main focus outside Africa", show=True), ent("New York", "Q60", role="early focus"),
                  ent("San Francisco", "Q62", role="reached about 1976")])
    st.state("route-west", active=True, line=chain(R_WEST))
    st.state("san-francisco", active=True, state="infected")
    st.state("us-west", active=True, state="infected", area=hull(SAN_FRANCISCO, (-122.3, 37.9), (-121.9, 37.3), km=70))
    st.state("us-east", state="infected")

    st.step("june-1981", "The first report", "June 1981",
        """A first news story appeared on 18 May 1981 in the gay newspaper New York Native. On 5 June 1981 the United States Centers for Disease Control and Prevention reported in its weekly bulletin a cluster of Pneumocystis pneumonia, a rare infection of people with badly weakened immunity, in five homosexual men in Los Angeles. Soon a rare skin cancer, Kaposi's sarcoma, appeared in many men too. Over the next 18 months clusters turned up in cities across the country, and the CDC formed a task force to follow them. By the time the first cases were noticed, infection had passed 5 percent in some communities.""",
        date=when(1981, 6, end=(1981, 12)), camera={"center": [-98.0, 38.0], "zoom": 3.4},
        entities=[ent(*USA, role="first reports", show=True)])
    st.state("los-angeles", active=True, state="infected")
    st.state("new-york", state="infected")
    st.state("san-francisco", state="infected")

    st.step("naming", "From GRID to AIDS", "June to September 1982",
        """The same opportunistic infections soon appeared in people who injected heroin and other drugs, in haemophiliacs and in Haitian immigrants, so some researchers spoke of a '4H disease'. A June 1982 report of cases among gay men in southern California suggested a sexually transmitted agent, and the syndrome was first called GRID, gay-related immune deficiency. Once it was clear it was not confined to gay men that name was judged misleading. The term Acquired Immune Deficiency Syndrome was introduced at a meeting in July 1982, and the CDC used it from August or September 1982.""",
        date=when(1982, 6, end=(1982, 9)), camera={"center": [-90.0, 30.0], "zoom": 3.0},
        entities=[ent(*USA, role="where the name was coined", show=True), ent(*HAITI, role="Haitian immigrants among the groups affected", show=True)])
    st.state("haiti-area", state="infected")
    st.state("port-au-prince", state="infected")

    st.step("virus", "The virus identified", "1983 to 1986",
        """In 1983 two research groups, led by Robert Gallo and Luc Montagnier, reported in the same issue of Science that a new retrovirus might be infecting people with AIDS. Gallo's group named its virus HTLV-III. Montagnier's group named theirs lymphadenopathy-associated virus, LAV, and showed that its core proteins differed from those of the related HTLV-I. The two proved to be the same virus, and in 1986 both names gave way to HIV. In 1985 the NAMES Project AIDS Memorial Quilt was conceived in San Francisco to honour people who had died of AIDS at a time when stigma kept many from receiving funerals.""",
        date=when(1983, 1, end=(1986, 12)), camera={"center": [-30.0, 40.0], "zoom": 2.3},
        entities=[ent("Robert Gallo", "Q469904", role="isolated HTLV-III"), ent("Luc Montagnier", "Q103598", role="isolated LAV"),
                  ent(*USA, role="Gallo's group", show=True), ent("San Francisco", "Q62", role="origin of the Memorial Quilt"),
                  ent("NAMES Project AIDS Memorial Quilt", "Q1418433", role="conceived in 1985")])

    st.step("east-europe", "Eastern Europe and Central Asia", "From the mid-1990s",
        """From the mid-1990s HIV infections began to grow rapidly in Eastern Europe and Central Asia, because of social and economic collapse, more intravenous drug use and more sex workers. According to the World Health Organization, reported cases in Russia rose from 15,000 in 1995 to 190,000 in 2002 and over 450,000 by 2010. The rise continued well beyond 2000, the end of this story, so this step marks only its beginning: in estimates for 2009 and 2012, Russia and then Ukraine had the highest prevalence in Europe.""",
        date=when(1995), camera={"center": [32.0, 53.0], "zoom": 3.6},
        entities=[ent("Russia", "Q159", role="reported cases from 1995", show=True), ent("Ukraine", "Q212", role="among the worst-affected in Europe by 2009", show=True)])
    st.state("moscow", active=True, state="infected")
    st.state("east-area", active=True, state="infected", area=hull(MOSCOW, UKRAINE, (30.5, 55.5), km=200))

    st.step("peak", "Global incidence at its highest", "1997",
        """The 2015 Global Burden of Disease Study estimated that new HIV infections worldwide reached a peak of 3.3 million a year in 1997. Estimated incidence fell rapidly in the years after. Worldwide, infection had spread from urban to rural areas. By then the United Nations had set up a joint programme on the disease, UNAIDS. These figures are estimates, not a count of cases.""",
        date=when(1997), camera={"center": [10.0, 15.0], "zoom": 1.7},
        entities=[ent("Joint United Nations Programme on HIV/AIDS", "Q588982", role="UN joint programme on HIV/AIDS"),
                  ent(*USA, role="affected", show=True), ent(*DRC, role="origin region", show=True)])

    st.step("africa-2000", "Sub-Saharan Africa in 2000", "2000",
        """Sub-Saharan Africa had become the worst-hit region, with women infected at younger ages than men. In some countries a quarter or more of the working adult population was HIV-positive. The World Health Organization estimated in 2000 that 25 percent of the blood units transfused in Africa were not tested for HIV, and that 10 percent of infections in Africa came through blood. Uganda, Zambia, Senegal and later Botswana adopted education and prevention measures, and Uganda succeeded in lowering its infection rate.""",
        date=when(2000), camera={"center": [20.0, -2.0], "zoom": 2.9},
        entities=[ent("Uganda", "Q1036", role="lowered its infection rate", show=True), ent("Zambia", "Q953", role="took prevention measures", show=True),
                  ent("Senegal", "Q1041", role="took prevention measures", show=True)])
    st.state("ssa-area", active=True, state="infected", area=hull(KAMPALA, KINSHASA, LUSAKA, JOHANNESBURG, km=250))
    for fid in ("kampala", "lusaka", "dakar", "johannesburg"):
        st.state(fid, active=True, state="infected")

    features = [
        city("cameroon", CAMEROON, "Southern Cameroon (spillover, conjectural)", name="Cameroon", kind="outbreak", conjectural=True),
        city("kinshasa", KINSHASA, "Kinshasa (Léopoldville)", name="Kinshasa", qid="Q3838", kind="outbreak"),
        city("port-au-prince", PORT_AU_PRINCE, "Port-au-Prince", name="Port-au-Prince", kind="outbreak"),
        city("new-york", NEW_YORK, "New York City", name="New York", qid="Q60", kind="outbreak"),
        city("san-francisco", SAN_FRANCISCO, "San Francisco", name="San Francisco", qid="Q62", kind="outbreak"),
        city("los-angeles", LOS_ANGELES, "Los Angeles", name="Los Angeles", kind="outbreak"),
        city("copenhagen", COPENHAGEN, "Denmark (Rask's return, conjectural)", name="Copenhagen", kind="outbreak", conjectural=True),
        city("moscow", MOSCOW, "Russia (marker at Moscow, conjectural)", name="Moscow", kind="outbreak", conjectural=True),
        city("kampala", KAMPALA, "Kampala", name="Kampala", kind="city"),
        city("lusaka", LUSAKA, "Lusaka", name="Lusaka", kind="city"),
        city("dakar", DAKAR, "Dakar", name="Dakar", kind="city"),
        city("johannesburg", JOHANNESBURG, "Johannesburg", name="Johannesburg", kind="city"),
        region("congo-area", "spread", "Congo cities (reconstructed)", hull(KINSHASA, (14.0, -2.5), (17.5, -3.0), km=110)),
        region("haiti-area", "spread", "Haiti (reconstructed)", hull(PORT_AU_PRINCE, (-72.0, 19.5), (-73.5, 18.5), km=60)),
        region("us-east", "spread", "North-east United States (reconstructed)", hull(NEW_YORK, (-77.0, 38.9), (-71.1, 42.4), km=90)),
        region("us-west", "spread", "San Francisco Bay (reconstructed)", hull(SAN_FRANCISCO, (-122.3, 37.9), (-121.9, 37.3), km=70)),
        region("east-area", "spread", "Eastern Europe (reconstructed)", hull(MOSCOW, UKRAINE, (30.5, 55.5), km=200)),
        region("ssa-area", "spread", "Central, eastern and southern Africa (reconstructed)", hull(KAMPALA, KINSHASA, LUSAKA, JOHANNESBURG, km=250)),
        march("route-congo", "From Cameroon to Kinshasa (reconstructed)", chain(R_CONGO), route_kind="migration"),
        march("route-haiti", "Congo to Haiti, about 1966 (reconstructed)", chain(R_HAITI), route_kind="migration"),
        march("route-us", "Haiti to the United States, about 1969 (reconstructed)", chain(R_US), route_kind="migration"),
        march("route-europe", "Central Africa to Denmark (reconstructed)", chain(R_EUROPE), route_kind="migration"),
        march("route-west", "New York to San Francisco, about 1976 (reconstructed)", chain(R_WEST), route_kind="migration"),
    ]
    return st.doc(
        schema=3, slug="hiv-aids", kind="epidemic",
        entity={"name": "HIV/AIDS", "wikidata": "Q12199"},
        title="HIV/AIDS: from central Africa to the world, 1920-2000", date_label="c. 1920-2000", year=1920,
        period={"start": {"year": 1920, "month": 1}, "end": {"year": 2000, "month": 12}},
        camera={"center": [-30.0, 20.0], "zoom": 1.9},
        intro="""HIV-1, the virus behind most of the AIDS pandemic, is believed to have crossed from chimpanzees to people in southern Cameroon early in the twentieth century. It is believed to have spread through the growing cities and along the railways of the Belgian Congo, and by the 1960s it had travelled to Haiti and from there to the United States. For years it went unnoticed, because symptoms of AIDS can take up to a decade or longer to appear and cases were at first few. It was first reported in June 1981, from a cluster of cases in Los Angeles, and was named AIDS in 1982. The virus was identified in 1983. By 2000 it was a global pandemic, worst in sub-Saharan Africa and spreading anew in Eastern Europe. This story follows that spread to the year 2000.""",
        outcome="By 2000 HIV/AIDS was a global pandemic, hardest on sub-Saharan Africa; by the estimate of the 2015 Global Burden of Disease Study, new infections had peaked in 1997.",
        uncertainty="""The origin, every route and every shaded area are reconstructions; none traces a named journey. The crossing to humans is placed in the early twentieth century in one account and in the late nineteenth or early twentieth century in others. The date of the group M ancestor is given as about 1910 in a 2008 study and about 1920 in another reconstruction. The Cameroon, Denmark and Moscow markers are not documented sites. The introduction to Haiti is put about 1966 by the present consensus and about 1967 in another account; the people who carried the virus to Haiti and on to the United States (about 1969) are unknown, and an older view dated its arrival in New York to about 1971. Why the epidemic emerged (colonial cities, unsterile injections, plasma centres) is debated. Robert Rayford's illness is dated from 1966, and in one account from 1968. The Norwegian family's deaths are dated to 1975 and 1976 in one account and all to 1976 in another. The first CDC report of June 1981 is described both as five homosexual men in Los Angeles and as a cluster of injecting drug users and gay men. Sources give both August and September 1982 for the CDC's adoption of the name AIDS. Gallo's group is said either to have reported in the same 1983 issue of Science as Montagnier's, or to have confirmed the discovery and named the virus HTLV-III only in May 1984; whether Montagnier's team or Gallo deserves more credit is disputed. The African prevention measures are undated.""",
        legend=[{"swatch": "#b91c1c", "label": "Spread area (reconstructed)", "style": "fill"},
                {"swatch": "#7c2d12", "label": "Inferred path of the virus (reconstructed)", "style": "line"},
                {"swatch": "#dc2626", "label": "Outbreak site", "style": "dot"}],
        sources=[{"title": "HIV/AIDS - Wikipedia", "url": "https://en.wikipedia.org/wiki/HIV/AIDS", "kind": "web"},
                 {"title": "History of HIV/AIDS - Wikipedia", "url": "https://en.wikipedia.org/wiki/History_of_HIV/AIDS", "kind": "web"},
                 {"title": "Epidemiology of HIV/AIDS - Wikipedia", "url": "https://en.wikipedia.org/wiki/Epidemiology_of_HIV/AIDS", "kind": "web"},
                 {"title": "Arvid Noe - Wikipedia", "url": "https://en.wikipedia.org/wiki/Arvid_Noe", "kind": "web"},
                 {"title": "Robert Rayford - Wikipedia", "url": "https://en.wikipedia.org/wiki/Robert_Rayford", "kind": "web"},
                 {"title": "NAMES Project AIDS Memorial Quilt - Wikipedia", "url": "https://en.wikipedia.org/wiki/NAMES_Project_AIDS_Memorial_Quilt", "kind": "web"}],
        sides=[{"id": "p", "name": "HIV/AIDS", "color": "#b91c1c"}],
        units=[],
        features=features,
    )
