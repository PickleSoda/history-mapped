"""Bangladesh Liberation War, 1971 — map story builder (schema 3, war).
Sources: Wikipedia, "Bangladesh Liberation War" and "India–Pakistan war of 1971", plus "Operation Jackpot", "Battle of Boyra"
and "Simla Agreement" for single facts, read through `brief` and `research`.
Anchors: cities from their P625 or OSM place nodes (Dhaka, Chittagong, Sylhet, Khulna, Jessore, Rajshahi, Comilla, Kolkata, Kamalpur (P625),
Agartala, Meherpur, Boyra); reconstructed: the Pakistani-held extent, the refugee area, the border front, every army and
guerrilla movement and the three Indian axes toward Dhaka (the sources name the aims, not the roads)."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

DHAKA = (90.394, 23.729)
CTG = (91.8325, 22.335)
SYLHET = (91.867, 24.9)
KHULNA = (89.55, 22.817)
JESSORE = (89.217, 23.167)
RAJSHAHI = (88.6, 24.367)
COMILLA = (91.18, 23.461)
KOLKATA = (88.364, 22.573)
AGARTALA = (91.282, 23.831)
MEHERPUR = (88.637, 23.782)
BOYRA = (88.979, 23.211)
RANGPUR = (89.25, 25.75)
MONGLA = (89.6, 22.477)
NARAYANGANJ = (90.499, 23.624)
CHANDPUR = (90.643, 23.231)
COXS = (91.98, 21.442)
BARISAL = (90.37, 22.705)
LALMONIRHAT = (89.446, 25.916)
AKHAURA = (91.209, 23.868)
ASHUGANJ = (91.01, 24.037)
TANGAIL = (89.915, 24.251)
MADARIPUR = (90.2, 23.167)
HEBBING = (89.0, 25.3)
KAMALPUR = (89.869, 25.213)
MYMENSINGH = (90.406, 24.747)
BHAIRAB = (90.976, 24.052)
NARSINGDI = (90.715, 23.92)
PLASSEY = (88.25, 23.8)

POL_EP = ("East Pakistan", "Q842931")
POL_PK = ("Pakistan", "Q843")
POL_IN = ("India", "Q668")
POL_BD = ("Provisional Government of Bangladesh", "Q3349507")

BAY = (90.5, 20.8)
MUKTI_E = [CTG, (91.7, 22.9), COMILLA, AGARTALA]

# Pakistani-held extent by mid-May: three hulls so Tripura (Agartala) stays outside.
CONTROL = merge_rings(hull(RAJSHAHI, RANGPUR, MYMENSINGH, DHAKA, BARISAL, KHULNA, JESSORE, km=15),
                      hull(DHAKA, MYMENSINGH, SYLHET, ASHUGANJ, km=15),
                      hull(DHAKA, ASHUGANJ, COMILLA, CTG, BARISAL, km=4))
# Refugee camps on Indian soil: West Bengal belt, Meghalaya/Assam hills, Tripura.
REFUGE = merge_rings(hull(KOLKATA, (88.5, 23.4), (88.25, 24.1), (88.14, 25.01), km=15),
                     hull((90.22, 25.51), (91.88, 25.57), (91.75, 26.14), km=15),
                     hull(AGARTALA, (91.48, 23.53), (92.17, 24.37), km=8))
FRONT = hull(MEHERPUR, BOYRA, HEBBING, LALMONIRHAT, km=25)


def build() -> dict:
    st = Story()

    st.step("searchlight", "Operation Searchlight in Dhaka", "25 March 1971", """On the night of 25 March 1971 the Pakistan Army, acting under the orders of Yahya Khan, began Operation Searchlight in East Pakistan. Foreign journalists had been deported beforehand. The plan was to take the major cities by 26 March and end political and military opposition within a month. Violence centred on Dhaka, then the provincial capital, and fell hard on the University of Dacca: an estimated 600 to 700 residents of Jagannath Hall, its only Hindu hall, were killed. The army denied any cold-blooded killings at the university; Pakistan's Hamoodur Rahman Commission concluded that overwhelming force was used. According to the Asia Times, Bengali members of the military services were disarmed and killed. Sheikh Mujibur Rahman was arrested.""",
            date=when(1971, 3, end=(1971, 3)), camera={"center": [90.2, 23.7], "zoom": 6.4},
            entities=[ent(*POL_EP, role="province where the operation began", show=True),
                      ent(*POL_PK, role="state whose army carried it out", show=True),
                      ent("Operation Searchlight", "Q2985554", role="the crackdown"),
                      ent("Yahya Khan", "Q333981", role="ordered the operation"),
                      ent("Sheikh Mujibur Rahman", "Q191375", role="arrested leader of the Awami League")])
    st.state("dhaka", active=True)
    st.state("jagannath", active=True, state="destroyed")
    st.put("pak-army", start=list(DHAKA), at=list(DHAKA))
    st.note((90.33, 23.8), "Dhaka: army moves in on the night of 25 March", "event")

    st.step("declaration", "Declaration from Chittagong", "26 March 1971", """News of Mujibur Rahman's arrest reached the radio station in Chittagong. Major Ziaur Rahman, who had begun to rebel with his troops and had been asked to guard the station, broadcast a declaration on 26 March. He spoke on behalf of Mujibur Rahman and announced the establishment of the Independent People's Republic of Bangladesh. The Kalurghat transmitter was weak, but a Japanese ship in the Bay of Bengal picked up the message, and Radio Australia and later the BBC re-broadcast it. 26 March is the official Independence Day of Bangladesh. Bengali soldiers, paramilitaries and civilians began to resist across the province.""",
            date=when(1971, 3, end=(1971, 3)), camera={"center": [90.4, 23.2], "zoom": 6.3},
            entities=[ent("Ziaur Rahman", "Q198313", role="read the declaration of independence"),
                      ent("Chittagong", "Q376749", role="city of the Kalurghat radio station"),
                      ent("Bangladesh", "Q902", role="state proclaimed")])
    st.state("ctg", active=True)
    st.put("mukti-e", start=list(CTG), at=list(CTG))

    st.step("crackdown", "The army retakes the towns", "April – May 1971", """Resistance at first was spontaneous and disorganised. Pakistan airlifted in two infantry divisions and reorganised its forces, and it raised paramilitaries, the Razakars, Al-Badr and Al-Shams, drawn mostly from the Muslim League and Islamist groups, along with Bengalis opposed to independence and Bihari Muslims settled since Partition. The main phase of Operation Searchlight ended in mid-May with the fall of the last major town held by the Bengalis. The army drove the armed Bengali fighters across the Indian border; Bengali soldiers kept defecting to the Mukti Bahini, which drew weapons from India.""",
            date=when(1971, 4, end=(1971, 5)),
            entities=[ent("Mukti Bahini", "Q2428759", role="Bengali guerrilla force"),
                      ent("Pakistan Army", "Q2078095", role="reasserted control"),
                      ent(*POL_EP, show=True)])
    st.state("control", active=True, area=CONTROL)
    st.state("khulna", active=True)
    st.state("rajshahi", active=True)
    st.state("sylhet", active=True)
    st.put("mukti-e", at=list(AGARTALA), move="retreat", via=MUKTI_E[1:-1])
    conj(st)

    st.step("exodus", "A government in exile and ten million refugees", "17 April 1971 onward", """A provisional government was formed on 17 April 1971 at Meherpur, in western Bangladesh on the Indian border. Mujibur Rahman, in prison in Pakistan, was named president, with Syed Nazrul Islam as acting president, Tajuddin Ahmad as prime minister and M. A. G. Osmani as commander-in-chief. As the fighting grew, an estimated 10 million Bengalis took refuge in the Indian states of Assam and West Bengal; the governments of West Bengal, Bihar, Assam, Meghalaya and Tripura set up refugee camps along the border. Indira Gandhi concluded that India would be economically better off going to war than taking in millions of refugees.""",
            date=when(1971, 4, end=(1971, 4)), camera={"center": [90.0, 23.8], "zoom": 6.2},
            entities=[ent(*POL_BD, role="formed at Meherpur", show=True),
                      ent("Tajuddin Ahmad", "Q2975772", role="prime minister"),
                      ent("M. A. G. Osmani", "Q140085", role="commander-in-chief"),
                      ent(*POL_IN, role="host of the refugees", show=True)])
    st.state("meherpur", active=True)
    st.state("refuge", active=True, state="peak", area=REFUGE)
    st.state("kolkata", active=True)
    st.state("agartala", active=True)
    st.put("refugees", start=list(DHAKA), at=list(KOLKATA), move="migrate", via=[JESSORE, (88.9, 22.9)])
    conj(st)
    st.put("mukti-w", start=list(MEHERPUR), at=list(MEHERPUR))

    st.step("sectors", "Eleven sectors and Indian training", "June – July 1971", """The Bangladesh forces command was set up on 11 July under Colonel Osmani. The country was divided into eleven sectors, each led by an officer who had defected from the Pakistani army, and the Mukti Bahini received two to five weeks of Indian training in camps near the border. The Indian leadership had at first envisioned a well-trained force of 8,000 guerrillas in small cells. Osmani preferred holding lodgments inside the country to seek recognition, first thought of at Mymensingh and then Sylhet. Three brigades for conventional war were raised and a guerrilla force put at about 100,000 was trained. On 13 June The Sunday Times published Anthony Mascarenhas's account of the killings.""",
            date=when(1971, 6, end=(1971, 7)),
            entities=[ent("Mukti Bahini", "Q2428759", role="guerrilla force"),
                      ent("M. A. G. Osmani", "Q140085", role="commander-in-chief"),
                      ent(*POL_IN, role="trained and supplied the force", show=True)])
    st.note((91.45, 24.2), "Training camps near the border, run with Indian help", "label")

    st.step("monsoon", "The Monsoon Offensive", "June – September 1971", """From June and July the Mukti Bahini began sending 2,000 to 5,000 guerrillas across the border in what is called the Monsoon Offensive. It missed its aims for lack of training, supplies and a support network inside the country. Regular Bengali units attacked border outposts at Mymensingh, Comilla and Sylhet with mixed results. Pakistani authorities concluded that they had contained the offensive, which proved nearly accurate. Guerrilla activity slackened during training and picked up after August, with attacks on economic and military targets in Dhaka.""",
            date=when(1971, 6, end=(1971, 9)),
            entities=[ent("Mukti Bahini", "Q2428759", role="guerrilla force"),
                      ent(*POL_EP, show=True)])
    st.put("mukti-e", at=list(COMILLA), move="attack")
    conj(st)
    st.note((90.6, 24.55), "Mymensingh, Comilla, Sylhet: border outposts attacked", "event")

    st.step("jackpot", "Operation Jackpot", "15 August 1971", """On 15 August 1971 Bengali naval commandos mined and blew up ships berthed at Chittagong, Mongla, Narayanganj and Chandpur. It was the major success of the guerrilla operations. The commandos, volunteers picked from the Mukti Bahini sectors, trained at a secret camp at Plassey in West Bengal set up on 23 May, and belonged to the 10th Sector under Osmani's command. The raid was the most notable attack of the nascent Bangladesh Navy, formed of officers and sailors who had defected from the Pakistan Navy. The name also covers a wider Indian training and supply effort for the Mukti Bahini, meant to sabotage military and economic assets and disrupt the army's supply network.""",
            date=when(1971, 8, end=(1971, 8)), camera={"center": [90.05, 23.05], "zoom": 6.2},
            entities=[ent("Operation Jackpot", "Q7097183", role="the commando attack"),
                      ent(*POL_BD, show=True)])
    st.state("chandpur", active=True, state="disrupted")
    st.state("narayanganj", active=True, state="disrupted")
    st.state("mongla", active=True, state="disrupted")
    st.state("ctg", state="disrupted")
    st.hide("mukti-e")
    st.put("commandos", start=list(PLASSEY), at=list(MONGLA), move="attack")
    conj(st)

    st.step("border", "Border posts and the Battle of Boyra", "October – November 1971", """From October Bengali regular forces attacked border outposts, among them Kamalpur, Belonia and Boyra, and 90 of 370 outposts fell to them. Indian troops were also fighting on the border before the formal war: the Battle of Boyra on 22 November was a ground and air battle between India and Pakistan, the culmination of fighting at Garibpur where the Mukti Bahini fought beside Indian troops. Guerrilla attacks intensified, as did reprisals by Pakistani forces and Razakars on civilians. Pakistan brought in eight battalions from West Pakistan, then five more. The independence fighters temporarily took airstrips at Lalmonirhat and Shalutikar to fly in supplies from India.""",
            date=when(1971, 10, end=(1971, 11)), camera={"center": [89.9, 24.0], "zoom": 6.1},
            entities=[ent("Battle of Boyra", "Q4870540", role="India–Pakistan ground and air battle, 22 November"),
                      ent("Battle of Kamalpur", "Q4871373", role="border post besieged"),
                      ent("Mukti Bahini", "Q2428759", role="attacked the border posts"),
                      ent(*POL_IN, role="fought on the border before the formal war")])
    st.state("boyra", active=True, state="contested")
    st.state("kamalpur", active=True, state="contested")
    st.state("lalmonirhat", active=True, state="captured", by="bd")
    st.state("front", active=True, area=FRONT)
    st.hide("commandos")
    st.put("mukti-w", at=list(BOYRA), move="attack")
    conj(st)
    st.put("ind-w", start=list(KOLKATA), at=[88.86, 23.1], move="march")
    conj(st)

    st.step("war", "India enters the war", "3 December 1971", """On the evening of 3 December 1971 the Pakistan Air Force made preemptive strikes on Indian airfields. India saw them as unprovoked aggression; Indira Gandhi said in a radio address that night that they were a declaration of war, and both states acknowledged a state of war although neither formally declared one. India joined on the side of the Mukti Bahini. Three Indian corps, with nearly three brigades of Mukti Bahini beside them, faced a Pakistani army of three divisions spread in small units along the border against the guerrillas. The Indian strategy was a swift, three-pronged assault that rapidly converged on Dhaka.""",
            date=when(1971, 12, end=(1971, 12)), camera={"center": [90.2, 24.0], "zoom": 6.0},
            entities=[ent(*POL_IN, role="entered the war", show=True),
                      ent("Indian Army", "Q355771", role="three corps in the east"),
                      ent("Indo-Pakistani War of 1971", "Q1922071", role="the wider war"),
                      ent("Indira Gandhi", "Q1149", role="Indian prime minister")])
    st.state("kolkata", state="held")
    st.state("control", active=False)
    st.state("front", active=False)
    st.put("ind-n", start=list(KAMALPUR), at=list(KAMALPUR))
    st.put("ind-e", start=list(AGARTALA), at=list(AKHAURA))
    st.note((89.2, 25.6), "Three Indian axes, routes reconstructed", "label")

    st.step("air-sea", "Air and naval supremacy", "December 1971", """Within a week Indian aircraft dominated the skies over East Pakistan. The only Pakistani air unit in the east, No. 14 Squadron, was grounded by Indian and Bangladeshi strikes at Tejgaon, Kurmitola, Lalmonirhat and Shamsher Nagar. Sea Hawks from the carrier INS Vikrant struck Chittagong, Barisal and Cox's Bazar, destroying the eastern wing of the Pakistan Navy and blockading the ports, which closed any escape route by sea for the stranded troops. The Bangladesh Navy helped the Indians in the marine war.""",
            date=when(1971, 12, end=(1971, 12)), camera={"center": [90.4, 23.6], "zoom": 5.5},
            entities=[ent(*POL_IN, show=True),
                      ent("Chittagong", "Q376749", role="struck from the sea")])
    st.state("barisal", active=True, state="disrupted")
    st.state("coxs", active=True, state="disrupted")
    st.state("ctg", state="disrupted")
    st.state("lalmonirhat", state="contested")
    st.put("ind-fleet", start=list(BAY), at=[91.2, 21.6])
    st.note((91.5, 22.0), "Carrier aircraft strike Chittagong, Cox's Bazar, Barisal", "event")

    st.step("dhaka-axes", "The advance on Dhaka", "4 – 15 December 1971", """Lieutenant General Jagjit Singh Aurora led Indian Eastern Command's thrust, and its chief of staff, Major General J. F. R. Jacob, planned the capture of Dhaka by bypassing other towns. The Indians engaged or bypassed strongholds; the Pakistani units, spread in small detachments along the border, could not counter them. After air strikes on 3 and 4 December the Kamalpur post surrendered. Between 9 and 12 December Indian troops crossed the Meghna at Ashuganj with fishing boats and helicopters and came within artillery range of Dhaka, and the Tangail airdrop of 11 December helped close on the city from the north.""",
            date=when(1971, 12, end=(1971, 12)), camera={"center": [90.3, 24.0], "zoom": 6.6},
            entities=[ent("Jagjit Singh Aurora", "Q983548", role="led Indian Eastern Command"),
                      ent("J. F. R. Jacob", "Q6105676", role="planned the capture of Dhaka"),
                      ent("Amir Abdullah Khan Niazi", "Q2641946", role="Pakistani commander in the east"),
                      ent("Mukti Bahini", "Q2428759", role="fought alongside the Indian corps")])
    st.state("jessore", active=True)
    st.state("kamalpur", state="captured", by="in")
    st.hide("ind-fleet")
    st.state("advance-w", active=True)
    st.state("advance-n", active=True)
    st.state("advance-e", active=True)
    st.put("ind-w", at=[90.30, 23.62], move="advance", via=[JESSORE, MADARIPUR])
    conj(st)
    st.put("ind-n", at=[90.0, 23.9], move="advance", via=[TANGAIL])
    conj(st)
    st.put("ind-e", at=[90.62, 23.86], move="advance", via=[ASHUGANJ, BHAIRAB])
    conj(st)
    st.put("mukti-w", at=[89.3, 23.1], move="advance")
    conj(st)

    st.step("surrender", "Surrender in Dhaka", "14 – 16 December 1971", """A large section of the intellectual community of Bangladesh was murdered, mostly by the Al-Shams and Al-Badr forces at the instruction of the Pakistani Army. On 14 December, two days before the surrender, the Pakistan Army and the Razakar militia picked up at least 100 physicians, professors, writers and engineers in Dhaka and killed them, leaving the bodies in a mass grave. On 16 December Lieutenant General A. A. K. Niazi signed the Instrument of Surrender with Aurora at the Ramna Race Course. About 93,000 prisoners were taken in the largest surrender since the Second World War, 79,676 to 81,000 of them uniformed personnel and 10,324 to 12,500 civilians.""",
            date=when(1971, 12, end=(1971, 12)), camera={"center": [90.3, 23.7], "zoom": 7.2},
            entities=[ent("Pakistani Instrument of Surrender", "Q3351237", role="signed in Dhaka"),
                      ent("Amir Abdullah Khan Niazi", "Q2641946", role="signed for Pakistan"),
                      ent("Bangladesh", "Q902", role="state that emerged", show=True)])
    st.state("dhaka", state="captured", by="in")
    st.state("surrender-site", active=True, state="founded")
    st.put("ind-w", at=[90.36, 23.70])
    st.put("ind-n", at=[90.38, 23.78])
    st.put("ind-e", at=[90.42, 23.72])
    st.put("pak-army", state="captured", by="in")
    st.note((90.33, 23.75), "14 December: intellectuals killed in Dhaka", "death")

    st.step("aftermath", "Independence and the Simla Agreement", "1972", """Yahya Khan's government collapsed and power passed to Bhutto. The Soviet Union, which had backed India and the Mukti Bahini and twice vetoed a US ceasefire resolution, recognised Bangladesh on 25 January 1972; the United States, Pakistan's ally, did so on 8 April. China vetoed Bangladesh's UN membership in 1972. The Simla Agreement of 2 July 1972 paved the way for Pakistan's diplomatic recognition of Bangladesh: the treaty gave an assurance of that recognition in exchange for the return of the Pakistani prisoners of war. India released more than 93,000 prisoners in five months, and the treaty also gave back 13,000 km² of land Indian troops had seized in West Pakistan.""",
            date=when(1972, 1, end=(1972, 7)), camera={"center": [90.0, 23.8], "zoom": 5.4},
            entities=[ent("Simla Agreement", "Q1470998", role="1972 treaty"),
                      ent("Bangladesh", "Q902", role="independent state", show=True),
                      ent(*POL_PK, show=True),
                      ent(*POL_IN, show=True),
                      ent("United States", "Q30", role="recognised Bangladesh on 8 April 1972"),
                      ent("Soviet Union", "Q15180", role="recognised Bangladesh on 25 January 1972")])
    st.state("dhaka", state="held")
    st.hide("pak-army")

    features = [
        city("dhaka", DHAKA, "Dhaka", name="Dhaka", qid="Q1354", kind="city"),
        city("ctg", CTG, "Chittagong", name="Chittagong", qid="Q376749", kind="port"),
        city("sylhet", SYLHET, "Sylhet", name="Sylhet", qid="Q466221", kind="city"),
        city("khulna", KHULNA, "Khulna", name="Khulna", qid="Q243325", kind="city"),
        city("jessore", JESSORE, "Jessore", name="Jashore", qid="Q1688300", kind="city"),
        city("rajshahi", RAJSHAHI, "Rajshahi", name="Rajshahi", qid="Q322155", kind="city"),
        city("kolkata", KOLKATA, "Kolkata", name="Kolkata", qid="Q1348", kind="city"),
        city("agartala", AGARTALA, "Agartala", name="Agartala", kind="city"),
        city("meherpur", MEHERPUR, "Meherpur", name="Meherpur", qid="Q2193272", kind="town"),
        city("mongla", MONGLA, "Mongla", name="Mongla", kind="port"),
        city("narayanganj", NARAYANGANJ, "Narayanganj", name="Narayanganj", kind="port"),
        city("chandpur", CHANDPUR, "Chandpur", name="Chandpur", kind="port"),
        city("barisal", BARISAL, "Barisal", name="Barisal", kind="port"),
        city("coxs", COXS, "Cox's Bazar", name="Cox's Bazar", qid="Q949746", kind="port"),
        city("lalmonirhat", LALMONIRHAT, "Lalmonirhat", name="Lalmonirhat", kind="town"),
        site("boyra", BOYRA, "Battle of Boyra, 22 November 1971", "Battle of Boyra", "Q4870540"),
        site("kamalpur", KAMALPUR, "Kamalpur border post", "Battle of Kamalpur", "Q4871373"),
        site("jagannath", (90.397, 23.732), "Jagannath Hall, Dhaka University", "Jagannath Hall", None),
        site("surrender-site", (90.405, 23.742), "Surrender, 16 December 1971", "Pakistani Instrument of Surrender", "Q3351237"),
        region("control", "extent", "Area retaken by the Pakistan Army, by mid-May", CONTROL, side="pk"),
        region("refuge", "affected", "Refugee camps in India (approximate)", REFUGE, side="in"),
        region("front", "front", "Western border front, autumn 1971 (approximate)", FRONT, side="bd"),
        march("advance-w", "Western prong to Dhaka (reconstructed)", chain([BOYRA, JESSORE, MADARIPUR, (90.3, 23.55), DHAKA]), route_kind="campaign"),
        march("advance-n", "Northern prong to Dhaka (reconstructed)", chain([KAMALPUR, TANGAIL, DHAKA]), route_kind="campaign"),
        march("advance-e", "Eastern prong to Dhaka (reconstructed)", chain([AKHAURA, ASHUGANJ, BHAIRAB, NARSINGDI, DHAKA]), route_kind="campaign"),
    ]
    return st.doc(
        schema=3, slug="bangladesh-liberation-war", kind="war",
        entity={"name": "Bangladesh Liberation War", "wikidata": "Q371394"},
        title="Bangladesh Liberation War, 1971", date_label="March – December 1971", year=1971,
        period={"start": {"year": 1971, "month": 3}, "end": {"year": 1972, "month": 7}},
        camera={"center": [90.2, 23.8], "zoom": 6.0},
        intro="The Bangladesh Liberation War of 1971 was an armed conflict sparked by the rise of the Bengali nationalist and self-determination movement in East Pakistan, and it ended in the independence of Bangladesh with India's help. It began on the night of 25 March with Operation Searchlight, launched by the Pakistani military junta on the orders of Yahya Khan, which began the events described as the Bangladesh genocide. The Mukti Bahini, formed of Bengali soldiers, paramilitaries and civilians, waged a guerrilla war with Indian training and supplies, while a provisional government was formed and some 10 million refugees fled to India. India entered on 3 December after Pakistani air strikes, and Pakistan's forces in the east surrendered in Dhaka on 16 December. This story follows the war from Dhaka and Chittagong, through the guerrilla months, to the surrender and the Simla Agreement.",
        outcome="East Pakistan became independent Bangladesh. Pakistan's Eastern Command surrendered in Dhaka on 16 December 1971 and about 93,000 prisoners were taken, most of them uniformed personnel; the 1972 Simla Agreement paved the way for Pakistan's recognition of the new state.",
        uncertainty="Deaths in Bangladesh are contested: Bangladeshi media and reference books give 300,000 to 3,000,000, independent researchers including a British Medical Journal study 125,000 to 505,000, and R. J. Rummel 1.5 million. Members of the Pakistani military and supporting paramilitary forces are reported to have raped between 200,000 and 400,000 Bangladeshi women; the exact numbers are not known and are debated. For Biharis killed by Bengalis, Bihari representatives said 500,000 in June 1971 and Rummel gives 150,000. Genocide is the term used in almost every major publication in Bangladesh; in Pakistan the accusations against Pakistani forces are disputed. One account gives the 93,000 as Pakistani troops who surrendered; another counts about 93,000 prisoners (about 90,000 elsewhere), of whom 79,676 to 81,000 were uniformed personnel and 10,324 to 12,500 civilians. Boyra is described both as one of the Bengali attacks on border posts and as one of the Indian army's battles before the formal war. China's 1972 veto of Bangladesh's UN membership is put down both to its alliance with Pakistan and to two UN resolutions on the repatriation of Pakistani prisoners of war and civilians that had not yet been implemented. The Pakistani-held extent, refugee areas, border front, unit movements, the three prongs toward Dhaka and the Boyra and Kamalpur points are reconstructed approximations.",
        legend=[{"swatch": "#15803d", "label": "Bangladesh and Mukti Bahini", "style": "dot"},
                {"swatch": "#b91c1c", "label": "Pakistan", "style": "dot"},
                {"swatch": "#ea580c", "label": "India", "style": "dot"},
                {"swatch": "#ea580c", "label": "Advance routes (reconstructed)", "style": "line"}],
        sources=[{"title": "Bangladesh Liberation War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Bangladesh_Liberation_War", "kind": "web"},
                 {"title": "India–Pakistan war of 1971 — Wikipedia", "url": "https://en.wikipedia.org/wiki/Indo-Pakistani_war_of_1971", "kind": "web"},
                 {"title": "Operation Jackpot — Wikipedia", "url": "https://en.wikipedia.org/wiki/Operation_Jackpot", "kind": "web"},
                 {"title": "Battle of Boyra — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Boyra", "kind": "web"},
                 {"title": "Simla Agreement — Wikipedia", "url": "https://en.wikipedia.org/wiki/Simla_Agreement", "kind": "web"}],
        sides=[{"id": "bd", "name": "Bangladesh and Mukti Bahini", "color": "#15803d", "polity": {"name": POL_BD[0], "wikidata": POL_BD[1]}},
               {"id": "pk", "name": "Pakistan", "color": "#b91c1c", "polity": {"name": POL_PK[0], "wikidata": POL_PK[1]}},
               {"id": "in", "name": "India", "color": "#ea580c", "polity": {"name": POL_IN[0], "wikidata": POL_IN[1]}}],
        units=[{"id": "pak-army", "side": "pk", "kind": "army", "label": "Pakistan Army, Dhaka"},
               {"id": "mukti-e", "side": "bd", "kind": "group", "label": "Mukti Bahini, east"},
               {"id": "mukti-w", "side": "bd", "kind": "group", "label": "Mukti Bahini, west"},
               {"id": "refugees", "side": "bd", "kind": "group", "label": "Refugees to India"},
               {"id": "commandos", "side": "bd", "kind": "group", "label": "Naval commandos"},
               {"id": "ind-w", "side": "in", "kind": "army", "label": "Indian western axis"},
               {"id": "ind-n", "side": "in", "kind": "army", "label": "Indian northern axis"},
               {"id": "ind-e", "side": "in", "kind": "army", "label": "Indian eastern axis"},
               {"id": "ind-fleet", "side": "in", "kind": "fleet", "label": "INS Vikrant group"}],
        features=features,
    )
