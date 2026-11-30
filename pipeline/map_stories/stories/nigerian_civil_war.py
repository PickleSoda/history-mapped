"""Nigerian Civil War, 1967-1970 — map story builder (schema 3, war).
Sources: the Wikipedia article "Nigerian Civil War" (Breakaway, War, Biafra surrounded, End of the war, Legacy sections),
read through `brief` and `research`.
Anchors: towns from OpenStreetMap-derived `places` points (Wikidata P625 where the brief lists one).
Reconstructed: all army movements and arrows, the extent of the Biafran-held area at each stage, the Niger crossings."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

LAGOS = (3.394, 6.455)
ORE = (4.877, 6.746)
BENIN = (5.622, 6.333)
ASABA = (6.730, 6.186)
ONITSHA = (6.802, 6.146)
ONITSHA_E = (6.9, 6.13)  # hull vertex east of Onitsha, so the shading stays off federal-held Asaba
ONITSHA_FRONT = (7.02, 6.10)  # hull vertex from 1968, so the shading stays off federal-held Onitsha (taken March 1968)
ENUGU = (7.514, 6.450)
NSUKKA = (7.393, 6.856)
OGOJA = (8.802, 6.658)
UMUAHIA = (7.492, 5.532)
OWERRI = (7.034, 5.490)
ABA = (7.365, 5.113)
PORT_HARCOURT = (7.019, 4.768)
BONNY = (7.175, 4.434)
CALABAR = (8.337, 4.980)
KWALE = (6.427, 5.697)
ULI = (6.867, 5.783)
FORCADOS = (5.440, 5.362)
ABAKALIKI = (8.113, 6.321)
MAKURDI = (8.538, 7.731)
KADUNA = (7.436, 10.518)
KANO = (8.522, 11.994)
ABURI = (-0.175, 5.847)
ABIDJAN = (-4.016, 5.320)
ABEOKUTA = (3.348, 7.161)
IBADAN = (3.897, 7.378)
# Biafra's Niger Delta west of the Onitsha–Bonny line (the Rivers State of 1967; today's Rivers and Bayelsa),
# drawn as small hulls so the shading follows the Niger and the Forcados and stays off the Mid-West
NIGER_E = (6.70, 5.78)  # east bank of the Niger between Onitsha and Ndoni
NIGER_FORK = (6.50, 5.30)  # where the Forcados leaves the Niger
SAGBAMA_S = (6.15, 5.08)  # south of the Forcados, clear of Patani and Bomadi
EKEREMOR = (5.75, 5.06)
W_DELTA = (5.50, 4.95)
AKASSA = (6.07, 4.33)
BRASS = (6.24, 4.31)
DELTA_E = (6.95, 4.45)  # coast west of Bonny, so the shading stays off Bonny Island once it has fallen

SEA_LAGOS_BONNY = [LAGOS, (4.0, 5.7), (5.0, 4.9), (5.8, 4.15), (6.5, 4.0), BONNY]
SEA_BONNY_CALABAR = [BONNY, (7.9, 4.2), (8.4, 4.45), (8.36, 4.75), CALABAR]
LEG_MW = [ONITSHA, ASABA, BENIN, ORE]
LEG_N = [(7.55, 7.35), NSUKKA, ENUGU]

NIGERIA = ("Nigeria", "Q1033")
BIAFRA = ("Biafra", "Q178469")
BENIN_REP = ("Republic of Benin (1967)", "Q1108659")
UK = ("United Kingdom", "Q145")
USSR = ("Soviet Union", "Q15180")
GOWON = ("Yakubu Gowon", "Q354695")
OJUKWU = ("Chukwuemeka Odumegwu Ojukwu", "Q380670")


def with_delta(main: list, east: tuple) -> list:
    """`main` joined to the Biafran-held delta, which meets the coast at `east` (Bonny, later Port Harcourt)."""
    return merge_rings(main,
                       hull(ONITSHA_E, NIGER_E, NIGER_FORK, east, km=6),
                       hull(NIGER_FORK, SAGBAMA_S, AKASSA, BRASS, DELTA_E, east, km=6),
                       hull(SAGBAMA_S, EKEREMOR, W_DELTA, AKASSA, km=6))


def build() -> dict:
    st = Story()

    st.step("aburi", "Aburi and the road to secession", "January 1967",
            """The war grew out of the events of 1966: a January coup in which northern leaders including Prime Minister Abubakar Tafawa Balewa were killed, a counter-coup in July that brought Yakubu Gowon to power, and pogroms in the North from June to October, estimated to have killed 10,000 to 30,000 Igbo and to have driven one to two million people to flee to the Eastern Region. In January 1967 Gowon and Colonel Ojukwu, military governor of the East, met for talks at Aburi in Ghana. The two sides later gave different accounts of what had been agreed: Ojukwu accused the federal government of going back on its promises, and the federal government accused him of distortion and half-truths.""",
            date=when(1967, 1, end=(1967, 3)),
            camera={"center": [5.5, 8.0], "zoom": 4.6},
            entities=[ent(*NIGERIA, role="federation under military rule", show=True),
                      ent(*GOWON, role="head of the federal military government"),
                      ent(*OJUKWU, role="military governor of the Eastern Region"),
                      ent("Abubakar Tafawa Balewa", "Q335684", role="prime minister killed in January 1966")])
    st.state("aburi", active=True)
    st.state("kano", active=True)
    st.state("kaduna", active=True)
    st.state("makurdi", active=True)
    st.state("lagos", active=True)
    st.state("enugu", active=True)
    st.note((7.75, 11.1), "Pogroms in the North, June–October 1966", "event")

    st.step("secession", "Twelve states and the Republic of Biafra", "27–30 May 1967",
            """On 27 May 1967 Gowon proclaimed twelve states, dividing the Eastern Region into three. The Igbo, concentrated in East Central State, would lose control of most of the petroleum, which lay in the other two. On 30 May Ojukwu declared independence and renamed the Eastern Region the Republic of Biafra. The federal government placed an embargo on shipping to and from Biafra, at first excluding oil tankers; it extended the embargo to oil after Shell-BP agreed to pay royalties to Biafra. Only five states formally recognised Biafra: Tanzania, Gabon, Ivory Coast, Zambia and Haiti.""",
            date=when(1967, 5, end=(1967, 6)),
            camera={"center": [7.6, 6.0], "zoom": 6.2},
            entities=[ent(*BIAFRA, role="declared independence on 30 May", show=True),
                      ent(*NIGERIA, role="federal government", show=True),
                      ent(*UK, role="supplied heavy weapons to Nigeria"),
                      ent("BP", "Q152057", role="joint owner, with Shell, of Shell-BP, which paid Biafra royalties")])
    st.state("bia", active=True, area=with_delta(hull(NSUKKA, OGOJA, CALABAR, BONNY, ONITSHA_E, km=15), BONNY))
    st.state("portharcourt", active=True)
    st.state("calabar", active=True)
    st.state("onitsha", active=True)
    st.state("umuahia", active=True)

    st.step("north", "The federal advance from the north", "July 1967",
            """The war began on 6 July 1967. A federal northern command in two brigades advanced on the Ogugu–Nsukka road and on the Gakem–Obudu–Ogoja road; the first brigade had taken its objectives by 10 July and the second had captured Gakem, Obudu and Ogoja by 12 July. Towards the end of July federal troops and marines took Bonny Island in the Niger Delta, with its Shell-BP facilities. Egypt sent six Ilyushin Il-28 bombers with Egyptian crews; the bombing of Red Cross hospitals, schools and marketplaces helped win Biafra international sympathy.""",
            date=when(1967, 7), camera={"center": [7.7, 6.0], "zoom": 6.4},
            entities=[ent(*NIGERIA, role="federal offensive", show=True), ent(*BIAFRA, show=True),
                      ent("Egypt", "Q170468", role="sent Il-28 bombers (United Arab Republic)")])
    st.state("bia", area=with_delta(hull(ENUGU, ABAKALIKI, CALABAR, PORT_HARCOURT, ONITSHA_E, km=12), PORT_HARCOURT))
    st.state("rnorth", active=True, line=chain(LEG_N[:2]))
    st.put("fed1", start=list(LEG_N[0]), at=list(NSUKKA), move="advance")
    st.put("fed2", start=[8.9, 7.0], at=list(OGOJA), move="advance")
    conj(st)
    st.put("biamain", at=list(ENUGU))
    st.put("fed3", start=list(LAGOS), at=list(BONNY), move="sail", via=SEA_LAGOS_BONNY[1:-1])
    conj(st)
    st.state("bonny", active=True, state="captured", by="fed")
    st.state("ogoja", active=True, state="captured", by="fed")

    st.step("midwest", "Biafra crosses the Niger", "9–21 August 1967",
            """On 9 August Biafran forces crossed the Niger into the Mid-Western State. Led by Victor Banjo, a Yoruba officer with the rank of brigadier in the Biafran army, they passed through Benin City and advanced westward until 21 August, when they were stopped at Ore, 210 km from Lagos. There was little resistance, partly because many soldiers posted in the Mid-West were Igbo from that region. Gowon declared total war and asked Colonel Murtala Mohammed to form a 2nd Infantry Division. By one count the federal army grew from 7,000 men in summer 1967 to 200,000 by spring 1969; another puts its 1967 strength at 85,000 to 150,000.""",
            date=when(1967, 8, end=(1967, 8)), camera={"center": [5.8, 6.4], "zoom": 6.6},
            entities=[ent(*BIAFRA, role="offensive into the Mid-West", show=True), ent(*NIGERIA, show=True),
                      ent("Murtala Mohammed", "Q373628", role="formed the 2nd Infantry Division")])
    st.state("rmw", active=True, line=chain(LEG_MW))
    st.put("biaw", start=list(ONITSHA), at=list(ORE), move="advance", via=[ASABA, BENIN])
    conj(st)
    st.state("benincity", active=True, state="captured", by="bia")
    st.state("ore", active=True)
    st.state("bia", area=with_delta(hull(ENUGU, ABAKALIKI, CALABAR, PORT_HARCOURT, ONITSHA, BENIN, ORE, km=12), PORT_HARCOURT))
    st.note(ORE, "Stopped at Ore, 21 August", "event")

    st.step("benin", "The Mid-West retaken", "September 1967",
            """As federal forces retook the Mid-West, the Biafran military administrator declared it the Republic of Benin on 19 September; it ceased to exist the next day. Accounts of the recapture of Benin City differ: federal troops reached it later on 19 September by one account, entered it the following day by another, and retook it on 22 September by a third. Judgements of the occupation differ too. In one view the Biafrans achieved their main purpose of tying down as many federal troops as they could; in another the occupation failed to achieve its objectives, turned non-Igbo residents against the secessionist cause and was used by the federal government to justify escalating the war. Gowon also launched an offensive from the Niger Delta into the riverine area, using much of the Lagos Garrison under Colonel Benjamin Adekunle to form the 3rd Infantry Division, later renamed the 3rd Marine Commando.""",
            date=when(1967, 9), camera={"center": [5.9, 6.2], "zoom": 6.6},
            entities=[ent(*BENIN_REP, role="declared 19 September, ended next day"), ent(*NIGERIA, show=True),
                      ent("Benjamin Adekunle", "Q4888183", role="commanded the 3rd Infantry Division")])
    st.put("fedw", start=list(LAGOS), at=list(BENIN), move="advance", via=[ORE])
    conj(st)
    st.put("biaw", at=list(ONITSHA), move="retreat", via=[BENIN, ASABA])
    conj(st)
    st.state("benincity", state="captured", by="fed")
    st.state("bia", area=with_delta(hull(ENUGU, ABAKALIKI, CALABAR, PORT_HARCOURT, ONITSHA, km=12), PORT_HARCOURT))
    st.state("rmw", line=chain(LEG_MW))

    st.step("enugu", "Enugu falls; the Niger and Calabar", "October 1967",
            """The federal 1st Division captured Enugu on 4 October. Ojukwu moved his government to Umuahia, deeper in Igbo territory. The 2nd Division took Asaba, where soldiers under Murtala Mohammed carried out a mass killing of 700 civilians. The first attempt to cross the Niger to Onitsha, on 12 October, cost the federal army over 5,000 men killed, wounded, captured or missing, and three crossings failed in the month. On 17 October Adekunle's forces invaded Calabar, which Colonel Ogi surrendered about 20 October. Many Nigerians had hoped that Enugu's fall would end the Igbo traditional elite's support for secession; it did not.""",
            date=when(1967, 10), camera={"center": [7.5, 5.9], "zoom": 6.7},
            entities=[ent(*NIGERIA, show=True), ent(*BIAFRA, role="capital moved to Umuahia", show=True)])
    st.put("fed1", at=list(ENUGU), move="advance")
    st.put("fedw", at=list(ASABA), move="advance")
    st.put("fed3", start=list(BONNY), at=list(CALABAR), move="sail", via=SEA_BONNY_CALABAR[1:-1])
    conj(st)
    st.put("biamain", at=list(UMUAHIA), move="retreat")
    st.state("rnorth", line=chain(LEG_N))
    st.state("rfed3", active=True, line=sea_chain(SEA_LAGOS_BONNY, SEA_BONNY_CALABAR))
    st.state("enugu", state="captured", by="fed")
    st.state("calabar", state="captured", by="fed")
    st.state("bia", area=with_delta(hull(UMUAHIA, ABAKALIKI, ONITSHA_E, PORT_HARCOURT, ABA, km=18), PORT_HARCOURT))
    st.note(ASABA, "Asaba: about 700 civilians killed", "death")

    st.step("ph1968", "Port Harcourt and the shrinking enclave", "March–June 1968",
            """In March 1968, after several failed river crossings, the 2nd Division under Murtala Mohammed took Onitsha across the Niger. A federal offensive from April to June 1968 began to close the ring around Biafra, with advances on the two northern fronts. Port Harcourt was captured on 19 May 1968. With Enugu, Bonny, Calabar and Port Harcourt taken, the outside world was left in no doubt of federal superiority. The oil facilities there were damaged and needed repair; Nigerian production reached about 540,000 barrels a day in 1969 and 1.08 million in 1970, and the royalties helped pay for weapons and mercenaries. Within a year, federal troops had surrounded Biafra and captured the coastal oil facilities and Port Harcourt.""",
            date=when(1968, 3, end=(1968, 6)), camera={"center": [7.3, 5.6], "zoom": 6.9},
            entities=[ent(*NIGERIA, show=True), ent(*BIAFRA, show=True)])
    st.put("fedw", at=list(ONITSHA), move="advance")
    conj(st)
    st.hide("biaw")
    st.state("onitsha", state="captured", by="fed")
    st.put("fed3", at=list(PORT_HARCOURT), move="advance", via=[(7.1, 4.6)])
    conj(st)
    st.state("portharcourt", state="captured", by="fed")
    st.state("bia", area=hull(UMUAHIA, ABAKALIKI, ONITSHA_FRONT, OWERRI, ABA, km=18))
    st.state("owerri", active=True)
    st.state("aba", active=True)

    st.step("blockade", "Blockade and famine", "1968",
            """From 1968 the war fell into a form of stalemate, while the blockade of the enclave produced widespread hunger. A federal "final offensive" planned in September 1968 was largely held off by Biafran ambushes, though in its later stages a southern federal offensive broke through. Frederick Forsyth, then a journalist, saw kwashiorkor, a protein deficiency, as the main problem. The International Committee of the Red Cross estimated in September 1968 that 8,000 to 10,000 people were dying from starvation each day. The leader of a Nigerian peace-conference delegation said in 1968 that starvation was a legitimate weapon of war; this stance is generally considered to reflect the policy of the Nigerian government.""",
            date=when(1968, 9, end=(1968, 12)), camera={"center": [7.2, 5.6], "zoom": 7.2},
            entities=[ent(*NIGERIA, role="imposed the blockade", show=True), ent(*BIAFRA, role="besieged", show=True),
                      ent("Frederick Forsyth", "Q249197", role="journalist who reported the famine")])
    st.state("bia", state="contested", area=hull(UMUAHIA, ABAKALIKI, ONITSHA_FRONT, ULI, km=12))
    st.state("owerri", state="captured", by="fed")
    st.note((7.25, 5.7), "Famine in the enclave; ICRC: 8,000–10,000 deaths a day, Sept 1968", "event")

    st.step("airlift", "The airlift and the world's attention", "1968–1969",
            """Relief flights known as the Biafran airlift, organised by church and other bodies, carried food and medicine into the enclave and, by some claims, weapons; a more common claim was that arms aircraft shadowed aid flights, making the two harder to tell apart. The flights landed at the Uli airstrip. Pilots including Count Carl Gustaf von Rosen and the Canadian Lynn Garrison took part. French doctors including Bernard Kouchner, who served in Biafra, later founded the group that became Médecins Sans Frontières in 1971. Biafra's publicity campaign, run partly by the firm Markpress from January 1968, framed the conflict as genocide. Britain and the Soviet Union supplied Nigeria; France covertly aided Biafra.""",
            date=when(1968, 9, end=(1969, 12)), camera={"center": [6.5, 5.6], "zoom": 6.9},
            entities=[ent(*BIAFRA, role="relief flights into the enclave", show=True), ent(*NIGERIA, show=True),
                      ent("Carl Gustaf von Rosen", "Q715877", role="pilot"), ent(*UK, role="supplied Nigeria"),
                      ent(*USSR, role="supplied Nigeria")])
    st.put("air", at=list(ULI))
    st.state("uli", active=True)

    st.step("owerri1969", "Biafran counter-offensives", "March 1969",
            """Biafra did not stand still. In March 1969 the Biafran 14th Division recaptured Owerri and moved towards Port Harcourt, but was halted just north of the city. By 1969 Biafra fielded about 90,000 men in five undermanned divisions, against a federal army that had grown to about 200,000 in three divisions. Throughout the war Ojukwu, distrusting most of the former federal officers who had rallied to Biafra, purged and executed officers accused of being saboteurs, and out of fear of a coup created units outside the normal chain of command, such as the 4th Commando Brigade. The German mercenary Rolf Steiner commanded it until December 1968, when, after the failed Operation Hiroshima, Ojukwu stripped him of command and he was expelled from Biafra. Barua wrote that the executions had a "disastrous impact" on the morale of the Biafran officer corps.""",
            date=when(1969, 3), camera={"center": [7.1, 5.4], "zoom": 7.2},
            entities=[ent(*BIAFRA, show=True), ent(*NIGERIA, show=True),
                      ent("Rolf Steiner", "Q71552", role="commanded the 4th Commando Brigade until December 1968")])
    st.put("biamain", at=list(OWERRI), move="advance")
    st.state("bia", area=hull(UMUAHIA, ABAKALIKI, ONITSHA_FRONT, ULI, OWERRI, (7.02, 5.0), km=15))
    st.state("owerri", state="captured", by="bia")

    st.step("kwale", "Kwale oilfield and the air raids", "May–July 1969",
            """In May 1969 Biafran commandos raided the Kwale oilfield, killing 11 Saipem and Agip workers and capturing three Europeans there and 15 more expatriates at the nearby Okpai field; the captives included 14 Italians, three West Germans and one Lebanese. It was claimed that they had been captured fighting alongside Nigerians; a Biafran court sentenced them to death. After pressure from Pope Paul VI and the governments of Italy, the United Kingdom and the United States, Ojukwu pardoned them on 4 June. From 22 May to 8 July, von Rosen's small force of MFI-9 aircraft attacked federal airfields at Port Harcourt, Enugu, Benin City and Ughelli, damaging a number of Nigerian jets. A Biafran land offensive in July was supported by foreign pilots.""",
            date=when(1969, 5, end=(1969, 7)), camera={"center": [6.6, 5.7], "zoom": 7.2},
            entities=[ent(*BIAFRA, show=True), ent(*NIGERIA, show=True),
                      ent("Carl Gustaf von Rosen", "Q715877", role="led the air raids")])
    st.put("biacdo", start=list(OWERRI), at=list(KWALE), move="attack")
    conj(st)
    st.note(ENUGU, "Air raid, May–July 1969", "clash")
    st.note(PORT_HARCOURT, "Air raid on the airfield", "clash")
    st.note(BENIN, "Air raid on the airfield", "clash")

    st.step("final", "The final offensive", "December 1969 – January 1970",
            """With increased British support, federal forces began a final offensive on 23 December 1969. The 3rd Marine Commando Division, commanded by Colonel Olusegun Obasanjo, split the Biafran enclave in two by the end of the year: in Operation Finishing Touch it advanced on Umuahia and took it on Christmas Day. Operation Tail-Wind began on 7 January 1970, with the 3rd Marine Commando attacking, supported by the 1st Infantry Division to the north and the 2nd Infantry Division to the south. Owerri fell on 9 January and Uli, the airstrip that had served the relief flights, on 11 January, or 12 January by another account. Only a few days earlier Ojukwu had fled by plane into exile in Ivory Coast, leaving his deputy Philip Effiong to handle the surrender.""",
            date=when(1969, 12, end=(1970, 1)), camera={"center": [7.1, 5.6], "zoom": 7.3},
            entities=[ent(*NIGERIA, show=True), ent(*BIAFRA, show=True),
                      ent("Olusegun Obasanjo", "Q202006", role="commanded the 3rd Marine Commando Division"),
                      ent(*UK, role="increased support")])
    st.put("fed3", at=list(ULI), move="attack", via=[(7.25, 5.15), UMUAHIA, OWERRI])
    conj(st)
    st.put("fed1", at=[7.3, 5.95], move="attack")
    conj(st)
    st.state("umuahia", state="captured", by="fed")
    st.state("owerri", state="captured", by="fed")
    st.state("uli", state="captured", by="fed")
    st.state("bia", area=hull((7.0, 5.92), (7.25, 5.82), (7.2, 5.62), (7.0, 5.68), km=8))
    st.put("biamain", at=[7.1, 5.76], move="retreat")
    st.hide("biacdo")
    st.hide("air")
    st.note((7.2, 5.62), "Ojukwu flies to Ivory Coast", "event")

    st.step("surrender", "Surrender", "13–15 January 1970",
            """On 13 January 1970 Effiong met Obasanjo, who insisted that Biafran troops surrender their arms and that a selection of Biafra's leaders go to Lagos and formally surrender to Gowon. The surrender document was signed in Lagos on 14 January, and on 15 January, at Dodan Barracks in Lagos and in Gowon's presence, Effiong declared that the Republic of Biafra ceased to exist. Fighting ended a few days later as federal forces entered the remaining Biafran-held areas against little resistance. After the war Gowon said that the tragic chapter of violence had ended and that the country was at the dawn of national reconciliation. No one was tried or punished for the 1966 anti-Igbo pogrom.""",
            date=when(1970, 1, end=(1970, 1)), camera={"center": [5.5, 6.0], "zoom": 6.0},
            entities=[ent(*NIGERIA, role="reunified", show=True), ent(*GOWON, role="received the surrender"),
                      ent("Philip Effiong", "Q3511351", role="Biafran deputy who arranged the surrender")])
    st.state("bia", active=False)
    st.note(LAGOS, "Surrender signed, 14 January 1970", "event")

    st.step("aftermath", "Reckoning and memory, 1970–2000", "1970–2000",
            """Estimates run from 45,000 to 100,000 combatants killed and, for civilians, from 500,000 up to 3 million deaths from starvation, with modern experts cited at 500,000 to one million; two to 4.5 million people were displaced. Reconstruction was marked by complaints that funds were diverted and that Igbo property in the Port Harcourt area was classed as abandoned. Herbert Ekwe-Ekwe and other academics call the war a genocide; critics, while accepting that starvation policies were deliberate, argue that the Igbo were not exterminated afterwards and that Nigeria sought to retain Biafra and its people. On 29 May 2000 The Guardian reported that President Obasanjo had commuted to retirement the dismissals of soldiers who had fought for Biafra.""",
            date=when(1970, 2, end=(2000, 5)), camera={"center": [7.0, 6.5], "zoom": 5.6},
            entities=[ent(*NIGERIA, show=True), ent("Olusegun Obasanjo", "Q202006", role="president; commuted dismissals, 2000")])
    st.hide("fed1"); st.hide("fed2"); st.hide("fed3"); st.hide("fedw"); st.hide("biamain"); st.hide("air")
    st.hide("biaw")
    st.note(PORT_HARCOURT, "Igbo property classed as abandoned", "event")

    features = [
        city("lagos", LAGOS, "Lagos", name="Lagos", qid="Q8673", kind="port"),
        city("aburi", ABURI, "Aburi, Ghana", name="Aburi", kind="town"),
        city("kano", KANO, "Kano", name="Kano", kind="city"),
        city("kaduna", KADUNA, "Kaduna", name="Kaduna", kind="city"),
        city("makurdi", MAKURDI, "Makurdi", name="Makurdi", kind="town"),
        city("enugu", ENUGU, "Enugu", name="Enugu", kind="city"),
        city("umuahia", UMUAHIA, "Umuahia", name="Umuahia", kind="city"),
        city("portharcourt", PORT_HARCOURT, "Port Harcourt", name="Port Harcourt", kind="port"),
        city("calabar", CALABAR, "Calabar", name="Calabar", kind="port"),
        city("onitsha", ONITSHA, "Onitsha", name="Onitsha", kind="city"),
        city("benincity", BENIN, "Benin City", name="Benin City", kind="city"),
        city("ore", ORE, "Ore", name="Ore", kind="town"),
        city("owerri", OWERRI, "Owerri", name="Owerri", kind="city"),
        city("aba", ABA, "Aba", name="Aba", kind="city"),
        city("bonny", BONNY, "Bonny", name="Bonny Island", kind="port"),
        city("ogoja", OGOJA, "Ogoja", name="Ogoja", kind="town"),
        city("uli", ULI, "Uli", name="Uli", kind="village"),
        march("rnorth", "Federal northern advance (reconstructed)", chain(LEG_N), route_kind="campaign"),
        march("rmw", "Biafran drive into the Mid-West (reconstructed)", chain(LEG_MW), route_kind="campaign"),
        march("rfed3", "Federal marines by sea to Bonny and Calabar (reconstructed)",
              sea_chain(SEA_LAGOS_BONNY, SEA_BONNY_CALABAR), route_kind="voyage"),
        region("bia", "extent", "Biafran-held area (approximate)",
               with_delta(hull(NSUKKA, OGOJA, CALABAR, BONNY, ONITSHA_E, km=15), BONNY), side="bia"),
    ]
    return st.doc(
        schema=3, slug="nigerian-civil-war", kind="war",
        entity={"name": "Nigerian Civil War", "wikidata": "Q829875"},
        title="Nigerian Civil War, 1967–1970", date_label="1967–1970", year=1967,
        period={"start": {"year": 1967, "month": 1}, "end": {"year": 2000, "month": 5}},
        camera={"center": [7.0, 6.5], "zoom": 5.6},
        intro="""The Nigerian Civil War, also called the Biafran War, was fought from 6 July 1967 to 15 January 1970 between the Nigerian federal government under General Yakubu Gowon and the Republic of Biafra, the former Eastern Region, which had declared its independence from Nigeria under Lieutenant Colonel Chukwuemeka Odumegwu Ojukwu. It followed the 1966 coup and counter-coup and the anti-Igbo pogroms in the North. Federal forces took the oil-rich coast and the capital Enugu, then Port Harcourt, and enclosed an inland enclave where blockade and famine killed very large numbers of civilians. This story follows the secession, the offensives of both sides, the siege, the surrender and the aftermath to 2000. Figures for the dead vary widely and are given as ranges.""",
        outcome="Federal victory: Biafra surrendered in January 1970 and Nigeria was reunified; no one was tried or punished for the 1966 anti-Igbo pogrom.",
        uncertainty="""Army movements, the Niger crossings and the Biafran-held area at each stage are reconstructed from written accounts, not traced from maps; the unit start points in the north and the shape of the last Biafran pocket are conjectural. Onitsha fell to the 2nd Division in March 1968 and Umuahia to the 3rd Marine Commando on Christmas Day 1969; no date is given for the fall of Abakaliki or the first federal capture of Owerri. Coordinates are modern town points. Different accounts date the recapture of Benin City to 19, 20 or 22 September 1967, and the capture of Uli to 11 or 12 January 1970. One passage has Rolf Steiner staying for the whole war; others have Ojukwu stripping him of command on 6 December 1968 and Steiner expelled from Biafra on 10 December. The 2nd Division is left at Onitsha, though it supported Operation Tail-Wind from the south. Death tolls are disputed: 45,000 to 100,000 combatants and 500,000 to 3 million civilian deaths from starvation in one set of figures, about 100,000 military casualties and 500,000 to 2 million civilian deaths in another, and 500,000 to one million by modern experts. The federal army's 1967 strength is given both as 7,000 and as 85,000 to 150,000. Whether the war and the blockade were genocide is debated: Herbert Ekwe-Ekwe and other academics say yes; critics, who accept that starvation policies were deliberate, point to Nigeria's aim of retaining the territory and its people. Accounts of the Aburi agreement differ between the two sides.""",
        legend=[{"swatch": "#15803d", "label": "Federal Nigeria", "style": "dot"},
                {"swatch": "#b91c1c", "label": "Biafra", "style": "dot"},
                {"swatch": "#b91c1c", "label": "Biafran-held area (approximate)", "style": "fill"},
                {"swatch": "#475569", "label": "Routes (reconstructed)", "style": "line"}],
        sources=[{"title": "Nigerian Civil War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Nigerian_Civil_War", "kind": "web"},
                 {"title": "Aburi Accord — Wikipedia", "url": "https://en.wikipedia.org/wiki/Aburi_Accord", "kind": "web"},
                 {"title": "Biafran airlift — Wikipedia", "url": "https://en.wikipedia.org/wiki/Biafran_airlift", "kind": "web"},
                 {"title": "Republic of Benin (1967) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Republic_of_Benin_(1967)", "kind": "web"},
                 {"title": "Olusegun Obasanjo — Wikipedia", "url": "https://en.wikipedia.org/wiki/Olusegun_Obasanjo", "kind": "web"},
                 {"title": "Murtala Muhammed — Wikipedia", "url": "https://en.wikipedia.org/wiki/Murtala_Muhammed", "kind": "web"},
                 {"title": "Rolf Steiner — Wikipedia", "url": "https://en.wikipedia.org/wiki/Rolf_Steiner", "kind": "web"},
                 {"title": "Philip Effiong — Wikipedia", "url": "https://en.wikipedia.org/wiki/Philip_Effiong", "kind": "web"}],
        sides=[{"id": "fed", "name": "Nigeria (federal)", "color": "#15803d", "polity": {"name": "Nigeria", "wikidata": "Q1033"}},
               {"id": "bia", "name": "Biafra", "color": "#b91c1c", "polity": {"name": "Biafra", "wikidata": "Q178469"}}],
        units=[{"id": "fed1", "side": "fed", "kind": "army", "label": "1st Division"},
               {"id": "fed2", "side": "fed", "kind": "army", "label": "Northern 2nd brigade"},
               {"id": "fedw", "side": "fed", "kind": "army", "label": "2nd Division"},
               {"id": "fed3", "side": "fed", "kind": "army", "label": "Marines (3rd Marine Commando)"},
               {"id": "biamain", "side": "bia", "kind": "army", "label": "Biafran army"},
               {"id": "biaw", "side": "bia", "kind": "army", "label": "Mid-West column"},
               {"id": "biacdo", "side": "bia", "kind": "army", "label": "Biafran commandos"},
               {"id": "air", "side": "bia", "kind": "group", "label": "Relief airlift"},
               ],
        features=features,
    )
