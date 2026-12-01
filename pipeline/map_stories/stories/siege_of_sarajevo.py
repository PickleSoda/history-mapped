"""Siege of Sarajevo, 5 April 1992 - 29 February 1996 - map story builder.

Anchors: city centre = Sarajevo boundary point (18.4126, 43.8571); airport, Ilidza, Grbavica, Vraca, Dobrinja,
Butmir, Lukavica, Zuc, Trebevic, Debelo Brdo, Markale, Dobrovoljacka, Holiday Inn, Vijecnica from `places`
(OSM/Wikidata points); Miljacka line from OSM. Orientation: the besiegers hold the ring of hills and the
western suburbs and face inward toward the valley; the defenders hold the valley floor, centre and east, and
face outward. Ring positions are the mainstream reconstruction (conjectural); the east side and the JNA
garrison point in the city are not placed by the sources.

SUPPORT:
background: Siege of Sarajevo > lead; Siege of Sarajevo > Background
mobilisation: Siege of Sarajevo > Start of the war
blockade: Siege of Sarajevo > Early fighting for control of the city; Siege of Sarajevo > Start of the war
convoy: Siege of Sarajevo > Early fighting for control of the city
airport: Siege of Sarajevo > Early fighting for control of the city; Siege of Sarajevo > Humanitarian airlift
summer: Siege of Sarajevo > Early fighting for control of the city; Siege of Sarajevo > lead
airlift: Siege of Sarajevo > Humanitarian airlift; Siege of Sarajevo > lead
turajlic: Siege of Sarajevo > 1993
markale1: Siege of Sarajevo > Markale massacres; Siege of Sarajevo > NATO's intervention
offensive: Siege of Sarajevo > 1995
markale2: Siege of Sarajevo > 1995; Siege of Sarajevo > lead
lifting: Siege of Sarajevo > Lifting of the siege; Siege of Sarajevo > lead
"""
from pipeline.map_stories.geo import bearing
from pipeline.map_stories.layout import Story, ent, when

CITY = (18.4126, 43.8571)
AIRPORT = (18.3332, 43.8254)
ILIDZA = (18.3077, 43.8306)
GRBAVICA = (18.3876, 43.8466)
VRACA = (18.3949, 43.8453)
DOBRINJA = (18.3464, 43.8291)
BUTMIR = (18.3257, 43.8191)
LUKAVICA = (18.3682, 43.8219)
ZUC = (18.3536, 43.8808)
TREBEVIC = (18.4609, 43.8184)
DEBELO = (18.4110, 43.8469)
MARKALE = (18.4233, 43.8590)
DOBROV = (18.4214, 43.8560)
HOLIDAY = (18.4040, 43.8564)
VIJECNICA = (18.4334, 43.8592)
SNIPER = (18.4130, 43.8560)
NORTH = (18.362, 43.899)  # conjectural northern Serb positions after the ARBiH took Zuc on 8 June 1992

MILJACKA = [[18.34105, 43.84717], [18.34324, 43.84935], [18.34618, 43.84681], [18.35607, 43.84932],
            [18.36024, 43.8454], [18.36446, 43.84847], [18.37645, 43.84897], [18.37963, 43.85122],
            [18.40787, 43.85354], [18.43691, 43.86031], [18.43881, 43.85826]]


def ring(c, rx_lon, ry_lat, n=12):
    import math
    return [[c[0] + rx_lon * math.cos(2 * math.pi * i / n), c[1] + ry_lat * math.sin(2 * math.pi * i / n)]
            for i in range(n)]


def face(a, b=CITY):
    return round(bearing(a, b))


def build() -> dict:
    st = Story()
    _put = st.put

    def put(uid, placement=None, move=None, via=(), mlabel=None, start=None, **pl):
        if isinstance(pl.get("at"), tuple):
            pl["at"] = list(pl["at"])
        return _put(uid, placement, move=move, via=via, mlabel=mlabel, start=start, **pl)

    st.put = put

    def blk(uid, at, w, d, **kw):
        st.put(uid, at=at, facing=kw.pop("facing", face(at)), width=w, depth=d, shape="block", **kw)

    # 1 background
    st.step("background", "Sarajevo in the hills", "Early 1992",
            """Sarajevo lies in a long valley along the Miljacka, ringed by hills and mountains. In the months before the war
            the Yugoslav People's Army (JNA) mobilised in those hills, moving in the artillery and other equipment that
            would matter in the siege. The government of Bosnia and Herzegovina had made a declaration on 15 October 1991,
            called both one of sovereignty and one of independence, and a referendum on 29 February and 1 March 1992 produced a 99.7 percent vote for independence on a 63.4 percent
            turnout, boycotted by the great majority of Serbs.""", date=when(1992, 2, end=(1992, 4)), light="day")
    blk("b-west", (18.322, 43.834), 1800, 500, facing=90, state="ready")
    blk("b-grbavica", (18.392, 43.8445), 1200, 400)
    blk("b-trebevic", (18.452, 43.826), 1600, 500, conjectural=True)
    blk("b-north", (18.355, 43.874), 1600, 500, conjectural=True)
    blk("b-east", (18.468, 43.864), 1400, 400, conjectural=True)
    blk("b-jna", (18.388, 43.8605), 400, 200, conjectural=True, facing=0)
    blk("a-city", (18.428, 43.8575), 3000, 650, facing=0, state="ready")
    blk("a-dobrinja", DOBRINJA, 700, 300, facing=270)
    st.note(CITY, "Sarajevo, capital of Bosnia and Herzegovina", "label")

    # 2 mobilisation
    st.step("mobilisation", "Mobilisation and the first shots", "4-6 April 1992",
            """On 4 April Alija Izetbegovic ordered reservists and police in Sarajevo to mobilise, and the Serb Democratic Party
            called on the city's Serbs to leave, the "definite rupture between the Bosnian government and Serbs". The
            next day Serb policemen attacked police stations and the interior ministry training school at Vraca, and a JNA
            unit seized the airport. After the presidency declared a state of emergency, Serb paramilitaries again put up
            barricades in the city; a peace march of 50,000 to 100,000 people of all communities rallied in protest, and
            when the crowd approached a barricade Serb forces killed a demonstrator. International recognition came on
            6 April, the day most commonly taken as the start of the war, and Serb forces began shelling the city.""",
            date=when(1992, 4, 4, end=(1992, 4, 6)))
    st.put("b-airport", at=AIRPORT, facing=45, width=500, depth=300, shape="block", state="ready", conjectural=True)
    st.put("b-grbavica", state="engaged")
    st.put("a-city", state="engaged")
    st.note(VRACA, "Interior ministry school attacked", "clash")
    st.note(HOLIDAY, "Peace march of 50,000-100,000", "event")

    # 3 blockade
    st.step("blockade", "The ring closes", "May 1992",
            """On 2 May Bosnian Serb forces established a total blockade, closing the main roads and cutting food, medicine,
            water, electricity and heating. The same day Bosniak forces fired on a column of JNA medical vehicles, an attack
            that caused the JNA to retreat to Serb-held positions in Lukavica, and the Green Berets and local gang members
            fought back a disorganised Serb attack meant to cut the city in two. The besiegers were
            far outnumbered by the ARBiH defenders but held the heavier weapons, and settled into at least 200
            reinforced positions and bunkers in the hills, from which they bombarded the city.""",
            date=when(1992, 5, 2, end=(1992, 5, 31)))
    st.put("b-jna", at=LUKAVICA, facing=90, width=500, depth=250, move="retreat", state="ready", conjectural=False)
    for u in ("b-west", "b-trebevic", "b-north", "b-east"):
        st.put(u, state="engaged")
    st.put("a-city", state="engaged")
    st.note(LUKAVICA, "JNA retreats to Lukavica", "event")

    # 4 convoy
    st.step("convoy", "Izetbegovic detained; the Dobrovoljacka convoy", "3 May - 6 June 1992",
            """Izetbegovic was detained at Sarajevo Airport, on 3 May by JNA officers in one account and on 2 May by
            Yugoslav police in another, and was used to gain safe passage for JNA troops leaving the city centre. On 3 May
            ARBiH members attacked the convoy of withdrawing JNA soldiers on Dobrovoljacka Street, breaking that
            agreement; the attack is thought to have been retaliation for Izetbegovic's arrest. General Milutin Kukanjac,
            the JNA commander in Sarajevo, confirmed four officers, one soldier and one civilian killed on Dobrovoljacka
            Street alone. On 30 May Bosnian forces attacked the JNA barracks in the city, followed by heavy shelling, and on 5 and
            6 June the last JNA personnel left during street fighting and shelling.""",
            date=when(1992, 5, 3, end=(1992, 6, 6)))
    st.hide("b-jna")
    st.put("a-city", state="engaged")
    st.note(DOBROV, "3 May: convoy attacked, Dobrovoljacka St", "clash")
    st.note(AIRPORT, "2 or 3 May: Izetbegovic detained at airport", "capture")

    # 5 airport
    st.step("airport", "The airport passes to the United Nations", "June 1992",
            """A cease-fire on 20 June, meant to allow the UN to take over Sarajevo Airport for humanitarian flights, was broken as
            both sides fought for the ground between the city and the airport. Boutros-Ghali issued an ultimatum on 26
            June, demanding that the Serbs stop attacks, let the UN take the airport and place heavy weapons under UN
            supervision. François Mitterrand visited on 28 and 29 June, and on 29 June the Serbs handed the airport to
            UNPROFOR.""", date=when(1992, 6, 20, end=(1992, 6, 29)))
    st.hide("b-airport")
    st.put("b-north", at=NORTH, facing=face(NORTH), move="retreat", conjectural=True)
    st.put("c-unprofor", at=AIRPORT, facing=0, width=500, depth=300, shape="block", state="ready")
    st.put("a-dobrinja", state="engaged")
    st.note(AIRPORT, "29 Jun: airport handed to UNPROFOR", "event")

    # 6 summer shelling
    st.step("shelling", "Shelling, sniping and the city under fire", "Summer 1992 onward",
            """From the hills the besiegers fired on the city with artillery, tanks, mortars and small arms, including
            sniper fire; an estimated 500,000 shells were fired at the city over the whole siege. Civilian casualties of the 27 May shelling led to UN sanctions on 30 May,
            and on 25 and 26 August, under Colonel Tomislav Sipcic, Serb gunners burned down the City Hall. On 30 August a shell
            hit a crowded market on the city's western edge, killing 15 and wounding 100. Residents faced utility cuts
            lasting up to six months in places. Particularly dangerous streets, most notably Ulica Zmaja od Bosne, the main
            street toward the airport, became known as "sniper alleys".""",
            date=when(1992, 6, 29, end=(1993, 12)))
    for u in ("b-west", "b-grbavica", "b-trebevic", "b-north", "b-east"):
        st.put(u, state="engaged")
    st.fire("b-trebevic", VIJECNICA, "shelling")
    st.fire("b-north", CITY, "shelling")
    st.fire("b-grbavica", SNIPER, "sniping")
    st.note(VIJECNICA, "25-26 Aug 1992: City Hall burned", "event")
    st.note(SNIPER, "Sniper Alley", "label")

    # 7 airlift and tunnel
    st.step("airlift", "The airlift and the tunnel", "1992 - 1995",
            """With the airport under UNPROFOR control, relief flights supplied the city from mid-1992 to early 1995: more than
            13,000 flights, the largest airlift to a capital since Berlin. The airstrip was the only way in or out, and
            several hundred people died running across it. Defenders then dug the Sarajevo Tunnel beneath the runway between
            Dobrinja and Butmir, which became the city's only land link with the outside world. The Italian transport that
            was shot down on 3 September 1992 crashed about 35 kilometres west of the city, killing its four crew.""",
            date=when(1992, 7, end=(1995, 1)))
    st.put("c-unprofor", state="engaged")
    st.note(BUTMIR, "Tunnel end at Butmir", "label")

    # 8 Turajlic and safe area
    st.step("turajlic", "The assassination of Hakija Turajlic; a Safe Area", "8 January and 6 May 1993",
            """On 8 January 1993 Deputy Prime Minister Hakija Turajlic, riding back from the airport in a UN armoured vehicle
            manned by three French soldiers, was stopped by two tanks and 40 to 50 Bosnian Serb soldiers. They demanded he be
            handed over, and when the rear door was opened a Bosnian Serb soldier shot him dead. Goran Vasic, charged
            with the killing, was acquitted in 2002. On 6 May UN Security Council Resolution 824 declared Sarajevo a UN Safe
            Area, placing it under the protection of UNPROFOR.""", date=when(1993, 1, 8, end=(1993, 5, 6)))
    st.note(AIRPORT, "8 Jan: Turajlic killed on the road back from the airport", "death")

    # 9 Markale 1
    st.step("markale1", "First Markale massacre and the exclusion zone", "5 February 1994 onward",
            """At 12:10-12:15 on 5 February 1994 a 120 mm mortar shell landed in the crowded Markale market, killing 68 and wounding
            144. The ICTY deemed the Army of Republika Srpska the likely perpetrator, and in convicting General Stanislav
            Galic in December 2003 concluded that the Serb forces around Sarajevo committed the massacre. On 9 February NATO authorised air strikes
            and set an ultimatum for heavy weapons to be removed from around the city by midnight of 20-21 February. A
            heavy-weapons exclusion zone was created and 12 February was the first casualty-free day in 22 months. In
            August and September 1994 NATO aircraft struck Serb targets after weapons seizures and an attack on a French
            armoured vehicle.""", date=when(1994, 2, 5, end=(1994, 9, 22)))
    st.put("b-trebevic", state="ready")
    st.put("c-nato", at=(18.29, 43.79), facing=0, width=300, depth=150, shape="block", state="ready", conjectural=True)
    st.put("c-nato", at=(18.31, 43.822), move="attack", state="engaged", facing=0, conjectural=True)
    st.note(MARKALE, "5 Feb 1994: Markale, 68 killed", "death")
    st.note(ILIDZA, "5 Aug: weapons seized at Ilidza site", "event")

    # 10 offensive
    st.step("offensive", "The June 1995 offensive", "15-22 June 1995",
            """From 15 to 22 June 1995 the ARBiH launched an offensive into the Sarajevo region to recover lost ground. In the
            north the 16th Division recaptured the Cemerska hills, which the Serbs then retook; in the centre the 12th Division
            attacked the Serb position at Debelo Brdo; in the south the 14th Division pushed the Serbs back to Route Viper
            and took the most ground of the offensive. The encirclement was not broken.""",
            date=when(1995, 6, 15, end=(1995, 6, 22)))
    st.put("a-city", state="engaged")
    st.put("a-south", at=(18.405, 43.8505), facing=170, width=500, depth=250, shape="block", state="engaged", conjectural=True)
    st.put("a-south", at=DEBELO, facing=160, width=500, depth=250, move="attack", conjectural=True)
    st.put("b-grbavica", state="engaged")
    st.note(DEBELO, "12th Division attacks Debelo Brdo", "clash")
    st.hide("c-nato")

    # 11 Markale 2
    st.step("markale2", "Second Markale massacre and Operation Deliberate Force", "28 August 1995",
            """At about 11:00 on 28 August 1995 five shells were fired onto the Markale market, killing 43 and wounding 73.
            In 2007 the ICTY found General Dragomir Milosevic, who had replaced Stanislav Galic as commander of the VRS's
            Sarajevo-Romanija Corps, guilty of the shelling and sniper terror campaign against the city from August 1994
            to late 1995, including this massacre. Hours before the attack the Bosnian Serb authorities had tentatively said they would accept Richard
            Holbrooke's peace plan. On 30 August NATO announced the start of Operation Deliberate Force, a sustained air campaign against Bosnian
            Serb military positions, including those near Sarajevo; as many as 400 NATO aircraft took part in the
            air campaign.""", date=when(1995, 8, 28, end=(1995, 9)))
    st.hide("a-south")
    st.put("c-nato", at=(18.50, 43.78), facing=300, state="ready", frame=False, conjectural=True)
    st.put("c-nato", at=(18.455, 43.822), move="attack", state="engaged", facing=300, conjectural=True)
    st.put("b-trebevic", state="engaged")
    st.note(MARKALE, "28 Aug 1995: 43 killed", "death")

    # 12 end
    st.step("lifting", "Ceasefire, Dayton and the end of the siege", "October 1995 - 29 February 1996",
            """Joint Bosnian and Croatian forces advanced in Operations Mistral 2, Sana and Southern Move in September and October
            1995, and the Serbs were slowly driven back, allowing the city's heating, electricity and water to be restored.
            A ceasefire came in October and the Dayton Agreement on 14 December. One of the last hostile acts was on 9 January
            1996, when a grenade fired from Grbavica hit a tram. The Bosnian government declared the siege over on 29 February
            1996, as Bosnian Serb forces left positions around the city.""",
            date=when(1995, 10, end=(1996, 2, 29)))
    for u in ("b-west", "b-trebevic", "b-north", "b-east", "b-grbavica"):
        st.put(u, state="ready")
    st.put("b-trebevic", at=(18.478, 43.82), move="retreat", conjectural=True, facing=90)
    st.put("b-east", at=(18.495, 43.865), move="retreat", conjectural=True, facing=90)
    st.put("b-grbavica", state="wavering")
    st.hide("c-nato")
    st.put("a-city", state="ready")
    st.note(GRBAVICA, "9 Jan 1996: grenade fired at a tram", "event")

    terrain = [
        {"id": "miljacka", "kind": "river", "label": "Miljacka", "line": MILJACKA},
        {"id": "trebevic", "kind": "hill", "label": "Trebevic", "area": ring(TREBEVIC, 0.03, 0.012)},
        {"id": "zuc", "kind": "hill", "label": "Zuc", "area": ring(ZUC, 0.014, 0.008)},
        {"id": "debelo", "kind": "hill", "label": "Debelo Brdo", "area": ring(DEBELO, 0.006, 0.004)},
        {"id": "ilidza", "kind": "town", "label": "Ilidza", "at": list(ILIDZA)},
        {"id": "airport", "kind": "site", "label": "Airport", "at": list(AIRPORT)},
        {"id": "grbavica", "kind": "town", "label": "Grbavica", "at": list(GRBAVICA)},
        {"id": "vraca", "kind": "site", "label": "Vraca", "at": list(VRACA)},
        {"id": "dobrinja", "kind": "town", "label": "Dobrinja", "at": list(DOBRINJA)},
        {"id": "markale", "kind": "market", "label": "Markale market", "at": list(MARKALE)},
        {"id": "tunnel", "kind": "route", "label": "Sarajevo Tunnel", "route_kind": "road", "line": [list(DOBRINJA), list(BUTMIR)],
         "conjectural": True},
    ]
    return st.doc(slug="siege-of-sarajevo", kind="siege", schema=3,
        entity={"name": "Siege of Sarajevo", "wikidata": "Q175653"},
        title="Siege of Sarajevo", date_label="5 April 1992 - 29 February 1996", year=1992,
        intro="""The Siege of Sarajevo was the blockade of the capital of Bosnia and Herzegovina by Bosnian Serb forces during the Bosnian War. It began on 5 April 1992 and ended on 29 February 1996, 1,425 days, which makes it widely regarded as the longest siege of a capital in modern warfare. The city lies in a valley along the Miljacka, and the besiegers held the surrounding hills and several suburbs, with an initial force of about 13,000 soldiers, while about 70,000 ARBiH and HVO troops defended the city, far weaker in heavy weapons. After the JNA withdrew, its Bosnian Serb personnel and equipment passed to the Army of Republika Srpska. The city endured shelling and sniper fire until Operation Deliberate Force, a ceasefire in October 1995 and the Dayton Agreement ended the war.""",
        outcome="Ceasefire in October 1995, Dayton Agreement on 14 December 1995; the siege was declared over on 29 February 1996.",
        uncertainty="""Ilidza, Nedzarici, parts of Grbavica, Lukavica and the surrounding hills are named as Serb-held; other positions and the 1995 attack axes are reconstructed. The 15 October 1991 declaration is called one of independence or of sovereignty; independence was officially declared on 3 March 1992. Besiegers: about 13,000 at the start, also given as 15,000-20,000 and 23,000 soldiers; defenders: about 70,000 ARBiH and HVO troops, also given as about 73,141 soldiers, militia fighters, local police and irregulars. The Dobrovoljacka Street toll is given, unattributed, as 6 to 42 soldiers; another account gives five JNA officers and one civilian killed and calls the propaganda figure of 42 disinformation. The first Markale shelling wounded 144, also given as 200; the second is described as five shells, while the ICTY concluded that a 120 mm mortar shell fired from Sarajevo-Romanija Corps positions hit the market. The Research and Documentation Center in Sarajevo counts 13,952 dead, among them 2,241 soldiers of the JNA or the VRS (also given as VRS losses alone); an ICTY report gave 4,548 ARBiH soldiers and 4,954 civilians; historian Smail Cekic gives 3,587 ARBiH casualties in the city. Federation officials have estimated that at least 150 Sarajevan Serb civilians were killed by government forces, while some nationalist groups among Serbs and Republika Srpska officials have put the number at 'many thousands'; efforts to substantiate the Bosnian Serb claims have been unconvincing.""",
        sources=[{"title": "Siege of Sarajevo - Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Sarajevo", "kind": "web"}],
        sides=[
            {"id": "a", "name": "Republic of Bosnia and Herzegovina (ARBiH and HVO)", "color": "#1d4ed8",
             "polity": {"name": "Republic of Bosnia and Herzegovina", "wikidata": "Q1274468"},
             "commanders": [{"name": "Alija Izetbegovic", "wikidata": "Q183848", "role": "President"},
                            {"name": "Jovan Divjak", "wikidata": "Q716049", "role": "ARBiH commander in Sarajevo"},
                            {"name": "Rasim Delic", "wikidata": "Q463856", "role": "ARBiH commander"}],
             "strength": "c. 70,000 in the city, ARBiH with HVO",
             "losses": "6,137 ARBiH soldiers killed (Research and Documentation Center count; an ICTY report gives 4,548); 5,434 civilians of all communities killed in the siege (RDC; the ICTY report gives 4,954)"},
            {"id": "b", "name": "JNA, then Bosnian Serb forces (VRS)", "color": "#b91c1c",
             "polity": {"name": "Republika Srpska"},
             "commanders": [{"name": "Milutin Kukanjac", "wikidata": "Q2679231", "role": "JNA commander in Sarajevo"},
                            {"name": "Ratko Mladic", "wikidata": "Q93167", "role": "VRS commander"},
                            {"name": "Radovan Karadzic", "wikidata": "Q123923", "role": "Bosnian Serb leader"},
                            {"name": "Stanislav Galic", "wikidata": "Q1273114", "role": "general, later convicted by the ICTY"}],
             "strength": "c. 13,000 at the start of the siege",
             "losses": "2,241 soldiers of the JNA or the VRS killed (Research and Documentation Center count)"},
            {"id": "c", "name": "UNPROFOR and NATO", "color": "#0f766e",
             "polity": {"name": "United Nations Protection Force (UNPROFOR)"},
             "commanders": [{"name": "Lewis MacKenzie", "wikidata": "Q3237299", "role": "UN commander in Sarajevo in 1992"}],
             "strength": "UNPROFOR 4,600 total personnel",
             "losses": "UNPROFOR: France 20 killed (11 in accidents) and 25 wounded; Ireland 1 killed in an accident; Canada 15 wounded; Ukraine 2 wounded. Airlift: one Italian G.222 transport shot down, 4 crew killed"},
        ],
        units=[
            {"id": "a-city", "side": "a", "kind": "infantry", "label": "ARBiH defenders of the city", "strength": "c. 70,000 with HVO"},
            {"id": "a-dobrinja", "side": "a", "kind": "infantry", "label": "Dobrinja defenders"},
            {"id": "a-south", "side": "a", "kind": "infantry", "label": "12th Division, 1995 attack"},
            {"id": "b-west", "side": "b", "kind": "artillery", "label": "Ilidza and Nedzarici ring"},
            {"id": "b-grbavica", "side": "b", "kind": "infantry", "label": "Grbavica and Vraca"},
            {"id": "b-trebevic", "side": "b", "kind": "artillery", "label": "Trebevic positions"},
            {"id": "b-north", "side": "b", "kind": "artillery", "label": "Northern positions"},
            {"id": "b-east", "side": "b", "kind": "infantry", "label": "Eastern positions"},
            {"id": "b-jna", "side": "b", "kind": "infantry", "label": "JNA garrison"},
            {"id": "b-airport", "side": "b", "kind": "infantry", "label": "JNA at the airport"},
            {"id": "c-unprofor", "side": "c", "kind": "infantry", "label": "UNPROFOR at the airport"},
            {"id": "c-nato", "side": "c", "kind": "group", "label": "NATO air campaign", "strength": "up to 400 aircraft"},
        ],
        terrain=terrain)
