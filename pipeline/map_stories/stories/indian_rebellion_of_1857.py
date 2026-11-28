"""Indian Rebellion of 1857, 1857-1858 — map story builder (schema 3, war).

Sources: the Wikipedia article "Indian Rebellion of 1857" (sections Meerut, Delhi, Initial stages,
Siege of Delhi, Cawnpore, Lucknow, Jhansi, Bihar), read through `brief` and `research`.
Anchors: town points from OSM/Wikidata P625 through `places`; Alambagh, Bithoor and Badli from `places`.
Reconstructed: every march line, the rebel-held zone hulls, Buxar, Fatehpur and the in-between positions."""
from pipeline.map_stories.geo import merge_rings, offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region

BARRACKPORE = (88.378, 22.764)
MEERUT = (77.706, 28.98)
DELHI = (77.217, 28.666)
AMBALA = (76.770, 30.384)
KARNAL = (76.98, 29.69)
BADLI = (77.137, 28.747)
AGRA = (78.010, 27.175)
MATHURA = (77.686, 27.496)
BAREILLY = (79.43, 28.35)
ALLAHABAD = (81.834, 25.438)
FATEHPUR = (80.81, 25.93)
KANPUR = (80.331, 26.4725)
LUCKNOW = (80.947, 26.847)
ALAMBAGH = (80.903, 26.814)
FAIZABAD = (82.149, 26.781)
JHANSI = (78.5756, 25.458)
KALPI = (79.746, 26.122)
GWALIOR = (78.1775, 26.2125)
SAGAR = (78.758, 23.808)
ARRAH = (84.663, 25.560)
DANAPUR = (85.047, 25.636)
JAGDISHPUR = (84.457, 25.482)
BUXAR = (83.98, 25.565)
BANDA = (80.336, 25.476)
SITAPUR = (80.68, 27.57)
BAHRAICH = (81.615, 27.574)

COMPANY = ("Company rule in India", "Q2001966")
MUGHAL = ("Mughal Empire", "Q33296")
OUDH = ("Oudh State", "Q18129046")

L_MEERUT = [MEERUT, DELHI]
L_COL = [AMBALA, KARNAL, BADLI, offset(DELHI, north=4_000)]
L_REL1 = [ALLAHABAD, FATEHPUR, KANPUR]
L_REL2 = [KANPUR, ALAMBAGH, LUCKNOW]
L_ROSE = [SAGAR, (78.7, 24.6), JHANSI]
L_ROSE2 = [JHANSI, KALPI, GWALIOR]
L_ARRAH = [BUXAR, ARRAH]

# Rebel-held areas, kept off places the Company still or again held (Kanpur after mid-July 1857,
# Agra, Allahabad; Delhi after September; Lucknow after March 1858).
BUNDELKHAND = hull(JHANSI, KALPI, BANDA, km=35)
AWADH_1858 = hull(SITAPUR, BAHRAICH, FAIZABAD, km=40)


def build() -> dict:
    st = Story()

    st.step("barrackpore", "The cartridge crisis", "Spring 1857", """Through the early spring of 1857 the Bengal Army, the Company's largest force, was uneasy about the new Enfield rifle, whose greased cartridges were rumoured to offend both Hindu and Muslim soldiers. At Barrackpore, near Calcutta, a sepoy named Mangal Pandey attacked his officers in late March and was hanged, and the regiment was disbanded. Unrest ran through other garrisons in April. Behind the cartridges lay older grievances: harsh land taxes, annexations such as Oudh the year before, and fear of forced religious change.""",
            date=when(1857, 3, end=(1857, 4)), camera={"center": [82.0, 26.0], "zoom": 4.4},
            entities=[ent(*COMPANY, role="ruler of the Bengal Army's India", show=True),
                      ent("Sepoy", "Q697185", role="Indian soldiers of the Bengal Army")])
    st.state("barrackpore", active=True)

    st.step("meerut", "Mutiny at Meerut", "10 May 1857", """Meerut held one of the largest British garrisons in India. After eighty-five troopers of the 3rd Light Cavalry were jailed for refusing the cartridges, the Indian regiments rose on the evening of Sunday 10 May, freed them and killed British officers and civilians. Some sepoys escorted trusted officers and families to safety. The Meerut rebels were not pursued and set out through the night for Delhi, forty miles away, the old Mughal capital, which had no British troops in garrison.""",
            date=when(1857, 5, 10), camera={"center": [77.5, 28.8], "zoom": 7.0},
            entities=[ent(*COMPANY, role="the garrison's masters", show=True),
                      ent("Meerut", "Q200237", role="cantonment where the revolt began")])
    st.state("meerut", active=True)
    st.put("meerutrebels", start=list(MEERUT), at=list(MEERUT), move="march")

    st.step("delhi", "Delhi proclaims the emperor", "11 May 1857", """On the morning of 11 May the first troopers reached Delhi and called under the palace windows on the aged Emperor Bahadur Shah II to lead them. He did nothing at first, but the revolt spread through the city that day, and the next day he held court and accepted the sepoys' allegiance. He was proclaimed emperor of all India, though most accounts say the sepoys and courtiers coerced him, and coins were struck in his name. The Mughal name still carried great prestige across northern India. Risings followed in the countryside and in towns across the upper Gangetic plain.""",
            date=when(1857, 5, 11, end=(1857, 5, 31)), camera={"center": [78.0, 27.8], "zoom": 5.6},
            entities=[ent(*MUGHAL, role="its emperor made the rebels' figurehead", show=True),
                      ent("Bahadur Shah Zafar", "Q127369", role="Mughal emperor, proclaimed ruler of the rebels")])
    st.state("delhi", active=True)
    st.state("meerutdelhi", active=True, line=chain(L_MEERUT))
    st.put("meerutrebels", at=list(DELHI), move="march")
    conj(st)
    st.state("rebelzone", active=True, area=hull(MEERUT, DELHI, MATHURA, km=40))

    st.step("cawnpore", "Cawnpore: siege and massacres", "June to July 1857", """In June the sepoys at Cawnpore rose, and Nana Sahib took command of the rebels there. General Wheeler's entrenchment held out about three weeks with little food or water. On 25 June Nana Sahib offered safe passage by boat to Allahabad; on the morning of 27 June, as the party reached the river, firing broke out and most of the men were killed; the sources disagree on who began it. The surviving women and children were held at the Bibighar and murdered on about 15 July as a relief force from Allahabad closed in. Cawnpore became a British war cry.""",
            date=when(1857, 6, 5, end=(1857, 7, 16)), camera={"center": [81.0, 26.2], "zoom": 6.3},
            entities=[ent(*COMPANY, role="besieged, then relieving", show=True),
                      ent("Nana Sahib", "Q951444", role="rebel leader at Cawnpore"),
                      ent("James George Smith Neill", "Q1668292", role="led reprisals along the road from Allahabad"),
                      ent("Kanpur", "Q66568", role="site of the siege"),
                      ent("Prayagraj", "Q162442", role="base of the relief column")])
    st.state("kanpur", active=True)
    st.state("allahabad", active=True)
    st.put("kanpurrebels", start=list(KANPUR), at=list(KANPUR), move="march")
    st.put("relief", start=list(ALLAHABAD), at=list(KANPUR), move="advance", via=[FATEHPUR])
    conj(st)
    st.state("reliefroute", active=True, line=chain(L_REL1))

    st.step("ridge", "The Delhi Ridge", "June to September 1857", """The British were slow to strike back. A column from Simla, by way of Ambala, and a smaller one from Meerut joined near Karnal, defeated the rebels' main army at Badli-ke-Serai and took a base on the ridge north of Delhi. The siege that followed lasted from about 1 July to 21 September, yet the encirclement was loose and for weeks the besiegers, ravaged by disease and sorties, seemed the besieged. The rebels' Bakht Khan became commander-in-chief. On 14 August John Nicholson's Punjab Movable Column reached the Ridge, helped by Punjab being held quiet.""",
            date=when(1857, 6, 8, end=(1857, 9, 13)), camera={"center": [77.2, 29.2], "zoom": 6.3},
            entities=[ent(*COMPANY, role="besieging force", show=True),
                      ent(*MUGHAL, role="held Delhi", show=True),
                      ent("Bakht Khan", "Q3774267", role="rebel commander-in-chief at Delhi"),
                      ent("Bahadur Shah Zafar", "Q127369")])
    st.state("agra", active=True)
    st.put("delhiforce", start=list(AMBALA), at=offset(DELHI, north=5_000), move="advance", via=[KARNAL, BADLI])
    conj(st)
    st.state("delhicolumn", active=True, line=chain(L_COL))

    st.step("lucknowsiege", "The Residency at Lucknow", "July to September 1857", """Oudh had been annexed barely a year earlier and rose almost at once. The British Commissioner at Lucknow, Sir Henry Lawrence, fortified the Residency compound and gathered about 1,700 defenders, including loyal sepoys. Rebel artillery and musket fire, mines and counter-mines followed, and Lawrence was among the first to die; John Inglis took over. After 90 days the garrison had shrunk to roughly 300 loyal sepoys, 350 British soldiers and 550 non-combatants. Across Oudh, Rajput taluqdars who had lost estates under British land policy led much of the rising.""",
            date=when(1857, 7, 1, end=(1857, 9, 24)), camera={"center": [81.0, 26.6], "zoom": 7.0},
            entities=[ent(*OUDH, role="rebel Awadh", show=True),
                      ent("Lucknow", "Q47916", role="capital of Oudh"),
                      ent("Henry Montgomery Lawrence", "Q58275", role="British Commissioner, killed early in the siege"),
                      ent(*COMPANY, role="garrison", show=True)])
    st.state("lucknow", active=True)
    st.put("residency", start=list(LUCKNOW), at=list(LUCKNOW), move="march")
    st.put("oudhrebels", start=offset(LUCKNOW, east=3_000, north=2_500), at=offset(LUCKNOW, east=3_000, north=2_500), move="march")
    st.state("kanpur", state="captured", by="company")
    st.hide("kanpurrebels")
    st.state("rebelzone", area=merge_rings(hull(DELHI, BAREILLY, FAIZABAD, LUCKNOW, km=30), BUNDELKHAND))

    st.step("arrah", "Arrah and Kunwar Singh", "July to August 1857", """In Bihar the revolt centred on the west. The Danapur garrison mutinied on 25 July and its regiments marched on Arrah, joined by Kunwar Singh, the eighty-year-old Rajput zamindar of Jagdishpur whose estate was being sequestrated. Eighteen civilians and fifty loyal Military Police held a fortified house against perhaps 2,000 to 3,000 rebels. A relief from Danapur was ambushed and driven back, but Major Vincent Eyre marched from Buxar, beat the rebels on 2 August and ended the siege on 3 August, then destroyed Kunwar Singh's palace.""",
            date=when(1857, 7, 25, end=(1857, 8, 3)), camera={"center": [84.7, 25.5], "zoom": 8.0},
            entities=[ent("Kunwar Singh", "Q3595882", role="rebel leader in Bihar"),
                      ent(*COMPANY, role="relief under Eyre", show=True)])
    st.state("arrah", active=True)
    st.put("kunwar", start=list(DANAPUR), at=list(ARRAH), move="march")
    st.put("eyre", start=list(BUXAR), at=offset(ARRAH, east=-2_000, north=-1_500), move="march")
    conj(st)
    st.state("eyreroute", active=True, line=chain(L_ARRAH))

    st.step("delhifalls", "The storming of Delhi", "14 to 21 September 1857", """With the siege train in place, the guns breached the walls from 7 September, and on the 14th the Company force stormed in by the Kashmiri Gate. Nicholson was mortally wounded and General Wilson wanted to withdraw, but his officers persuaded him to hold. After a week of street fighting the British reached the Red Fort. Bahadur Shah had already fled to Humayun's tomb; he was arrested, and Major Hodson had two of his sons and a grandson shot. The city was looted and many residents killed. The emperor was later exiled to Rangoon, where his death in 1862 ended the Mughal dynasty.""",
            date=when(1857, 9, 14, end=(1857, 9, 21)), camera={"center": [77.2, 28.7], "zoom": 8.5},
            entities=[ent(*COMPANY, role="stormed the city", show=True),
                      ent(*MUGHAL, role="its court destroyed", show=True),
                      ent("John Nicholson (East India Company officer)", "Q469572", role="mortally wounded in the assault")])
    st.state("delhi", state="captured", by="company")
    st.put("delhiforce", at=list(DELHI), move="attack")
    st.put("meerutrebels", state="routed")
    st.hide("kunwar")
    st.hide("eyre")
    st.state("rebelzone", area=merge_rings(hull(BAREILLY, FAIZABAD, LUCKNOW, km=45), BUNDELKHAND))

    st.step("relief", "The relief of Lucknow", "September to November 1857", """Henry Havelock, with James Outram, fought his way from Cawnpore and entered the Residency on 25 September, but was too weak to break the siege and joined the garrison; Neill was killed there the next day. A larger army under the new commander-in-chief, Sir Colin Campbell, then relieved the garrison and on 18 November evacuated the Residency, women and children first. He left a force at Alambagh and fell back to Cawnpore, where he beat Tatya Tope's attempt to retake it. Havelock died on 24 November.""",
            date=when(1857, 9, 25, end=(1857, 11, 30)), camera={"center": [80.7, 26.6], "zoom": 7.2},
            entities=[ent("Henry Havelock", "Q1606848", role="led the first relief"),
                      ent("Sir James Outram, 1st Baronet", "Q584416", role="with Havelock"),
                      ent("Colin Campbell, 1st Baron Clyde", "Q336049", role="commander-in-chief"),
                      ent("Tatya Tope", "Q983579", role="rebel general at Cawnpore"),
                      ent(*COMPANY, show=True)])
    st.put("relief", at=list(LUCKNOW), move="advance", via=[ALAMBAGH])
    conj(st)
    st.state("reliefroute", line=chain(L_REL1, L_REL2))
    st.hide("residency")
    st.hide("meerutrebels")

    st.step("lucknowretaken", "Campbell retakes Lucknow", "March 1858", """In March 1858 Campbell advanced on Lucknow again with a large army, meeting the force at Alambagh, while a large Nepalese contingent under Jung Bahadur came down from the north; Dhir Shamsher Rana also led Nepalese troops at Lucknow. Outram crossed the river on cask bridges on 4 March to fire into the rebels' flank, and the last fighting ended on 21 March. Campbell's slow, methodical advance cost few British lives but let many rebels slip away into Awadh, where he spent the summer and autumn on scattered pockets of resistance, losing men to heat and disease.""",
            date=when(1858, 3, 1, end=(1858, 3, 21)), camera={"center": [81.0, 26.8], "zoom": 7.5},
            entities=[ent("Kingdom of Nepal", "Q1078602", role="sent troops under Jung Bahadur", show=True),
                      ent("Dhir Shumsher Rana", "Q20096130", role="Nepalese general"),
                      ent("Colin Campbell, 1st Baron Clyde", "Q336049"),
                      ent(*OUDH, show=True)])
    st.put("campbell", start=list(ALAMBAGH), at=list(LUCKNOW), move="attack")
    st.state("lucknow", state="captured", by="company")
    st.hide("oudhrebels")
    st.hide("kanpurrebels")
    st.hide("relief")
    st.state("rebelzone", area=merge_rings(AWADH_1858, BUNDELKHAND))

    st.step("jhansi", "Rose and the Rani of Jhansi", "March to April 1858", """Jhansi had been annexed in 1853 under the doctrine of lapse. After the sepoys there mutinied, its widowed queen, Rani Lakshmibai, took over its rule, and in autumn 1857 she led the defence of the city against neighbouring rajas; she was slow to side with the rebels, but the British treated her as an enemy. Sir Hugh Rose's Central India Field Force set out from Indore in January 1858, broke the siege of Saugor on 3 February and in March besieged Jhansi. The Company forces took the city and the Rani fled in disguise to the rebel leaders at Kalpi. Rose then pressed after her.""",
            date=when(1858, 3, 22, end=(1858, 4, 30)), camera={"center": [78.7, 25.2], "zoom": 7.2},
            entities=[ent("Hugh Rose, 1st Baron Strathnairn", "Q335777", role="commander of the Central India Field Force"),
                      ent("Rani Lakshmibai", "Q181878", role="queen of Jhansi, rebel leader"),
                      ent("Jhansi State", "Q11927544", role="annexed 1853")])
    st.state("jhansi", active=True, state="captured", by="company")
    st.put("rose", start=list(SAGAR), at=list(JHANSI), move="advance", via=[(78.7, 24.6)])
    st.put("rani", start=list(JHANSI), at=list(KALPI), move="retreat")
    conj(st)
    st.state("roseroute", active=True, line=chain(L_ROSE))
    st.state("rebelzone", area=merge_rings(AWADH_1858, hull(KALPI, BANDA, km=35)))

    st.step("gwalior", "Gwalior, June 1858", "1 to 20 June 1858", """Driven from Jhansi and Kalpi, the Rani and a body of Maratha rebels seized the fortress city of Gwalior on 1 June from the Scindia rulers, who were British allies. It might have revived the rebellion, but the Central India Field Force advanced on the city very quickly. The Rani died on 17 June, the second day of the battle, probably shot by a carbine of the 8th Hussars, according to three independent Indian representatives. The Company forces took Gwalior again within three days, ending the rebels' last big stand.""",
            date=when(1858, 6, 1, end=(1858, 6, 20)), camera={"center": [78.6, 25.9], "zoom": 7.4},
            entities=[ent("Gwalior State", "Q1557792", role="its ruler's capital seized, then retaken", show=True),
                      ent("Gwalior", "Q158467", role="last battle"),
                      ent("Rani Lakshmibai", "Q181878", role="killed 17 June")])
    st.state("gwalior", state="captured", by="company")
    st.put("rani", at=list(GWALIOR), move="march", state="routed")
    st.put("rose", at=list(GWALIOR), move="attack", via=[KALPI])
    conj(st)
    st.state("roseroute", line=chain(L_ROSE, L_ROSE2))
    st.state("rebelzone", area=AWADH_1858)

    st.step("aftermath", "Amnesty and Crown rule", "November 1858", """The rebellion was contained only with the defeat at Gwalior, but small bands fought on. On 1 November 1858 the British granted amnesty to all rebels not involved in murder, though hostilities were not declared formally over until 8 July 1859. The Company's rule ended in 1858 and India passed to the Crown. Many princely states that stayed loyal kept their dominions, while the Mughal empire was gone. Death tolls are uncertain: about 6,000 of the 40,000 British in India died, and a rough comparison of older data with the 1871 census suggests 800,000 Indians or more, counting famine and disease.""",
            date=when(1858, 11, 1), camera={"center": [80.0, 26.0], "zoom": 4.6},
            entities=[ent(*COMPANY, role="ended in 1858", show=True),
                      ent("Charles Canning, 1st Earl Canning", "Q335786", role="Governor-General, who ordered moderation")])
    st.state("rebelzone", active=False)
    st.hide("delhiforce")
    st.hide("campbell")
    st.hide("rose")
    st.hide("rani")

    features = [
        city("barrackpore", BARRACKPORE, "Barrackpore", name="Barrackpore", kind="town"),
        city("meerut", MEERUT, "Meerut", name="Meerut", qid="Q200237"),
        city("delhi", DELHI, "Delhi", name="Delhi"),
        city("agra", AGRA, "Agra", name="Agra"),
        city("kanpur", KANPUR, "Cawnpore (Kanpur)", name="Kanpur", qid="Q66568"),
        city("allahabad", ALLAHABAD, "Allahabad", name="Prayagraj", qid="Q162442"),
        city("lucknow", LUCKNOW, "Lucknow", name="Lucknow", qid="Q47916"),
        city("arrah", ARRAH, "Arrah", name="Arrah"),
        city("jhansi", JHANSI, "Jhansi", name="Jhansi", qid="Q242995"),
        city("gwalior", GWALIOR, "Gwalior", name="Gwalior", qid="Q158467"),
        march("meerutdelhi", "Meerut mutineers to Delhi, 10-11 May", chain(L_MEERUT), side="rebels"),
        march("delhicolumn", "Simla column by Ambala and Karnal to the Ridge, 1857", chain(L_COL), side="company"),
        march("reliefroute", "Relief columns Allahabad - Cawnpore - Lucknow", chain(L_REL1, L_REL2), side="company"),
        march("eyreroute", "Eyre's march to Arrah, 30 July - 3 August", chain(L_ARRAH), side="company"),
        march("roseroute", "Rose's Central India campaign, 1858", chain(L_ROSE, L_ROSE2), side="company"),
        region("rebelzone", "extent", "Area held by rebels (reconstructed)", hull(MEERUT, DELHI, MATHURA, km=40), side="rebels", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="indian-rebellion-of-1857", kind="war",
        entity={"name": "Indian Rebellion of 1857", "wikidata": "Q129864"},
        title="Indian Rebellion of 1857: Meerut to Delhi, Cawnpore, Lucknow and Gwalior",
        date_label="1857-1858", year=1857,
        period={"start": {"year": 1857, "month": 3}, "end": {"year": 1858, "month": 11}},
        camera={"center": [80.0, 26.5], "zoom": 4.8},
        intro="""The rebellion began on 10 May 1857 as a mutiny of sepoys of the East India Company's garrison at Meerut and grew into mutinies and civilian risings across the upper Gangetic plain and central India. Rebels took Delhi and set up the last Mughal emperor as their figurehead, besieged Cawnpore and Lucknow, and found leaders in Nana Sahib, Rani Lakshmibai and Kunwar Singh. The Company, helped by Punjab, Nepal and loyal princely states, stormed Delhi in September, relieved Lucknow in stages and defeated the last large rebel force at Gwalior in June 1858. Many Indians fought for the British, and most stayed out.""",
        outcome="British victory: Company rule ended in 1858 and India passed to the Crown; the Mughal line was finished.",
        uncertainty="""All marches are reconstructed from named waypoints, as are the rebel-held zone hulls, the Fatehpur and Buxar positions and the in-between stages. The regions are broad approximations. Sources differ on who fired first at the Cawnpore boats, on whether Bahadur Shah joined willingly, on the Rani of Jhansi's part in the revolt before 1858, and on whether she died on 17 or 18 June 1858. Casualty figures are rough: about 6,000 British dead, and probably 800,000 or more Indians, counting famine and disease, from a rough comparison of older data with the 1871 census. The name of the revolt is itself contested.""",
        legend=[{"swatch": "#b91c1c", "label": "Rebel forces and area", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Company forces and marches", "style": "line"}],
        sources=[{"title": "Indian Rebellion of 1857 - Wikipedia", "url": "https://en.wikipedia.org/wiki/Indian_Rebellion_of_1857", "kind": "web"},
                 {"title": "Lakshmibai, Rani of Jhansi - Wikipedia", "url": "https://en.wikipedia.org/wiki/Lakshmibai,_Rani_of_Jhansi", "kind": "web"},
                 {"title": "Battle of Badli-ki-Serai - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Badli-ki-Serai", "kind": "web"}],
        sides=[{"id": "rebels", "name": "Rebels", "color": "#b91c1c", "polity": {"name": MUGHAL[0], "wikidata": MUGHAL[1]}},
               {"id": "company", "name": "Company and allies", "color": "#1d4ed8", "polity": {"name": COMPANY[0], "wikidata": COMPANY[1]}}],
        units=[{"id": "meerutrebels", "side": "rebels", "kind": "army", "label": "Meerut mutineers"},
               {"id": "kanpurrebels", "side": "rebels", "kind": "army", "label": "Nana Sahib's rebels"},
               {"id": "oudhrebels", "side": "rebels", "kind": "army", "label": "Rebels besieging the Residency"},
               {"id": "kunwar", "side": "rebels", "kind": "army", "label": "Kunwar Singh and the Danapur sepoys"},
               {"id": "rani", "side": "rebels", "kind": "army", "label": "Rani Lakshmibai's force"},
               {"id": "delhiforce", "side": "company", "kind": "army", "label": "Delhi Field Force"},
               {"id": "residency", "side": "company", "kind": "army", "label": "Residency garrison"},
               {"id": "relief", "side": "company", "kind": "army", "label": "Neill and Havelock's column"},
               {"id": "eyre", "side": "company", "kind": "army", "label": "Eyre's column"},
               {"id": "campbell", "side": "company", "kind": "army", "label": "Campbell's army"},
               {"id": "rose", "side": "company", "kind": "army", "label": "Central India Field Force"}],
        features=features,
    )
