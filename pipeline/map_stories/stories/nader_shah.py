"""Nader Shah's campaigns, 1729-1747 - map story builder (schema 3, campaign).

Sources: the Wikipedia article "Nader Shah" (lead, Fall of the Safavid dynasty, Fall of the Hotaki dynasty,
First Ottoman campaign and the reconquest of the Caucasus, Shah of Iran, Invasion of India, Central Asia / North
Caucasus / Arabia / second Ottoman war, Death and aftermath), read through `brief` and `research`; battle and
campaign dates from the linked battle and war records.
Anchors: cities from OSM/Wikidata points via `places`; Damghan, Karnal from their P625.
Reconstructed (conjectural): every march line and army position between named places, the Murchakhort,
Yeghevard, Moghan, Chenab and Dagestan points, the loot's hill route in northern Punjab, the Gulf sea lane, and the hull regions.

SUPPORT:
herat: Nader Shah > Fall of the Hotaki dynasty; Nader Shah > Fall of the Safavid dynasty
isfahan: Nader Shah > Fall of the Hotaki dynasty
west-1730: Nader Shah > First Ottoman campaign and the reconquest of the Caucasus
abdication: Nader Shah > First Ottoman campaign and the reconquest of the Caucasus
baghdad: Nader Shah > First Ottoman campaign and the reconquest of the Caucasus
caucasus: Nader Shah > First Ottoman campaign and the reconquest of the Caucasus; Battle of Yeghevārd > lead
moghan: Nader Shah > Shah of Iran
kandahar: Nader Shah > Fall of the Hotaki dynasty; Nader Shah > Invasion of India
khyber: Nader Shah > Invasion of India; Battle of Karnal > Nader's entry into the Mughal Empire
karnal: Nader Shah > Invasion of India; Battle of Karnal > lead; Battle of Karnal > Muhammad Shah gathers a large force
delhi: Nader Shah > Invasion of India
chenab: Nader Shah > Invasion of India
central-asia: Nader Shah > Central Asia, North Caucasus, Arabia, and the second Ottoman war
dagestan: Nader Shah > Central Asia, North Caucasus, Arabia, and the second Ottoman war
gulf: Nader Shah > Central Asia, North Caucasus, Arabia, and the second Ottoman war
ottoman-war: Nader Shah > Central Asia, North Caucasus, Arabia, and the second Ottoman war; Battle of Kars (1745) > lead; Battle of Kars (1745) > Battle near Mosul; Ottoman–Persian War (1743–1746) > The war
quchan: Nader Shah > Death and aftermath
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

MASHHAD = (59.606, 36.297)
HERAT = (62.216, 34.349)
ISFAHAN = (51.665, 32.671)
DAMGHAN = (54.348, 36.168)
MURCHAKHORT = (51.5, 33.1)
TEHRAN = (51.39, 35.689)
TABRIZ = (46.298, 38.074)
BAGHDAD = (44.387, 33.306)
GANJA = (46.36, 40.68)
YEREVAN = (44.513, 40.178)
YEGHEVARD = (44.48, 40.32)
TIFLIS = (44.7925, 41.7225)
MOGHAN = (47.9, 39.4)
KANDAHAR = (65.716, 31.621)
GHAZNI = (68.413, 33.545)
KABUL = (69.185, 34.527)
KHYBER = (71.144, 34.094)
PESHAWAR = (71.579, 34.012)
LAHORE = (74.314, 31.566)
KARNAL = (77.07, 29.725)
DELHI = (77.22, 28.633)
CHENAB = (74.09, 32.49)
MERV = (62.19, 37.66)
BUKHARA = (64.415, 39.776)
KHIVA = (60.363, 41.378)
DERBENT = (48.289, 42.058)
BUSHEHR = (50.846, 28.931)
MUSCAT = (58.594, 23.612)
MOSUL = (43.13, 36.342)
KARS = (43.09, 40.6)
QUCHAN = (58.509, 37.106)

# route segments
R1 = [MASHHAD, (60.8, 35.6), HERAT]
R2 = [HERAT, (60.8, 35.6), MASHHAD, (57.0, 36.4), DAMGHAN, MURCHAKHORT, ISFAHAN]
R3 = [ISFAHAN, (48.5, 34.8), (53.0, 35.5), MASHHAD, HERAT]
R4 = [HERAT, MASHHAD, (55.5, 35.8), (53.0, 34.3), ISFAHAN]
R5 = [ISFAHAN, (49.0, 33.8), (46.5, 33.7), BAGHDAD]
R6 = [BAGHDAD, (45.5, 36.0), TABRIZ, GANJA, YEREVAN, YEGHEVARD]
R7 = [YEGHEVARD, GANJA, MOGHAN]
R8 = [MOGHAN, TEHRAN, MASHHAD, HERAT, (62.1, 32.4), KANDAHAR]
R9 = [KANDAHAR, GHAZNI, KABUL, KHYBER, PESHAWAR, (73.0, 33.6), (73.9, 32.4), LAHORE]
R10 = [LAHORE, (75.0, 31.0), (76.0, 30.2), KARNAL, DELHI]
R11 = [DELHI, (76.8, 30.4), (76.1, 31.3), (75.5, 32.2), (74.7, 32.6), CHENAB]
R12 = [LAHORE, PESHAWAR, KABUL, (66.9, 36.8), MERV, BUKHARA, (62.5, 40.5), KHIVA]
R13 = [KHIVA, (59.0, 38.0), MASHHAD, (53.06, 36.56), TEHRAN, (48.5, 38.2), GANJA, (48.6, 40.6), DERBENT]
R14 = [DERBENT, GANJA, TABRIZ, MOSUL, (44.0, 37.5), (44.2, 39.5), KARS]
R15 = [KARS, TABRIZ, TEHRAN, (55.0, 36.4), QUCHAN]
G1 = [BUSHEHR, (51.5, 27.6), (52.8, 26.9), (54.5, 26.0), (56.5, 26.6), (57.3, 25.3), MUSCAT]

AFS = ("Afsharid Iran", "Q63149558")
OTT = ("Ottoman Empire", "Q12560")
SAF = ("Safavid dynasty", "Q161205")
RUS = ("Russian Empire", "Q34266")
MUG = ("Mughal Empire", "Q33296")
KHI = ("Khanate of Khiva", "Q491106")
BUK = ("Khanate of Bukhara", "Q577668")


def build() -> dict:
    st = Story()

    st.step("herat", "Mashhad to Herat", "May 1729", """Iran was in pieces: Ghilzai Afghans held Isfahan, and the Ottomans and Russians had taken provinces on the borders. Nader, who had recaptured Mashhad in late 1726 as general of the Safavid claimant Tahmasp II, did not march straight on the capital. In May 1729 he first struck eastward and beat the Abdali Afghans near Herat, and many of the defeated then joined his army.""",
            date=when(1729, 5),
            entities=[ent(*AFS, role="state Nader would found", show=False), ent(*SAF, role="the dynasty Nader served", show=False),
                      ent("Nader Shah", "Q192868", role="Tahmasp Qoli, general")])
    st.state("r-east", active=True, line=chain(R1))
    st.state("mashhad", active=True)
    st.state("herat-c", active=True)
    st.put("army", start=list(MASHHAD), at=list(HERAT), move="march", via=[(60.8, 35.6)])
    conj(st)

    st.step("isfahan", "Damghan, Murchakhort and Isfahan", "September-December 1729", """The Ghilzai ruler Ashraf marched against Nader. Nader defeated him at Damghan in late September 1729 and decisively at Murchakhort in November. Ashraf fled, taking Safavid princesses with him, and Nader entered Isfahan in December and handed it to Tahmasp. The citizens' joy faded when Nader plundered them to pay his troops. Tahmasp made him governor of many eastern provinces, Khorasan among them. Ashraf was later killed by his own followers.""",
            date=when(1729, 9, end=(1729, 12)),
            entities=[ent("Battle of Damghan", "Q2888384", role="Nader's first victory over Ashraf"),
                      ent("Battle of Murche-Khort", "Q18205173", role="decisive defeat of Ashraf"),
                      ent(*SAF, role="restored at Isfahan", show=False), ent("Isfahan", "Q42053", role="capital recovered")])
    st.state("r-east", line=chain(R1, R2))
    st.state("damghan", active=True)
    st.state("murchakhort", active=True)
    st.state("isfahan-c", active=True)
    st.put("army", at=list(ISFAHAN), move="march", via=[HERAT, MASHHAD, (57.0, 36.4), DAMGHAN, MURCHAKHORT])
    conj(st)

    st.step("west-1730", "Against the Ottomans, then back east", "1730-1732", """In spring 1730 Nader attacked the Ottomans and regained most of the territory lost in the chaos. At the same time the Abdali Afghans rose and besieged Mashhad, where his brother Ebrahim was, so he broke off and marched east; it took him fourteen months to crush the revolt, and the Herat campaign is dated August 1730 to February 1732. In his absence Tahmasp's own campaign to retake Yerevan failed and the shah ceded Georgia and Armenia to the Ottomans in exchange for Tabriz.""",
            date=when(1730, 3, end=(1732, 2)),
            entities=[ent(*OTT, role="enemy, then holder of the Caucasus", show=True), ent(*AFS, role="Nader's later realm", show=False),
                      ent("Herat Campaign of 1731", "Q18206401", role="campaign against the Abdali"),
                      ent("Western Persia campaign of 1730", "Q18210700", role="first strike on the Ottomans")])
    st.state("r-mid", active=True, line=chain(R3))
    st.state("herat-c", state="held")
    st.put("army", at=list(HERAT), move="march", via=[(48.5, 34.8), (53.0, 35.5), MASHHAD])
    conj(st)

    st.step("abdication", "Tahmasp set aside", "1732", """Nader, furious at the treaty that gave Georgia and Armenia back to the Ottomans, denounced it and sought support for a new war. In Isfahan he got Tahmasp drunk, showed him to the courtiers and asked whether a man in such a state was fit to rule. In 1732 he forced the shah to abdicate in favour of Tahmasp's infant son Abbas III, and became regent. Nader now ran Iran in all but name, and planned to take Baghdad and trade it for the lost provinces.""",
            date=when(1732),
            entities=[ent(*SAF, role="the last Safavid shahs", show=False), ent("Abbas III", "Q281336", role="infant shah under Nader's regency"),
                      ent(*OTT, role="holder of Armenia and Georgia", show=True)])
    st.state("isfahan-c", state="held")
    st.state("r-mid", line=chain(R3, R4))
    st.put("army", at=list(ISFAHAN), move="march", via=[MASHHAD, (55.5, 35.8), (53.0, 34.3)])
    conj(st)

    st.step("baghdad", "Defeat before Baghdad", "1733", """Nader tried to take Baghdad to bargain for the lost provinces, but in 1733 the Ottoman general Topal Osman Pasha routed his army near the city. The 12,000 men left under Mohammad Khan Baloch to continue the siege were also put to flight. It was the only battlefield defeat Nader ever suffered; it is put down to overconfidence bred by his unbroken record. With revolts breaking out in Iran he returned with a larger force, defeated and killed Topal, and besieged Baghdad again and Ganja in the north.""",
            date=when(1733),
            entities=[ent(*OTT, role="defender of Iraq", show=True), ent("Ottoman-Persian War (1730-1735)", "Q2913821", role="the wider war"),
                      ent("Baghdad", "Q1530", role="target of the siege")])
    st.state("r-west", active=True, line=chain(R5))
    st.state("baghdad-c", active=True)
    st.put("army", at=list(BAGHDAD), move="march", via=[(49.0, 33.8), (46.5, 33.7)])
    conj(st)

    st.step("caucasus", "Ganja and Yeghevard", "March-June 1735", """In March 1735 Nader signed a treaty with the Russians at Ganja, by which they agreed to leave Iranian territory, and the two states stood allied against the Ottomans. In June he won a great victory over a much larger Ottoman force at Baghavard near Yeghevard. By the summer Iranian Armenia and Georgia were his again, and Iranian rule was re-established over the whole Caucasus and the north of the country.""",
            date=when(1735, 3, end=(1735, 6)),
            entities=[ent(*RUS, role="ally, withdrew from Iranian land", show=True), ent(*OTT, role="defeated", show=True),
                      ent("Battle of Yeghevard", "Q18162511", role="decisive victory of June 1735"),
                      ent("Caucasus Campaign", "Q18162517", role="the reconquest")])
    st.state("r-west", line=chain(R5, R6))
    st.state("ganja-c", active=True)
    st.state("yeghevard", active=True)
    st.state("caucasus", active=True, state="recovered", area=hull(GANJA, YEREVAN, TIFLIS, TABRIZ, km=60))
    st.put("army", at=list(YEGHEVARD), move="march", via=[(45.5, 36.0), TABRIZ, GANJA, YEREVAN])
    conj(st)

    st.step("moghan", "Crowned on the Moghan plain", "January-March 1736", """After a hunt on the Moghan plain, Nader proposed himself as shah in place of the boy Abbas III. Notables and clergy were summoned, and from January 1736 gathered at a qoroltai there, chosen for its size and its fodder. He was crowned on 8 March 1736, a date picked by his astrologers. He accepted only on conditions that moved Iran toward Sunni practice and made his own descendants his heirs. The Safavid line, which had ruled for over two centuries, was at an end.""",
            date=when(1736, 1, end=(1736, 3)),
            entities=[ent(*AFS, role="new empire", show=True), ent("Afsharid dynasty", "Q388739", role="founded by Nader"),
                      ent("Abbas III", "Q281336", role="deposed")])
    st.state("r-west", line=chain(R5, R6, R7))
    st.state("moghan", active=True)
    st.put("army", at=list(MOGHAN), move="march", via=[YEREVAN, GANJA])
    conj(st)

    st.step("kandahar", "Kandahar and Naderabad", "1738", """In 1738 Nader besieged and destroyed Kandahar, last seat of the Hotaki dynasty, and built a new city nearby that he called Naderabad. The Ghilzai power that had broken the Safavids was finished. Afghan rebels who had fled into India gave him a reason to look east: he asked the Mughal emperor Muhammad Shah to hand them over and was refused. Nader used this as his pretext to cross the border into a rich but decaying empire.""",
            date=when(1738),
            entities=[ent(*AFS, role="the empire", show=True), ent(*MUG, role="refused to give up the Afghan rebels", show=True),
                      ent("Kandahar", "Q45604", role="last Hotaki stronghold"), ent("Muhammad Shah", "Q558714", role="Mughal emperor")])
    st.state("r-south", active=True, line=chain(R8))
    st.state("kandahar-c", active=True, state="captured", by="iran")
    st.put("army", at=list(KANDAHAR), move="march", via=[TEHRAN, MASHHAD, HERAT, (62.1, 32.4)])
    conj(st)

    st.step("khyber", "Khyber Pass to Lahore", "Late 1738", """Nader took a small force on a flank march through nearly impassable mountains and surprised the troops of the governor of Peshawar posted at the mouth of the Khyber Pass, beating them though outnumbered two to one. In the campaign Ghazni, Kabul, Peshawar, Sindh and Lahore fell; he crossed the Khyber Pass in November and the Indus before the end of the year. Erekle II, a Georgian subject and later king of eastern Georgia, rode with a Georgian contingent. The fall of the northern Mughal lands brought alarm to Delhi.""",
            date=when(1738, end=(1738, 12)),
            entities=[ent(*MUG, role="invaded", show=True), ent(*AFS, role="invader", show=True)])
    st.state("r-south", line=chain(R8, R9))
    st.state("kabul-c", active=True, state="captured", by="iran")
    st.state("lahore-c", active=True, state="captured", by="iran")
    st.state("khyber-pass", active=True)
    st.put("army", at=list(LAHORE), move="march", via=[GHAZNI, KABUL, KHYBER, PESHAWAR, (73.0, 33.6), (73.9, 32.4)])
    conj(st)

    st.step("karnal", "Karnal", "February 1739", """Muhammad Shah raised a large army and marched out against the invaders. At Karnal, north of Delhi, Nader defeated the Mughal army in under three hours. Muhammad Shah submitted to Nader, and the road to Delhi lay open.""",
            date=when(1739, 2),
            entities=[ent("Battle of Karnal", "Q2736986", role="decisive victory"), ent(*MUG, role="defeated", show=True),
                      ent("Muhammad Shah", "Q558714", role="defeated, then submitted")])
    st.state("r-india", active=True, line=chain(R10[:-1]))
    st.state("karnal-site", active=True)
    st.put("army", at=list(KARNAL), move="march", via=[(75.0, 31.0), (76.0, 30.2)])
    conj(st)

    st.step("delhi", "The sack of Delhi", "March-May 1739", """Nader entered Delhi with Muhammad Shah. A rumour that Nader had been killed set off an attack in which Iranian soldiers were killed; about 900 Iranian soldiers were dead by midday, and Nader ordered a sack. On 22 March Iranian troops killed an estimated 20,000 to 30,000 people and enslaved up to 10,000 women and children. Muhammad Shah handed over his treasury and the Peacock Throne, and the Koh-i-Noor passed to Nader. Iranian troops left Delhi at the start of May, and Nader ceded back the lands east of the Indus.""",
            date=when(1739, 3, end=(1739, 5)),
            entities=[ent(*MUG, role="sacked, paid tribute", show=True), ent("Delhi", "Q1353", role="the sacked capital"),
                      ent("Muhammad Shah", "Q558714", role="forced to pay")])
    st.state("r-india", line=chain(R10))
    st.state("delhi-c", active=True, state="captured", by="iran")
    st.state("india-reach", active=True)
    st.put("army", at=list(DELHI), move="march", via=[(77.15, 29.2)])
    conj(st)

    st.step("chenab", "Sikhs strike the baggage in the Chenab valley", "May 1739", """Nader left India through the mountains of northern Punjab. The booty was loaded on 700 elephants, 4,000 camels and 12,000 horses. Learning his route, Sikh bands gathered and attacked in the Chenab valley, seizing much of the loot and freeing most of the captives. The Iranians, weighed down by what remained and overcome by the heat of May, did not pursue. The plunder left was so great that Nader suspended taxation in Iran for three years.""",
            date=when(1739, 5),
            entities=[ent(*AFS, role="laden with loot", show=True), ent(*MUG, role="lost the treasure", show=False)])
    st.state("r-india", line=chain(R10, R11))
    st.state("chenab-site", active=True)
    st.state("india-reach", active=False)
    st.hide("army")
    st.put("loot", start=list(DELHI), at=list(CHENAB), move="march", via=R11[1:-1])
    conj(st)

    st.step("central-asia", "Bukhara and Khiva", "1740", """Nader learned that his son Reza Qoli, left as regent, had murdered the former shah Tahmasp and his family, including the boy Abbas III, on a rumour of his father's death. Nader rebuked him but took him on the 1740 expedition into Transoxiana. Khiva was conquered and the Uzbek khanate of Bukhara forced to submit. Nader viewed Merv as vital to his north-eastern defences, and sent funds and engineers there to restore its prosperity and rebuild its dam, but Merv did not prosper.""",
            date=when(1740),
            entities=[ent(*KHI, role="conquered", show=True), ent(*BUK, role="forced to submit", show=True),
                      ent("Reza Qoli Mirza Afshar", "Q18394220", role="Nader's son and regent")])
    st.state("r-north", active=True, line=chain(R12))
    st.state("merv-c", active=True)
    st.state("bukhara-c", active=True, state="captured", by="iran")
    st.state("khiva-c", active=True, state="captured", by="iran")
    st.state("central-reach", active=True)
    st.hide("loot")
    st.put("army", start=list(LAHORE), at=list(KHIVA), move="march", via=[PESHAWAR, KABUL, (66.9, 36.8), MERV, BUKHARA, (62.5, 40.5)])
    conj(st)

    st.step("dagestan", "Dagestan", "1741", """Nader set out to punish Dagestan for the death of his brother Ebrahim Qoli in an earlier campaign. While he crossed the Mazandaran forest in 1741 an assassin shot at him and only lightly wounded him. He suspected his son Reza Qoli, whom he confined and later blinded. His health failed and the Lezgin tribes, with Avars and Laks, answered with guerrilla warfare. Nader took most of Dagestan but could not hold it, and was later forced to withdraw. In his last years he grew steadily more paranoid and cruel.""",
            date=when(1741),
            entities=[ent(*AFS, role="invader", show=True),
                      ent("Reza Qoli Mirza Afshar", "Q18394220", role="suspected, then blinded")])
    st.state("r-north", line=chain(R12, R13))
    st.state("derbent-c", active=True)
    st.put("army", at=list(DERBENT), move="march", via=[(59.0, 38.0), MASHHAD, (53.06, 36.56), TEHRAN, (48.5, 38.2), GANJA, (48.6, 40.6)])
    conj(st)

    st.step("gulf", "A fleet for the Gulf and Oman", "1743", """With the wealth he had gained Nader began to build an Iranian navy. Timber from Mazandaran went to ships built at Bushehr, and he bought thirty more in India. His forces recaptured the island of Bahrain from the Arabs, and in 1743 he conquered Oman, including its capital Muscat. Oman regained its independence after his death.""",
            date=when(1743),
            entities=[ent(*AFS, role="builder of a fleet", show=True)])
    st.state("r-gulf", active=True, line=sea_chain(G1))
    st.state("bushehr-c", active=True)
    st.state("muscat-c", active=True, state="captured", by="iran")
    st.hide("army")
    st.put("fleet", start=list(BUSHEHR), at=list(MUSCAT), move="sail", via=G1[1:-1])
    conj(st)

    st.step("ottoman-war", "The second Ottoman war", "1743-1746", """In 1743 Nader opened a new war with the Ottomans. With a huge army he took Kirkuk and Erbil, but his 40-day siege of Mosul failed, as did a siege of Kars in 1744. In August 1745 he routed an Ottoman army at Kars in a battle fought over ten days, while a force under his son Nasrollah Mirza crushed another near Mosul. Even so, he showed little of his old brilliance, and revolts over high taxes broke out in Iran. The war ended in 1746 with the Treaty of Kerden.""",
            date=when(1743, end=(1746,)),
            entities=[ent(*OTT, role="opponent", show=True), ent("Ottoman-Persian War (1743-1746)", "Q4465891", role="the war"),
                      ent("Battle of Kars (1745)", "Q18356954", role="victory of 1745")])
    st.state("r-west2", active=True, line=chain(R14))
    st.state("mosul-c", active=True)
    st.state("kars-site", active=True)
    st.hide("fleet")
    st.put("army", start=list(DERBENT), at=list(KARS), move="march", via=[GANJA, TABRIZ, MOSUL, (44.0, 37.5), (44.2, 39.5)])
    conj(st)

    st.step("quchan", "Murder at Quchan", "June 1747", """In June 1747 Nader became convinced that his own guard meant to kill him and called up Ahmad Shah Durrani and loyal troops to arrest them at dawn. News leaked, and the conspirators struck first, entering his tent at Quchan and cutting him down. His nephew Ali Qoli, probably party to the plot, succeeded as Adel Shah. The empire broke apart: Oman and the khanates regained independence, the Ottomans regained their lands, Durrani founded what became Afghanistan, and Karim Khan Zand ruled Iran by 1760.""",
            date=when(1747, 6),
            entities=[ent("Ahmad Shah Durrani", "Q46798", role="commander who founded an Afghan state"),
                      ent("Adil Shah", "Q197881", role="successor, probably in the plot"),
                      ent("Zand dynasty", "Q97629053", role="later rulers of Iran")])
    st.state("r-end", active=True, line=chain(R15))
    st.state("quchan-c", active=True)
    st.put("army", at=list(QUCHAN), move="march", via=[TABRIZ, TEHRAN, (55.0, 36.4)])
    conj(st)

    features = [
        city("mashhad", MASHHAD, "Mashhad", name="Mashhad", qid="Q121157"),
        city("herat-c", HERAT, "Herat", name="Herat", qid="Q45313"),
        city("isfahan-c", ISFAHAN, "Isfahan", name="Isfahan", qid="Q42053"),
        site("damghan", DAMGHAN, "Damghan, 1729", "Battle of Damghan", "Q2888384"),
        site("murchakhort", MURCHAKHORT, "Murchakhort, 1729", "Battle of Murche-Khort", "Q18205173", conjectural=True),
        city("baghdad-c", BAGHDAD, "Baghdad", name="Baghdad", qid="Q1530"),
        city("ganja-c", GANJA, "Ganja", name="Ganja"),
        site("yeghevard", YEGHEVARD, "Yeghevard, 1735", "Battle of Yeghevard", "Q18162511", conjectural=True),
        site("moghan", MOGHAN, "Moghan plain", "Moghan plain", None, conjectural=True),
        city("kandahar-c", KANDAHAR, "Kandahar", name="Kandahar", qid="Q45604"),
        city("kabul-c", KABUL, "Kabul", name="Kabul"),
        site("khyber-pass", KHYBER, "Khyber Pass", "Khyber Pass", None),
        city("lahore-c", LAHORE, "Lahore", name="Lahore"),
        site("karnal-site", KARNAL, "Karnal, 1739", "Battle of Karnal", "Q2736986"),
        city("delhi-c", DELHI, "Delhi", name="Delhi", qid="Q1353"),
        site("chenab-site", CHENAB, "Chenab valley", "Chenab valley", None, conjectural=True),
        city("merv-c", MERV, "Merv", name="Merv"),
        city("bukhara-c", BUKHARA, "Bukhara", name="Bukhara"),
        city("khiva-c", KHIVA, "Khiva", name="Khiva"),
        city("derbent-c", DERBENT, "Derbent", name="Derbent"),
        city("bushehr-c", BUSHEHR, "Bushehr", name="Bushehr", kind="port"),
        city("muscat-c", MUSCAT, "Muscat", name="Muscat", kind="port"),
        city("mosul-c", MOSUL, "Mosul", name="Mosul"),
        site("kars-site", KARS, "Kars, 1745", "Battle of Kars (1745)", "Q18356954"),
        city("quchan-c", QUCHAN, "Quchan", name="Quchan"),
        march("r-east", "Campaign in Khorasan and Isfahan, 1729", chain(R1, R2), route_kind="campaign"),
        march("r-mid", "Back east and to Isfahan, 1730-32", chain(R3, R4), route_kind="campaign"),
        march("r-west", "Western front, 1733-36", chain(R5, R6, R7), route_kind="campaign"),
        march("r-south", "To Kandahar and the Punjab, 1738", chain(R8, R9), route_kind="campaign"),
        march("r-india", "Karnal and Delhi, 1739", chain(R10, R11), route_kind="campaign"),
        march("r-north", "Transoxiana and Dagestan, 1740-41", chain(R12, R13), route_kind="campaign"),
        march("r-gulf", "Fleet to Muscat, 1743", sea_chain(G1), route_kind="voyage"),
        march("r-west2", "Second Ottoman war, 1743-46", chain(R14), route_kind="campaign"),
        march("r-end", "To Quchan, 1747", chain(R15), route_kind="campaign"),
        region("caucasus", "front", "Caucasus recovered by 1735", hull(GANJA, YEREVAN, TIFLIS, TABRIZ, km=60), side="iran"),
        region("india-reach", "extent", "Lands overrun in the Indian campaign", hull(KANDAHAR, KABUL, PESHAWAR, LAHORE, DELHI, km=50), side="iran"),
        region("central-reach", "influence", "Nader's reach in Transoxiana", hull(MERV, BUKHARA, KHIVA, km=60), side="iran"),
    ]
    return st.doc(
        schema=3, slug="nader-shah", kind="campaign",
        entity={"name": "Nader Shah", "wikidata": "Q192868"},
        title="Nader Shah's campaigns, 1729-1747", date_label="1729-1747", year=1729,
        period={"start": {"year": 1729, "month": 5}, "end": {"year": 1747, "month": 6}},
        camera={"center": [58.0, 35.0], "zoom": 3.4},
        intro="""In 1729 Iran was shattered. Ghilzai Afghans had overthrown the Safavid shah and held Isfahan, while the Ottomans and Russians had taken provinces on the borders. Nader, a Khorasani of the Afshar tribe, rose as general of the Safavid claimant Tahmasp II. He expelled the Afghans, beat the Ottomans back from Armenia and Georgia, removed the Safavids and was crowned shah in 1736. He then took Kandahar, invaded the Mughal Empire, won at Karnal and sacked Delhi in 1739, subdued Khiva and Bukhara, fought in Dagestan, took Oman and fought a second Ottoman war. In June 1747 his own officers murdered him at Quchan.""",
        outcome="Nader's victories briefly made him West Asia's most powerful sovereign; after his murder in 1747 the empire broke into pieces, and the Zand dynasty ruled Iran by 1760.",
        uncertainty="""Every march line and army position between named places is reconstructed, as are the Murchakhort, Yeghevard, Moghan and Chenab sites, the loot's hill route in northern Punjab, the Gulf sea lane and the shaded regions. Sources date Karnal to 13 February and to 24 February 1739. Nader's birth year is also disputed (1688 or 1698). The numbers at Karnal differ: one account gives Muhammad Shah an army of some 300,000 and has Nader outnumbered five to one; another counts a Mughal war-camp of 300,000 including non-combatants, of whom 75,000 were deployed in the field, against a Persian force that Rustam Ali estimates at about 55,000 mounted men. At Yeghevard Nader is said to have been outnumbered nearly six to one; another account has the Ottoman force four or five times the size of his own. One account has the Khyber Pass victory lead to the capture of Ghazni, Kabul, Peshawar, Sindh and Lahore; another dates the loss of Kabul to June 1738 and Nader's crossing of the pass to November. Accounts of the Treaty of Kerden also differ: one has the Ottomans let Nader occupy Najaf, another says the boundaries were left unchanged and Baghdad stayed Ottoman. One account has Nader capture Muhammad Shah after Karnal; another has the emperor come to Nader's camp with much ceremony on 26 February to negotiate and then return to his own encampment. The dead of the sack of Delhi (20,000 to 30,000) are an estimate, and the exact month of the 1741 Dagestan operations is not given.""",
        legend=[{"swatch": "#b91c1c", "label": "Nader's march (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Territory under Nader's control", "style": "fill"}],
        sources=[{"title": "Nader Shah - Wikipedia", "url": "https://en.wikipedia.org/wiki/Nader_Shah", "kind": "web"}],
        sides=[{"id": "iran", "name": "Nader's Iran", "color": "#b91c1c", "polity": {"name": AFS[0], "wikidata": AFS[1]}}],
        units=[{"id": "army", "side": "iran", "kind": "army", "label": "Nader's army"},
               {"id": "fleet", "side": "iran", "kind": "fleet", "label": "Iranian Gulf fleet"},
               {"id": "loot", "side": "iran", "kind": "caravan", "label": "Loot from Delhi"}],
        features=features,
    )
