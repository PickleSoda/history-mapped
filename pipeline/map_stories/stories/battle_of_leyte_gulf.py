"""Battle of Leyte Gulf, October 1944 - map story builder (schema 3, campaign).
Sources: Wikipedia, "Battle of Leyte Gulf" (and "Jisaburō Ozawa" for the Lingga and Inland Sea
departures and Ozawa's position against TF 38), read through `brief` and `research`.
Anchors: battle P625 (125.355, 10.37); straits and Tacloban from OSM/Wikidata points via `places`;
Brunei P625. Reconstructed: every ship route and fleet position (the sources give times and
named waters, not tracks), the Leyte beachhead area and the Cape Engano and Samar positions."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import city, conj, hull, march, region, sea_chain

BRUNEI = (114.92, 4.92)
LINGGA = (104.606, -0.155)     # Lingga anchorage (Ozawa article: Kurita left it two days before 20 Oct)
KURE = (132.56, 34.25)         # Inland Sea (Ozawa article: Northern Force left it on 20 Oct)
ULITHI = (139.79, 10.02)
LEYTE_GULF = (125.355, 10.37)
SURIGAO = (125.374, 10.135)
SAN_BERNARDINO = (124.239, 12.649)
TACLOBAN = (125.008, 11.243)
SIBUYAN = (122.5, 12.667)
CAPE_ENGANO = (122.133, 18.581)
FORMOSA_E = (123.8, 23.0)

KURITA1 = [BRUNEI, (116.0, 7.5), (117.6, 9.8), (119.2, 11.6)]            # Palawan Passage
# Mindoro Strait north of the Calamian group, round Mindoro's south, up Tablas Strait, into the Sibuyan Sea
KURITA2 = [(119.2, 11.6), (119.75, 12.45), (120.6, 12.3), (121.0, 12.05), (121.6, 12.2), (121.75, 12.6),
           (121.85, 13.05), (122.3, 13.0), SIBUYAN]
KURITA3 = [SIBUYAN, (123.4, 12.69), (123.81, 12.71), (123.82, 12.55), (124.1, 12.52), SAN_BERNARDINO]  # past Ticao
KURITA4 = [SAN_BERNARDINO, (124.55, 12.85), (125.2, 12.85), (125.6, 12.5), (126.2, 11.4)]  # off northern Samar
KURITA5 = [(126.2, 11.4), (125.9, 12.4), (125.35, 12.95), (124.6, 12.95), SAN_BERNARDINO]
# Leyte Gulf article: Sulu Sea, then past the southern tip of Negros into the Mindanao Sea, Mindanao to starboard
NISH_A = [BRUNEI, (115.16, 5.0), (115.08, 5.4), (116.97, 7.6)]   # out of Brunei Bay, Balabac Strait
NISH_B = [(116.97, 7.6), (120.5, 8.8)]                            # Sulu Sea
NISH_C = [(120.5, 8.8), (122.9, 8.8), (123.6, 8.95), (125.0, 9.7), (125.4, 9.9), SURIGAO]
# Ozawa article: on the morning of 24 Oct about 100 nmi from TG 38.3; at the first strike on 25 Oct
# 140 nmi north-east of TF 38, having headed north at daybreak. Exit by the Bungo Channel is reconstructed.
OZAWA = [KURE, (132.5, 34.22), (132.4, 34.1), (132.46, 34.0), (132.48, 33.9), (132.45, 33.75), (132.05, 33.6),
         (131.95, 33.3), (132.15, 33.0), (132.1, 32.6), (131.0, 28.0), (127.6, 22.0), (126.2, 17.6)]
OZAWA_N = [(126.2, 17.6), (125.7, 19.3)]
TF38N = [(125.7, 14.5), (125.4, 16.3), (125.3, 17.6)]
TF38A = [FORMOSA_E, (126.0, 18.0)]
TF38B = [(125.5, 15.0), (125.9, 18.5)]

US = ("United States", "Q30")
JP = ("Empire of Japan", "Q188712")


def build() -> dict:
    st = Story()

    st.step("plan", "Shō-Gō 1: a decoy and two jaws", "Early October 1944", """
        After the defeat in the Philippine Sea, the Japanese Combined Fleet chief Soemu Toyoda drew up four
        victory plans. Shō-Gō 1 answered an American invasion of the Philippines: Ozawa's carriers, nearly
        stripped of aircraft, would draw the American fast carriers away, while Kurita's powerful Center Force
        and the Southern Force of Nishimura and Shima struck the landing area from two directions. Kurita's
        force lay at the Lingga anchorage, nearer its fuel, while Ozawa's carriers stayed in Japan to train
        new pilots. American bombardments in early October left little doubt that the invasion was near.""",
            date=when(1944, 10, 1, end=(1944, 10, 11)),
            camera={"center": [120.0, 11.0], "zoom": 4.0},
            entities=[ent(*US, role="prepared to invade the Philippines", show=True),
                      ent(*JP, role="defended them", show=True),
                      ent("Combined Fleet", "Q697037", role="Japanese main fleet"),
                      ent("Soemu Toyoda", "Q467127", role="Combined Fleet chief")])
    st.put("kurita", at=list(LINGGA))
    st.put("ozawa", at=list(KURE))
    st.put("tf38", at=list(ULITHI))

    st.step("formosa", "Carrier raids on Formosa", "From 12 October 1944", """
        On 12 October Halsey began carrier raids on Formosa and the Ryukyus so that Japanese aircraft there
        could not interfere with the Leyte landings. Tokyo put Shō-Gō 2 into action and sent waves of air
        attacks against Third Fleet's carriers. Halsey called it a knock-down, drag-out fight between
        carrier-based and land-based air. The Japanese lost roughly 600 aircraft in three days, almost
        their whole air strength in the region.""",
            date=when(1944, 10, 12, end=(1944, 10, 14)),
            camera={"center": [125.0, 19.0], "zoom": 4.3},
            entities=[ent("United States Third Fleet", "Q2463761", role="raiding Formosa", show=False),
                      ent("William Halsey", "Q439984", role="Third Fleet commander"),
                      ent(*JP, role="lost most of its regional air strength", show=True)])
    st.put("tf38", start=list(ULITHI), at=list(FORMOSA_E), move="sail",
           via=[(132.0, 14.0), (127.0, 19.0)])
    conj(st)

    st.step("landing", "The landings and the Japanese sortie", "20-22 October 1944", """
        American forces landed on Leyte on 20 October, the start of the Philippines campaign. Two of Third
        Fleet's carrier groups left for Ulithi to rearm and supply. Kinkaid's Seventh Fleet, with American
        and Royal Australian units, covered the beachhead, while Halsey's Third Fleet was to give distant
        cover. The Japanese turned to Shō-Gō 1. Kurita, up from Lingga, left Brunei with five battleships, ten
        heavy cruisers, two light cruisers and fifteen destroyers, and Ozawa's Northern Force left the Inland Sea.""",
            date=when(1944, 10, 20, end=(1944, 10, 22)),
            camera={"center": [118.0, 9.0], "zoom": 4.4},
            entities=[ent("Philippines campaign of 1944–1945", "Q371573", role="the invasion", show=False),
                      ent("United States Seventh Fleet", "Q484950", role="covered the landings"),
                      ent("Thomas Kinkaid", "Q202365", role="Seventh Fleet commander"),
                      ent("Takeo Kurita", "Q187698", role="Center Force commander")])
    st.state("beachhead", active=True)
    st.state("tacloban", active=True)
    st.state("brunei", active=True)
    st.put("kurita", start=list(LINGGA), at=list(BRUNEI), move="sail", via=[(107.5, 1.5), (109.0, 2.3), (110.5, 3.6)])
    conj(st)
    st.put("nishimura", at=list(BRUNEI))
    st.put("seventh", start=[126.5, 10.0], at=[125.5, 10.7], move="sail", via=[(126.0, 10.3)])
    conj(st)
    st.put("tf38", start=list(FORMOSA_E), at=[126.5, 15.5], move="sail", via=[(125.0, 20.0)])
    conj(st)
    st.put("ozawa", start=list(KURE), at=list(OZAWA[-3]), move="sail", via=OZAWA[1:-3])
    conj(st)
    st.state("ozawaroute", active=True, line=sea_chain(OZAWA[:-2]))

    st.step("palawan", "Submarines strike in Palawan Passage", "23 October 1944", """
        Around midnight Kurita's ships passed Palawan, where the American submarines Darter and Dace lay on
        the surface. Darter's radar picked them up at 01:16 and the pair raced ahead for a dawn attack. Darter
        put at least four torpedoes into Kurita's flagship Atago and hit Takao; Dace hit Maya. Atago and Maya
        sank fast, Kurita swam until a destroyer picked him up, and he moved his flag to Yamato. Takao limped
        back to Brunei, and Darter later ran aground on Bombay Shoal and was abandoned.""",
            date=when(1944, 10, 23),
            camera={"center": [118.0, 9.0], "zoom": 5.6},
            entities=[ent("Takeo Kurita", "Q187698", role="swam, then shifted to Yamato"),
                      ent("Empire of Japan", "Q188712", role="lost two heavy cruisers", show=True)])
    st.state("kuritaroute", active=True, line=sea_chain(KURITA1))
    st.state("palawansite", active=True)
    st.put("kurita", start=list(BRUNEI), at=[119.2, 11.6], move="sail", via=KURITA1[1:-1])
    conj(st)
    st.put("nishimura", start=list(BRUNEI), at=list(NISH_A[-1]), move="sail", via=NISH_A[1:-1])
    conj(st)
    st.state("nishimuraroute", active=True, line=sea_chain(NISH_A))
    st.put("ozawa", at=list(OZAWA[-2]), move="sail")
    conj(st)
    st.state("ozawaroute", line=sea_chain(OZAWA[:-1]))

    st.step("sibuyan", "Air strikes in the Sibuyan Sea", "24 October 1944", """
        On 24 October Third Fleet's carriers struck Center Force in the Sibuyan Sea while Luzon-based
        aircraft attacked Sherman's group. A single bomber hit the light carrier Princeton, whose armed
        and fuelled torpedo bombers exploded; she was scuttled at 17:50. Waves of American planes put
        at least 17 bombs and 19 torpedoes into Musashi, which capsized around 19:35, and crippled the
        cruiser Myōkō. Every other ship in Kurita's force stayed fit to fight, and Kurita briefly turned back.""",
            date=when(1944, 10, 24),
            camera={"center": [123.0, 12.5], "zoom": 5.8},
            entities=[ent("Takeo Kurita", "Q187698", role="Center Force commander")])
    st.state("kuritaroute", line=sea_chain(KURITA1, KURITA2))
    st.state("sibuyansite", active=True)
    st.put("kurita", at=list(SIBUYAN), move="sail", via=KURITA2[1:-1])
    conj(st)
    st.put("nishimura", at=[120.5, 8.8], move="sail", via=[(119.0, 8.3)])
    conj(st)
    st.state("nishimuraroute", line=sea_chain(NISH_A, NISH_B))
    st.put("tf38", at=list(TF38N[0]), move="sail", via=[(126.4, 15.0)])
    conj(st)
    st.put("ozawa", at=list(OZAWA[-1]), move="sail")
    conj(st)
    st.state("ozawaroute", line=sea_chain(OZAWA))

    st.step("decision", "Halsey goes north", "24-25 October 1944", """
        Ozawa's decoy was found only at 16:40 on 24 October. Halsey took it for the main threat, believed
        Center Force crippled, and signalled that he was going north with three groups. His earlier message
        that Task Force 34 'will be formed' was read by Kinkaid as done: he assumed Lee's battleships guarded
        San Bernardino Strait. In fact they sailed north with the carriers. Kurita turned around again at
        17:15 and steamed through the unguarded strait that night.""",
            date=when(1944, 10, 24, end=(1944, 10, 25)),
            camera={"center": [125.0, 15.0], "zoom": 4.8},
            entities=[ent("William Halsey", "Q439984", role="chose to chase the carriers"),
                      ent("Jisaburō Ozawa", "Q354197", role="commanded the decoy Northern Force")])
    st.state("kuritaroute", line=sea_chain(KURITA1, KURITA2, KURITA3))
    st.put("kurita", at=list(SAN_BERNARDINO), move="sail", via=KURITA3[1:-1])
    conj(st)
    st.put("tf38", at=list(TF38N[1]), move="sail")
    conj(st)
    st.state("tf38route", active=True, line=sea_chain(TF38N[:2]))

    st.step("surigao", "Surigao Strait: the last battleship duel", "25 October 1944", """
        Nishimura's Southern Force steamed into a trap. PT boats harried it from 22:36 on the 24th without scoring, then
        Oldendorf's destroyers torpedoed both Japanese battleships around 03:00. Fusō fell out and sank;
        two of four destroyers went down and Asagumo later sank. Yamashiro pressed on into the line of
        six battleships, heavy and light cruisers across the strait's far mouth. Nishimura died and the
        southern jaw of the plan was destroyed. It was the last battle between battleships in history.""",
            date=when(1944, 10, 25),
            camera={"center": [125.3, 10.3], "zoom": 6.5},
            entities=[ent("Jesse B. Oldendorf", "Q1356563", role="Task Group 77.2 commander"),
                      ent("Shōji Nishimura", "Q935282", role="Southern Force commander, killed"),
                      ent("Battle of Leyte Gulf", "Q308999", role="the battle", show=False)])
    st.state("nishimuraroute", line=sea_chain(NISH_A, NISH_B, NISH_C))
    st.state("surigaosite", active=True)
    st.put("nishimura", at=[125.3, 10.2], move="sail", via=NISH_C[1:-1])
    conj(st)
    st.put("nishimura", state="sunk")
    st.put("oldendorf", start=[125.5, 10.7], at=[125.35, 10.35])

    st.step("samar", "Off Samar: the small boys attack", "25 October 1944", """
        At 03:00 Kurita emerged unopposed from San Bernardino Strait and turned south along Samar, where only
        the sixteen escort carriers of Seventh Fleet's three Taffy units and their screens stood in his way.
        He caught Taffy 3 by surprise; Sprague ran for a rain squall and ordered smoke. Johnston, Hoel, Heermann and Samuel B. Roberts charged the Japanese line; Johnston, Hoel and
        Roberts were lost. Gambier Bay was sunk by gunfire at 09:07, and kamikaze attacks began that day
        against other escort carriers. Kurita's General Attack order scattered his fleet.""",
            date=when(1944, 10, 25),
            camera={"center": [126.0, 11.8], "zoom": 6.2},
            entities=[ent("Clifton Sprague", "Q347178", role="Taffy 3 commander"),
                      ent("Ernest E. Evans", "Q5393004", role="commanded USS Johnston, killed")])
    st.state("kuritaroute", line=sea_chain(KURITA1, KURITA2, KURITA3, KURITA4))
    st.state("samarsite", active=True)
    st.put("kurita", at=[126.2, 11.4], move="sail", via=KURITA4[1:-1])
    conj(st)
    st.put("taffy3", start=[126.3, 10.9], at=[126.4, 10.8])
    st.put("taffy3", state="wavering")

    st.step("engano", "Cape Engaño: the decoy is destroyed", "25 October 1944", """
        Ozawa launched most of his 108 aircraft at dawn without effect. American search planes found
        his force at 07:10 and Third Fleet flew 527 sorties by evening, sinking Zuikaku and the light carriers
        Chitose and Zuihō, and the destroyer Akizuki. Kinkaid's desperate calls reached Halsey from
        shortly after 08:00; at 11:15 he turned Task Force 34 south. A cruiser group under DuBose stayed to finish
        Chiyoda around 17:00 and Hatsuzuki that night. The submarine Jallao sank Tama at 23:10.""",
            date=when(1944, 10, 25, end=(1944, 10, 26)),
            camera={"center": [125.5, 18.5], "zoom": 5.8},
            entities=[ent("Jisaburō Ozawa", "Q354197", role="Northern Force commander"),
                      ent("Fast Carrier Task Force", "Q496770", role="Task Force 38")])
    st.state("ozawaroute", line=sea_chain(OZAWA, OZAWA_N))
    st.state("enganosite", active=True)
    st.put("ozawa", at=list(OZAWA_N[1]), move="sail")
    conj(st)
    st.put("ozawa", state="burning")
    st.put("tf38", at=list(TF38N[2]), move="sail")
    conj(st)
    st.state("tf38route", line=sea_chain(TF38N))

    st.step("withdraw", "Kurita breaks off", "25-26 October 1944", """
        Yamato turned away to dodge torpedoes and lost touch; Kurita broke off, ordering his ships north.
        By his own battle report he went after a carrier group reported to the north, believing he had met
        fleet carriers, and so lost the chance to reach the transports in Leyte Gulf. When he failed to find it he turned back for San
        Bernardino Strait and withdrew. The last act of the battle was a final round of air strikes on
        retreating Japanese ships on 26 October.""",
            date=when(1944, 10, 25, end=(1944, 10, 26)),
            camera={"center": [125.0, 12.0], "zoom": 5.8},
            entities=[ent("Takeo Kurita", "Q187698", role="withdrew", show=False)])
    st.state("kuritaroute", line=sea_chain(KURITA1, KURITA2, KURITA3, KURITA4, KURITA5))
    st.put("kurita", at=list(SAN_BERNARDINO), move="sail", via=KURITA5[1:-1])
    conj(st)
    st.put("taffy3", state="ready")

    st.step("aftermath", "A broken fleet", "26 October 1944 and after", """
        The battle secured the American beachheads on Leyte against attack from the sea, though fighting
        on the island lasted to the end of December, and made the loss of the Philippines inevitable for
        Japan. Accounts of the losses vary: Samuel Morison's list has Japan losing 26 warships, among them
        four carriers, three battleships and ten cruisers, and the United States at least eleven, and the
        dead are put at some 12,000 Japanese and 3,000 Allied. The surviving Japanese surface ships returned
        to base and, apart from the April 1945 sortie of Yamato, did little more.""",
            date=when(1944, 10, 26, end=(1944, 12)),
            camera={"center": [123.5, 13.0], "zoom": 4.8},
            entities=[ent(*US, role="won the battle", show=True), ent(*JP, role="lost its surface fleet", show=True),
                      ent("Battle of Leyte Gulf", "Q308999", role="the battle", show=False)])

    sites = [
        ("palawansite", (117.6, 9.8), "Palawan Passage, 23 Oct"),
        ("sibuyansite", SIBUYAN, "Sibuyan Sea, 24 Oct"),
        ("surigaosite", SURIGAO, "Surigao Strait, 25 Oct"),
        ("samarsite", (126.0, 11.5), "Off Samar, 25 Oct"),
        ("enganosite", (125.6, 19.4), "Off Cape Engaño, 25 Oct"),
    ]
    features = [city(i, p, l, kind="site") for i, p, l in sites]
    features += [
        city("brunei", BRUNEI, "Brunei", kind="port"),
        city("tacloban", TACLOBAN, "Tacloban", kind="port"),
        region("beachhead", "extent", "Leyte landing area",
               hull((124.95, 11.2), (125.0, 10.3), (124.8, 10.8), (125.05, 10.9), km=20), side="us"),
        march("kuritaroute", "Center Force, Brunei to Samar and back", sea_chain(KURITA1, KURITA2, KURITA3, KURITA4, KURITA5), side="jp", route_kind="voyage"),
        march("nishimuraroute", "Southern Force to Surigao Strait", sea_chain(NISH_A, NISH_B, NISH_C), side="jp", route_kind="voyage"),
        march("ozawaroute", "Northern Force from Japan", sea_chain(OZAWA, OZAWA_N), side="jp", route_kind="voyage"),
        march("tf38route", "Third Fleet north to Cape Engaño", sea_chain(TF38N), side="us", route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="battle-of-leyte-gulf", kind="campaign",
        entity={"name": "Battle of Leyte Gulf", "wikidata": "Q308999"},
        title="Battle of Leyte Gulf, October 1944", date_label="October 1944", year=1944,
        period={"start": {"year": 1944, "month": 10, "day": 1}, "end": {"year": 1944, "month": 12}},
        camera={"center": [122.0, 14.0], "zoom": 4.3},
        intro="""In October 1944 the Imperial Japanese Navy staked nearly all it had left on stopping the American return to the Philippines. The battle of Leyte Gulf, fought from 23 to 26 October, is counted the largest naval battle of the Second World War, with over 200,000 sailors engaged. Japan's plan used a nearly empty carrier force as a lure and sent two surface fleets at the Leyte landings through the Sibuyan Sea, San Bernardino Strait and Surigao Strait. The Americans had two fleets under separate chains of command, and that split, with failures in communication, nearly let Kurita's battleships reach the transports. This story follows the four engagements in order: the Sibuyan Sea, Surigao Strait, off Samar and Cape Engaño.""",
        outcome="Allied victory: the Japanese surface fleet was broken, the Leyte beachheads were secure and Japan's loss of the Philippines became inevitable.",
        uncertainty="""All ship tracks and fleet positions are reconstructed from times and named waters in the account: the Center Force, Southern Force, Northern Force and Third Fleet routes, and the Taffy 3 and Seventh Fleet positions. The Leyte landing area is a rough hull, not a mapped front. Sources differ on details such as how Fusō sank, and accounts of the losses vary; the ship counts given follow Morison's list. The Ozawa article dates Ozawa's carrier strike (76 planes against Sherman's group) to the morning of 24 October, the Leyte Gulf article (75 planes) to dawn on the 25th; the story follows the latter. Why Kurita turned north is disputed: his report cites carriers reported to the north, while Clifton Sprague held that he was taking too much damage. The Wikidata point for the battle (125.355, 10.37) is a single mark for a battle spread across the Philippines. Shima's second Southern Force group is not shown.""",
        legend=[{"swatch": "#b91c1c", "label": "Japanese fleets (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "American fleets (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Leyte landing area", "style": "fill"}],
        sources=[{"title": "Battle of Leyte Gulf - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Leyte_Gulf", "kind": "web"},
                 {"title": "Jisaburō Ozawa - Wikipedia", "url": "https://en.wikipedia.org/wiki/Jisabur%C5%8D_Ozawa", "kind": "web"}],
        sides=[{"id": "us", "name": "United States and Allies", "color": "#1d4ed8", "polity": {"name": US[0], "wikidata": US[1]}},
               {"id": "jp", "name": "Empire of Japan", "color": "#b91c1c", "polity": {"name": JP[0], "wikidata": JP[1]}}],
        units=[{"id": "kurita", "side": "jp", "kind": "fleet", "label": "Center Force (Kurita)"},
               {"id": "nishimura", "side": "jp", "kind": "fleet", "label": "Southern Force (Nishimura)"},
               {"id": "ozawa", "side": "jp", "kind": "fleet", "label": "Northern Force (Ozawa)"},
               {"id": "tf38", "side": "us", "kind": "fleet", "label": "Third Fleet, Task Force 38"},
               {"id": "seventh", "side": "us", "kind": "fleet", "label": "Seventh Fleet"},
               {"id": "oldendorf", "side": "us", "kind": "fleet", "label": "Oldendorf's battle line"},
               {"id": "taffy3", "side": "us", "kind": "fleet", "label": "Taffy 3"}],
        features=features,
    )
