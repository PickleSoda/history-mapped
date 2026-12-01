"""Iran–Iraq War, 1980–1988 — map story builder (schema 3, war).
Sources: the Wikipedia article "Iran–Iraq War" (sections read through `research`), plus Wikidata for the linked subjects.
Anchors: towns and islands from OSM/Wikidata points (places tool), Iran Air Flight 655 from its P625.
Reconstructed: every advance arrow, the invasion axes, the sea lane, and all hand-made regions (hulls around named places).

SUPPORT:
invasion: Iran–Iraq War > Background; 1980: Iraqi invasion
khorramshahr-1980: Iran–Iraq War > First Battle of Khorramshahr
stalled: Iran–Iraq War > Iraqi advance stalls
khuzestan-1982: Iran–Iraq War > Operation Fath ol-Mobin; Operation Beit ol-Moqaddas
khorramshahr-1982: Iran–Iraq War > Second Battle of Khorramshahr
dawn-1983: Iran–Iraq War > Operation Before the Dawn; Dawn Operations
marshes-1984: Iran–Iraq War > Battle of the Marshes
tanker-war: Iran–Iraq War > Attacks on shipping
badr-1985: Iran–Iraq War > Operation Badr; Attacks on cities
faw-1986: Iran–Iraq War > First Battle of al-Faw
karbala-1987: Iran–Iraq War > Karbala-5 (Sixth Battle of Basra)
faw-1988: Iran–Iraq War > Second Battle of al-Faw; Operation Praying Mantis; Operation Praying Mantis > lead
tawakalna-1988: Iran–Iraq War > Tawakalna ala Allah operations; Iran Air Flight 655; Tawakalna ala Allah Operations > lead; Renewed offensives into Iran
ceasefire-1988: Iran–Iraq War > Iran accepts the ceasefire; Operation Mersad and end of the war; Operation Mersad > lead
"""
from pipeline.map_stories.geo import merge_rings, offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

BAGHDAD = (44.387, 33.306)
BASRA = (47.809, 30.495)
KHORR = (48.178, 30.433)
ABADAN = (48.259, 30.364)
AHVAZ = (48.679, 31.323)
DEZFUL = (48.403, 32.378)
SUSANG = (48.188, 31.557)
MEHRAN = (46.167, 33.124)
QASR = (45.580, 34.516)
AMARAH = (47.150, 31.850)
FAW = (48.472, 29.974)
QURNA = (47.43, 31.0)
MAJNOON = (47.630, 31.089)
KHARG = (50.312, 29.254)
LARAK = (56.361, 26.856)
KUWAIT = (47.973, 29.380)
TEHRAN = (51.390, 35.689)
SHALAM = (48.046, 30.502)
DEHLORAN = (47.267, 32.691)
HAJ = (44.94, 36.66)
SARDASHT = (45.480, 36.155)
SULAY = (45.433, 35.55)
KERMAN = (47.074, 34.324)
FLIGHT = (56.045, 26.668)
ISLAM = (46.47, 34.11)
SARPOL = (45.87, 34.46)
MUSIAN = (47.375, 32.522)
BOSTAN = (47.987, 31.722)
PIRAN = (45.142, 36.694)
# Ground the two armoured divisions held, "bounded by Khorramshahr, Ahvaz, Susangerd and Musian";
# kept east of the border, without Ahvaz (never taken) or Abadan (besieged, never taken).
IQHOLD80 = merge_rings(hull(KHORR, SUSANG, BOSTAN, km=5), hull(SUSANG, BOSTAN, MUSIAN, km=5))
IQHOLD82 = hull(KHORR, SHALAM, km=4)

IRAN = ("Iran", "Q794")
IRAQ = ("Ba'athist Iraq", "Q3108185")

INV_S = [BASRA, (48.10, 30.50), KHORR, (48.17, 31.0), SUSANG]
INV_C = [(45.90, 33.10), MEHRAN]
INV_Q = [(45.30, 34.35), QASR]
ADV82 = [AHVAZ, SUSANG, (48.20, 30.95), KHORR]
MARSH = [(47.85, 31.55), (47.75, 31.30), MAJNOON]
BADR = [MAJNOON, (47.45, 31.20), (47.35, 31.30)]
LANE = [(48.40, 29.50), (49.50, 28.80), (50.40, 28.00), (51.50, 27.00), (53.00, 26.90),
        (55.00, 26.20), (56.60, 26.50), (57.50, 25.60)]


def build() -> dict:
    st = Story()

    st.step("invasion", "Iraq crosses the border", "September 1980",
            """On 22 September 1980 the Iraqi air force struck ten Iranian airfields; it failed to cripple Iran's air force, whose aircraft sat largely in hardened shelters. The next day Iraqi ground forces attacked on three axes along a front of about 644 km. Four divisions went into Khuzestan to cut the Shatt al-Arab off from the rest of Iran, and two more entered across the northern and central border. Saddam hoped the attack would bring down Iran's new government, or at least end its calls for his overthrow, and Iraq planned to retake the eastern bank of the Shatt al-Arab ceded in the 1975 Algiers Agreement. Hoped-for risings by Khuzestan's Arabs did not happen.""",
            date=when(1980, 9, end=(1980, 9)),
            entities=[ent(*IRAN, role="invaded state", show=True), ent(*IRAQ, role="invader", show=True),
                      ent("Saddam Hussein", "Q1316", role="Iraqi president"),
                      ent("Ruhollah Khomeini", "Q38823", role="Iranian leader"),
                      ent("1975 Algiers Agreement", "Q321865", role="border settlement Iraq wished to undo")])
    st.state("invs", active=True); st.state("invc", active=True); st.state("invq", active=True)
    st.put("iqs", start=list(BASRA), at=[48.10, 30.50], move="advance"); conj(st)
    st.put("iqc", start=[45.90, 33.10], at=list(MEHRAN), move="advance"); conj(st)
    st.put("ir", at=list(AHVAZ))

    st.step("khorramshahr-1980", "The fight for Khorramshahr", "September–October 1980",
            """The battle for Khorramshahr began on 22 September. Iraqi mechanised divisions advanced on the city in a crescent and were slowed by Iranian air attacks and Revolutionary Guard troops; the Iranians flooded the marshes, forcing the Iraqis onto narrow strips of land. By 30 September the Iraqis had cleared the outskirts, and an assault into the city the next day was repelled. A second offensive on 14 October led the Iranians to begin withdrawing. By 24 October most of the city was taken and the Iranians had crossed the Karun River. The battle left around 7,000 dead on each side, and Abadan was besieged.""",
            date=when(1980, 9, end=(1980, 10)),
            entities=[ent(*IRAN, show=True), ent(*IRAQ, show=True)])
    st.put("iqs", at=list(KHORR), move="advance"); conj(st)
    st.put("ir", at=[48.22, 30.46])
    st.state("iqhold", active=True, area=IQHOLD80)
    st.state("khorramshahr", active=True, state="captured", by="iq")

    st.step("stalled", "The Iraqi advance stalls", "November–December 1980",
            """Khorramshahr had cost the Iraqis time that let Iran deploy its forces more widely. In November Saddam ordered an advance towards Dezful and Ahvaz, but the offensive was badly damaged by Iranian militias and air power, and Iran's air force struck Iraqi supply depots and fuel stocks. On 28 November Iran launched Operation Morvarid, an air and sea attack which destroyed 80 percent of Iraq's navy. Iraq's strategic reserves were depleted, and on 7 December Saddam announced that Iraq was going on the defensive.""",
            date=when(1980, 11, end=(1980, 12)),
            entities=[ent(*IRAN, show=True), ent(*IRAQ, show=True)])
    st.put("iqs", at=[48.15, 31.45], move="advance"); conj(st)
    st.put("ir", at=list(AHVAZ), move="march"); conj(st)

    st.step("khuzestan-1982", "Iran retakes Khuzestan", "March–May 1982",
            """Iran's next major offensive, Operation Fath ol-Mobin in March 1982, surprised the Iraqis: helicopters landed behind their lines, silenced artillery and captured a headquarters, and Iraqi forces were driven from Shush, Dezful and Ahvaz. In April Operation Beit ol-Moqaddas followed, with 70,000 Revolutionary Guard and Basij members striking on several axes including Bostan, Susangerd and the west bank of the Karun. Within a month Iran had cleared the Susangerd area, and the Iraqis fell back to the Karun, holding only Khorramshahr and a few outlying areas. Most of Khuzestan was recaptured.""",
            date=when(1982, 3, end=(1982, 5)),
            entities=[ent(*IRAN, show=True), ent(*IRAQ, show=True)])
    st.put("ir", at=list(SUSANG), move="advance"); conj(st)
    st.put("iqs", at=list(KHORR), move="retreat", via=[(48.19, 31.0)]); conj(st)
    st.state("adv82", active=True)
    st.state("iqhold", area=IQHOLD82)

    st.step("khorramshahr-1982", "Iran retakes Khorramshahr", "May 1982",
            """In the early hours of 23 May 1982 Iranian forces began their drive on Khorramshahr across the Karun River, led by the 77th Khorasan division with tanks, the Revolutionary Guard and Basij. After air strikes and heavy artillery they crossed the river, took bridgeheads and attacked towards the city. In less than 48 hours the Iraqi defence collapsed and 19,000 Iraqis surrendered. 10,000 Iraqis were killed or wounded at Khorramshahr and the Iranians suffered 30,000 casualties; across all of Operation Beit ol-Moqaddas, 33,000 Iraqi soldiers were captured.""",
            date=when(1982, 5, end=(1982, 5)),
            entities=[ent(*IRAN, show=True), ent(*IRAQ, show=True)])
    st.put("ir", at=list(KHORR), move="advance"); conj(st)
    st.put("iqs", at=list(KHORR), state="routed")
    st.state("khorramshahr", state="recovered")
    st.state("iqhold", active=False)
    st.state("invs", active=False); st.state("invc", active=False); st.state("invq", active=False)

    st.step("dawn-1983", "Fighting in the centre and north", "1983",
            """After 1982 Iraq stayed mostly on the defensive while Iran launched more than 70 offensives. In February 1983 Operation Before the Dawn sent 200,000 Revolutionary Guardsmen at Amarah in an attempt to reach the highways joining northern and southern Iraq; hills, forests and river torrents stalled it. Operation Dawn-1 pushed west from Dezful that month. In July Dawn-2, with Kurdish support, took the Iraqi town of Haj Omran. In September Dawn-4 advanced from Marivan and Sardasht towards Sulaymaniyah and was stopped 15 km into Iraq. By the end of 1983 an estimated 120,000 Iranians and 60,000 Iraqis had been killed.""",
            date=when(1983, 2, end=(1983, 9)),
            entities=[ent(*IRAN, show=True), ent(*IRAQ, show=True), ent("Sulaymaniyah", "Q191204", role="threatened by Dawn-4")])
    st.hide("iqs")
    st.hide("ir")
    st.put("irc", start=list(DEZFUL), at=[47.55, 32.05], move="advance"); conj(st)
    st.put("iqs", start=list(BASRA), at=list(BASRA), state="ready")
    st.put("irn", start=list(PIRAN), at=list(HAJ), move="advance"); conj(st)
    st.state("adv82", active=False)

    st.step("marshes-1984", "The battle of the marshes", "February–March 1984",
            """From 15 February 1984 Iran attacked the Iraqi Second Army Corps, 250,000 against 250,000, hoping to cut the Basra–Baghdad highway. Iraq had left the marshlands north of Basra largely unreinforced. In Operation Kheibar from 24 February, Iranian infantry crossed the Hawizeh Marshes in boats and helicopters and took Majnoon Island by 27 February, though Iraq shot down 49 of 50 helicopters carrying Guard troops. Reaching open ground near Qurna, the Iranians met Iraqi counterattacks including mustard gas and fell back into the marshes, holding the island. At least 20,000 Iranians died in the marsh battles.""",
            date=when(1984, 2, end=(1984, 3)),
            entities=[ent(*IRAN, show=True), ent(*IRAQ, show=True)])
    st.put("irc", at=list(MAJNOON), move="advance", via=[(47.75, 31.55)]); conj(st)
    st.put("iqs", at=list(QURNA), move="advance"); conj(st)
    st.state("marsh", active=True)

    st.step("tanker-war", "The tanker war", "1984",
            """The tanker war began when Iraq attacked oil infrastructure at Kharg Island in early 1984 and declared that ships bound to or from Iranian ports in the northern Gulf were liable to attack. Iran answered on 13 May 1984 by hitting a Kuwaiti tanker carrying Iraqi oil near Bahrain, and on 16 May a Saudi tanker. Iran limited its retaliation to Iraqi shipping and left the Strait of Hormuz open, attacking tankers carrying Iraqi oil from Kuwait and later those of any Gulf state supporting Iraq. Iran moved its shipping port to Larak Island and relied on Revolutionary Guard speedboats and on frigates that stopped ships suspected of trading with Iraq.""",
            date=when(1984, 5, end=(1984, 6)),
            entities=[ent(*IRAN, show=True), ent(*IRAQ, show=True)],
            camera={"center": [52.5, 27.8], "zoom": 5.0})
    st.state("lane", active=True); st.hide("irn"); st.hide("iqc")
    st.put("tanker", start=list(KUWAIT), at=[57.5, 25.6], move="sail", via=LANE[:-1]); conj(st)
    st.put("boats", at=[56.0, 26.4])

    st.step("badr-1985", "Operation Badr and the war of the cities", "March 1985",
            """Operation Badr began on 11 March 1985, with 100,000 Iranian troops and 60,000 in reserve, again aimed at the Baghdad–Basra highway. Iran broke through north of Qurna on 14 March, crossed the Tigris on pontoon bridges and took part of Highway 6. Iraq replied with chemical attacks on the Iranian positions and an air and missile campaign against twenty to thirty Iranian population centres, including Tehran. Iraqi counterattacks, supported by helicopters, retook the highway. Casualties were put at 10,000 to 12,000 Iraqi and 15,000 Iranian.""",
            date=when(1985, 3, end=(1985, 3)),
            entities=[ent(*IRAN, show=True), ent(*IRAQ, show=True)])
    st.state("lane", active=False)
    st.hide("tanker"); st.hide("boats")
    st.put("irc", at=[47.35, 31.30], move="advance", via=[(47.45, 31.20)]); conj(st)
    st.state("badr", active=True)

    st.step("faw-1986", "Iran takes al-Faw", "February 1986",
            """On 10–11 February 1986 Iran launched Operation Dawn 8, sending 30,000 Revolutionary Guard and Basij men to take the al-Faw peninsula, Iraq's only land on the Persian Gulf. After a feint at Basra, an amphibious force landed at the foot of the peninsula, brushed aside several thousand poorly trained Popular Army troops and bridged the Shatt al-Arab. The peninsula fell after about 24 hours of fighting. Iraqi counteroffensives from 12 and 24 February failed, and an Iranian push towards Umm Qasr in March failed for want of armour. Casualties by then were 17,000 Iraqi and 30,000 Iranian.""",
            date=when(1986, 2, end=(1986, 3)),
            entities=[ent(*IRAN, show=True), ent(*IRAQ, show=True)],
            camera={"center": [48.2, 30.5], "zoom": 7.0})
    st.hide("irc"); st.hide("iqc")
    st.hide("iqs")
    st.put("irf", start=[48.65, 30.15], at=list(FAW), move="landing"); conj(st)
    st.state("fawhold", active=True, area=hull(FAW, (48.42, 30.12), (48.35, 30.02), km=4))
    st.state("badr", active=False); st.state("marsh", active=False)

    st.step("karbala-1987", "Karbala-5 and the Gulf", "1987",
            """In early 1987 Iran tried to take Basra in Operation Karbala-5, the Sixth Battle of Basra, the biggest battle of the war, known for its heavy casualties. Iranian forces crossed the border and took the eastern part of Basra Governorate, but the operation ended in stalemate. In the Gulf, the American Operation Earnest Will began in July 1987 and ran to September 1988. Since late 1982 Iraq had relied on defence in depth: static defences bled Iranian attacks and channelled them into pockets, where air and artillery attacks pinned them down for counterattacks by tanks and mechanised infantry.""",
            date=when(1987, end=(1987, 7)),
            entities=[ent(*IRAN, show=True), ent(*IRAQ, show=True), ent("Operation Earnest Will", "Q1687078", role="US Gulf operation from July 1987")],
            camera={"center": [48.2, 30.6], "zoom": 7.0})
    st.put("ir", start=[48.15, 30.55], at=[47.95, 30.58], move="advance", state="engaged"); conj(st)
    st.state("basraeast", active=True, area=hull(SHALAM, (47.95, 30.62), (47.92, 30.78), km=8))

    st.step("faw-1988", "Iraq retakes al-Faw", "April 1988",
            """On 17 April 1988 Iraq launched Operation Ramadan Mubarak against the 15,000 Basij troops on the al-Faw peninsula. After an artillery and air barrage with mustard and nerve gas as well as conventional explosives, helicopters landed Iraqi commandos behind Iranian lines while the main force attacked from the front. Within 48 hours the peninsula was cleared of Iranian forces, and Iraq celebrated the day as Faw Liberation Day. On 18 April the US Navy launched Operation Praying Mantis against Iran after a warship was damaged by a mine; the attack destroyed, damaged or sank two Iranian oil platforms, two frigates, a fast-attack craft, several armed boats and two fighter jets. These defeats nudged Iran's leaders towards ending the war.""",
            date=when(1988, 4, end=(1988, 4)),
            entities=[ent(*IRAN, show=True), ent(*IRAQ, show=True),
                      ent("Operation Praying Mantis", "Q2026308", role="US attack on Iranian naval targets, 18 April 1988")],
            camera={"center": [48.3, 30.4], "zoom": 7.0})
    st.hide("irf")
    st.put("iqs", start=list(BASRA), at=list(FAW), move="attack", via=[(48.10, 30.20)], state="ready"); conj(st)
    st.state("fawhold", active=False)

    st.step("tawakalna-1988", "The Tawakalna ala Allah operations", "May–July 1988",
            """Iraq launched the first of five Tawakalna ala Allah operations on 25 May 1988 with one of the largest artillery barrages in history, along with chemical weapons. Dry marshes let tanks bypass Iranian fortifications and take Shalamcheh in under ten hours. On 25 June Iraqi forces retook Majnoon Island in about eight hours. Later operations were near Amarah and Khaneqan, and by 12 July Iraq held Dehloran with 2,500 prisoners. Stephen Pelletiere wrote that the operations destroyed Iran's military machine. On 3 July the USS Vincennes shot down Iran Air Flight 655, killing all 290 aboard.""",
            date=when(1988, 5, end=(1988, 7)),
            entities=[ent(*IRAN, show=True), ent(*IRAQ, show=True),
                      ent("Tawakalna ala Allah Operations", "Q7689201", role="Iraqi offensives"),
                      ent("Iran Air Flight 655 shootdown", "Q743060", role="airliner shot down 3 July")],
            camera={"center": [51.5, 29.5], "zoom": 4.6})
    st.put("iqs", at=list(MAJNOON), move="attack", via=[SHALAM]); conj(st)
    st.put("iqc", start=list(AMARAH), at=list(DEHLORAN), move="attack", state="ready"); conj(st)
    st.hide("ir")
    st.state("basraeast", active=False)
    st.state("flight655", active=True)

    st.step("ceasefire-1988", "Ceasefire and Operation Mersad", "July–August 1988",
            """In mid-1988 Saddam threatened a new invasion and attacks on Iranian cities with weapons of mass destruction; shortly afterwards Iraqi aircraft bombed the town of Oshnavieh with poison gas, killing and wounding over 2,000 civilians. On 14 July Rafsanjani ordered a retreat from Haj Omran. Persuaded by Rafsanjani and others, Khomeini accepted Resolution 598 on 20 July, and it took effect on 8 August. On 26 July the People's Mojahedin, supported by the Iraqi army and Iraqi air power, launched Operation Forough Javidan (Eternal Light) into Iran, taking Qasr-e Shirin and other towns and reaching 145 km deep; the popular uprising they expected did not come. Iran's counter-attack, Operation Mersad, defeated them at Kerend-e Gharb on 29 July and drove them out of Qasr-e Shirin and Sarpol-e Zahab on 31 July, though the Mojahedin said they had withdrawn voluntarily.""",
            date=when(1988, 7, end=(1988, 8)),
            entities=[ent(*IRAN, show=True), ent(*IRAQ, show=True),
                      ent("Akbar Hashemi Rafsanjani", "Q186111", role="urged the ceasefire"),
                      ent("Operation Mersad", "Q2059536", role="Iranian counter-offensive against the Mojahedin, July 1988")],
            camera={"center": [46.5, 34.3], "zoom": 6.0})
    st.hide("iqs"); st.hide("iqc")
    st.put("irn", start=list(HAJ), at=list(PIRAN), move="retreat", state="ready")
    st.put("mek", start=list(QASR), at=list(ISLAM), move="advance", via=[SARPOL]); conj(st)
    st.state("mekzone", active=True, area=hull(QASR, ISLAM, SARPOL, km=8))

    features = [
        city("baghdad", BAGHDAD, "Baghdad", name="Baghdad", kind="city"),
        city("tehran", TEHRAN, "Tehran", name="Tehran", kind="city"),
        city("basra", BASRA, "Basra", name="Basra", kind="city"),
        city("khorramshahr", KHORR, "Khorramshahr", name="Khorramshahr", kind="port"),
        city("abadan", ABADAN, "Abadan", name="Abadan", kind="port"),
        city("ahvaz", AHVAZ, "Ahvaz", name="Ahvaz", kind="city"),
        city("dezful", DEZFUL, "Dezful", name="Dezful", kind="city"),
        city("amarah", AMARAH, "Amarah", name="Amarah", kind="city"),
        city("faw", FAW, "al-Faw", name="al-Faw", kind="port"),
        city("kharg", KHARG, "Kharg Island", name="Kharg Island", kind="port"),
        city("larak", LARAK, "Larak Island", name="Larak Island", kind="port"),
        city("kuwait", KUWAIT, "Kuwait City", name="Kuwait City", kind="port"),
        city("qasr", QASR, "Qasr-e Shirin", name="Qasr-e Shirin", kind="town"),
        city("majnoon", MAJNOON, "Majnoon Island", name="Majnoon Island", kind="site"),
        site("flight655", FLIGHT, "Iran Air Flight 655 shot down, 3 July 1988", "Iran Air Flight 655 shootdown", "Q743060"),
        march("invs", "Iraqi southern axis, September 1980", chain(INV_S), side="iq", route_kind="campaign"),
        march("invc", "Iraqi central axis to Mehran", chain(INV_C), side="iq", route_kind="campaign"),
        march("invq", "Iraqi axis to Qasr-e Shirin", chain(INV_Q), side="iq", route_kind="campaign"),
        march("adv82", "Iranian advance in Khuzestan, 1982", chain(ADV82), side="ir", route_kind="campaign"),
        march("marsh", "Iranian crossing of the Hawizeh Marshes, 1984", chain(MARSH), side="ir", route_kind="campaign"),
        march("badr", "Operation Badr, 1985", chain(BADR), side="ir", route_kind="campaign"),
        march("lane", "Gulf shipping lane to Hormuz", sea_chain(LANE), route_kind="trade"),
        region("iqhold", "extent", "Iraqi-held ground in south-western Iran", IQHOLD80, side="iq"),
        region("fawhold", "extent", "Iranian-held al-Faw, 1986–88", hull(FAW, (48.42, 30.12), (48.35, 30.02), km=4), side="ir"),
        region("basraeast", "extent", "Iranian gains east of Basra, 1987", hull(SHALAM, (47.95, 30.62), (47.92, 30.78), km=8), side="ir"),
        region("mekzone", "extent", "Mojahedin advance, July 1988", hull(QASR, ISLAM, SARPOL, km=8), side="mek"),
    ]
    for f in features:
        if f.get("id") in ("iqhold", "fawhold", "basraeast", "mekzone"):
            f["conjectural"] = True

    return st.doc(
        schema=3, slug="iraniraq-war", kind="war",
        entity={"name": "Iran–Iraq War", "wikidata": "Q82664"},
        title="The Iran–Iraq War, 1980–1988", date_label="1980–1988", year=1980,
        period={"start": {"year": 1980, "month": 9}, "end": {"year": 1988, "month": 8}},
        camera={"center": [48.5, 31.5], "zoom": 5.4},
        intro="""The Iran–Iraq War began with the Iraqi invasion of Iran in September 1980 and ended with a United Nations-brokered ceasefire in August 1988. Iraq's president Saddam Hussein wanted to stop Ruhollah Khomeini exporting Iran's revolution, to retake the eastern bank of the Shatt al-Arab ceded in 1975, and to displace Iran as the leading Gulf power. Iraq expected a decisive victory over a revolutionary Iran in turmoil, but the invasion stalled by December 1980. The war involved large-scale trench warfare, deliberate attacks on civilians, including Iraqi chemical attacks, and a struggle over Gulf shipping. Encyclopædia Britannica puts the number killed on both sides at perhaps 500,000, and the war ended roughly where it began.""",
        outcome="Both states accepted a ceasefire, effective August 1988. The war ended inconclusively, with no permanent border changes and perhaps 500,000 dead, by Encyclopædia Britannica's estimate; most Western analysts saw no winner, while some saw Iraq as the victor for its April–July 1988 successes.",
        uncertainty="""Every arrow, the three invasion axes, the Hawizeh Marshes crossing, the Badr line, the Gulf shipping lane and the regions (Iraqi-held south-western Iran, Faw, east of Basra, the Mojahedin advance) are reconstructions from named places, not traced fronts. Unit positions are schematic. Casualty figures are contested, and both governments manipulated them. Estimates of Iranian military dead run from about 200,000 to 600,000. Iran's own figure for its war deaths is 200,000–220,000, and conservative Western estimates put the number at up to 262,000; the Iraqi government claimed that 800,000 Iranians were killed in action. Iraqi dead are estimated at 105,000–200,000 killed, while other estimates of Iraqi military dead run to 500,000. Encyclopædia Britannica puts the number killed on both sides at perhaps 500,000, with Iran suffering the greatest losses. Estimates made by April 1988 put the dead at 150,000–340,000 Iraqis and 450,000–730,000 Iranians, and shortly after the war Iran was thought to have lost more than a million dead. Resolution 598 took effect on 8 August 1988, and peace was restored by 20 August. Accounts differ on when the Tawakalna ala Allah series began: with the attack of 25 May 1988 east of Basra, or with the retaking of al-Faw on 17 April. The US first said the Vincennes was in international waters; Iran says it was in Iranian waters, and Admiral William Crowe later acknowledged that it was in Iranian territorial waters.""",
        legend=[{"swatch": "#b91c1c", "label": "Iraqi axis or area (reconstructed)", "style": "line"},
                {"swatch": "#15803d", "label": "Iranian advance or area (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Gulf shipping lane", "style": "line"}],
        sources=[{"title": "Iran–Iraq War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Iran%E2%80%93Iraq_War", "kind": "web"}],
        sides=[{"id": "ir", "name": "Iran", "color": "#15803d", "polity": {"name": IRAN[0], "wikidata": IRAN[1]}},
               {"id": "iq", "name": "Iraq", "color": "#b91c1c", "polity": {"name": IRAQ[0], "wikidata": IRAQ[1]}},
               {"id": "mek", "name": "People's Mojahedin", "color": "#d97706"},
               {"id": "gulf", "name": "Gulf shipping", "color": "#1d4ed8"}],
        units=[{"id": "iqs", "side": "iq", "kind": "army", "label": "Iraqi southern forces"},
               {"id": "iqc", "side": "iq", "kind": "army", "label": "Iraqi central forces"},
               {"id": "ir", "side": "ir", "kind": "army", "label": "Iranian forces"},
               {"id": "irc", "side": "ir", "kind": "army", "label": "Iranian central force"},
               {"id": "irn", "side": "ir", "kind": "army", "label": "Iranian and Kurdish northern force"},
               {"id": "irf", "side": "ir", "kind": "army", "label": "Iranian Faw force"},
               {"id": "mek", "side": "mek", "kind": "army", "label": "Mojahedin army"},
               {"id": "tanker", "side": "gulf", "kind": "merchant_ship", "label": "Tanker carrying Iraqi oil"},
               {"id": "boats", "side": "ir", "kind": "fleet", "label": "Revolutionary Guard speedboats"}],
        features=features,
    )
