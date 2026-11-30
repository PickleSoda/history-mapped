"""Bosnian War, 1992-1995 (and its settlement to 1996) — map story builder (schema 3, war).
Sources: the Wikipedia articles Bosnian War, Siege of Sarajevo, Srebrenica massacre and Dayton Agreement,
read through `brief` and `research`.
Anchors: towns from OpenStreetMap-based `places` (checked within 1 km of the town centre) and the P625 of Sarajevo,
Srebrenica, Tuzla and Doboj. Reconstructed: the Serb-held area of 1992-95 and the area retaken in autumn 1995 (schematic
hulls around named towns), the unit positions and every march line."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site
from shapely.geometry import Polygon
from shapely.ops import unary_union

SARAJEVO = (18.4131, 43.8564)
PALE = (18.5696, 43.8141)
SREBRENICA = (19.2953, 44.1063)
ZVORNIK = (19.1028, 44.3854)
VISEGRAD = (19.2941, 43.7864)
FOCA = (18.7744, 43.5059)
GORAZDE = (18.9759, 43.6684)
ZEPA = (19.1324, 43.9535)
BIJELJINA = (19.2175, 44.7574)
PRIJEDOR = (16.7124, 44.9801)
BANJA_LUKA = (17.1918, 44.7721)
BIHAC = (15.8690, 44.8147)
TUZLA = (18.6749, 44.5393)
DOBOJ = (18.0850, 44.7325)
JAJCE = (17.2712, 44.3397)
VITEZ = (17.7915, 44.1508)
MOSTAR = (17.8077, 43.3436)
KNIN = (16.1994, 44.0409)
GORNJI_VAKUF = (17.5794, 43.9401)
KUPRES = (17.2775, 43.9928)
DONJI_VAKUF = (17.3950, 44.1445)       # (OSM)
DRVAR = (16.3846, 44.3741)
KLJUC = (16.7762, 44.5333)
LIVNO = (17.0042, 43.8259)
CAPLJINA = (17.7050, 43.1134)
BEOGRAD = (20.4457, 44.8153)
ZAGREB = (15.9773, 45.8131)
GRAHOVO = (16.3640, 44.1795)   # Bosansko Grahovo (OSM)
KRUPA = (16.1577, 44.8824)     # Bosanska Krupa (OSM)
GLAMOC = (16.8499, 44.0450)
SIPOVO = (17.0853, 44.2809)
SANSKI_MOST = (16.6657, 44.7652)
PETROVAC = (16.3687, 44.5544)  # Bosanski Petrovac
AHMICI = (17.8401, 44.1438)    # east of Vitez (OSM)
MARKALE = (18.4234, 43.8590)   # Markale market (OSM)
SREBRENICA_SOUTH = (19.3000, 44.0200)  # southern edge of the enclave, where the July 1995 attack began (reconstructed)
WINTER_END = (16.8000, 43.9600)        # about 20 km up the Livno field from Livno (reconstructed)
LOZNICA = (19.2238, 44.5309)           # Serbia, across the Drina from Zvornik (OSM)
MOKRA_GORA = (19.5031, 43.7898)        # Serbia, east of Višegrad (OSM)
PRIBOJ = (19.5258, 43.5829)            # Serbia, the nearest Serbian town to Foča (OSM)
GORAZDE_E = (19.0600, 43.6800)         # besiegers' lines about 7 km east of Goražde (reconstructed)
GORAZDE_NEAR = (19.0100, 43.6720)      # about 3 km from the town, the April 1994 push (reconstructed)
DERVENTA = (17.9070, 44.9767)          # (OSM)
MODRICA = (18.3011, 44.9565)           # (OSM)
# Cutters that keep the Serb-held areas inside Bosnia: Serbia beyond the Drina (OSM river points, Bijeljina to Skelani),
# then a line west of Perućac, Zaovine, Mokra Gora and Priboj; Croatia beyond the Sava (OSM river points, Gradiška to Brčko).
SERBIA_SIDE = [(19.30, 44.90), (19.338, 44.749), (19.242, 44.616), (19.186, 44.577), (19.133, 44.527), (19.12, 44.504),
               (19.151, 44.451), (19.147, 44.415), (19.11, 44.397), (19.103, 44.373), (19.114, 44.345), (19.132, 44.315),
               (19.169, 44.282), (19.222, 44.27), (19.295, 44.27), (19.341, 44.245), (19.357, 44.184), (19.419, 44.145),
               (19.494, 44.116), (19.509, 44.083), (19.524, 43.99), (19.44, 43.957), (19.33, 43.90), (19.32, 43.80),
               (19.38, 43.77), (19.38, 43.40), (20.5, 43.40), (20.5, 45.6), (19.30, 45.6)]
CROATIA_SIDE = [(17.0, 45.22), (17.25, 45.147), (17.6, 45.106), (17.864, 45.045), (18.114, 45.082), (18.32, 45.102),
                (18.475, 45.063), (18.692, 45.041), (18.731, 44.993), (18.758, 44.928), (18.797, 44.886), (18.85, 44.855),
                (18.984, 44.85), (19.064, 44.861), (19.103, 44.884), (19.30, 44.90), (19.30, 45.6), (17.0, 45.6)]


def _poly(*rings):
    return unary_union([Polygon(r).buffer(0) for r in rings])


def _area(geom):
    """A shapely (multi)polygon as a region `area`: one open ring, or a list of them."""
    polys = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
    rings = [[[round(x, 4), round(y, 4)] for x, y in p.exterior.coords[:-1]] for p in polys]
    return rings[0] if len(rings) == 1 else rings

def build() -> dict:
    st = Story()
    BIH = ("Republic of Bosnia and Herzegovina", "Q1274468")
    RS = ("Republika Srpska", "Q16761250")
    HB = ("Croatian Republic of Herzeg-Bosnia", "Q334731")
    HR = ("Croatia", "Q224")
    FRY = ("Federal Republic of Yugoslavia", "Q838261")
    RSK = ("Republic of Serbian Krajina", "Q211853")
    NATO = ("NATO", "Q7184")

    # 1
    st.step("referendum", "Referendum and first clashes", "February – April 1992", """The republic of Bosnia and Herzegovina, home to Bosniaks (44 percent), Serbs (32.5) and Croats (17), held an independence referendum on 29 February and 1 March 1992. Bosnian Serb representatives boycotted it and rejected the result, having already proclaimed their own Serb republic on 9 January. On 3 March Izetbegović declared Bosnia and Herzegovina independent in the Bosnian parliament. On 3 April the Battle of Kupres began between the JNA and a combined force of the Croatian army and the HVO, and ended in a JNA victory. The war is most commonly dated from 6 April, the day the United States and the European Community recognised Bosnia and Herzegovina.""",
            date=when(1992, 2, end=(1992, 4)), camera={"center": [17.9, 44.2], "zoom": 7.0},
            entities=[ent(*BIH, role="declared independence", show=True), ent(*RS, role="proclaimed by Bosnian Serb leaders", show=True),
                      ent("Yugoslav People's Army", "Q272110", role="army in Bosnia"), ent("Alija Izetbegović", "Q183848", role="president of Bosnia"),
                      ent("Radovan Karadžić", "Q123923", role="Bosnian Serb leader")])
    st.state("sarajevo", active=True)
    st.put("serb-west", at=list(KUPRES))
    st.put("hvo", at=[KUPRES[0] - 0.12, KUPRES[1] - 0.04])
    st.put("arbih-sar", at=list(SARAJEVO))
    st.state("kupres", active=True, state="contested")

    # 2
    st.step("drina", "Sarajevo besieged, the Drina towns fall", "April 1992", """Serb forces began shelling Sarajevo on 6 April, and the city stayed under siege until 29 February 1996. In the next two days Serb forces crossed the Drina from Serbia and besieged the Bosniak-majority towns of Zvornik, Višegrad and Foča. After the capture of Zvornik, Bosnian Serb troops killed several hundred Bosniaks and forced tens of thousands to flee. Prijedor was taken over by Serbs on 30 April. Within months Serb forces had seized the Bosniak-majority towns along the Drina and Sava rivers and expelled their Muslim population, in the ethnic cleansing that marked the Bosnian Serb campaign.""",
            date=when(1992, 4, end=(1992, 4)),
            entities=[ent(*RS, role="seized the Drina towns", show=True), ent(*FRY, role="backed the Bosnian Serb side", show=True),
                      ent("Siege of Sarajevo", "Q175653", role="began"), ent(*BIH, role="defended", show=True)])
    st.put("serb-east", start=list(MOKRA_GORA), at=list(VISEGRAD), move="advance")
    conj(st)
    st.put("serb-west", at=list(PRIJEDOR))
    st.put("serb-sarajevo", at=list(PALE))
    st.hide("hvo")
    st.state("route-zvornik", active=True, line=chain([LOZNICA, ZVORNIK]))
    st.state("route-visegrad", active=True, line=chain([MOKRA_GORA, VISEGRAD]))
    st.state("route-foca", active=True, line=chain([PRIBOJ, FOCA]))
    for f in ("zvornik", "visegrad", "foca", "prijedor"):
        st.state(f, active=True, state="captured", by="serb")
    st.state("siege-sarajevo", active=True)
    st.state("serb-held", active=True)
    st.state("serb-drina", active=True)

    # 3
    st.step("jna-exit", "The JNA leaves, the VRS is formed", "May – August 1992", """On 20 May the Bosnian presidency declared the JNA an occupation force, two days after an agreement on its evacuation. Much of its Bosnian Serb personnel and weaponry passed to the new Army of Republika Srpska under General Ratko Mladić. UN Secretary-General Boutros-Ghali attributed the shelling of Sarajevo in late May to Mladić, and Resolution 757 imposed sanctions on 30 May. A ceasefire of 20 June, meant to let the UN take over Sarajevo airport for humanitarian flights, was broken as both sides fought for the ground between the city and the airport. In June the Bosnian Serbs started Operation Corridor in northern Bosnia against HV–HVO forces, to secure a road between Belgrade, Banja Luka and Knin, and the VRS took Modriča, Derventa and Odžak between 28 June and 12 July. Elsewhere Bosnian forces retook Srebrenica under Naser Orić, and the VRS besieged Goražde from May to August.""",
            date=when(1992, 5, end=(1992, 8)),
            entities=[ent(*RS, role="VRS formed", show=True), ent("Ratko Mladić", "Q93167", role="VRS commander"),
                      ent("Yugoslav People's Army", "Q272110", role="withdrew"), ent(*BIH, role="admitted to the UN on 22 May", show=True)])
    st.put("serb-east", at=list(GORAZDE_E), move="advance")
    st.put("intl", at=[SARAJEVO[0] - 0.08, SARAJEVO[1] - 0.04])
    st.state("gorazde", active=True, state="contested")
    st.state("srebrenica", active=True, state="held")
    st.state("serb-corridor", active=True)
    st.state("tuzla", active=True)

    # 4
    st.step("late1992", "Strains between Croat and Bosniak forces", "September – November 1992", """Bosniak and Croat forces fought the VRS together, but under two commands, and local clashes multiplied in central Bosnia. In September the ARBiH broke the siege of Goražde. On 18 October a dispute at Novi Travnik grew into fighting, and on 23 October a battle began at Prozor that ended in an HVO victory. On 29 October the VRS captured Jajce, defended by both the HVO and ARBiH; around 20,000 Bosniak refugees went to the Travnik area and Croat refugees to Herzegovina and Croatia. Tuđman and Izetbegović agreed on a joint command on 1 November.""",
            date=when(1992, 9, end=(1992, 11)),
            entities=[ent(*HB, role="Bosnian Croat entity", show=True), ent(*BIH, role="government", show=True),
                      ent("Franjo Tuđman", "Q183703", role="president of Croatia"), ent("Croat–Bosniak War", "Q1069736", role="approaching")])
    st.put("serb-west", at=list(JAJCE), move="advance")
    st.put("hvo", at=[JAJCE[0] + 0.08, JAJCE[1] - 0.05])
    st.put("arbih-c", at=[JAJCE[0] + 0.1, JAJCE[1] + 0.03])
    st.state("jajce", active=True, state="captured", by="serb")
    st.state("gorazde", state="held")

    # 5
    st.step("early1993", "Peace plans and the Safe Areas", "January – June 1993", """On 7 January the ARBiH's Srebrenica unit attacked Kravica near Bratunac, and the Vance-Owen plan, presented that month, proposed ten autonomous provinces; it was rejected in a referendum on 15–16 May. The UN tribunal was set up by Resolution 827 on 25 May, and NATO began Operation Deny Flight in April. On 6 May Resolution 824 declared Sarajevo, Goražde, Srebrenica, Tuzla, Žepa and Bihać safe areas, and Resolution 836 in June authorised force to protect them. In early January the HVO and the ARBiH clashed at Gornji Vakuf, and the fighting spread to Busovača later that month.""",
            date=when(1993, 1, end=(1993, 6)),
            entities=[ent(*BIH, role="safe areas declared", show=True), ent(*NATO, role="Deny Flight")])
    st.put("hvo", at=[GORNJI_VAKUF[0] - 0.05, GORNJI_VAKUF[1]], move="march")
    st.put("arbih-c", at=[GORNJI_VAKUF[0] + 0.05, GORNJI_VAKUF[1]], move="march")
    for f in ("gorazde", "srebrenica", "tuzla", "bihac", "zepa"):
        st.state(f, active=True, state="held")
    st.state("sarajevo", state="held")

    # 6
    st.step("croat-bosniak", "The Croat–Bosniak War", "April – November 1993", """In April the clashes grew into open war in the Lašva Valley and northern Herzegovina. On 16 April HVO units attacked Ahmići, east of Vitez, and killed more than 100 Bosniak civilians; in the Kordić and Čerkez case the ICTY concluded that the Croat leadership had planned to cleanse Bosniaks from the Lašva Valley. That day ARBiH troops killed 15 Croat civilians and 7 prisoners at Trusina. Mostar, divided by mid-April into an HVO-held west and an ARBiH-held east, came under artillery fire from 9 May, and both sides ran prison camps. In June the ARBiH took Travnik and Kakanj, in late July Bugojno, and in September launched Operation Neretva '93. On 29 August Izetbegović rejected a plan giving Bosnian Serbs 52 percent of the land.""",
            date=when(1993, 4, end=(1993, 11)),
            entities=[ent("Croat–Bosniak War", "Q1069736", role="main theatre"), ent(*HB, role="HVO-held area", show=True),
                      ent("Mate Boban", "Q36111", role="Herzeg-Bosnia leader"), ent("Enver Hadžihasanović", "Q3822621", role="ARBiH 3rd Corps commander")])
    st.put("hvo", at=list(VITEZ), move="attack")
    st.put("arbih-c", at=[VITEZ[0] + 0.1, VITEZ[1] + 0.05], move="attack")
    st.state("vitez", active=True, state="contested")
    st.state("mostar", active=True, state="contested")
    st.state("ahmici", active=True, state="contested")

    # 7
    st.step("markale1", "Markale, the Washington Agreement", "February – March 1994", """On 5 February a shell struck the Markale market in Sarajevo, killing 68 and wounding 144, the siege's deadliest single attack. NATO authorised air strikes and set an ultimatum for removing heavy weapons around the city; the first casualty-free day followed on 12 February. A ceasefire signed on 23 February ended the Croat–Bosniak War, and on 28 February NATO jets shot down four Serb aircraft over central Bosnia. The Washington Agreement, signed on 18 March, created the Federation of Bosnia and Herzegovina and renewed the Croat–Bosniak alliance.""",
            date=when(1994, 2, end=(1994, 3)),
            entities=[ent("Washington Agreement", "Q1378244", role="signed 18 March", show=False), ent(*NATO, role="air strikes authorised"),
                      ent("Rasim Delić", "Q463856", role="ARBiH chief of staff"), ent(*BIH, role="party to the Washington Agreement", show=True)])
    st.put("intl", at=list(SARAJEVO), move="march")
    st.state("vitez", state="held")
    st.state("mostar", state="held")
    st.state("markale", active=True)

    # 8
    st.step("gorazde94", "Goražde, embargo and Winter '94", "April – December 1994", """On 10–11 April NATO aircraft struck a Serb command post near Goražde, the alliance's first air strikes. Serbs took 150 UN personnel hostage, and Bosnian lines at Goražde broke on 15 April. On 3 November the HVO and ARBiH retook Kupres, and on 29 November the Croatian army and the HVO opened Operation Winter '94 in the south-west, taking around 200 square kilometres and threatening the main supply route between Republika Srpska and Knin. The aim of relieving the Bihać pocket was not achieved. On 12–13 November the US unilaterally lifted the arms embargo against the Bosnian government.""",
            date=when(1994, 4, end=(1994, 12)),
            entities=[ent(*NATO, role="first air strikes", show=False), ent(*HR, role="Operation Winter '94", show=True),
                      ent(*RSK, role="Serb-held Croatia", show=True)])
    st.put("serb-east", at=list(GORAZDE_NEAR), move="attack")
    conj(st)
    st.put("intl", at=list(GORAZDE), move="march")
    st.put("hv", start=list(LIVNO), at=list(WINTER_END), move="advance")
    conj(st)
    st.put("hvo", at=list(KUPRES), move="advance")
    conj(st)
    st.put("arbih-w", at=list(BIHAC))
    st.state("kupres", state="held")
    st.state("bihac", state="contested")
    st.state("route-winter", active=True, line=chain([LIVNO, (16.9000, 43.8800), WINTER_END]))

    # 9
    st.step("srebrenica", "Srebrenica and Žepa", "May – July 1995", """On 25 May NATO bombed VRS positions at Pale; the VRS then shelled all the safe areas, including Tuzla, and about 70 civilians were killed. On 27 May there was a clash at the Vrbanja bridge in Sarajevo. On 11 July VRS forces under Ratko Mladić occupied the Srebrenica safe area; the Dutch UNPROFOR contingent failed to prevent its capture and the massacre that followed. VRS units under Mladić, joined by the Scorpions paramilitary unit, killed more than 8,000 Bosniak men and boys, and 25,000 to 30,000 Bosniaks, mainly women and children, were forcibly moved out. The ICTY (Krstić, 2004) and the ICJ (2007) ruled it genocide. On 25 July the VRS launched Operation Stupčanica 95 against Žepa and took the town, ending a siege that had lasted since 1992.""",
            date=when(1995, 5, end=(1995, 7)),
            entities=[ent("Srebrenica massacre", "Q170334", role="July 1995"), ent("Ratko Mladić", "Q93167", role="VRS commander"),
                      ent(*RS, role="VRS operations", show=True)])
    st.put("serb-east", at=[SREBRENICA[0] + 0.02, SREBRENICA[1] - 0.03])
    st.put("intl", at=[SREBRENICA[0] - 0.05, SREBRENICA[1] + 0.04])
    st.state("srebrenica", state="captured", by="serb")
    st.state("zepa", state="captured", by="serb")
    st.state("srebrenica-massacre", active=True)
    st.state("route-srebrenica", active=True, line=chain([SREBRENICA_SOUTH, SREBRENICA, ZEPA]))

    # 10
    st.step("storm", "Operation Storm and the Split Agreement", "July – August 1995", """The Split Agreement of 22 July between Tuđman and Izetbegović brought a joint HV-HVO offensive, Operation Summer '95, which took Glamoč and Bosansko Grahovo and isolated Knin from Republika Srpska. On 4 August the Croatian army launched Operation Storm, which effectively dissolved the Republic of Serbian Krajina. The Bosniak–Croat alliance now held the initiative and began taking much of western Bosnia from the VRS.""",
            date=when(1995, 7, end=(1995, 8)),
            entities=[ent(*HR, role="Operation Storm", show=True), ent(*RSK, role="dissolved", show=True), ent(*HB, role="allied with the ARBiH", show=True)])
    st.put("hv", at=list(KNIN), move="attack", via=[GRAHOVO])
    st.state("knin", active=True, state="captured", by="hvo")
    st.state("route-summer", active=True, line=chain([LIVNO, GRAHOVO, KNIN]))
    conj(st)

    # 11
    st.step("deliberate-force", "Markale again, Deliberate Force, western Bosnia", "August – October 1995", """On 28 August a VRS mortar attack on the Markale market killed 43. NATO began Operation Deliberate Force on 30 August, with UNPROFOR artillery, and suspended it on 14 September for a heavy-weapons withdrawal around Sarajevo. On the ground, the HV-HVO took over 2,500 square kilometres in Operation Mistral 2, including Jajce, Šipovo and Drvar, while the ARBiH's Operation Sana took Bosanska Krupa, Bosanski Petrovac, Ključ and Sanski Most. A 60-day ceasefire began on 12 October.""",
            date=when(1995, 8, end=(1995, 10)),
            entities=[ent(*NATO, role="Operation Deliberate Force", show=True), ent(*BIH, role="Operation Sana", show=True),
                      ent(*RS, role="lost ground in the west", show=True)])
    st.put("hv", at=list(JAJCE), move="attack", via=[GRAHOVO, DRVAR])
    st.put("hvo", at=[JAJCE[0] - 0.1, JAJCE[1] - 0.08], move="attack", via=[LIVNO])
    conj(st)
    st.put("arbih-w", at=list(KLJUC), move="attack", via=[KRUPA])
    conj(st)
    st.put("intl", at=[SARAJEVO[0] - 0.08, SARAJEVO[1] - 0.04])
    st.put("serb-west", at=list(BANJA_LUKA), move="retreat")
    st.state("jajce", state="captured", by="hvo")
    st.state("retaken", active=True)
    st.state("taken-sana", active=True)
    st.state("route-sana", active=True, line=chain([BIHAC, KRUPA, KLJUC]))
    st.state("route-mistral", active=True, line=chain([GRAHOVO, DRVAR, JAJCE]))

    # 12
    st.step("dayton", "Talks at Dayton", "November – December 1995", """Peace talks opened at Dayton, Ohio, on 1 November. The agreement was initialled there on 21 November and formally signed in Paris on 14 December. It kept Bosnia and Herzegovina as one sovereign state composed of two parts, the Federation of Bosnia and Herzegovina and the largely Serb-populated Republika Srpska, and a NATO-led Implementation Force of 80,000 was deployed to enforce the peace. The accords have been praised for establishing a lasting peace and criticised for creating an unduly complex system of government and for entrenching ethnic cleansing.""",
            date=when(1995, 11, end=(1995, 12)),
            entities=[ent("Dayton Agreement", "Q190315", role="initialled at Dayton, Ohio"), ent("Slobodan Milošević", "Q47139", role="Serbian president"),
                      ent(*BIH, role="party", show=True), ent(*RS, role="party", show=True), ent(*NATO, role="implementation force")])
    st.note(list(SARAJEVO), "Dayton: initialled in Ohio 21 Nov, signed in Paris 14 Dec", "event")

    # 13
    st.step("after", "End of the siege and the war's toll", "1996", """The siege of Sarajevo ended on 29 February 1996, after 1,425 days. Herzeg-Bosnia was abolished in 1996, and the Office of the High Representative oversaw the civilian side of the peace agreement. The ICTY was set up by the UN in 1993; according to legal experts, by early 2008 it had convicted 45 Serbs, 12 Croats and 4 Bosniaks of war crimes connected with the Balkan wars of the 1990s. The Research and Documentation Center's final count, in 2012, was 101,040 dead or missing, and the UNHCR stated that more than 2.2 million people had fled their homes, at the time the largest displacement in Europe since the Second World War. Whether the war was a civil war or a war of aggression by Serbia and Croatia remains debated.""",
            date=when(1996, 2, end=(1996, 12)),
            entities=[ent("Siege of Sarajevo", "Q175653", role="ended 29 February 1996"), ent("Bosnia and Herzegovina", "Q225", role="state continued"), ent("Republika Srpska", "Q11196", role="entity of the state")])
    st.state("siege-sarajevo", state="recovered")
    st.state("sarajevo", state="recovered")

    outside = _poly(SERBIA_SIDE, CROATIA_SIDE)
    # the north-west, with the Sana towns the ARBiH took from the VRS in 1995 (narrow round Bosanska Krupa, the Bihać pocket)
    # and the ground north of Livno that Operation Winter '94 took from the VRS; cut back between Jajce and Kupres so that
    # Bugojno (seized by the ARBiH in late July 1993) stays outside and Donji Vakuf (VRS-held in June 1993) inside
    wide_nw = _poly(hull(BANJA_LUKA, PRIJEDOR, KRUPA, PETROVAC, DRVAR, GRAHOVO, KUPRES, km=8),
                    hull(BANJA_LUKA, PRIJEDOR, KLJUC, KUPRES, km=20), hull(GLAMOC, KUPRES, km=12))
    north_west = wide_nw.intersection(_poly(hull(BANJA_LUKA, PRIJEDOR, KRUPA, PETROVAC, DRVAR, GRAHOVO, KUPRES, km=8),
                                            hull(BANJA_LUKA, PRIJEDOR, KLJUC, JAJCE, km=20), hull(GLAMOC, KUPRES, km=12),
                                            hull(JAJCE, DONJI_VAKUF, KUPRES, km=5)))
    features = [
        city("sarajevo", SARAJEVO, "Sarajevo", name="Sarajevo", qid="Q11194", kind="city"),
        city("srebrenica", SREBRENICA, "Srebrenica", name="Srebrenica", qid="Q156053", kind="town"),
        city("tuzla", TUZLA, "Tuzla", name="Tuzla", qid="Q174684", kind="city"),
        city("gorazde", GORAZDE, "Goražde", name="Goražde", kind="town"),
        city("zepa", ZEPA, "Žepa", name="Žepa", kind="village"),
        city("bihac", BIHAC, "Bihać", name="Bihać", kind="town"),
        city("zvornik", ZVORNIK, "Zvornik", name="Zvornik", kind="town"),
        city("visegrad", VISEGRAD, "Višegrad", name="Višegrad", kind="town"),
        city("foca", FOCA, "Foča", name="Foča", kind="town"),
        city("prijedor", PRIJEDOR, "Prijedor", name="Prijedor", kind="town"),
        city("jajce", JAJCE, "Jajce", name="Jajce", kind="town"),
        city("vitez", VITEZ, "Vitez", name="Vitez", kind="town"),
        city("mostar", MOSTAR, "Mostar", name="Mostar", kind="city"),
        city("knin", KNIN, "Knin", name="Knin", kind="town"),
        city("ahmici", AHMICI, "Ahmići", name="Ahmići", kind="village"),
        site("kupres", KUPRES, "Battle of Kupres, 3 April 1992", "Battle of Kupres", None),
        site("markale", MARKALE, "Markale market, Sarajevo", "Markale", None),
        site("siege-sarajevo", (18.3564, 43.8475), "Siege of Sarajevo, 1992–96", "Siege of Sarajevo", "Q175653"),
        site("srebrenica-massacre", (19.3, 44.1), "Srebrenica massacre, July 1995", "Srebrenica massacre", "Q170334"),
        march("route-zvornik", "Serb forces cross the Drina from Serbia to Zvornik, April 1992 (reconstructed)", chain([LOZNICA, ZVORNIK]), route_kind="campaign"),
        march("route-visegrad", "Serb forces cross from Serbia to Višegrad, April 1992 (reconstructed)", chain([MOKRA_GORA, VISEGRAD]), route_kind="campaign"),
        march("route-foca", "Serb forces from Serbia to Foča, April 1992 (reconstructed)", chain([PRIBOJ, FOCA]), route_kind="campaign"),
        march("route-winter", "Operation Winter '94 up the Livno field (reconstructed)", chain([LIVNO, (16.9000, 43.8800), WINTER_END]), route_kind="campaign"),
        march("route-srebrenica", "VRS attack on Srebrenica from the south, then Žepa (reconstructed)", chain([SREBRENICA_SOUTH, SREBRENICA, ZEPA]), route_kind="campaign"),
        march("route-summer", "Operation Summer '95 and Storm axis (reconstructed)", chain([LIVNO, GRAHOVO, KNIN]), route_kind="campaign"),
        march("route-sana", "Operation Sana (reconstructed)", chain([BIHAC, KRUPA, KLJUC]), route_kind="campaign"),
        march("route-mistral", "Operation Mistral 2 (reconstructed)", chain([GRAHOVO, DRVAR, JAJCE]), route_kind="campaign"),
        region("serb-held", "extent", "Serb-held north-west, 1992–95 (schematic)", _area(north_west), side="serb"),
        region("serb-drina", "extent", "Serb-held Drina valley and Pale, 1992–95 (schematic)",
               _area(_poly(hull(BIJELJINA, ZVORNIK, VISEGRAD, FOCA, km=18), hull(PALE, VISEGRAD, FOCA, km=6)).difference(outside)), side="serb"),
        region("serb-corridor", "extent", "Serb-held northern Bosnia after Operation Corridor, from June 1992 (schematic)",
               _area(_poly(hull(BANJA_LUKA, DERVENTA, MODRICA, DOBOJ, km=8), hull(MODRICA, BIJELJINA, km=5)).difference(outside)), side="serb"),
        region("retaken", "front", "Taken by the HV and HVO, July–October 1995 (schematic)",
               _area(_poly(hull(GRAHOVO, GLAMOC, SIPOVO, JAJCE, DRVAR, km=12)).intersection(north_west)), side="hvo"),
        region("taken-sana", "front", "Taken by the ARBiH in Operation Sana, 1995 (schematic)",
               _area(_poly(hull(KRUPA, SANSKI_MOST, KLJUC, PETROVAC, km=12)).intersection(north_west)), side="bih"),
    ]
    return st.doc(
        schema=3, slug="bosnian-war", kind="war",
        entity={"name": "Bosnian War", "wikidata": "Q181533"},
        title="The Bosnian War, 1992–1995", date_label="1992–1996", year=1992,
        period={"start": {"year": 1992, "month": 2}, "end": {"year": 1996, "month": 12}},
        camera={"center": [17.9, 44.2], "zoom": 6.2},
        intro="""The Bosnian War was fought in Bosnia and Herzegovina from 1992 to 1995 as part of the breakup of Yugoslavia. After the republic's independence referendum of 29 February and 1 March 1992, which Bosnian Serb representatives boycotted, Bosnian Serb forces led by Radovan Karadžić, supported by Slobodan Milošević's Serbia and supplied by the Yugoslav People's Army, seized about 70 percent of the territory in a campaign marked by ethnic cleansing. The republic's army, mostly Bosniak, and the Croatian Defence Council fought them, then each other in 1993, until a ceasefire in February 1994 and the Washington Agreement that March. The siege of Sarajevo and the Srebrenica genocide of July 1995 became the war's best known events. It ended with the Dayton Accords.""",
        outcome="Military stalemate and the Dayton Agreement: one state of two entities, over 101,000 dead or missing by the RDC count, and a NATO-led force.",
        uncertainty="""The Serb-held areas (north-west; Drina valley and Pale; a northern strip joining them, from the towns taken in Operation Corridor in 1992) and the areas taken in 1995 are schematic outlines around named towns, covering only part of the roughly 70 percent Bosnian Serb forces seized; the Drina area does not cut out the government-held enclaves of Srebrenica, Žepa and Goražde, and the north-western one also covers Jajce before its fall in October 1992 and Kupres after November 1994. Every march line and unit position is a reconstruction. Death counts differ: the RDC gives 101,040 dead or missing (2012), a 2010 study for the ICTY prosecutors a minimum of 89,186 and a probable 104,732, and estimates of total casualties have ranged from 25,000 to 329,000. The war's nature is disputed: civil war, or a war of aggression by Serbia and Croatia. The ICJ (2007) found genocide only at Srebrenica, cleared Serbia of direct responsibility, and found that it failed to prevent and punish the genocide. The war's start is dated 22 March (Glenny), 2 April (Gallagher) or, most commonly, 6 April 1992, and the siege of Sarajevo is dated from 5 April. Bosnia's declaration of independence is dated 3 March 1992, when Izetbegović made it in parliament, and also 1 March, the referendum's second day. The ICTY's early-2008 tally of 45 Serbs, 12 Croats and 4 Bosniaks convicted is given both for the war in Bosnia alone and, by legal experts, for all the Balkan wars of the 1990s.""",
        legend=[{"swatch": "#b91c1c", "label": "Bosnian Serb forces and area", "style": "fill"},
                {"swatch": "#15803d", "label": "Army of the Republic of Bosnia and Herzegovina", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "HVO and Croatian forces", "style": "fill"},
                {"swatch": "#64748b", "label": "UNPROFOR and NATO", "style": "dot"}],
        sources=[{"title": "Bosnian War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Bosnian_War", "kind": "web"},
                 {"title": "Siege of Sarajevo — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Sarajevo", "kind": "web"},
                 {"title": "Srebrenica massacre — Wikipedia", "url": "https://en.wikipedia.org/wiki/Srebrenica_massacre", "kind": "web"},
                 {"title": "Dayton Agreement — Wikipedia", "url": "https://en.wikipedia.org/wiki/Dayton_Agreement", "kind": "web"},
                 {"title": "Siege of Žepa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_%C5%BDepa", "kind": "web"}],
        sides=[{"id": "serb", "name": "Bosnian Serb forces (JNA, then VRS)", "color": "#b91c1c", "polity": {"name": RS[0], "wikidata": RS[1]}},
               {"id": "bih", "name": "Army of the Republic of Bosnia and Herzegovina", "color": "#15803d", "polity": {"name": BIH[0], "wikidata": BIH[1]}},
               {"id": "hvo", "name": "HVO and Croatian army", "color": "#1d4ed8", "polity": {"name": HB[0], "wikidata": HB[1]}},
               {"id": "intl", "name": "UNPROFOR and NATO", "color": "#64748b", "polity": {"name": NATO[0], "wikidata": NATO[1]}}],
        units=[{"id": "serb-west", "side": "serb", "kind": "army", "label": "JNA / VRS, west"},
               {"id": "serb-east", "side": "serb", "kind": "army", "label": "JNA / VRS, east (Drina)"},
               {"id": "serb-sarajevo", "side": "serb", "kind": "army", "label": "Serb forces besieging Sarajevo"},
               {"id": "arbih-sar", "side": "bih", "kind": "army", "label": "ARBiH, Sarajevo"},
               {"id": "arbih-c", "side": "bih", "kind": "army", "label": "ARBiH, central Bosnia"},
               {"id": "arbih-w", "side": "bih", "kind": "army", "label": "ARBiH, Bihać pocket"},
               {"id": "hvo", "side": "hvo", "kind": "army", "label": "HVO"},
               {"id": "hv", "side": "hvo", "kind": "army", "label": "Croatian army (HV)"},
               {"id": "intl", "side": "intl", "kind": "army", "label": "UNPROFOR and NATO"}],
        features=features,
    )
