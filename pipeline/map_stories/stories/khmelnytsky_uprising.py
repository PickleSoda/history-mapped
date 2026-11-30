"""Khmelnytsky Uprising, 1648-1654 — map story builder (schema 3, war).
Sources: the Wikipedia article "Khmelnytsky Uprising" and the articles of its battles, read through `brief` and `research`.
Anchors: towns and battle sites from their P625 (Zhovti Vody battle site, about 20 miles north of the town, Korsun, Berestechko, Batih, Zhvanets, Zbarazh);
the 1648 Sich is the Mykytyn Sich at Mykytyn Rih (Nikopol, P625 of Q4319838), not Khortytsia; Pyliavtsi uses the Wikidata point. Reconstructed: all march lines, the unit positions between battles,
the peasant-revolt area and the autonomy areas (hulls around named towns)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

SICH = (34.41, 47.55)        # Mykytyn Sich at Mykytyn Rih (present Nikopol), Wikidata P625 of Q4319838
KORSUN_TOWN = (31.26, 49.42)  # the hetmans' camp on the Ros by the town
ZHYTOMYR = (28.66, 50.25)
CHERKASY = (32.06, 49.44)
ZHOVTI = (33.73, 48.63)      # Battle of Zhovti Vody, P625 of Q1073645 (about 20 miles north of the town)
KORSUN = (31.17, 49.44)      # battle P625
BILA = (30.12, 49.80)        # Bila Tserkva
PYL = (27.46, 49.60)         # Wikidata P625 of the battle, doubtful
LVIV = (24.03, 49.84)
ZAMOSC = (23.26, 50.72)
KYIV = (30.52, 50.45)
PEREI = (31.44, 50.06)       # Pereiaslav
ZBARAZH = (25.78, 49.66)
ZBORIV = (25.14, 49.66)
BEREST = (25.12, 50.35)
BATIH = (29.28, 48.59)
ZHVAN = (26.48, 48.55)
KHOTYN = (26.49, 48.51)
BAKH = (33.85, 44.75)        # Bakhchysarai
PEREKOP = (33.7, 46.15)
NEMYRIV = (28.84, 48.97)
BYKHAW = (30.24, 53.52)
MOGILEV = (30.34, 53.91)
NIZHYN = (31.89, 51.05)
LUBNY = (33.00, 50.02)
NOVHOROD = (33.26, 52.00)
LUTSK = (25.34, 50.75)
KOLOMYIA = (25.04, 48.53)
CHERNIHIV = (31.29, 51.50)
SLUCH = (27.21, 49.76)       # Starokostiantyniv
UMAN = (30.20, 48.75)

L1 = [SICH, (34.2, 48.1), ZHOVTI]
L2 = [ZHOVTI, (32.3, 48.9), KORSUN]
L3 = [KORSUN, BILA]
L4 = [BILA, (28.8, 49.7), PYL]
L5 = [PYL, (26.0, 49.6), LVIV, ZAMOSC]
L6 = [ZAMOSC, (24.5, 50.5), (27.0, 50.6), KYIV, PEREI]
L7 = [PEREI, (30.5, 50.4), (28.5, 50.0), SLUCH, ZBARAZH, ZBORIV]
L8 = [ZBORIV, BEREST]
L9 = [BEREST, (26.8, 50.0), (28.5, 49.9), BILA]
L10 = [BILA, (29.5, 49.2), BATIH]
L11 = [BATIH, (28.0, 48.6), ZHVAN]
L12 = [ZHVAN, (28.7, 49.0), BILA, PEREI]
LZ = [PEREI, (31.0, 51.3), (30.5, 52.4), BYKHAW, MOGILEV]
T_ZV = [BAKH, PEREKOP, (33.6, 47.3), ZHOVTI]
T_KO = [ZHOVTI, (32.3, 48.9), KORSUN]
T_PY = [BAKH, PEREKOP, (31.0, 48.0), (29.0, 49.0), PYL]
T_ZB = [BAKH, PEREKOP, (30.0, 48.5), (27.5, 49.2), ZBORIV]
T_BA = [BAKH, PEREKOP, (31.5, 47.8), BATIH]
T_ZH = [BAKH, PEREKOP, (30.0, 47.9), (28.0, 48.2), ZHVAN]
T_UM = [BAKH, PEREKOP, (32.0, 47.5), UMAN]

COSS = ("Zaporozhian Sich", "Q2418795")
CWL = ("Polish-Lithuanian Commonwealth", "Q172107")
CRIM = ("Crimean Khanate", "Q160440")
RUS = ("Tsardom of Russia", "Q186096")
HET = ("Cossack Hetmanate", "Q212439")
BOH = ("Bohdan Khmelnytsky", "Q203808")


def build() -> dict:
    st = Story()

    def go(uid, leg, **kw):
        st.put(uid, at=list(leg[-1]), move="march", via=leg[1:-1], **kw)

    st.step("sich", "Khmelnytsky takes the Sich", "January 1648",
            """On 25 January 1648 (4 February New Style, in one account) Bohdan Khmelnytsky came to an island south of Khortytsia with a few hundred Cossacks and attacked the Sich on Mykytyn Rih, held by Crown troops and Registered Cossacks. The garrison was beaten, the Registered Cossacks joined him and a Commonwealth attempt to retake the Sich failed. He was elected hetman, by the end of the month in one account, in mid-February or at a council on 19 April in others. He spent the following weeks recruiting, buying gunpowder and sending envoys to the Crimean Khanate, and in the spring Khan Islam III Giray agreed to an alliance.""",
            date=when(1648, 1, end=(1648, 3)), camera={"center": [33.5, 48.2], "zoom": 5.6},
            entities=[ent(*COSS, role="rebel host", show=True), ent(*BOH, role="elected hetman"),
                      ent(*CWL, role="the state attacked", show=True), ent(*CRIM, role="allied from spring 1648", show=True)])
    st.state("sich", active=True)
    st.put("cos", start=list(SICH), at=list(SICH), move="march")

    st.step("zhovti", "Zhovti Vody", "April-May 1648",
            """A Commonwealth force under Stefan Potocki, given as about 3,000 or 3,500-5,000 men, went to meet Khmelnytsky without waiting for Jeremi Wisniowiecki, while Registered Cossacks were sent down the Dnieper. Khmelnytsky left the Sich in late April and joined 3,000-4,000 Tatars of Tugay Bey; his army is put at about 8,000 on leaving, or at a main body of 2,000 leaving on 22 April, with 4,000-5,000 Cossacks at the battle. From 29 April the Polish troops held a defensive camp at Zhovti Vody, while the main Cossack force went to the Dnieper and won over the Registered Cossacks there; two Cossack regiments in the Polish camp later deserted too, and talks began. In one account the talks failed and Khmelnytsky ordered the camp stormed on 14 May; in another the Poles gave up their cannon for safe passage, and Khmelnytsky broke the agreement and imprisoned their deputies. After a breakout attempt, on the night of 15-16 May the Polish troops were encircled and routed.""",
            date=when(1648, 4, end=(1648, 5)), camera={"center": [33.0, 47.8], "zoom": 5.4},
            entities=[ent("Battle of Zhovti Vody", "Q1073645", role="first Cossack victory"), ent(*CRIM, role="allied", show=True),
                      ent("Tugay Bey", "Q983357", role="Tatar commander"), ent(*CWL, show=True)])
    st.state("route", active=True, line=chain(L1))
    st.state("zv", active=True, state="contested")
    go("cos", L1)
    st.put("tat", start=list(BAKH), at=list(ZHOVTI), move="march", via=T_ZV[1:-1]); conj(st)
    st.put("crown", start=[33.9, 48.9], at=list(ZHOVTI), move="march")

    st.step("korsun", "Korsun", "25-26 May 1648",
            """After Zhovti Vody the Cossacks marched north towards the camp of the two Crown hetmans, Mikolaj Potocki and Marcin Kalinowski, on the Ros river near Korsun. On 25 May the troops of Colonel Maksym Kryvonis, helped by Tugay Bey's Tatars, cut off the line of retreat. In a breakout attempt the hetmans' column was caught in a deep ravine on the road from Korsun to Bohuslav. Both commanders were taken prisoner by the Tatars. In one account most of their soldiers died; in another over 8,500 were captured, about 1,500 escaped and the rest were killed, from an army put at 4,000 to 20,000; a third gives 500 killed and 95% of the army taken prisoner. King Wladyslaw IV had died a few days earlier, leaving the Crown without a ruler.""",
            date=when(1648, 5, end=(1648, 5)), camera={"center": [32.2, 49.0], "zoom": 5.8},
            entities=[ent("Battle of Korsun", "Q2443770", role="Crown army destroyed"), ent("Maksym Kryvonis", "Q2624048", role="Cossack colonel"),
                      ent("Mikołaj Potocki", "Q2626598", role="captured"), ent("Marcin Kalinowski", "Q1960458", role="captured"),
                      ent("Władysław IV Vasa", "Q54054", role="died in May 1648")])
    st.state("route", line=chain(L1, L2))
    st.state("zv", state="held")
    st.state("ko", active=True, state="contested")
    go("cos", L2)
    st.put("tat", start=list(ZHOVTI), at=list(KORSUN), move="march", via=T_KO[1:-1]); conj(st)
    st.hide("crown")
    st.put("hetm", start=list(KORSUN_TOWN), at=list(KORSUN), move="march"); conj(st)

    st.step("summer", "First talks and a country in revolt", "May-August 1648",
            """In June chancellor Jerzy Ossolinski sent a delegation under the Orthodox nobleman Adam Kysil to the rebels. Khmelnytsky halted at Bila Tserkva and set out his demands: more Registered Cossacks, return of churches to the Orthodox and five years of unpaid wages. Meanwhile the revolt spread far beyond his army. In June rebel bands in Left-bank Ukraine took Lubny, Nizhyn and Novhorod-Siverskyi, and by the end of the summer it reached Galicia. Cossacks and rebel peasants killed Poles, Catholic and Uniate clergy and Jews; a 2014 estimate puts the Jews killed by Cossacks at Nemyriv in May at 3,000-6,000. Wisniowiecki's troops, retreating west, took reprisals on civilians and burned towns and villages.""",
            date=when(1648, 6, end=(1648, 8)), camera={"center": [29.5, 50.0], "zoom": 4.9},
            entities=[ent(*HET, role="state taking shape", show=True), ent("Jeremi Wiśniowiecki", "Q963002", role="led reprisals"),
                      ent("Jewish people", "Q7325", role="victims of the massacres")])
    st.state("route", line=chain(L1, L2, L3))
    st.state("ko", state="held")
    st.state("revolt", active=True, state="contested", area=hull(NIZHYN, LUBNY, NOVHOROD, NEMYRIV, KORSUN, LUTSK, km=30))
    st.state("bila", active=True)
    st.state("nemyriv", active=True)
    go("cos", L3)
    st.hide("tat"); st.hide("hetm")
    st.note(NEMYRIV, "Nemyriv, May 1648: Jews killed", "death")

    st.step("pyliavtsi", "Pyliavtsi", "September 1648",
            """From late June royal troops under Wladyslaw Dominik Zaslawski, Mikolaj Ostrorog and Aleksander Koniecpolski gathered in Volhynia, slowed by an enormous baggage train; their strength is given as 35,000-40,000 or about 80,000. On the Ikva river they faced Cossacks, counted at 50,000-70,000, with Tatar cavalry; another count puts the Cossack and Tatar force at 84,000. At Pyliavtsi the Commonwealth infantry was destroyed and the commanders fled. The rebels took the Commonwealth artillery, over 90 cannon in one count and 80 in another, and large stores valued at 7-10 million zloty, and the road west lay open. The battle is dated 21-23 September, with the armies facing each other on the Ikva on 23 September; another account has the Crown army camped on the Ikva from 8 September and routed after an attack on 13 September.""",
            date=when(1648, 9, end=(1648, 9)), camera={"center": [28.5, 49.6], "zoom": 5.4},
            entities=[ent("Battle of Pyliavtsi", "Q1973061", role="Commonwealth defeat"), ent(*CWL, show=True), ent(*CRIM, role="allied cavalry")])
    st.state("route", line=chain(L1, L2, L3, L4))
    st.state("pyl", active=True, state="contested")
    go("cos", L4)
    st.put("tat", start=list(BILA), at=list(PYL), move="march", via=T_PY[3:-1]); conj(st)
    st.put("crown", start=[25.5, 50.2], at=list(PYL), move="march", via=[(26.3, 49.9)]); conj(st)

    st.step("lvivzamosc", "Lviv and Zamosc", "October-November 1648",
            """The Cossack army reached Lviv in early October and besieged it for about three weeks, lifting the siege for a ransom of 200,000 ducats, much of it used to pay the Tatar allies. On 26 October it began to besiege Zamosc. Behind it the peasant war went on devastating noble estates in Volhynia, Galicia and Pokuttia. The Sejm considered a general levy under Wisniowiecki. Hunger, disease and flagging motivation reduced the Cossack army. John II Casimir was elected king on 17 November, Khmelnytsky had hinted at supporting him, and on 23-24 November the Cossacks left Zamosc.""",
            date=when(1648, 10, end=(1648, 11)), camera={"center": [26.0, 49.9], "zoom": 5.2},
            entities=[ent("John II Casimir of Poland", "Q53452", role="elected king 17 November"), ent(*CWL, show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5))
    st.state("pyl", state="held")
    st.state("lviv", active=True, state="contested")
    st.state("zamosc", active=True, state="contested")
    st.state("revolt", area=hull(NIZHYN, LUBNY, NOVHOROD, NEMYRIV, KORSUN, LUTSK, LVIV, KOLOMYIA, km=30))
    go("cos", L5)
    st.hide("crown")
    st.hide("tat")

    st.step("kyiv", "Entry into Kyiv and the claims of 1649", "January-February 1649",
            """According to Hrushevsky, the new king wrote asking Khmelnytsky to stop and await a royal delegation, and he agreed. He turned back and ordered rebel peasants to obey their landlords. On 2 January 1649 he entered Kyiv, where Patriarch Paisius of Jerusalem and Metropolitan Sylvester Kosiv greeted him. In February, at talks with Adam Kysil in Pereiaslav, he called himself sole autocrat of Rus and claimed the land as far as Lviv, Chelm and Halych. The Polish envoys understood that he now presented himself as head of a separate state, not just of the Zaporozhian Host.""",
            date=when(1649, 1, end=(1649, 2)), camera={"center": [29.5, 50.4], "zoom": 5.4},
            entities=[ent(*BOH, role="entered Kyiv"), ent(*HET, role="claims a state", show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6))
    st.state("lviv", state="held"); st.state("zamosc", state="held")
    st.state("kyiv", active=True, state="held")
    st.state("revolt", active=False)
    st.state("pereiaslav", active=True)
    go("cos", L6)

    st.step("zboriv", "Zbarazh and Zboriv", "July-August 1649",
            """By late May 1649 a force reported at 120,000-150,000 men, among them 30,000-40,000 Cossacks, had gathered near Kyiv, with Khan Islam III Giray arriving in person. The Crown army, up to 15,000, fell back to the fortress of Zbarazh; advance forces of the Cossacks and Tatars reached it by 10 July and, after failed assaults, besieged it (the siege is also dated from 20 July); the force there is put at around 130,000, two thirds of them Cossacks. When King John II Casimir advanced with a relief army, Khmelnytsky and the khan ambushed it at the Strypa near Zboriv on 15 August. The king was surrounded, and days later, on 17, 18 or 19 August by different accounts, the Treaty of Zboriv gave autonomy to the Kyiv, Bratslav and Chernihiv voivodeships and an amnesty to the rebels.""",
            date=when(1649, 7, end=(1649, 8)), camera={"center": [27.5, 49.9], "zoom": 5.3},
            entities=[ent("Siege of Zbarazh", "Q831792", role="besieged fortress"), ent("Treaty of Zboriv", "Q729936", role="signed August 1649"),
                      ent(*CRIM, role="allied", show=True), ent(*CWL, show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7))
    st.state("zbarazh", active=True, state="contested")
    st.state("zboriv", active=True, state="held")
    st.state("autonomy", active=True, state="founded", area=hull(KYIV, CHERNIHIV, NOVHOROD, LUBNY, UMAN, NEMYRIV, SLUCH, PEREI, km=25))
    go("cos", L7)
    st.put("tat", start=list(BAKH), at=list(ZBORIV), move="march", via=T_ZB[1:-1]); conj(st)
    st.put("crown", start=list(ZAMOSC), at=list(ZBORIV), move="march", via=[(24.2, 50.2)]); conj(st)
    st.note(ZBARAZH, "Zbarazh besieged, July-August 1649", "clash")

    st.step("berestechko", "Berestechko", "June-July 1651",
            """After the Zboriv settlement collapsed, the Sejm raised the army and called a levy in December 1650; by April 1651 regulars, mercenaries and noble militia stood near Sokal. Boguslaw Radziwill, one of the Polish commanders, put the Crown Army at 80,000 (40,000 regulars and 40,000 noble levy); the historians Wojcik, Gierowski and Czaplinski give 60,000-63,000. Khmelnytsky's army was reported at up to 100,000, with 30,000-40,000 Tatars. Fighting at Berestechko began on 28 June. Jeremi Wisniowiecki's cavalry and German mercenaries turned the battle: in one account the Germans reached the khan's tent after midnight; in another the charge came at 3 p.m. on 30 June and Polish artillery fired at the khan's standard. The Tatars fled and Khmelnytsky, trying to stop them, was held captive by them. The Cossack camp held for ten days; its retreat across the Pliashivka cost the rearguard and much artillery. Piasecki and Brzostowski, who fought there, put the Cossacks and peasants killed in the retreat at 3,000 and the Tsar's envoy Bogdanov at 4,000; another account gives over 8,000.""",
            date=when(1651, 6, end=(1651, 7)), camera={"center": [25.6, 50.1], "zoom": 5.8},
            entities=[ent("Battle of Berestechko", "Q593045", role="Commonwealth victory"), ent("Ivan Bohun", "Q730067", role="led the retreat"),
                      ent(*CRIM, role="allied", show=True), ent(*CWL, show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8))
    st.state("berest", active=True, state="contested")
    go("cos", L8)
    st.put("tat", start=list(BAKH), at=list(BEREST), move="march", via=T_ZB[1:-1] + [ZBORIV]); conj(st)
    st.put("crown", start=[24.3, 50.5], at=list(BEREST), move="march")

    st.step("bilatserkva", "The Treaty of Bila Tserkva", "Summer-September 1651",
            """After Berestechko Right-bank landowners regained their estates and many people fled east of the Dnieper. The Commonwealth pursuit was harassed by peasant partisans and weakened by hunger and epidemics, and Jeremi Wisniowiecki died on the march near Pavoloch. Khmelnytsky got free of Tatar captivity: in one account he escaped; in another the khan, Islam III Giray, soon released him after promises of money. He then reached Bila Tserkva and gathered an army of about 25,000 Cossacks and 6,000 Nogays. On 28 September (18 September Old Style) the exhausted sides signed the Treaty of Bila Tserkva, cutting the Cossack register to 20,000, limiting autonomy to the Kyiv voivodeship and barring foreign contacts. The Sejm of 1652 never ratified it, after a deputy used the liberum veto.""",
            date=when(1651, 8, end=(1651, 9)), camera={"center": [29.0, 50.0], "zoom": 5.4},
            entities=[ent("Treaty of Bila Tserkva", "Q2379459", role="signed 28 September 1651"), ent("Jeremi Wiśniowiecki", "Q963002", role="died August 1651"),
                      ent(*HET, show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9))
    st.state("berest", state="held")
    st.state("autonomy", state="held", area=hull(KYIV, BILA, PEREI, (30.0, 50.9), ZHYTOMYR, CHERKASY, LUBNY, km=20))
    go("cos", L9)
    st.hide("tat")
    st.put("crown", start=list(BEREST), at=list(BILA), move="march", via=L9[1:-1]); conj(st)

    st.step("batih", "Batih", "June 1652",
            """With the treaty unratified, Khmelnytsky prepared for new war in April 1652; the stated occasion was a Cossack and Tatar expedition into Moldova under his son Tymish. Field Hetman Marcin Kalinowski, with about 12,000 hussars and 8,000 infantry, camped at Batih mountain near Ladyzhyn to stop it. In one account Tatar cavalry took the camp by surprise and surrounded it by the evening of 1 June; in another the Polish cavalry attacked a relatively small Tatar vanguard on 1 June, Khmelnytsky's main forces passed round the camp unnoticed in the night, and on the second day Kalinowski found himself surrounded by Cossack and Tatar forces. In both, the camp was stormed on the second day. Kalinowski died with half his hussars. Khmelnytsky ordered Polish prisoners, some of them bought from the Tatars, to be killed, in an event known as the Batih massacre.""",
            date=when(1652, 6, end=(1652, 6)), camera={"center": [29.2, 49.0], "zoom": 5.8},
            entities=[ent("Battle of Batih", "Q2236860", role="Cossack-Tatar victory"), ent("Marcin Kalinowski", "Q1960458", role="killed"),
                      ent(*CRIM, role="allied", show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10))
    st.state("batih", active=True, state="contested")
    st.state("autonomy", active=False)
    go("cos", L10)
    st.put("tat", start=list(BAKH), at=list(BATIH), move="march", via=T_BA[1:-1]); conj(st)
    st.put("crown", start=[28.0, 49.7], at=list(BATIH), move="march"); conj(st)

    st.step("zhvanets", "Zhvanets", "1653",
            """After Batih the Sejm refused to restore the Treaty of Zboriv. In March 1653 Stefan Czarniecki's troops devastated the Bratslav area, and in July the king took command of the Crown army at Hlyniany near Lviv. Later in the year about 40,000 Commonwealth soldiers camped at Zhvanets on the Dniester, across from Khotyn, where a Cossack army of similar size, supported by Tatars, blockaded them. After an exhausting siege Khan Islam III Giray began talks. In one account the royal army camped there in early October and a peace treaty was signed on 17 December 1653; in another the siege began in late August or September and ended on 15 or 16 December with an oral truce between the Poles and the Tatars, after which Khmelnytsky had to end the siege and the Poles agreed to renew the Treaty of Zboriv.""",
            date=when(1653, 3, end=(1653, 12)), camera={"center": [27.2, 48.9], "zoom": 5.8},
            entities=[ent("Siege of Zhvanets", "Q4087375", role="blockade of the royal army"), ent("Stefan Czarniecki", "Q561031", role="devastated Bratslav area, 1653"),
                      ent(*CWL, show=True), ent(*CRIM, role="khan opened the peace talks", show=True)])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11))
    st.state("batih", state="held")
    st.state("zhvanets", active=True, state="contested")
    go("cos", L11)
    st.put("tat", start=list(BATIH), at=list(ZHVAN), move="march", via=[(28.0, 48.6)]); conj(st)
    st.put("crown", start=list(LVIV), at=[26.4, 48.62], move="march", via=[(25.2, 49.2)]); conj(st)

    st.step("pereiaslav", "Pereiaslav and the Russian alliance", "October 1653-January 1654",
            """While Zhvanets was still besieged, on 11 October 1653 the Zemsky Sobor in Moscow agreed to accept the Zaporozhian Host under the tsar's rule. In January 1654, at Pereiaslav, the Cossack leadership pledged allegiance to Tsar Alexis in exchange for military protection; the tsar's envoy Vasily Buturlin refused to swear an oath in return, and the exact nature of the relationship is a matter of scholarly controversy. Weakened by the wars, Khmelnytsky had persuaded the Cossacks to the alliance. The war, after six years, gained an international character and led to the Russo-Polish War of 1654-1667.""",
            date=when(1654, 1, end=(1654, 1)), camera={"center": [31.0, 50.5], "zoom": 5.4},
            entities=[ent("Pereyaslav Agreement", "Q525758", role="Cossacks accept the tsar"), ent(*RUS, role="tsar accepts the Cossack Host", show=True),
                      ent(*HET, show=True), ent("Alexis I", "Q7731", role="tsar")])
    st.state("route", line=chain(L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L12))
    st.state("zhvanets", state="held")
    st.state("pereiaslav", state="held")
    go("cos", L12)
    st.hide("tat"); st.hide("crown")

    st.step("belarus", "The Cossack corps in Belarus", "1654",
            """Under the new alliance an 18,000-strong Cossack corps under acting hetman Ivan Zolotarenko joined the tsar's army in the invasion of Belarus. By July 1654 it had occupied the areas of Bykhaw, Krychaw and Mogilev, where it spent the winter. In summer 1655 the corps went on to Svislach, Minsk, Vilnius and Grodno. The war was now moving beyond the borders of the Commonwealth's Ukrainian lands and into a Russo-Polish struggle.""",
            date=when(1654, 5, end=(1654, 7)), camera={"center": [31.0, 52.0], "zoom": 5.0},
            entities=[ent("Ivan Zolotarenko", "Q1959225", role="acting hetman"), ent(*RUS, role="allied army", show=True),
                      ent("Russo-Polish War", "Q631991", role="1654-1667")])
    st.state("route2", active=True, line=chain(LZ))
    st.state("bykhaw", active=True)
    st.state("mogilev", active=True)
    st.put("zol", start=list(PEREI), at=list(MOGILEV), move="march", via=LZ[1:-1]); conj(st)

    st.step("counter", "The Polish-Tatar counterstroke", "June-October 1654",
            """Facing the Cossack-Muscovite alliance, Poland signed an eternal treaty with the Crimean Khanate at Bakhchysarai in June 1654, ending the khan's union with Khmelnytsky. In October a 30,000-strong force under Seweryn Potocki entered the Bratslav region while the Tatars moved towards Uman. The raid devastated Podolia, and thousands fled to Moldova. It delayed Khmelnytsky's own offensive towards Volhynia. The fighting continued past this story's span: in January 1655 the allies met the Crown army at Okhmativ, to a stalemate.""",
            date=when(1654, 10, end=(1654, 10)), camera={"center": [29.5, 49.6], "zoom": 5.4},
            entities=[ent(*CWL, show=True), ent(*CRIM, role="now allied with Poland", show=True), ent(*COSS, show=True)])
    st.hide("zol")
    st.put("tat", start=list(BAKH), at=list(UMAN), move="march", via=T_UM[1:-1]); conj(st)
    st.put("crown", start=[25.5, 49.5], at=[28.0, 49.2], move="march", via=[(26.8, 49.3)]); conj(st)
    st.state("route2", line=chain(LZ))

    features = [
        city("sich", SICH, "Mykytyn Sich", name="Mykytyn Sich", qid="Q4319838", kind="town"),
        site("zv", ZHOVTI, "Zhovti Vody, April-May 1648", "Battle of Zhovti Vody", "Q1073645"),
        site("ko", KORSUN, "Korsun, 25-26 May 1648", "Battle of Korsun", "Q2443770"),
        city("bila", BILA, "Bila Tserkva", name="Bila Tserkva", kind="town"),
        city("nemyriv", NEMYRIV, "Nemyriv", name="Nemyriv", kind="town"),
        site("pyl", PYL, "Pyliavtsi, September 1648", "Battle of Pyliavtsi", "Q1973061", conjectural=True),
        city("lviv", LVIV, "Lviv", name="Lviv", qid="Q36036", kind="city"),
        city("zamosc", ZAMOSC, "Zamosc", name="Zamosc", kind="town"),
        city("kyiv", KYIV, "Kyiv", name="Kyiv", kind="city"),
        city("pereiaslav", PEREI, "Pereiaslav", name="Pereiaslav", kind="town"),
        site("zbarazh", ZBARAZH, "Siege of Zbarazh, 1649", "Siege of Zbarazh", "Q831792"),
        site("zboriv", ZBORIV, "Zboriv, 15 August 1649", "Battle of Zboriv", "Q2470292"),
        site("berest", BEREST, "Berestechko, 1651", "Battle of Berestechko", "Q593045"),
        site("batih", BATIH, "Batih, 1-2 June 1652", "Battle of Batih", "Q2236860"),
        site("zhvanets", ZHVAN, "Zhvanets, 1653", "Siege of Zhvanets", "Q4087375"),
        city("bykhaw", BYKHAW, "Bykhaw", name="Bykhaw", kind="town"),
        city("mogilev", MOGILEV, "Mogilev", name="Mogilev", kind="town"),
        march("route", "Khmelnytsky's campaigns, 1648-1654", chain(L1), route_kind="campaign"),
        march("route2", "Cossack corps into Belarus, 1654", chain(LZ), route_kind="campaign"),
        region("revolt", "affected", "Area of the peasant revolt, 1648", hull(NIZHYN, LUBNY, NOVHOROD, NEMYRIV, KORSUN, LUTSK, km=30), side="cossack"),
        region("autonomy", "extent", "Cossack autonomy under the treaties", hull(KYIV, CHERNIHIV, NOVHOROD, LUBNY, UMAN, NEMYRIV, SLUCH, PEREI, km=25), side="cossack"),
    ]
    return st.doc(
        schema=3, slug="khmelnytsky-uprising", kind="war",
        entity={"name": "Khmelnytsky Uprising", "wikidata": "Q641479"},
        title="Khmelnytsky Uprising, 1648-1654", date_label="1648-1654", year=1648,
        period={"start": {"year": 1648, "month": 1}, "end": {"year": 1654, "month": 10}},
        camera={"center": [30.0, 49.5], "zoom": 4.8},
        intro="""In January 1648 the Cossack Bohdan Khmelnytsky seized the Zaporozhian Sich and began a rebellion in the eastern lands of the Polish-Lithuanian Commonwealth. Allied at first with the Crimean Khanate and joined by a rebelling peasantry, the Cossacks beat Commonwealth armies at Zhovti Vody, Korsun and Pyliavtsi in 1648, reached Lviv and Zamosc, and won autonomy at Zboriv in 1649. The war was marked by mass killings of Poles, Jews and Roman Catholic and Uniate clergy by Cossacks and rebelling peasants, and by reprisals by the Polish nobility and army, especially Jeremi Wisniowiecki's troops. A defeat at Berestechko in 1651, the unratified Treaty of Bila Tserkva, the victory at Batih, the Zhvanets peace of 1653 and, in 1654, the Pereiaslav agreement with the Tsardom of Russia follow. This map follows the war from January 1648 to October 1654, with the main armies as reconstructed markers.""",
        outcome="The uprising is generally seen as a Cossack success that created the Cossack Hetmanate; by 1654 it had become part of a wider Russo-Polish war.",
        uncertainty="""All march lines and army positions between named battles are reconstructed; the revolt and autonomy areas are rough hulls around named towns. Sources differ on when the uprising ended: Russian and some Polish sources give 1654 (Pereiaslav), a few Polish sources 1655 (Jezierna), Ukrainian sources 1657 (Khmelnytsky's death). Army sizes, several battle dates and some events vary between accounts. The Commonwealth forces near Sokal in 1651 are given as 40,000 regulars, as many mercenaries and 60,000-80,000 noble militia, and the army at Berestechko as about 80,000, 20,000 of them mercenaries; no reliable figure exists for the Cossacks and Tatars, estimated at 90,000-130,000 in all, with 25,000-30,000 Tatars or fewer. Estimates of Jewish deaths have been revised downwards: 17th-century chroniclers gave 60,000-100,000 (Hannover, Sabbatai Cohen) and early 20th-century figures (Dubnow, 1916) 100,000-500,000 or more; many modern sources still give 100,000 or more, others 40,000-100,000; a 1996 estimate gives 15,000-30,000 killed or captured; Shaul Stampfer (2003) gives 18,000-20,000 deaths, many from disease and famine, and a 2014 estimate 18,000-20,000 for 1648-1649; Pelenski 6,000-14,000; Subtelny gives tens of thousands, citing a lack of reliable data. In 1654 Paul of Aleppo reported that the Cossacks had killed hundreds of thousands of Poles. The nature of the Pereiaslav agreement is a matter of scholarly controversy (incorporation, autonomy, union, vassalage or protectorate).""",
        legend=[{"swatch": "#b91c1c", "label": "Cossack march lines (reconstructed)", "style": "line"},
                {"swatch": "#f59e0b", "label": "Revolt and autonomy areas (approximate)", "style": "fill"}],
        sources=[{"title": "Khmelnytsky Uprising - Wikipedia", "url": "https://en.wikipedia.org/wiki/Khmelnytsky_Uprising", "kind": "web"},
                 {"title": "Pereiaslav Agreement - Wikipedia", "url": "https://en.wikipedia.org/wiki/Pereiaslav_Agreement", "kind": "web"},
                 {"title": "Treaty of Bila Tserkva - Wikipedia", "url": "https://en.wikipedia.org/wiki/Treaty_of_Bila_Tserkva", "kind": "web"},
                 {"title": "Mykytyn Sich - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mykytyn_Sich", "kind": "web"},
                 {"title": "Battle of Zhovti Vody - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Zhovti_Vody", "kind": "web"},
                 {"title": "Battle of Korsuń - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Korsuń", "kind": "web"},
                 {"title": "Battle of Pyliavtsi - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Pyliavtsi", "kind": "web"},
                 {"title": "Siege of Zbarazh - Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Zbarazh", "kind": "web"},
                 {"title": "Treaty of Zboriv - Wikipedia", "url": "https://en.wikipedia.org/wiki/Treaty_of_Zboriv", "kind": "web"},
                 {"title": "Battle of Berestechko - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Berestechko", "kind": "web"},
                 {"title": "Siege of Zhvanets - Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Zhvanets", "kind": "web"}],
        sides=[{"id": "cossack", "name": "Cossacks", "color": "#b91c1c", "polity": {"name": COSS[0], "wikidata": COSS[1]}},
               {"id": "tatar", "name": "Crimean Khanate", "color": "#15803d", "polity": {"name": CRIM[0], "wikidata": CRIM[1]}},
               {"id": "cwl", "name": "Commonwealth", "color": "#1d4ed8", "polity": {"name": CWL[0], "wikidata": CWL[1]}}],
        units=[{"id": "cos", "side": "cossack", "kind": "army", "label": "Khmelnytsky's army"},
               {"id": "tat", "side": "tatar", "kind": "army", "label": "Tatar cavalry"},
               {"id": "crown", "side": "cwl", "kind": "army", "label": "Commonwealth army"},
               {"id": "hetm", "side": "cwl", "kind": "army", "label": "Crown hetmans' army"},
               {"id": "zol", "side": "cossack", "kind": "army", "label": "Zolotarenko's corps"}],
        features=features,
    )
