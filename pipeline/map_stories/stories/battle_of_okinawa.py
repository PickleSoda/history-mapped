"""Battle of Okinawa, March-June 1945 — map story builder (schema 3, campaign).
Sources: the Wikipedia article on the Battle of Okinawa (Operation Iceberg) and the lead of Operation Ten-Go,
read through `brief` and `research`.
Anchors: Shuri Castle, Naha, Itoman, Mabuni, Hedo Point, Ie Shima, Kadena (own P625 or OSM, via `places`).
Reconstructed: all unit paths, the Yamato track, the Kyushu raid line, front hulls and the Sakishima station."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

KERAMA = (127.37, 26.23)
KADENA = (127.774, 26.349)
YOMITAN = (127.745, 26.396)
ISHIKAWA = (127.85, 26.45)
MOTOBU = (127.93, 26.667)
YAEDAKE = (127.928, 26.636)
HEDO = (128.264, 26.873)
IE_SHIMA = (127.79, 26.722)
SHURI = (127.719, 26.217)
NAHA = (127.679, 26.212)
OROKU = (127.655, 26.19)
ITOMAN = (127.666, 26.123)
MABUNI = (127.721, 26.097)
KAKAZU = (127.737, 26.259)     # article coordinates
SUGAR_LOAF = (127.696, 26.222)  # article coordinates
CONICAL = (127.75, 26.21)       # article coordinates
SAKISHIMA = (124.4, 24.5)       # conjectural station of the British carriers
KYUSHU_AF = (130.8, 31.4)       # conjectural: Kyushu airfields generally
INLAND_SEA = (131.8, 34.0)      # conjectural Yamato departure
YAMATO_END = (128.067, 30.367)  # Ten-Go article: 30°22′N 128°04′E

YAMATO_VIA = [(131.95, 33.32), (132.25, 32.95), (131.8, 32.2), (131.55, 31.35),  # Bungo Channel, Kyushu's east coast
              (131.1, 30.95), (130.8, 30.88), (130.0, 30.62)]                     # past the Osumi Peninsula, then west
RAID_VIA = [(129.7, 29.4)]
NORTH_VIA = [(127.85, 26.5), (128.0, 26.7)]

US = ("United States", "Q30")
JP = ("Empire of Japan", "Q188712")


def build() -> dict:
    st = Story()

    st.step("kerama", "The Kerama Islands", "26-31 March 1945", """The campaign opens a week before the main landing. On 26 March the 77th Infantry Division
        went ashore on the Kerama Islands, a group of small islands about 24 km west of Okinawa, and secured them over the next
        five days, giving the fleet a protected anchorage and removing the threat from suicide boats. Behind the fleet stood
        Tenth Army, a joint Army and Marine force of more than 182,000 men under Lieutenant General Buckner, with Raymond Spruance's Fifth Fleet providing the ships. The aim was to turn
        Okinawa into an airbase and staging point for the invasion of Japan, some 550 km further north.""",
            date=when(1945, 3, end=(1945, 3)), camera={"center": [127.7, 26.4], "zoom": 8.2},
            entities=[ent(*US, role="attacker", show=True), ent(*JP, role="defender", show=True),
                      ent("Tenth Army", "Q1775742", role="US ground force"),
                      ent("United States Fifth Fleet", "Q537291", role="naval force")])
    st.state("kerama", active=True)
    st.state("naha", active=True)
    st.state("shuri", active=True)
    st.put("usfleet", at=[127.22, 26.2])
    st.put("j32", at=list(SHURI))
    st.note((127.2, 26.05), "Kerama Islands taken 26 March", "event")

    st.step("landing", "Landing at Hagushi", "1 April 1945", """The largest amphibious assault of the Pacific war came ashore on the
        Hagushi beaches of the west coast, with the Army's XXIV Corps and the Marines' III Amphibious Corps landing side by side.
        Opposition was weak: the Japanese 32nd Army under General Ushijima planned to make its main resistance in the south, so
        Tenth Army swept across the south-central part of the island with relative ease and took Kadena and Yomitan airfields
        within hours. Off the Minatoga beaches in the south-east the 2nd Marine Division made a feint to deceive the Japanese and
        delay the movement of their reserves.""",
            date=when(1945, 4, end=(1945, 4)),
            entities=[ent("Thirty-Second Army", "Q6143392", role="Japanese garrison"),
                      ent("Mitsuru Ushijima", "Q1050388", role="Japanese commander"),
                      ent("Simon Bolivar Buckner", "Q704763", role="Tenth Army commander"),
                      ent(*US, show=True), ent(*JP, show=True)])
    st.put("usfleet", at=[127.6, 26.37], move="sail")
    st.put("tenth", start=[127.6, 26.37], at=[127.745, 26.37], move="landing")
    st.put("tf58", at=[129.0, 26.4])
    st.state("kadena", active=True)
    st.state("uszone", active=True, area=hull(YOMITAN, KADENA, (127.76, 26.29), km=4))
    conj(st)
    st.note((127.95, 26.1), "2nd Marine Division feint at Minatoga", "event")

    st.step("kamikaze", "Kikusui and the picket line", "6 April-22 June 1945", """Japanese air opposition was light until 6 April, when about
        400 aircraft flew from Kyushu in the first of a series of mass raids the Japanese called Kikusui. Between 6 April and 22 June they
        flew 1,465 kamikaze aircraft in large raids, plus several hundred single sorties. Radar picket destroyers stationed around
        the island took the brunt of it. Task Force 58 held its carriers east of Okinawa, while the British Pacific Fleet worked
        against the Sakishima airfields to the south-west. No major Allied warship was lost, though several fleet carriers were
        badly damaged.""",
            date=when(1945, 4, end=(1945, 6)),
            entities=[ent("Combined Fleet", "Q697037", role="Japanese naval forces"),
                      ent("British Pacific Fleet", "Q2417872", role="Task Force 57")])
    st.put("jair", start=list(KYUSHU_AF), at=[128.6, 26.8], move="attack", via=RAID_VIA)
    st.put("bpf", at=list(SAKISHIMA))
    conj(st)
    st.note((129.2, 27.3), "20 ships sunk and 157 damaged by 30 April", "event")

    st.step("yamato", "Yamato's last sortie", "7 April 1945", """On 6 April the battleship Yamato, the light cruiser Yahagi and eight destroyers
        departed Tokuyama on a one-way mission: to fight their way to Okinawa, beach themselves and fight as shore batteries until
        destroyed. Shadowed by American submarines and flying boats, they were attacked the next day south-west of Kyushu by
        aircraft from the carriers of Task Force 58. Yamato blew up and sank less than two hours after the first wave arrived,
        and five other ships were sunk or scuttled, for the loss of ten American aircraft. Ten-Go was the last major Japanese naval operation of the war, and the surviving warships saw
        little more combat.""",
            date=when(1945, 4, end=(1945, 4)), camera={"center": [129.5, 29.5], "zoom": 5.4},
            entities=[ent("Combined Fleet", "Q697037", role="Yamato's parent fleet")])
    st.hide("jair")
    st.hide("bpf")
    st.put("yamato", start=list(INLAND_SEA), at=list(YAMATO_END), move="sail", via=YAMATO_VIA)
    conj(st)
    st.put("yamato", state="sunk")
    st.note(offset(YAMATO_END, east=-60_000, north=20_000), "Yamato sunk 7 April", "death")

    st.step("north", "Clearing the north", "7-21 April 1945", """In light of the weak opposition, General Buckner moved at once to
        the next phase of his plan, the seizure of the north, and sent the 6th Marine Division up the Ishikawa isthmus. By 7 April
        it had sealed off the Motobu peninsula, and on 13 April a Marine battalion reached Hedo Point at the island's tip. Colonel
        Udo's northern force was cornered on Motobu and held Mount Yaedake until 18 April. The 77th Infantry Division assaulted
        Ie Shima, off Motobu, on 16 April; it was secured on 21 April and became another airbase. Ground combat in the north was
        not quite over: on 24 May Japanese commandos flew in on a suicide raid against Yomitan airfield.""",
            date=when(1945, 4, end=(1945, 4)), camera={"center": [127.95, 26.6], "zoom": 8.6},
            entities=[ent("6th Marine Division", "Q194578", role="northern drive"),
                      ent("77th Infantry Division", "Q2052362", role="took Ie Shima")])
    st.hide("yamato")
    st.hide("tf58")
    st.put("m6", start=[127.74, 26.4], at=list(HEDO), move="advance", via=NORTH_VIA)
    st.state("hedo", active=True)
    st.state("ieshima", active=True, state="captured", by="us")
    st.state("uszone", area=hull(HEDO, MOTOBU, YOMITAN, KADENA, (127.76, 26.29), km=3))
    conj(st)
    st.note(YAEDAKE, "Mount Yaedake cleared 18 April", "clash")

    st.step("kakazu", "The Shuri line holds", "8-19 April 1945", """Moving south, the Army divisions cleared outposts such as Cactus Ridge
        and the Pinnacle by 8 April, then met Kakazu Ridge, two hills joined by a saddle in the outer defences of the Shuri line.
        Japanese troops waited out bombardments in caves and on reverse slopes, then emerged to meet the infantry. Ushijima
        attacked across the whole front on the nights of 12 and 13 April and again on 14 April, and was repulsed each time. The
        offensive launched on 19 April behind 324 guns, the largest barrage of the Pacific war, still failed to break through,
        and the tank force sent around Kakazu lost 22 vehicles.""",
            date=when(1945, 4, end=(1945, 4)), camera={"center": [127.72, 26.25], "zoom": 10.4},
            entities=[ent("Thirty-Second Army", "Q6143392", role="defenders of the Shuri line")])
    st.hide("tf58")
    st.hide("m6")
    st.put("tenth", at=[127.73, 26.29], move="attack")
    st.put("j32", at=[127.71, 26.235], move="attack")
    st.state("kakazu", active=True, state="contested")
    st.state("shuriline", active=True, area=hull((127.69, 26.27), (127.78, 26.27), (127.8, 26.2), (127.66, 26.2), km=2))
    conj(st)

    st.step("counter", "A counteroffensive fails", "Early May 1945", """On 4 May the 32nd Army struck again, this time attempting amphibious
        landings on the coasts behind the American lines and moving its artillery into the open to support the attack. The guns
        fired 13,000 rounds, but American counter-battery fire destroyed dozens of them, and the attack failed. By then the 1st
        Marine Division had relieved the 27th Division and the III Amphibious Corps was taking over the right flank. The
        British carriers, withdrawn to San Pedro Bay on 23 April, were back in action from 1 May, now bombarding the airfields
        from the sea as well as from the air.""",
            date=when(1945, 5, end=(1945, 5)), camera={"center": [127.75, 26.25], "zoom": 10.0},
            entities=[ent("1st Marine Division", "Q163669", role="relieved the 27th Division")])
    st.put("bpf", start=list(SAKISHIMA), at=list(SAKISHIMA))
    st.put("j32", at=[127.72, 26.24], move="attack")
    st.put("tenth", at=[127.73, 26.28], move="advance")
    conj(st)

    st.step("sugarloaf", "Conical Hill and Sugar Loaf", "11-21 May 1945", """Buckner launched another attack on 11 May, and ten days of fierce
        fighting followed. On the 13th soldiers of the 96th Infantry Division and the 763rd Tank Battalion took Conical Hill, the
        eastern anchor of the main Japanese defences, while on the opposite coast the 1st and 6th Marine Divisions fought for
        Sugar Loaf Hill. Taking the two positions exposed the Japanese around Shuri on both sides. By the end of May monsoon
        rains had turned hills and roads into mud, flooded roads hampered the evacuation of the wounded, and the dead lay
        unburied.""",
            date=when(1945, 5, end=(1945, 5)), camera={"center": [127.71, 26.23], "zoom": 11.0},
            entities=[ent("6th Marine Division", "Q194578", role="Sugar Loaf Hill")])
    st.hide("usfleet")
    st.put("m6", start=[127.95, 26.6], at=[127.7, 26.26], move="march", via=[(127.8, 26.4)])
    st.put("tenth", at=[127.74, 26.23], move="attack")
    st.state("kakazu", state="held")
    st.state("sugar", active=True, state="contested")
    st.state("conical", active=True, state="captured", by="us")
    conj(st)

    st.step("shuri", "Naha and Shuri Castle", "24-31 May 1945", """The 6th Marine Division moved cautiously into the largely deserted
        ruins of Naha between 24 and 27 May. On 29 May Marines occupied Shuri Castle, shelled for three days by the battleship
        Mississippi, and found it undefended. The 32nd Army had withdrawn to the south, at night, with great skill and aided by
        the monsoon storms, and moved nearly 30,000 men into its last defence line on the Kiyan peninsula. The fighting there
        led to the greatest slaughter of the battle, including the deaths of thousands of civilians.""",
            date=when(1945, 5, end=(1945, 5)), camera={"center": [127.7, 26.17], "zoom": 10.8},
            entities=[ent("Mitsuru Ushijima", "Q1050388", role="32nd Army commander")])
    st.put("j32", at=[127.7, 26.12], move="retreat", via=[(127.71, 26.17)])
    st.put("m6", at=list(NAHA), move="advance")
    st.put("tenth", at=list(SHURI), move="advance")
    st.state("naha", active=True, state="captured", by="us")
    st.state("shuri", active=True, state="captured", by="us")
    st.state("shuriline", active=False)
    st.state("uszone", area=hull(HEDO, MOTOBU, YOMITAN, SHURI, NAHA, km=3))
    conj(st)

    st.step("oroku", "The naval base at Oroku", "4-13 June 1945", """On 4 June elements of the 6th Marine Division landed from the sea on the Oroku
        peninsula, south of Naha, where about 4,000 naval troops under Rear Admiral Ota held tunnels beneath the base. The
        sailors had few trained infantry among them, and the fighting ended on 13 June when Ota and many of his men took
        their own lives in the headquarters tunnels. Away from the tunnels the rest of the 32nd Army was being pushed
        back into a smaller pocket in the far south of the island.""",
            date=when(1945, 6, end=(1945, 6)), camera={"center": [127.68, 26.17], "zoom": 11.2},
            entities=[ent("Minoru Ota", "Q4664847", role="naval commander at Oroku")])
    st.put("jnav", at=list(OROKU))
    st.put("m6", at=[127.66, 26.19], move="landing", start=[127.62, 26.22])
    st.state("oroku", active=True, state="captured", by="us")
    conj(st)
    st.put("jnav", state="destroyed")

    st.step("mabuni", "The last pocket", "17-22 June 1945", """By 17 June the remnants of the 32nd Army had been pushed into a small pocket in
        the far south, south-east of Itoman. General Buckner was killed by Japanese artillery fire on 18 June, and Roy Geiger
        briefly took command of Tenth Army. Ushijima and his chief of staff Isamu Cho took their own lives in their headquarters
        on Hill 89 in the closing hours of the battle. Colonel Yahara, ordered to live because no one else would know the truth
        of the battle, survived and later wrote a book about it. On 22 June Tenth Army held a flag-raising to mark the end of
        organised resistance.""",
            date=when(1945, 6, end=(1945, 6)), camera={"center": [127.7, 26.13], "zoom": 11.4},
            entities=[ent("Hiromichi Yahara", "Q1041039", role="surviving senior staff officer"),
                      ent("Simon Bolivar Buckner", "Q704763", role="killed 18 June")])
    st.hide("jnav")
    st.put("j32", at=list(MABUNI), move="retreat")
    st.put("tenth", at=[127.7, 26.17], move="advance")
    st.state("itoman", active=True, state="captured", by="us")
    st.state("pocket", active=True, area=hull(ITOMAN, MABUNI, (127.75, 26.12), km=3))
    conj(st)
    st.note((127.8, 26.04), "Ushijima and Cho die on Hill 89", "death")
    st.put("j32", state="destroyed")

    st.step("after", "Mopping up and aftermath", "23 June-7 September 1945", """A mopping-up operation ran from 23 to 30 June, though some Japanese hid
        longer, and the surrender ceremony was held on 7 September near Kadena. About 12,500 Americans were killed. Japanese
        military dead are given as 94,136, while a US military estimate of 110,071 includes Okinawan conscripts. Tenth Army
        reckoned about 42,000 civilians killed, Okinawa Prefecture over 100,000. At least 90% of the island's buildings were
        destroyed. The US occupied Okinawa as a fleet anchorage and airbase, and in 1995 the Okinawa government erected the
        Cornerstone of Peace at Mabuni, listing the dead of every side.""",
            date=when(1945, 6, end=(1945, 9)), camera={"center": [127.8, 26.4], "zoom": 8.4},
            entities=[ent("Pacific War", "Q184425", role="wider war"), ent(*US, show=True), ent(*JP, show=True)])
    st.hide("j32")
    st.state("pocket", active=False)
    st.state("uszone", area=hull(HEDO, MOTOBU, YOMITAN, SHURI, ITOMAN, MABUNI, km=3))
    st.state("mabuni", active=True)

    features = [
        city("kerama", KERAMA, "Kerama Islands", name="Kerama Islands", kind="site"),
        city("kadena", KADENA, "Kadena airfield", name="Kadena", kind="site"),
        city("hedo", HEDO, "Hedo Point", name="Hedo Point", kind="site"),
        city("ieshima", IE_SHIMA, "Ie Shima", name="Ie Shima", kind="site"),
        city("naha", NAHA, "Naha", name="Naha", kind="city"),
        city("shuri", SHURI, "Shuri Castle", name="Shuri Castle", kind="site"),
        city("itoman", ITOMAN, "Itoman", name="Itoman", kind="town"),
        city("mabuni", MABUNI, "Mabuni", name="Mabuni", kind="site"),
        site("kakazu", KAKAZU, "Kakazu Ridge", "Kakazu Ridge", None),
        site("sugar", SUGAR_LOAF, "Sugar Loaf Hill", "Sugar Loaf Hill", None),
        site("conical", CONICAL, "Conical Hill", "Conical Hill", None),
        site("oroku", OROKU, "Oroku naval base", "Oroku naval base", None),
        march("yamatoroute", "Yamato's sortie, 6-7 April", sea_chain([INLAND_SEA] + YAMATO_VIA + [YAMATO_END]), route_kind="voyage"),
        region("uszone", "extent", "Ground held by Tenth Army", hull(YOMITAN, KADENA, (127.76, 26.29), km=4), side="us"),
        region("shuriline", "front", "Shuri defensive line", hull((127.69, 26.27), (127.78, 26.27), (127.8, 26.2), (127.66, 26.2), km=2), side="jp"),
        region("pocket", "front", "Last Japanese pocket", hull(ITOMAN, MABUNI, (127.75, 26.12), km=3), side="jp"),
    ]
    st.state("yamatoroute", active=False)
    return st.doc(
        schema=3, slug="battle-of-okinawa", kind="campaign",
        entity={"name": "Battle of Okinawa", "wikidata": "Q192660"},
        title="The Battle of Okinawa, April-June 1945", date_label="March-June 1945", year=1945,
        period={"start": {"year": 1945, "month": 3}, "end": {"year": 1945, "month": 9}},
        camera={"center": [127.8, 26.4], "zoom": 8.4},
        intro="""Okinawa was the bloodiest battle of the Pacific War, and its opening landing the largest amphibious assault of the theatre. In the spring of 1945 the
        United States wanted the island as an airbase and staging area for the invasion of Japan, about 550 km to the north. Tenth Army,
        a joint Army and Marine force of more than 182,000, landed on the west coast on 1 April, backed by a vast fleet. General
        Ushijima's 32nd Army, with Okinawan conscripts, chose to fight underground in the south, while the Japanese navy and air forces
        threw kamikaze aircraft and the battleship Yamato at the fleet. The land fight lasted 82 days and killed tens of thousands of
        civilians.""",
        outcome="Allied victory on 22 June 1945: Okinawa became the base for the planned invasion of Japan, at the cost of about 12,500 American and some 94,000 to 110,000 Japanese military dead.",
        uncertainty="""All unit paths, the Yamato track, the kamikaze raid line from Kyushu, the Sakishima station of the British carriers and the fronts and areas held are schematic reconstructions; only Kakazu Ridge, Conical Hill, Sugar Loaf Hill and the point where Yamato sank are placed at their published coordinates. Casualty figures vary: Japanese military dead from 94,136 to a US military estimate of 110,071 that includes Okinawan conscripts, and civilian dead from about 42,000 (Tenth Army) to over 100,000 (Okinawa Prefecture); local authorities count at least 149,425 Okinawans killed, dead by coerced suicide or missing. The last remnants of Japanese resistance ended on 21 June, while Tenth Army's flag-raising marking the end of organised resistance was held on 22 June; Ushijima and Cho died by seppuku at their headquarters on Hill 89 in the early hours of 22 June.""",
        legend=[{"swatch": "#1d4ed8", "label": "Ground held by Tenth Army (reconstructed)", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Japanese defensive line (reconstructed)", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Yamato's sortie (reconstructed)", "style": "line"}],
        sources=[{"title": "Battle of Okinawa - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Okinawa", "kind": "web"},
                 {"title": "Operation Ten-Go - Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Ten-Go", "kind": "web"}],
        sides=[{"id": "us", "name": "United States and Allies", "color": "#1d4ed8", "polity": {"name": US[0], "wikidata": US[1]}},
               {"id": "jp", "name": "Japan", "color": "#b91c1c", "polity": {"name": JP[0], "wikidata": JP[1]}}],
        units=[{"id": "usfleet", "side": "us", "kind": "fleet", "label": "US amphibious fleet"},
               {"id": "tf58", "side": "us", "kind": "fleet", "label": "Task Force 58 carriers"},
               {"id": "bpf", "side": "us", "kind": "fleet", "label": "British Pacific Fleet"},
               {"id": "tenth", "side": "us", "kind": "army", "label": "Tenth Army"},
               {"id": "m6", "side": "us", "kind": "army", "label": "6th Marine Division"},
               {"id": "j32", "side": "jp", "kind": "army", "label": "32nd Army"},
               {"id": "jnav", "side": "jp", "kind": "army", "label": "Naval garrison, Oroku"},
               {"id": "jair", "side": "jp", "kind": "group", "label": "Kamikaze raid from Kyushu"},
               {"id": "yamato", "side": "jp", "kind": "fleet", "label": "Yamato task force"}],
        features=features,
    )
