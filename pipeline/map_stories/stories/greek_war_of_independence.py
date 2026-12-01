"""Greek War of Independence, 1821-1829 — map story builder (schema 3, war).
Sources: the Wikipedia article on the war (Q182062) and the Battle of Navarino and Third Siege of Missolonghi
entities, read through `brief` and `research`.
Anchors: towns from OSM place points via `places`; Navarino and Missolonghi from their P625.
Reconstructed: all army and fleet moves, the Dervenakia and Peta sites (village/hamlet points), the 1821 Morea
and 1829 Central Greece areas, the Egyptian sea passage.

SUPPORT:
prut: Greek War of Independence > Danubian principalities
wallachia: Greek War of Independence > Danubian principalities
morea: Greek War of Independence > Peloponnese
roumeli: Greek War of Independence > Central Greece
tripolitsa: Greek War of Independence > Peloponnese
chios: Greek War of Independence > 1822–1824; Chios massacre > Massacre; Chios massacre > Greek response
peta-dervenakia: Greek War of Independence > 1822–1824; Greek War of Independence > Revolution in peril and infighting
karpenisi: Greek War of Independence > 1822–1824; Greek War of Independence > Revolution in peril and infighting; Battle of Karpenisi > infobox
egypt: Greek War of Independence > Egyptian intervention; Greek War of Independence > Crete
missolonghi: Greek War of Independence > Egyptian intervention; Third siege of Missolonghi > lead; Third siege of Missolonghi > Sortie
mani-athens: Greek War of Independence > Egyptian intervention
powers: Greek War of Independence > Change of stance; Greek War of Independence > Battle of Navarino (1827)
navarino: Greek War of Independence > Battle of Navarino (1827); Battle of Navarino > lead; Battle of Navarino > Engagement; Battle of Navarino > infobox; Battle of Navarino > Order of battle; Battle of Navarino > Aftermath
morea-1828: Greek War of Independence > Battle of Navarino (1827); Battle of Navarino > Aftermath
settlement: Greek War of Independence > Autonomy to independence; Greek War of Independence > Battle of Navarino (1827); Battle of Navarino > lead
uncertainty: Greek War of Independence > lead; Greek War of Independence > Massacres; Greek War of Independence > Peloponnese; Battle of Navarino > Engagement; Chios massacre > lead; the step sources above
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

PRUT = (27.78, 47.20)          # on the Prut east of Iasi, conjectural point
IASI = (27.584, 47.162)        # places (OSM)
BUCHAREST = (26.103, 44.436)   # places (OSM)
AREOPOLI = (22.383, 36.666)    # places
KALAMATA = (22.111, 37.037)    # places
TRIPOLITSA = (22.372, 37.510)  # places
NAFPLION = (22.797, 37.565)    # places
ARGOS = (22.729, 37.635)       # places
DERVENAKIA = (22.721, 37.783)  # places (hamlet), conjectural for the pass
ISTHMUS = (22.99, 37.93)       # Isthmus of Corinth, approximate
LIVADEIA = (22.879, 38.438)    # places
GRAVIA = (22.431, 38.672)      # places (village), battle site approximate
ALAMANA = (22.55, 38.83)       # near Thermopylae, approximate
LAMIA = (22.43, 38.90)         # approximate
THEBES = (23.32, 38.32)        # approximate
ATHENS = (23.728, 37.984)      # Q1524 P625
PIRAEUS = (23.647, 37.943)     # places
PATRAS = (21.735, 38.246)      # places
MISSOLONGHI = (21.428, 38.368) # Q650567 P625
KARPENISI = (21.794, 38.915)   # places
PETA = (21.035, 39.167)        # places (village)
IOANNINA = (20.85, 39.665)     # approximate
METHONI = (21.707, 36.823)     # places
NAVARINO = (21.688, 36.936)    # Q238440 P625
PETALIDI = (21.927, 36.959)    # places
CHIOS = (26.133, 38.372)       # places (town; the island point is 26.065, 38.376)
HYDRA = (23.466, 37.349)       # places
POROS = (23.475, 37.527)       # places
ALEXANDRIA = (29.895, 31.199)  # places
STRAIT_N = (26.05, 39.98)      # off the Dardanelles, at sea, approximate
NAV_MOUTH = (21.678, 36.902)   # southern mouth of Navarino Bay, approximate
VERGAS = (22.2, 36.93)         # northern Mani near Kalamata, approximate

OTTOMAN = ("Ottoman Empire", "Q12560")
RUSSIA = ("Russian Empire", "Q34266")

LEG_PRUT = [PRUT, IASI]
LEG_WALL = [IASI, (27.2, 46.2), (26.6, 45.2), BUCHAREST]
LEG_VRIONI = [ALAMANA, GRAVIA, LIVADEIA, THEBES, ATHENS]
LEG_EGYPT = [ALEXANDRIA, (27.0, 33.5), (24.0, 34.2), (22.0, 35.8), METHONI]
LEG_FLEET_EG = [ALEXANDRIA, (27.0, 33.5), (24.0, 34.2), (22.0, 35.8), (21.4, 36.6), NAV_MOUTH, NAVARINO]


def build() -> dict:
    st = Story()

    # 1 -- Prut
    st.step("prut", "Across the Prut into Moldavia", "February–March 1821", """
        The first revolt began in the Danubian Principalities. Alexander Ypsilantis, head of the Filiki Eteria since
        April 1820, crossed the river Prut with his followers on 22 February (6 March in the Gregorian calendar).
        Two days later, at Iași, the Moldavian capital, he issued a proclamation calling all Greeks and Christians
        to rise. He hoped to draw in the Christians of the Balkans and perhaps push Russia to intervene, and he
        announced the support of a Great Power, implying Russia. The Patriarch of Constantinople and the Synod instead excommunicated
        him and his supporter, Prince Michael Soutzos.""",
            date=when(1821, 2, end=(1821, 3)), camera={"center": [26.5, 45.8], "zoom": 5.2},
            entities=[ent("Alexander Ypsilantis", "Q319700", role="head of the Filiki Eteria"),
                      ent(*OTTOMAN, role="suzerain of the principalities", show=True),
                      ent(*RUSSIA, role="the power Ypsilantis hoped for", show=True)])
    st.state("route-prut", active=True, line=chain(LEG_PRUT))
    st.state("iasi", active=True)
    st.put("ypsilantis", start=list(PRUT), at=list(IASI), move="march")
    conj(st)

    # 2 -- Wallachia
    st.step("wallachia", "Delay in Iași, defeat of the Danubian effort", "March–June 1821", """
        Ypsilantis stayed at Iași rather than advancing on Brăila, where he might have blocked Ottoman armies from
        entering the principalities, and ordered the execution of several pro-Ottoman Moldavians. He reached
        Bucharest in early April. There he decided he could not rely on the Pandurs of Tudor Vladimirescu. On the
        orders of Tsar Alexander I, Kapodistrias wrote to tell him that his name had been struck off the army list and
        that he must lay down his arms. Vladimirescu took this as the end of his alliance with the Eteria,
        and after a conflict in the camp he was tried and put to death by the Eteria on 26 May (7 June in the
        Gregorian calendar). The loss of their Romanian allies and an Ottoman intervention in Wallachia sealed the
        defeat of the Greek exiles, which culminated in the Battle of Dragashani and the destruction of the Sacred
        Band on 7 June (19 June).""",
            date=when(1821, 3, end=(1821, 6)),
            entities=[ent("Alexander Ypsilantis", "Q319700", role="leader of the northern revolt"),
                      ent("Ioannis Kapodistrias", "Q220430", role="Russian foreign minister"),
                      ent(*OTTOMAN, role="suzerain", show=True)])
    st.state("route-prut", line=chain(LEG_PRUT, LEG_WALL))
    st.state("bucharest", active=True)
    st.put("ypsilantis", at=list(BUCHAREST), move="march", via=LEG_WALL[1:-1])
    conj(st)

    # 3 -- Morea
    st.step("morea", "Uprising in the Morea", "March 1821", """
        The Peloponnese became the heartland of the revolt. Its Ottoman governor, Hursid Pasha, was away with many
        of his troops. Chieftains and prelates met at Vostitsa on 26 January. War was declared by the Maniots at
        Areopoli on 17 March, and Petros Mavromichalis led some 2,000 men to Kalamata, which fell on 23 March. By
        tradition Metropolitan Germanos raised the banner at Agia Lavra on 25 March, though some historians, among
        them David Brewer, doubt it. By the end of March the Greeks held the countryside, and the Ottomans were confined to fortresses such
        as Patras, Nafplion and Tripolitsa.""",
            date=when(1821, 3), camera={"center": [22.3, 37.5], "zoom": 6.6},
            entities=[ent("Petrobey Mavromichalis", "Q2562396", role="Maniot leader"),
                      ent("Theodoros Kolokotronis", "Q319678", role="leader of the Peloponnesian forces"),
                      ent("Germanos III of Old Patras", "Q950329", role="Metropolitan of Patras"),
                      ent(*OTTOMAN, role="ruled the Morea", show=True)])
    st.hide("ypsilantis")
    st.state("kalamata", active=True, state="captured", by="greek")
    st.state("areopoli", active=True)
    st.state("morea-held", active=True)
    st.put("morea-greeks", start=list(AREOPOLI), at=list(KALAMATA), move="advance")
    st.note(PATRAS, "Ottomans held Patras's fortress", "event")

    # 4 -- Roumeli
    st.step("roumeli", "Central Greece and Vrioni's counter-thrust", "March–September 1821", """
        In Roumeli, Phocis and Salona rose first, and Athanasios Diakos took Livadeia on 31 March; Thebes fell two
        days later. Omer Vrioni then defeated the Greeks at Alamana and Eleftherohori, and Diakos, captured at
        Alamana, was executed after refusing to swear allegiance to the Sultan. Odysseas Androutsos held up the
        advance at Gravia. Vrioni retook Livadeia on 10 June and relieved the Acropolis of Athens, but a Greek force
        destroyed a Turkish relief army on its way to him at Vassilika. He left Attica in September and withdrew to Ioannina.""",
            date=when(1821, 3, end=(1821, 9)), camera={"center": [22.7, 38.3], "zoom": 6.8},
            entities=[ent("Omer Vrioni", "Q3352014", role="Ottoman commander in Roumeli"),
                      ent("Athanasios Diakos", "Q469525", role="Greek leader, executed"),
                      ent("Odysseas Androutsos", "Q1335936", role="Greek leader at Gravia"),
                      ent(*OTTOMAN, role="ruled Roumeli", show=True)])
    st.state("livadeia", active=True)
    st.state("athens", active=True, state="contested")
    st.put("vrioni", start=list(ALAMANA), at=list(ATHENS), move="advance", via=LEG_VRIONI[1:-1])
    conj(st)
    st.hide("morea-greeks")

    # 5 -- Tripolitsa
    st.step("tripolitsa", "Fall of Tripolitsa", "September–October 1821", """
        Since May, Kolokotronis had organised the siege of Tripolitsa, where many Muslims had fled with their
        families at the start of the uprising. Greek forces twice beat off Ottoman attempts to drive away the besiegers. It
        was taken on 23 September (5 October in the Gregorian calendar) and was given over to the mob for two days;
        the Muslim inhabitants and the Jews who had taken refuge there were massacred. The revolutionaries lacked artillery, so the coastal fortresses, which the Ottoman fleet could supply,
        held out longer, and Acrocorinth surrendered on 14 January 1822. In December 1821 the First National
        Assembly met at Epidaurus.""",
            date=when(1821, 9, end=(1821, 10)), camera={"center": [22.4, 37.6], "zoom": 6.8},
            entities=[ent("Theodoros Kolokotronis", "Q319678", role="besieged Tripolitsa"),
                      ent(*OTTOMAN, role="lost the Morea's interior", show=True)])
    st.hide("vrioni")
    st.state("tripolitsa", active=True, state="captured", by="greek")
    st.put("morea-greeks", start=list(KALAMATA), at=list(TRIPOLITSA), move="advance")
    conj(st)

    # 6 -- Chios
    st.step("chios", "Chios and the fire ships", "March–June 1822", """
        In March 1822 several hundred armed Greeks from Samos landed on Chios and attacked its Turks. Many islanders
        joined them, but by all accounts the great majority had done nothing to provoke reprisals and had not
        joined the revolt. That spring the Ottoman fleet under
        the Kapitan Pasha, Kara Ali, came to the island, and its sailors and soldiers went on a rampage of killing
        and rape. Of between 100,000 and 120,000 Greeks living on the island,
        at least 25,000 were killed and another 45,000, mostly women and children, were sold into slavery. The
        massacre shocked Europe and raised sympathy for the Greek cause. On the night of 18 June a fire ship under
        Konstantinos Kanaris blew up Kara Ali's flagship; of some 2,286 aboard, about 180 survived.""",
            date=when(1822, 3, end=(1822, 6)), camera={"center": [25.0, 38.0], "zoom": 6.2},
            entities=[ent("Konstantinos Kanaris", "Q365201", role="fire-ship commander"),
                      ent("Ottoman Navy", "Q1062125", role="fleet of Kara Ali"),
                      ent(*OTTOMAN, role="carried out the massacre", show=True)])
    st.state("chios", active=True, state="destroyed")
    st.put("ottoman-fleet", start=list(STRAIT_N), at=[26.19, 38.37], move="sail",
           via=[(25.85, 39.6), (25.6, 39.25), (25.75, 38.75), (26.1, 38.66), (26.2, 38.58), (26.19, 38.48)])
    st.put("greek-fleet", start=list(HYDRA), at=[26.22, 38.40], move="sail",
           via=[(24.3, 37.2), (25.0, 37.3), (25.6, 37.8), (26.2, 38.2)])
    conj(st)

    # 7 -- Peta and Dervenakia
    st.step("peta-dervenakia", "Peta and Dervenakia", "July–November 1822", """
        In July 1822 Alexandros Mavrokordatos and a force of Greeks and philhellenes fought Omer Vrioni at Peta and
        were undone when the captain Gogos Bakolas betrayed his own side to the Ottomans. Most of the philhellenes were killed.
        The same year, Mahmud Dramali Pasha crossed Roumeli and invaded the Morea but was annihilated at Dervenakia
        by Kolokotronis, who became the hero of the hour. The central administration tried to sideline Kolokotronis,
        who held the fort of Nafplion; in November 1822 it asked him to hand the fort back for a new National
        Assembly there, and he refused.""",
            date=when(1822, 7, end=(1822, 11)), camera={"center": [22.2, 38.2], "zoom": 6.0},
            entities=[ent("Alexandros Mavrokordatos", "Q459887", role="commander at Peta"),
                      ent("Mahmud Dramali Pasha", "Q3038917", role="invaded the Morea"),
                      ent("Theodoros Kolokotronis", "Q319678", role="victor of Dervenakia"),
                      ent(*OTTOMAN, role="invaded from Roumeli", show=True)])
    st.hide("ottoman-fleet")
    st.hide("greek-fleet")
    st.state("peta", active=True)
    st.state("dervenakia", active=True)
    st.put("dramali", start=list(LAMIA), at=list(DERVENAKIA), move="advance",
           via=[LIVADEIA, THEBES, ISTHMUS, ARGOS])
    conj(st)
    st.put("morea-greeks", at=list(DERVENAKIA), move="march", via=[(22.5, 37.7)])
    conj(st)
    st.put("dramali", state="destroyed")

    # 8 -- 1823
    st.step("karpenisi", "Roumeli campaigns and Greek disunity", "1823", """
        By 1823 most Ottoman forces in Greece were Albanians hired for a campaigning season. That year's campaign
        in Western Greece was led by northern Albanian forces under Mustafa Pasha of
        Scutari, and southern Albanian forces under Omer Vrioni. At Karpenisi in the summer the Souliot Markos
        Botsaris was shot dead trying to halt the Albanian advance, and the news stirred sympathy in Europe. The
        campaign ended with the Second Siege of Missolonghi in December. Meanwhile Greek leaders quarrelled: the National Assembly
        met at Astros in March, and the dispute between Kolokotronis and the Roumeliot and Hydriot parties
        deepened.""",
            date=when(1823), camera={"center": [22.0, 38.3], "zoom": 6.4},
            entities=[ent("Markos Botsaris", "Q577254", role="killed at Karpenisi"),
                      ent("Omer Vrioni", "Q3352014", role="southern Albanian forces"),
                      ent(*OTTOMAN, role="hired Albanian forces", show=True)])
    st.hide("dramali")
    st.hide("morea-greeks")
    st.state("karpenisi", active=True)
    st.put("scutari", start=[21.5, 39.5], at=list(KARPENISI), move="advance")
    conj(st)
    st.put("vrioni", start=list(IOANNINA), at=list(MISSOLONGHI), move="advance", via=[(21.3, 39.1)])
    conj(st)

    # 9 -- Egypt
    st.step("egypt", "Ibrahim Pasha comes to the Morea", "July 1824–March 1825", """
        On 19 July 1824 a large fleet of 54 warships and 400 transports set out from Alexandria; Egyptian
        intervention was at first limited to Crete and Cyprus. Muhammad Ali agreed to send his son Ibrahim Pasha
        to Greece in return for Crete and Cyprus, and the Peloponnese and Syria as well. Ibrahim landed at Methoni
        on 24 February 1825 and was joined a month later by an army of 10,000 infantry and 1,000 cavalry. The
        French-trained Egyptian troops held their ground better than the earlier Turkish and Albanian units.""",
            date=when(1824, 7, end=(1825, 3)), camera={"center": [24.5, 34.8], "zoom": 5.0},
            entities=[ent("Ibrahim Pasha", "Q311789", role="landed at Methoni"),
                      ent("Muhammad Ali", "Q182781", role="ruler of Egypt"),
                      ent(*OTTOMAN, role="overlord of Egypt", show=True)])
    st.hide("vrioni")
    st.hide("scutari")
    st.state("route-egypt", active=True, line=sea_chain(LEG_EGYPT))
    st.state("alexandria", active=True)
    st.state("methoni", active=True)
    st.put("egypt-fleet", start=list(ALEXANDRIA), at=list(METHONI), move="sail", via=LEG_EGYPT[1:-1])
    conj(st)
    st.put("ibrahim", start=list(METHONI), at=list(METHONI), move=None)

    # 10 -- Missolonghi
    st.step("missolonghi", "Third Siege of Missolonghi", "April 1825–April 1826", """
        The siege began on 15 April 1825, the day Navarino fell to Ibrahim. Greek ships under Miaoulis forced the
        Ottoman fleet in the Gulf of Corinth to retreat in early autumn, and Ibrahim joined the besiegers in
        mid-winter. In spring 1826 he took the marshes around the town and cut the supply route by sea. With their
        food gone, the defenders tried to break out with the women and children on the night of 10 April (22 April
        in the Gregorian calendar). A deserter had betrayed the plan, and the breakout ended in disaster, with the
        larger part of the Greeks killed. Many who stayed behind blew themselves up with gunpowder rather than be
        enslaved; the rest were killed or sold into slavery.""",
            date=when(1825, 4, end=(1826, 4)), camera={"center": [21.9, 37.9], "zoom": 6.8},
            entities=[ent("Third Siege of Missolonghi", "Q650567", role="siege"),
                      ent("Ibrahim Pasha", "Q311789", role="joined the siege"),
                      ent("Andreas Miaoulis", "Q499572", role="Greek admiral"),
                      ent(*OTTOMAN, role="besieging power", show=True)])
    st.hide("egypt-fleet")
    st.state("missolonghi", active=True, state="captured", by="ottoman")
    st.put("ibrahim", at=list(MISSOLONGHI), move="march",
           via=[(21.85, 37.4), PATRAS, (21.785, 38.30), (21.766, 38.33), (21.6, 38.42)])
    conj(st)

    # 11 -- Mani and Athens
    st.step("mani-athens", "Mani and the siege of Athens", "June 1826–April 1827", """
        On 21 June 1826 Ibrahim tried to enter Mani. His 7,000 men were held at Vergas by 2,000 Maniots and 500
        refugees until Kolokotronis struck from the rear, and further attempts at Pyrgos Dirou and Polytsaravo
        failed. In late June Reshid Pasha laid siege to Athens; by mid-August only the Acropolis still held out,
        under Yannis Gouras. A relief attack on 18 August under Karaiskakis and Fabvier was driven off with the loss
        of some 300 dead. Richard Church, given command of the Greek army in the summer of 1826, landed in March
        1827, and Lord Cochrane arrived a week later to command the navy; the Trizina Assembly, from 31 March,
        offered the presidency to Kapodistrias.""",
            date=when(1826, 6, end=(1827, 4)), camera={"center": [22.8, 37.6], "zoom": 6.3},
            entities=[ent("Georgios Karaiskakis", "Q734967", role="led the relief attack"),
                      ent("Charles Nicolas Fabvier", "Q1065646", role="French philhellene"),
                      ent("Richard Church", "Q2500093", role="Greek army commander"),
                      ent("Reşid Mehmed Pasha", "Q3123755", role="besieged the Acropolis"),
                      ent(*OTTOMAN, role="besieged Athens", show=True)])
    st.state("athens", active=True, state="contested")
    st.put("ibrahim", at=list(VERGAS), move="march",
           via=[(21.6, 38.42), (21.766, 38.33), (21.785, 38.30), (21.9, 37.9), (22.2, 37.5)])
    conj(st)
    st.put("reshid", start=list(LIVADEIA), at=list(ATHENS), move="advance", via=[THEBES])
    conj(st)

    # 12 -- Powers
    st.step("powers", "The Powers intervene", "1826–October 1827", """
        The Tsar's accession in December 1825 prompted Canning to act, and the Anglo-Russian Protocol of St
        Petersburg of 4 April 1826 offered mediation on the basis of Greek autonomy under Ottoman sovereignty. France
        joined, and the Treaty of London of 6 July 1827 committed the three powers to force a halt if the Sultan
        refused. Muhammad Ali's new fleet left Alexandria and joined the Ottoman-Egyptian ships at Navarino on 8
        September. The British squadron of Codrington arrived off Navarino on 12 September, and the French and
        Russian squadrons joined on 13 October.""",
            date=when(1826, 6, end=(1827, 10)), camera={"center": [22.8, 35.8], "zoom": 5.3},
            entities=[ent("Edward Codrington", "Q958853", role="British admiral"),
                      ent("Henri de Rigny", "Q2634483", role="French admiral"),
                      ent(*RUSSIA, role="treaty partner", show=True),
                      ent(*OTTOMAN, role="rejected the terms", show=True)])
    st.hide("reshid")
    st.hide("ibrahim")
    st.state("route-egypt", line=sea_chain(LEG_EGYPT, [METHONI, NAVARINO]))
    st.put("egypt-fleet", start=list(ALEXANDRIA), at=list(NAVARINO), move="sail", via=LEG_FLEET_EG[1:-1])
    conj(st)
    st.put("allied-fleet", start=[20.5, 36.6], at=[21.3, 36.8], move="sail")

    # 13 -- Navarino
    st.step("navarino", "Battle of Navarino", "20 October 1827", """
        On 20 October, as the weather worsened, the British, French and Russian squadrons entered the Bay of
        Navarino to shelter and to keep the Egyptian-Turkish fleet from slipping out to attack Hydra. Codrington
        claimed that the Ottomans started the fighting. By Allied accounts, a boat sent from a British frigate to
        the Egyptian-Turkish fire ships was fired on, and the frigate answered with musket fire; the French
        flagship, the Sirène, and an Ottoman ship then exchanged fire. The fight spread along the line into a full engagement and ended in
        the annihilation of the Egyptian-Turkish fleet; the Allies lost no ship and suffered 181 deaths. Counts of
        the Egyptian-Turkish fleet differ: 89 ships took part in one account and 78 vessels in another, while one
        report by Letellier, the Ottoman fleet's French secretary, gives 60 warships and W. James puts its
        effective strength at 36 ships. The Russo-Turkish War of 1828–29
        followed.""",
            date=when(1827, 10, 20), camera={"center": [21.75, 36.95], "zoom": 8.6},
            entities=[ent("Battle of Navarino", "Q238440", role="decisive naval battle"),
                      ent("Edward Codrington", "Q958853", role="commanded the Allied fleet"),
                      ent(*OTTOMAN, role="fleet destroyed", show=True),
                      ent(*RUSSIA, role="sent a squadron", show=True)])
    st.state("navarino", active=True)
    st.put("allied-fleet", at=[21.70, 36.93], move="sail", via=[(21.5, 36.85), NAV_MOUTH])
    st.put("egypt-fleet", state="destroyed")

    # 14 -- Morea freed
    st.step("morea-1828", "Kapodistrias and the French corps", "1828", """
        Kapodistrias arrived in Greece as governor on 28 January 1828. France sent an expeditionary corps of
        15,000 men under Nicolas Joseph Maison, which landed at Petalidi on 30 August and helped the Greeks clear
        the Peloponnese of hostile troops, carrying out the convention Codrington had signed in Alexandria with
        Muhammad Ali for the withdrawal of all Egyptian troops; the Egyptians left in October. Seventeen scientists accompanied
        the corps. Its troops stayed until 1833.""",
            date=when(1828, 1, end=(1828, 10)), camera={"center": [22.2, 37.2], "zoom": 6.9},
            entities=[ent("Ioannis Kapodistrias", "Q220430", role="governor of Greece"),
                      ent("Nicolas Joseph Maison", "Q704188", role="commanded the French corps"),
                      ent(*OTTOMAN, role="lost the Morea", show=True)])
    st.hide("allied-fleet")
    st.hide("egypt-fleet")
    st.state("petalidi", active=True)
    st.state("nafplion", active=True)
    st.put("french-corps", start=[22.02, 36.9], at=list(PETALIDI), move="landing")
    st.put("ibrahim", start=list(METHONI), at=list(METHONI), move=None)
    conj(st)

    # 15 -- End
    st.step("settlement", "Central Greece, Poros and the end of the war", "October 1828–September 1829", """
        In October 1828 the Greeks formed a new government under Kapodistrias, who used the Russo-Turkish war to
        send the reorganised Hellenic Army into Central Greece; it advanced to seize as much territory as possible,
        including Athens and Thebes, before the Western powers imposed a ceasefire. The last major engagement, the
        Battle of Petra, was won by Demetrios Ypsilantis against Aslan Bey; the Turks gave up the land from
        Livadeia to the Spercheios in return for safe passage. The Conference of Poros met in September 1828, its
        protocol of 21 December proposed an Arta–Volos line, and the London protocol of 22 March 1829 drew the
        border farther south. The war's end is dated 12 September 1829.""",
            date=when(1828, 10, end=(1829, 9)), camera={"center": [22.6, 38.4], "zoom": 6.5},
            entities=[ent("Demetrios Ypsilantis", "Q574899", role="victor at Petra"),
                      ent("Ioannis Kapodistrias", "Q220430", role="governor"),
                      ent(*OTTOMAN, role="recognised autonomy", show=True),
                      ent(*RUSSIA, role="at war with the Porte, 1828-29", show=True)])
    st.hide("french-corps")
    st.hide("ibrahim")
    st.state("poros", active=True)
    st.state("athens", active=True, state="contested")
    st.state("gains-1829", active=True)
    st.put("greek-army", start=list(ISTHMUS), at=list(LIVADEIA), move="advance", via=[THEBES])
    conj(st)

    features = [
        march("route-prut", "Ypsilantis's march, 1821", chain(LEG_PRUT), side="greek"),
        march("route-egypt", "Egyptian fleet's passage, 1824–27", sea_chain(LEG_EGYPT), side="ottoman", route_kind="voyage"),
        city("iasi", IASI, "Iași", name="Iași", kind="city"),
        city("bucharest", BUCHAREST, "Bucharest", name="Bucharest"),
        city("areopoli", AREOPOLI, "Areopoli", name="Areopoli", kind="town"),
        city("kalamata", KALAMATA, "Kalamata", name="Kalamata", kind="town"),
        city("tripolitsa", TRIPOLITSA, "Tripolitsa", name="Tripolitsa", kind="town"),
        city("nafplion", NAFPLION, "Nafplion", name="Nafplion", kind="town"),
        city("livadeia", LIVADEIA, "Livadeia", name="Livadeia", kind="town"),
        city("athens", ATHENS, "Athens", name="Athens", qid="Q1524"),
        city("chios", CHIOS, "Chios", name="Chios", kind="town"),
        city("peta", PETA, "Peta", name="Peta", kind="village", conjectural=True),
        city("dervenakia", DERVENAKIA, "Dervenakia", name="Dervenakia", kind="village", conjectural=True),
        city("karpenisi", KARPENISI, "Karpenisi", name="Karpenisi", kind="town"),
        city("alexandria", ALEXANDRIA, "Alexandria", name="Alexandria", kind="port"),
        city("methoni", METHONI, "Methoni", name="Methoni", kind="port"),
        city("petalidi", PETALIDI, "Petalidi", name="Petalidi", kind="port"),
        city("poros", POROS, "Poros", name="Poros", kind="port"),
        site("missolonghi", MISSOLONGHI, "Missolonghi", "Third Siege of Missolonghi", "Q650567"),
        site("navarino", NAVARINO, "Navarino, 1827", "Battle of Navarino", "Q238440"),
        region("morea-held", "extent", "Countryside held by the Greeks, end of March 1821",
               hull(KALAMATA, AREOPOLI, ARGOS, (22.1, 38.0), (21.9, 37.6), km=10), side="greek"),
        region("gains-1829", "extent", "Land from Livadeia to the Spercheios, given up after Petra",
               hull(LIVADEIA, GRAVIA, ALAMANA, (22.98, 38.62), km=12), side="greek"),
    ]
    return st.doc(
        schema=3, slug="greek-war-of-independence", kind="war",
        entity={"name": "Greek War of Independence", "wikidata": "Q182062"},
        title="Greek War of Independence, 1821–1829", date_label="1821–1829", year=1821,
        period={"start": {"year": 1821, "month": 2}, "end": {"year": 1829, "month": 9}},
        camera={"center": [24.5, 38.5], "zoom": 4.9},
        intro="""The Greek War of Independence, or Greek Revolution, was fought by Greek revolutionaries against the
            Ottoman Empire from 1821 to 1829. It was planned by the secret Filiki Eteria for 25 March 1821, but the
            plot was discovered, and the first revolt began in the Danubian Principalities on 21 February. The
            revolution then took root in the Peloponnese and Central Greece, and was fought at sea around the
            islands. Ottoman Egypt, which had sent a fleet to Crete in 1822, landed Ibrahim Pasha's army in the
            Peloponnese in 1825, and in 1826 and 1827 Britain, France and Russia moved from hostility to mediation
            and finally to armed intervention at Navarino.
            The war led to the formation of modern Greece.""",
        outcome="Greek victory: after Navarino, the French corps in the Morea and the protocols of 1829–32, Greece became an independent state.",
        uncertainty=(
            "All moves, the Prut crossing, the Peta and Dervenakia points and the shaded areas are reconstructed. "
            "Civilian dead are put at 230,000–600,000 Greeks and "
            "15,000–25,000 Muslims (25,000 in another estimate). The Ottoman fleet reached Chios on 22 March or "
            "11 April 1822, and other estimates of the dead there ran upward of 50,000, with as many enslaved; "
            "another puts up to 100,000 killed or enslaved. At "
            "Missolonghi, one account has 3,000 men break out with 6,000 non-combatants following, Ibrahim deploy "
            "his whole army, 1,800 get through and 3,000–4,000 women and children enslaved; another has 7,000 of "
            "9,000 inhabitants try to escape, Ibrahim do little to block them and 1,000 reach safety. Navarino's "
            "Egyptian-Turkish losses are given as 14 of 89 ships returning and over 8,000 dead, or as 55 ships "
            "lost, 4,000 killed or wounded and 4,000 captured. At Navarino, one account has an Egyptian ship fire a cannon "
            "shot at the Sirène, which returned fire; the Allied one has the Sirène open musket fire in support, then "
            "an Ottoman corvette attack her with its guns. "
            "Russia declared war on the Ottomans in April 1828 in one "
            "account, the Ottomans on Russia in another. The French corps landed at Petalidi on 30 August 1828, "
            "or in Navarino Bay; the Peloponnese was cleared of all hostile troops by 30 October, or of its last "
            "Ottoman garrisons by the end of 1828. Scholars dispute whether Greek massacres, as at Tripolitsa, "
            "answered earlier events or were separate atrocities from the revolt's start."),
        legend=[{"swatch": "#1d4ed8", "label": "Greek forces and areas", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Ottoman and Egyptian forces", "style": "fill"},
                {"swatch": "#15803d", "label": "Allied powers", "style": "fill"},
                {"swatch": "#475569", "label": "Routes (reconstructed)", "style": "line"}],
        sources=[{"title": "Greek War of Independence — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Greek_War_of_Independence", "kind": "web"},
                 {"title": "Third siege of Missolonghi — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Third_siege_of_Missolonghi", "kind": "web"},
                 {"title": "Battle of Navarino — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Battle_of_Navarino", "kind": "web"},
                 {"title": "Chios massacre — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Chios_massacre", "kind": "web"}],
        sides=[{"id": "greek", "name": "Greek revolutionaries", "color": "#1d4ed8"},
               {"id": "ottoman", "name": "Ottoman Empire and Egypt", "color": "#b91c1c",
                "polity": {"name": OTTOMAN[0], "wikidata": OTTOMAN[1]}},
               {"id": "allies", "name": "Britain, France and Russia", "color": "#15803d"}],
        units=[{"id": "ypsilantis", "side": "greek", "kind": "army", "label": "Ypsilantis's force"},
               {"id": "morea-greeks", "side": "greek", "kind": "army", "label": "Peloponnesian forces"},
               {"id": "greek-fleet", "side": "greek", "kind": "fleet", "label": "Greek fire ships"},
               {"id": "greek-army", "side": "greek", "kind": "army", "label": "Hellenic Army"},
               {"id": "vrioni", "side": "ottoman", "kind": "army", "label": "Omer Vrioni's army"},
               {"id": "dramali", "side": "ottoman", "kind": "army", "label": "Dramali Pasha's army"},
               {"id": "scutari", "side": "ottoman", "kind": "army", "label": "Northern Albanian forces"},
               {"id": "reshid", "side": "ottoman", "kind": "army", "label": "Reshid Pasha's army"},
               {"id": "ottoman-fleet", "side": "ottoman", "kind": "fleet", "label": "Kara Ali's fleet"},
               {"id": "egypt-fleet", "side": "ottoman", "kind": "fleet", "label": "Egyptian fleet"},
               {"id": "ibrahim", "side": "ottoman", "kind": "army", "label": "Ibrahim Pasha's army"},
               {"id": "allied-fleet", "side": "allies", "kind": "fleet", "label": "Allied squadrons"},
               {"id": "french-corps", "side": "allies", "kind": "army", "label": "French expeditionary corps"}],
        features=features,
    )
