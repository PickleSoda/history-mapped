"""Kindertransport, 1938-1940 — map story builder (schema 3, migration).
Sources: the Wikipedia articles on the Kindertransport and Nicholas Winton, read through `brief` and `research`.
Anchors: city points from OSM/Wikidata (places tool). Reconstructed: the rail corridors between the departure
cities and the Dutch coast (the sources name the stages, not every station) and the gathering area."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain

BERLIN = (13.395, 52.517)
HAMBURG = (10.001, 53.550)
VIENNA = (16.3725, 48.2084)
PRAGUE = (14.4214, 50.0875)
DANZIG = (18.654, 54.348)
HOOK = (4.131, 51.977)
ROTTERDAM = (4.48, 51.92)
IJMUIDEN = (4.612, 52.457)
HARWICH = (1.290, 51.945)
DOVERCOURT = (1.278, 51.934)
LONDON = (-0.0828, 51.518)
ISLE_OF_MAN = (-4.48, 54.15)
LIVERPOOL = (-2.99168, 53.40720)
BENTHEIM = (7.116, 52.307)
EMMERICH = (6.243, 51.832)

BERLIN_RAIL = [BERLIN, (9.74, 52.37), BENTHEIM, (5.12, 52.09), ROTTERDAM, HOOK]
VIENNA_RAIL = [VIENNA, (13.46, 48.57), (11.08, 49.45), (8.68, 50.11), (6.96, 50.94), EMMERICH, ROTTERDAM, HOOK]
PRAGUE_RAIL = [PRAGUE, (11.08, 49.45), (8.68, 50.11), (6.96, 50.94), EMMERICH, ROTTERDAM, HOOK]
FERRY = [HOOK, (3.0, 52.0), HARWICH]
TO_LONDON = [HARWICH, (0.9, 51.85), (0.0, 51.6), LONDON]
AMS_IJM = [(4.9, 52.37), IJMUIDEN]
BODEGRAVEN = [IJMUIDEN, (3.5, 52.3), (2.5, 51.6), (1.55, 51.05), (0.5, 50.6), (-1.5, 50.3), (-3.5, 50.0),
              (-5.5, 49.8), (-6.0, 49.95), (-6.0, 51.0), (-5.6, 52.0), (-5.0, 53.0), (-4.8, 53.5), (-3.8, 53.5),
              (-3.2, 53.48), (-3.03, 53.45), LIVERPOOL]

UK = ("United Kingdom", "Q145")
DE = ("Nazi Germany", "Q7318")
NL = ("Netherlands", "Q55")
CZ = ("Second Czechoslovak Republic", "Q2010024")
CZP = ("Protectorate of Bohemia and Moravia", "Q152750")
DZ = ("Free City of Danzig", "Q216173")
PAL = ("Mandatory Palestine", "Q193714")


def build() -> dict:
    st = Story()

    st.step("pogrom", "After the Night of Broken Glass", "November 1938", """
        On 9 and 10 November 1938 the Kristallnacht pogrom destroyed synagogues and damaged or destroyed Jewish businesses across
        Germany, annexed Austria and the Sudetenland, and 30,000 Jewish men were arrested and held in concentration camps. Wilfrid Israel,
        speaking for the German Jewish community bodies, urged a rescue plan on the British Foreign Office and helped British
        Quakers visit Jewish communities across Germany to show that parents were prepared to part with their children. What
        was about to be proposed was narrow: the children would come alone and the parents would stay behind. This story
        follows that rescue from its starting cities to the British coast.""",
            date=when(1938, 11), camera={"center": [10.0, 51.0], "zoom": 4.2},
            entities=[ent(*DE, role="state where the pogrom took place", show=True),
                      ent("Kristallnacht", "Q36756", role="trigger"),
                      ent("Anschluss", "Q154681", role="annexed Austria")])
    st.state("source", active=True, state="disrupted", area=hull(BERLIN, HAMBURG, VIENNA, PRAGUE, km=70))
    st.state("berlin", active=True)
    st.state("vienna", active=True)
    st.put("berlin-party", start=list(BERLIN), at=list(BERLIN))
    st.hide("berlin-party")
    st.put("vienna-party", start=list(VIENNA), at=list(VIENNA))
    st.hide("vienna-party")
    st.put("prague-party", start=list(PRAGUE), at=list(PRAGUE))
    st.hide("prague-party")
    st.put("ss-bodegraven", start=list(IJMUIDEN), at=list(IJMUIDEN))
    st.hide("ss-bodegraven")

    st.step("appeal", "The appeal to Chamberlain", "November 1938", """
        On 15 November a delegation of British, Jewish and Quaker leaders asked Prime Minister Neville Chamberlain to admit
        unaccompanied Jewish children. The Cabinet debated it the next day, and on 21 November the Home Secretary, Samuel Hoare,
        told the Commons that no obstacle would be put in the way of children. There was no public cap. The state would waive
        the usual visa rules, but the refugee agencies had to guarantee 50 pounds per child and find every home themselves.""",
            date=when(1938, 11, end=(1938, 11)), camera={"center": [2.0, 52.0], "zoom": 4.6},
            entities=[ent(*UK, role="waived the visa rules", show=True),
                      ent("Neville Chamberlain", "Q10664", role="Prime Minister"),
                      ent("Samuel Hoare", "Q333429", role="Home Secretary"),
                      ent("Quakers", "Q170208", role="part of the delegation"),
                      ent(*PAL, role="the Colonial Office refused to admit 10,000 children here")])
    st.state("london", active=True)

    st.step("homes", "Finding homes", "Late November 1938", """
        The agencies formed the Movement for the Care of Children from Germany, later the Refugee Children's Movement. On 25
        November the former Home Secretary Viscount Samuel appealed for foster homes on the BBC Home Service, and soon there were
        500 offers. In Germany organisers drew up priority lists of those most in peril: teenagers in concentration camps or in
        danger of arrest, Polish children threatened with deportation, children in Jewish orphanages, children with a parent in a
        concentration camp, and children whose parents were too poor to keep them. Each child could take only a small sealed
        suitcase, no valuables and ten marks or less.""",
            date=when(1938, 11, end=(1938, 12)), camera={"center": [8.0, 51.5], "zoom": 4.4},
            entities=[ent("Herbert Samuel", "Q335218", role="made the radio appeal"),
                      ent(*UK, role="host country", show=True)])

    st.step("berlin", "The first train from Berlin", "1 December 1938", """
        The first transport left Berlin on 1 December 1938 and reached Harwich on 2 December with 196 children, most from a
        Berlin Jewish orphanage burned by the Nazis on the night of 9 November, the rest from Hamburg. The Nazis had ruled that the
        evacuations must not block German ports, so most parties went by rail across Germany to the Netherlands, then by ferry from
        the Hook of Holland. The first party crossed on the steamer Prague and landed at Parkeston Quay.""",
            date=when(1938, 12), camera={"center": [6.0, 52.2], "zoom": 5.0},
            entities=[ent(*DE, role="the children's homeland", show=True),
                      ent(*NL, role="transit country", show=True),
                      ent("Rotterdam", "Q34370", role="city near the Hook of Holland"),
                      ent("Harwich", "Q990616", role="British landing port")])
    st.state("rail-berlin", active=True, line=chain(BERLIN_RAIL))
    st.state("hook", active=True)
    st.state("harwich", active=True)
    st.state("ferry", active=True, line=sea_chain(FERRY))
    st.put("berlin-party", start=list(BERLIN), at=list(HOOK), move="migrate", via=BERLIN_RAIL[1:-1])
    conj(st)

    st.step("harwich", "Harwich and the holiday camps", "December 1938", """
        The ferry from the Hook of Holland reached Harwich, and from the port a train took some children to Liverpool Street
        station in London, where volunteer foster parents waited. Children with no prearranged home went to holiday camps used as
        reception centres, notably Dovercourt beside Harwich, and Pakefield. It was a winter landing in camps built for summer
        holidays.""",
            date=when(1938, 12, end=(1938, 12)), camera={"center": [1.0, 51.8], "zoom": 6.5},
            entities=[ent("Harwich", "Q990616", role="port of arrival"),
                      ent(*UK, role="host country", show=True)])
    st.state("rail-london", active=True, line=chain(TO_LONDON))
    st.state("dovercourt", active=True)
    st.put("berlin-party", at=list(HARWICH), move="migrate", via=[(3.0, 52.0)], start=list(HOOK))
    conj(st)

    st.step("vienna", "The first train from Vienna", "10 December 1938", """
        The first train from Vienna left on 10 December with 600 children. It came out of the work of the Dutch organiser
        Geertruida Wijsmuller-Meijer, who went to Vienna to negotiate directly with Adolf Eichmann. Turned away at first, she
        persisted, and, as she later wrote, Eichmann suddenly "gave" her 600 children, intending to overload her and make a transport
        at such short notice impossible. She managed it: 500 went on to Harwich and the holiday camp at Dovercourt, and 100 found
        refuge in the Netherlands.""",
            date=when(1938, 12, end=(1938, 12)), camera={"center": [8.0, 50.5], "zoom": 4.4},
            entities=[ent("Gertruida Wijsmuller-Meier", "Q129771", role="Dutch organiser"),
                      ent("Adolf Eichmann", "Q28085", role="official she negotiated with"),
                      ent(*DE, role="annexed Austria", show=True),
                      ent(*NL, role="refuge for 100 children", show=True)])
    st.state("rail-vienna", active=True, line=chain(VIENNA_RAIL))
    st.hide("berlin-party")
    st.put("vienna-party", start=list(VIENNA), at=list(HOOK), move="migrate", via=VIENNA_RAIL[1:-1])
    conj(st)

    st.step("winton", "Winton in Prague", "December 1938 to January 1939", """
        Before Christmas 1938 the 29-year-old stockbroker Nicholas Winton, of German-Jewish origin, went to Prague to help a friend and
        spent three weeks compiling a list of children, mostly Jewish refugees from Nazi Germany, under the British Committee for
        Refugees from Czechoslovakia. The Munich Agreement had given Hitler the Sudetenland and many Jews had fled it. Winton went
        home to meet the legal requirements and find sponsors, while Trevor Chadwick stayed to run the programme in Prague.""",
            date=when(1938, 12, end=(1939, 1)), camera={"center": [10.0, 50.5], "zoom": 4.3},
            entities=[ent("Nicholas Winton", "Q460431", role="compiled the list in Prague"),
                      ent(*CZ, role="where the children had taken refuge", show=True),
                      ent("Sudetenland", "Q194242", role="ceded under the Munich Agreement"),
                      ent("Prague", "Q1085", role="centre of the Czech effort")])
    st.state("prague", active=True)
    st.hide("vienna-party")

    st.step("orthodox", "Orthodox children and Rabbi Schonfeld", "1938–1939", """
        Rabbi Solomon Schonfeld, working through the Chief Rabbi's Religious Emergency Council, brought 300 Orthodox children to
        Britain. At first he housed many in his own London home, and in the Blitz he found them places in the countryside, often
        with non-Jewish families. To keep the dietary laws he told the children to say they were fish-eating vegetarians.""",
            date=when(1938, 12, end=(1939, 8)), camera={"center": [2.0, 52.0], "zoom": 5.4},
            entities=[ent(*UK, role="host country", show=True)])

    st.step("prague-trains", "The Czech Kindertransport", "1939", """
        Through 1939 a total of 669 children left Czechoslovakia for Britain, through the work of Chadwick, Doreen Warriner,
        Beatrice Wellington, the Americans Waitstill and Martha Sharp, Quaker volunteers such as Tessa Rowntree, and others on the
        spot, while Winton worked in Britain. The children travelled while their parents stayed in Czechoslovakia. It was seen as a temporary measure, but the war was coming.""",
            date=when(1939, 3, end=(1939, 8)), camera={"center": [6.0, 51.5], "zoom": 4.4},
            entities=[ent(*CZP, role="departure country, occupied from March 1939", show=True),
                      ent("Nicholas Winton", "Q460431", role="organised the British side")])
    st.state("rail-prague", active=True, line=chain(PRAGUE_RAIL))
    st.put("prague-party", start=list(PRAGUE), at=list(HOOK), move="migrate", via=PRAGUE_RAIL[1:-1])
    conj(st)

    st.step("last-train", "The last Prague group", "September 1939", """
        The last group of children left Germany on 1 September 1939, the day Germany invaded Poland; two days later Britain and
        France declared war on Germany. The last group from Prague never reached Britain: accounts differ on whether it left on
        3 September and was sent back, or could not leave at all. The outbreak of war closed the borders to Britain and ended the
        transports. Danzig, Germany, Austria and Czechoslovakia had all been sources, and by then about 10,000 children had
        reached Britain; one last sailing from the Netherlands was still to come.""",
            date=when(1939, 9), camera={"center": [10.0, 51.5], "zoom": 4.0},
            entities=[ent("World War II", "Q362", role="ended the programme"),
                      ent(*DZ, role="source of some children, incorporated into Germany 1 September 1939", show=True),
                      ent(*CZP, role="source of the final group", show=True)])
    st.state("danzig", active=True)
    st.hide("prague-party")

    st.step("bodegraven", "The last ship from IJmuiden", "14 to 19 May 1940", """
        Germany invaded the Netherlands on 10 May 1940. On 14 May the passenger-freighter SS Bodegraven left IJmuiden with 74 children,
        66 of them collected by Wijsmuller-Meijer from the orphanage on the Kalverstraat in Amsterdam. She could have sailed with them
        but stayed. The Dutch surrender was announced on the radio that evening, and this was the last ship to leave the country
        freely. Because the children were German nationals they were at first not allowed to land in England, and the ship finally
        moored at Liverpool on 19 May. The parents had not been told in advance, and according to unnamed accounts some were at first
        very upset.""",
            date=when(1940, 5), camera={"center": [0.5, 52.0], "zoom": 5.0},
            entities=[ent("German invasion of the Netherlands", "Q2649081", role="the invasion"),
                      ent(*NL, role="country overrun", show=True),
                      ent("Gertruida Wijsmuller-Meier", "Q129771", role="organiser who stayed behind"),
                      ent("Liverpool", "Q24826", role="where the ship finally moored")])
    st.state("ijmuiden", active=True)
    st.state("ferry", active=False)
    st.state("liverpool", active=True)
    st.put("ss-bodegraven", start=list(IJMUIDEN), at=list(LIVERPOOL), move="sail", via=BODEGRAVEN[1:-1])
    conj(st)

    st.step("internment", "Internment and service", "June to July 1940", """
        In June 1940 Churchill ordered the internment of male refugees from enemy countries aged 16 to 70, and about 1,000 earlier
        Kinder, now young men, were interned, many on the Isle of Man. Some 400 were sent overseas to Canada and Australia. Many of
        the refugees and internees aboard the liner Arandora Star, sunk by the German submarine U-47 on 2 July 1940 with the loss
        of 805 lives, were former Kinder. Those who reached 18 could do war work or join the Pioneer Corps, and about 1,000 went on
        to serve in the British forces.""",
            date=when(1940, 6, end=(1940, 7)), camera={"center": [-2.0, 53.0], "zoom": 5.0},
            entities=[ent(*UK, role="interning state", show=True),
                      ent("Battle of France", "Q151340", role="context")])
    st.state("iom", active=True)

    features = [
        city("berlin", BERLIN, "Berlin", name="Berlin"),
        city("vienna", VIENNA, "Vienna", name="Vienna"),
        city("prague", PRAGUE, "Prague", name="Prague", qid="Q1085"),
        city("danzig", DANZIG, "Danzig", name="Gdańsk"),
        city("hook", HOOK, "Hook of Holland", name="Hook of Holland", kind="port"),
        city("harwich", HARWICH, "Harwich", name="Harwich", qid="Q990616", kind="port"),
        city("dovercourt", DOVERCOURT, "Dovercourt camp", name="Dovercourt"),
        city("ijmuiden", IJMUIDEN, "IJmuiden", name="IJmuiden", kind="port"),
        city("london", LONDON, "London Liverpool Street", name="London"),
        city("iom", ISLE_OF_MAN, "Isle of Man", name="Isle of Man"),
        city("liverpool", LIVERPOOL, "Liverpool", name="Liverpool", qid="Q24826", kind="port"),
        march("rail-berlin", "Berlin to the Hook, December 1938", chain(BERLIN_RAIL), route_kind="migration"),
        march("rail-vienna", "Vienna to the Hook", chain(VIENNA_RAIL), route_kind="migration"),
        march("rail-prague", "Prague to the Hook, 1939", chain(PRAGUE_RAIL), route_kind="migration"),
        march("ferry", "Hook of Holland to Harwich", sea_chain(FERRY), route_kind="voyage"),
        march("rail-london", "Harwich to London", chain(TO_LONDON), route_kind="migration"),
        region("source", "affected", "Where the children were gathered", hull(BERLIN, HAMBURG, VIENNA, PRAGUE, km=70), side="kids"),
    ]
    return st.doc(
        schema=3, slug="kindertransport", kind="migration",
        entity={"name": "Kindertransport", "wikidata": "Q683056"},
        title="Kindertransport, 1938-1940", date_label="1938–1940", year=1938,
        period={"start": {"year": 1938, "month": 11}, "end": {"year": 1940, "month": 7}},
        camera={"center": [6.0, 51.5], "zoom": 4.2},
        intro="""After the Kristallnacht pogrom of November 1938 Britain agreed to admit unaccompanied Jewish children, and over the next nine months nearly
        10,000 children from Germany, Austria, Czechoslovakia and the Free City of Danzig came to Britain, most of them by rail across
        Germany to the Netherlands and by ferry, generally to Harwich. The British government waived visa rules but left funding, homes
        and organisation to voluntary agencies, which had to guarantee 50 pounds for every child. Most parents stayed behind, and for many the children were the only
        survivors of their families. This story follows the main stages, from the first Berlin train to the last ship from IJmuiden.""",
        outcome="""About 10,000 children reached Britain before the war ended the scheme in September 1939, with one final Dutch sailing in May 1940; many never saw their parents again.""",
        uncertainty="""The rail corridors from Berlin, Vienna and Prague to the Hook of Holland, the ferry track, the Bodegraven's track to Liverpool and the gathering area are reconstructed. Only the stages, the ports and the border crossings are recorded: trains from the north-east passed Bentheim and trains from the south-east came via Emmerich; the stations between are not. Rabbi Schonfeld's Orthodox transports are not dated more closely than the programme itself. Accounts of the last group from Prague differ: in one it left Prague on 3 September 1939 and was sent back; in another the intended last transport was due to leave on 3 September but did not set off because the war had begun; in a third the last group was scheduled to leave on 1 September, the day Germany invaded Poland, and was unable to depart, and of the 250 children due on that train only two survived the war. The total is given as nearly 10,000 or about 10,000 children, and depends on what is counted as a Kindertransport.""",
        legend=[{"swatch": "#b45309", "label": "Rail route (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Sea crossing", "style": "line"},
                {"swatch": "#7c3aed", "label": "Gathering area", "style": "fill"}],
        sources=[{"title": "Kindertransport — Wikipedia", "url": "https://en.wikipedia.org/wiki/Kindertransport", "kind": "web"},
                 {"title": "Nicholas Winton — Wikipedia", "url": "https://en.wikipedia.org/wiki/Nicholas_Winton", "kind": "web"},
                 {"title": "Geertruida Wijsmuller-Meijer — Wikipedia", "url": "https://en.wikipedia.org/wiki/Geertruida_Wijsmuller-Meijer", "kind": "web"},
                 {"title": "Kristallnacht — Wikipedia", "url": "https://en.wikipedia.org/wiki/Kristallnacht", "kind": "web"}],
        sides=[{"id": "kids", "name": "Rescue effort", "color": "#b45309", "polity": {"name": UK[0], "wikidata": UK[1]}}],
        units=[{"id": "berlin-party", "side": "kids", "kind": "group", "label": "First Berlin party"},
               {"id": "vienna-party", "side": "kids", "kind": "group", "label": "Vienna party"},
               {"id": "prague-party", "side": "kids", "kind": "group", "label": "Prague parties"},
               {"id": "ss-bodegraven", "side": "kids", "kind": "merchant_ship", "label": "SS Bodegraven"}],
        features=features,
    )
