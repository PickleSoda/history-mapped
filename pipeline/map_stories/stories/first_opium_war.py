"""First Opium War, 1839-1842 — map story builder (schema 3, war).
Sources: Wikipedia 'First Opium War', 'Treaty of Nanjing' and 'Battle of Chuenpi', read through `brief` and `research`.
Anchors: city and battle points from P625 / OSM via `places`; the Chuenpi, Chinkiang and Chapoo sites from their own P625.
Reconstructed: every sailing line and anchorage, the Pearl River and Yangtze front regions, army positions."""
from pipeline.map_stories.geo import merge_rings, offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

SINGAPORE = (103.85, 1.29)
GUANGZHOU = (113.259, 23.129)
FACTORIES = (113.245, 23.108)
WHAMPOA = (113.42, 23.10)
HUMEN = (113.668, 22.816)
CHUENPI = (113.658, 22.762)
HONGKONG = (114.195, 22.255)
HK_ANCH = (114.25, 22.15)
KOWLOON = (114.177, 22.312)
MACAU = (113.551, 22.176)
DINGHAI = (122.103, 30.022)
DH_HARB = (122.12, 29.95)
ZHENHAI = (121.78, 29.99)
NINGBO = (121.550, 29.872)
CIXI = (121.24, 30.17)
ZHAPU = (121.091, 30.606)
WUSONG = (121.490, 31.375)
SHANGHAI = (121.470, 31.231)
ZHENJIANG = (119.420, 32.189)
NANJING = (118.779, 32.044)
XIAMEN = (118.085, 24.480)
AMOY_ANCH = (118.15, 24.42)
TIANJIN = (117.196, 39.084)
TAKU = (117.85, 38.95)

A = [SINGAPORE, (104.0, 1.22), (104.5, 1.3), (107.0, 6.0), (111.0, 12.0), (114.0, 20.5), HK_ANCH, (116.5, 22.1), (118.5, 22.6), (120.5, 25.0), (122.4, 29.2), DH_HARB]
B = [DH_HARB, (122.4, 28.5), (121.2, 26.3), (119.5, 24.0), (116.5, 22.1), (115.0, 21.8), HK_ANCH]
N = [DH_HARB, (122.2, 29.9), (122.3, 29.83), (122.5, 29.85), (122.6, 30.3), (123.0, 31.5), (123.0, 35.0), (123.3, 37.6), (121.2, 38.2), (120.0, 38.9), (118.2, 38.7), TAKU]
# Round Lantau to the Bogue, then up the Pearl River channel past Humen to Whampoa and the factories.
C1 = [HK_ANCH, (114.1, 22.13), (113.9, 22.14), (113.82, 22.17), (113.78, 22.3), (113.76, 22.5), (113.72, 22.65)]
RIV = [(113.65, 22.74), (113.64, 22.79), (113.6, 22.86), (113.57, 22.93), (113.54, 22.98), (113.51, 23.03), (113.48, 23.062)]
C = C1 + RIV + [WHAMPOA, (113.32, 23.09), FACTORIES]
D = [HK_ANCH, (116.5, 22.1), (118.0, 23.5), AMOY_ANCH]
E = [AMOY_ANCH, (118.2, 24.35), (118.6, 24.33), (119.8, 24.5), (121.2, 26.3), (122.4, 28.5), DH_HARB, ZHENHAI]
G = [ZHENHAI, (121.7, 30.35), (121.3, 30.45), ZHAPU]
H = [ZHAPU, (121.4, 30.45), (122.0, 30.75), (122.2, 31.2), (121.95, 31.3), (121.75, 31.31), (121.66, 31.36), (121.6, 31.40)]
# Up the Yangtze channel: past Nantong, under Jiangyin, east and north of Yangzhong island, to Jiaoshan below Zhenjiang.
I = [(121.6, 31.40), (121.0, 31.785), (120.9, 31.85), (120.8, 31.95), (120.7, 32.02), (120.6, 32.012), (120.55, 32.035), (120.5, 32.045), (120.45, 32.025),
     (120.35, 31.99), (120.25, 31.93), (120.15, 31.925), (120.05, 31.955), (119.95, 32.04), (119.9, 32.14), (119.85, 32.25),
     (119.78, 32.305), (119.7, 32.28), (119.65, 32.21), (119.5, 32.24)]
J = [(119.5, 32.24), (119.0, 32.2), (118.74, 32.10)]
# The British-held reach of the Yangtze: a 10 km band along the river line, not the land between.
RIVER_I = [WUSONG] + I
YANGTZE_LOW = merge_rings(*[hull(a, b, km=10) for a, b in zip(RIVER_I, RIVER_I[1:])], hull(I[-1], ZHENJIANG, km=10))
YANGTZE_ALL = merge_rings(YANGTZE_LOW, *[hull(a, b, km=5) for a, b in zip(J, J[1:])])

UK = ("United Kingdom of Great Britain and Ireland", "Q174193")
QING = ("Qing dynasty", "Q8733")
EIC = ("East India Company", "Q83164")


def build() -> dict:
    st = Story()

    st.step("seizure", "Lin Zexu confiscates the opium", "March–June 1839", """In 1839 the Daoguang Emperor sent Lin Zexu to
        Guangzhou to end the opium trade for good. Lin demanded every chest in foreign hands and cut off the merchants in the
        Thirteen Factories, the enclave on the river bank. Charles Elliot, Britain's Superintendent of Trade, persuaded the traders
        to hand their stocks over and promised that London would make the loss good. Over April and May British and American
        dealers surrendered 20,283 chests and 200 sacks, and on 3 June Lin had the opium destroyed in public on Humen Beach.
        That pledge of compensation, which the British government could not pay without a political storm, later served as an
        important justification for war.""",
        date=when(1839, 3, end=(1839, 6)), camera={"center": [113.7, 23.0], "zoom": 8.0},
        entities=[ent(*QING, role="imperial government", show=True), ent(*UK, role="home government", show=True),
                  ent("Lin Zexu", "Q184999", role="Special Imperial Commissioner"),
                  ent("Charles Elliot", "Q184780", role="Superintendent of Trade"),
                  ent("Guangzhou", "Q16572", role="port and site of the seizure")])
    st.put("traders", at=list(FACTORIES))
    st.state("guangzhou", active=True)

    st.step("kowloon", "Expulsion and the skirmish at Kowloon", "July–September 1839", """A drunken brawl at Kowloon in July left a
        villager dead. Elliot tried five sailors himself aboard a ship and would not hand them over, so Lin recalled Chinese
        labourers, banned food sales to the British and had Macau close its harbour on 24 August. More than 60 British vessels and
        over 2,000 people then drifted off the coast short of supplies. On 4 September Elliot sent armed boats to Kowloon to buy
        food. At the afternoon deadline they opened fire on three Chinese war junks, and the junks and shore guns replied before
        night ended the exchange.""",
        date=when(1839, 7, end=(1839, 9)), camera={"center": [113.9, 22.4], "zoom": 8.3},
        entities=[ent("Battle of Kowloon", "Q4871489", role="first clash of the war"),
                  ent("Charles Elliot", "Q184780", role="tried the sailors and sent boats to Kowloon"),
                  ent("Lin Zexu", "Q184999", role="issued the embargo"),
                  ent(*QING, show=True), ent(*UK, show=True)])
    st.put("traders", move="sail", via=[(113.32, 23.09), WHAMPOA] + RIV[::-1] + [(113.66, 22.72), (113.72, 22.5), (113.62, 22.1)], at=list(HK_ANCH))
    st.put("brit", start=list(HK_ANCH), at=[114.175, 22.29])
    conj(st)
    st.state("kowloonsite", active=True, state="contested")

    st.step("chuenpi1", "The first Chuenpi clash", "November 1839", """In late October the Quaker-owned Thomas Coutts sailed to Guangzhou
        and signed the bond Lin demanded, promising no opium. Elliot, who had forbidden that bond, blockaded British shipping in the
        river to stop others following. On 3 November HMS Volage and HMS Hyacinth fired warning shots at the Royal Saxon, and a
        Chinese war-junk squadron under Admiral Guan Tianpei came out to shield her. Four junks were destroyed and both sides drew
        off. The Qing report still claimed a victory. Fearing fire rafts, Elliot then ordered all ships out of Chuenpi to
        offshore anchorages beyond Lin's reach.""",
        date=when(1839, 11), camera={"center": [113.9, 22.5], "zoom": 8.5},
        entities=[ent("Battle of Chuenpi", "Q4870743", role="first battle at the Bogue, 3 November"),
                  ent("Guan Tianpei", "Q1935221", role="Qing admiral"), ent("Charles Elliot", "Q184780", role="British Superintendent"),
                  ent(*QING, show=True), ent(*UK, show=True)])
    st.put("qingnavy", at=[113.72, 22.72])
    st.put("brit", at=[113.74, 22.68], move="sail", via=[(114.12, 22.285), (114.07, 22.21)] + C1[2:-1])
    st.put("traders", at=[113.76, 22.62], move="sail", via=C1[1:-1])
    conj(st)

    st.step("zhoushan", "The expedition takes Zhoushan", "June–July 1840", """The British had spent months pulling an expedition together:
        regiments from Britain, volunteers from India, ships from the Cape and Australia, with Singapore as the rendezvous. Reaching China
        in late June 1840 under Commodore Gordon Bremer, the force had its demand for compensation rebuffed at Guangzhou and turned
        north to the Zhoushan archipelago. The garrison at Dinghai refused to surrender, a dozen junks were destroyed, and a naval
        bombardment on 5 July drove out the defenders. Sickness then ravaged the occupiers: by early 1841 only 1,900 of the 3,300
        men who had taken Dinghai were left, many of them unfit to fight, and an estimated 500 had died of disease.""",
        date=when(1840, 6, end=(1840, 7)), camera={"center": [113.0, 16.0], "zoom": 3.9},
        entities=[ent("Gordon Bremer", "Q460181", role="commodore"), ent(*UK, show=True), ent(*EIC, role="Indian troops and steamers"),
                  ent("Dinghai", "Q113491288", role="captured port"), ent(*QING, show=True)])
    st.hide("traders")
    st.hide("qingnavy")
    st.hide("brit")
    st.put("brit", at=list(DH_HARB))
    st.put("troops", start=list(SINGAPORE), at=list(DINGHAI), move="sail", via=A[1:-1])
    conj(st)
    st.state("route1", active=True, line=chain(A))
    st.state("dinghai", active=True, state="captured", held_by="gb")
    st.state("singapore", active=True)

    st.step("north", "Letter to the emperor at the Hai River", "August–December 1840", """With Dinghai held, the force divided. One squadron
        sailed up the Yellow Sea to the Hai River, where Elliot gave Palmerston's letter for the emperor to Qing officials sent from
        the capital. Lin was dismissed and Qishan took charge of the talks. After a week the two sides agreed to move the
        negotiations south to the Pearl River, and the British withdrew from the north. The other squadron sailed south to the
        Pearl River. The interval brought no peace, since both sides kept fighting.""",
        date=when(1840, 8, end=(1840, 12)), camera={"center": [118.5, 29.5], "zoom": 4.1},
        entities=[ent("Qishan", "Q700481", role="Qing negotiator"), ent("Charles Elliot", "Q184780", role="British plenipotentiary"),
                  ent("Henry John Temple, 3rd Viscount Palmerston", "Q193656", role="British foreign secretary"),
                  ent("Tianjin", "Q11736", role="city on the Hai River"), ent(*QING, show=True), ent(*UK, show=True)])
    st.put("britn", start=list(DH_HARB), at=list(TAKU), move="sail", via=N[1:-1])
    st.put("brit", at=list(HK_ANCH), move="sail", via=B[1:-1])
    conj(st)
    st.state("routen", active=True, line=chain(N))
    st.state("route1", line=chain(A, B))
    st.state("tianjin", active=True)

    st.step("chuenpi2", "Chuenpi, Humen and the failed convention", "January 1841", """Admiral Guan Tianpei had reinforced the Humen forts,
        garrisoned with some 3,000 men and 306 guns, at the narrows of the Bogue. On 7 January 1841 the British took the forts at
        Chuenpi and destroyed 11 junks. Qishan and Elliot then drafted the Convention of Chuenpi, which gave Hong Kong Island to
        Britain for Zhoushan, reopened Guangzhou trade and promised six million silver dollars, and on 26 January the British
        raised the Union Jack on Hong Kong. The Daoguang Emperor ordered Qishan arrested, and Palmerston recalled Elliot,
        rejecting the deal as too lenient.""",
        date=when(1841, 1), camera={"center": [113.9, 22.6], "zoom": 8.5},
        entities=[ent("Second Battle of Chuenpee", "Q7443080", role="British victory"), ent("Guan Tianpei", "Q1935221", role="Qing admiral"),
                  ent("Qishan", "Q700481", role="negotiator"), ent("Charles Elliot", "Q184780", role="negotiator"),
                  ent("Hong Kong Island", "Q19483", role="ceded in the convention"), ent(*QING, show=True), ent(*UK, show=True)])
    st.hide("britn")
    st.hide("troops")
    st.put("qingnavy", at=[113.69, 22.73], state="destroyed")
    st.put("brit", at=[113.72, 22.70], move="sail", via=C1[1:])
    conj(st)
    st.state("chuenpisite", active=True, state="captured", held_by="gb")
    st.state("hongkong", active=True, state="captured", held_by="gb")

    st.step("canton", "Up the Pearl River to Guangzhou", "February–March 1841", """When the convention collapsed, the British took the remaining
        Bogue forts on 26 February, and Guan Tianpei died in the fighting. On 2 March Major General Hugh Gough, newly arrived from
        Madras, directed the capture of Whampoa, and between 3 and 6 March the troops pulled out of Zhoushan reached the river.
        By 16 March General Yang Fang had some 30,000 men around Guangzhou. From 13 to 15 March, in the Broadway expedition, the
        frigate Samarang and the shallow-draught steamers Nemesis and Atalanta worked up the back channels from Macau, destroying
        or capturing nine junks, six forts and 105 guns. On 18 March the British took the Thirteen Factories and partly occupied
        the city.""",
        date=when(1841, 2, end=(1841, 3)), camera={"center": [113.5, 23.0], "zoom": 9.0},
        entities=[ent("Hugh Gough", "Q335994", role="British commander on land"), ent("Guan Tianpei", "Q1935221", role="killed 26 February"),
                  ent("Yang Fang", "Q11102074", role="Qing general"), ent("Guangzhou", "Q16572", role="city threatened"),
                  ent(*QING, show=True), ent(*UK, show=True)])
    st.hide("qingnavy")
    st.put("brit", at=list(WHAMPOA), move="sail", via=RIV)
    st.put("troops", start=list(DINGHAI), at=list(FACTORIES), move="sail", via=B[1:] + C[1:-1])
    st.put("qings", at=[113.27, 23.22])
    conj(st)
    st.state("route1", line=chain(A, B, C))
    st.state("pearl", active=True)
    st.state("guangzhou", state="contested")
    st.state("dinghai", state="held", held_by="qing")

    st.step("fireraft", "Fire rafts and a failed night attack", "May 1841", """After a truce on 20 March Elliot pulled most of his warships back
        downriver to the Bogue. Yishan, the new viceroy, then gathered some 50,000 men near Guangzhou, and in May many Cohong
        merchants and their families left the city. On 21 May Elliot told British merchants to leave by sundown. That night the
        Qing struck with hidden batteries, a chain of 200 fire rafts and armed fishing boats, and retook the British factory. The
        warships slipped clear, and stray rafts set the waterfront alight, foiling the attack. Gough's reinforcements
        counter-attacked on 25 May and took the heights, and under the Ransom of Canton the British were paid to withdraw beyond
        the Bogue, which they did by 31 May.""",
        date=when(1841, 5), camera={"center": [113.4, 23.1], "zoom": 9.5},
        entities=[ent("Yishan", "Q8053838", role="Qing viceroy"), ent("Charles Elliot", "Q184780", role="British Superintendent"),
                  ent("Battle of Canton", "Q4870635", role="night attack of 21 May"), ent(*QING, show=True), ent(*UK, show=True)])
    st.put("qings", at=[113.30, 23.20], move="attack")
    st.state("pearl", state="contested")

    st.step("amoy", "Pottinger and the strike north to Amoy", "August 1841", """After leaving Guangzhou the expedition regrouped at Hong Kong.
        Elliot was replaced by Henry Pottinger, who arrived on 10 August determined to settle terms for all China, not just the
        Pearl River, and Admiral William Parker took over the fleet. The fleet sailed north on 21 August and reached Amoy four days
        later. On 26 August marines and infantry, covered by the warships, flanked the batteries built into the granite cliffs, and
        the city was abandoned the next day. Gough forbade looting, but once the British pulled back to an island in the river,
        peasants and deserters plundered the town until the Qing army returned several days later.""",
        date=when(1841, 8), camera={"center": [116.5, 23.8], "zoom": 5.8},
        entities=[ent("Henry Pottinger", "Q1607189", role="new Superintendent"), ent("William Parker", "Q715051", role="admiral"),
                  ent("Battle of Amoy", "Q4870294", role="26 August 1841"), ent("Xiamen", "Q68744", role="port captured"),
                  ent(*QING, show=True), ent(*UK, show=True)])
    st.hide("qings")
    st.put("brit", start=list(HK_ANCH), at=list(AMOY_ANCH), move="sail", via=D[1:-1])
    st.put("troops", start=list(HK_ANCH), at=list(XIAMEN), move="sail", via=D[1:])
    conj(st)
    st.state("route2", active=True, line=chain(D))
    st.state("xiamen", active=True, state="captured", held_by="gb")
    st.state("guangzhou", state="held", held_by=None)
    st.state("pearl", active=False)

    st.step("ningbo", "Zhoushan retaken and Ningbo occupied", "September–October 1841", """In September the transport Nerbudda was wrecked off Formosa, and
        its survivors were later executed or died in captivity. In October the British, fearing Qing improvements to Zhoushan's
        defences, attacked again on 1 October and killed some 1,500 defenders. They went on to storm a fort outside Ningbo
        on 10 October and routed a Chinese force of 1,500 on the Chinhai road. The city was evacuated, and British forces
        entered on 13 October, capturing an imperial cannon foundry. Winter then halted operations.""",
        date=when(1841, 9, end=(1841, 10)), camera={"center": [121.9, 29.9], "zoom": 7.5},
        entities=[ent("Ningbo", "Q42780", role="city occupied"), ent("Dinghai", "Q113491288", role="retaken 1 October"),
                  ent("William Parker", "Q715051", role="admiral"), ent(*QING, show=True), ent(*UK, show=True)])
    st.put("brit", at=list(ZHENHAI), move="sail", via=E[1:-1])
    st.put("troops", at=list(NINGBO), move="sail", via=E[1:-1])
    conj(st)
    st.state("route2", line=chain(D, E))
    st.state("dinghai", state="captured", held_by="gb")
    st.state("ningbo", active=True, state="captured", held_by="gb")
    st.state("xiamen", state="held", held_by="qing")

    st.step("cixi", "Counterattack at Ningbo", "March 1842", """In late 1841 the Daoguang Emperor found that his officials in Guangzhou and
        Amoy had sent him embellished reports. Yishan was recalled and removed from command, and towns along the coast began to
        fortify. In the spring the emperor sent his cousin Yijing to retake Ningbo. On 10 March the Qing army attacked, and the
        garrison lured it into the city streets before opening fire with rifles and naval guns, causing heavy Chinese losses.
        The British pursued the retreating army and captured the nearby city of Cixi on 15 March.""",
        date=when(1842, 3), camera={"center": [121.5, 30.0], "zoom": 8.5},
        entities=[ent("Yijing", "Q8053583", role="Qing commander"), ent("Ningbo", "Q42780", role="city defended"),
                  ent(*QING, show=True), ent(*UK, show=True)])
    st.put("qingn", start=[120.9, 29.80], at=[121.52, 29.875], move="attack", via=[(121.30, 29.86)])
    conj(st)
    st.put("qingn", at=[121.38, 29.99], move="retreat", state="routed")
    conj(st)
    st.put("troops", at=list(CIXI), move="pursuit")
    conj(st)

    st.step("chapu", "Chapu falls", "May 1842", """On 18 May the fleet bombarded Zhapu, on the northern shore of Hangzhou Bay, and forced the town to
        surrender. A holdout of 300 Eight Banners soldiers stalled the British advance for several hours, a stand that Gough
        commended. With many Chinese ports now blockaded or occupied, Gough meant to cripple the empire's finances by striking up
        the Yangtze, and that May some 25 warships and 10,000 men were assembled at Ningbo and Zhapu for the advance into the
        interior.""",
        date=when(1842, 5), camera={"center": [121.3, 30.4], "zoom": 8.5},
        entities=[ent("Battle of Chapoo", "Q4870711", role="British victory"), ent("Hugh Gough", "Q335994", role="British commander"),
                  ent("Eight Banners", "Q340803", role="300-man holdout"), ent(*QING, show=True), ent(*UK, show=True)])
    st.hide("qingn")
    st.put("brit", at=[121.12, 30.55], move="sail", via=G[1:-1])
    conj(st)
    st.put("troops", start=list(ZHENHAI), at=list(ZHAPU), move="sail", via=G[1:-1])
    conj(st)
    st.state("route3", active=True, line=chain(G))
    st.state("chapusite", active=True, state="captured", held_by="gb")

    st.step("woosung", "Woosung and Shanghai", "June 1842", """The Huangpu mouth fell on 14 June. After the Battle of Woosung on 16 June the British
        took Wusong and Baoshan and held the outskirts of Shanghai from 19 June. Admiral Chen Huacheng was killed defending the
        fort at Wusong. Shanghai was looted by retreating bannermen, British soldiers and local civilians. Advance ships of the
        expedition also sailed up the Yangtze and seized imperial tax barges, slashing the court's revenue, and the way up the
        great river lay open.""",
        date=when(1842, 6), camera={"center": [121.5, 31.2], "zoom": 8.8},
        entities=[ent("Battle of Woosung", "Q4087474", role="16 June 1842"), ent("Chen Huacheng", "Q30532845", role="Qing admiral, killed"),
                  ent("Shanghai", "Q8686", role="city occupied"), ent(*QING, show=True), ent(*UK, show=True)])
    st.put("brit", at=[121.6, 31.40], move="sail", via=H[1:-1])
    st.put("troops", at=list(WUSONG), move="sail", via=H[1:])
    conj(st)
    st.put("troops", at=list(SHANGHAI), move="advance")
    conj(st)
    st.state("route3", line=chain(G, H))
    st.state("woosungsite", active=True, state="captured", held_by="gb")
    st.state("shanghai", active=True, state="captured", held_by="gb")

    st.step("chinkiang", "Zhenjiang and the Grand Canal", "July 1842", """The fleet started up the Yangtze on 14 July. A reconnaissance had marked
        Zhenjiang as the logistical key, and its guns had mostly been moved to Wusong. The fleet came off the city on 21 July and
        blasted the forts. Fierce street fighting followed after engineers blew in the west gate, and many Chinese soldiers
        and families chose suicide rather than capture. The British suffered their highest combat losses of the war, 36 killed. Holding
        Zhenjiang, they cut the Grand Canal and the grain tribute trade that it carried.""",
        date=when(1842, 7), camera={"center": [120.2, 31.9], "zoom": 8.0},
        entities=[ent("Battle of Chinkiang", "Q4870730", role="21 July 1842"), ent(*QING, show=True), ent(*UK, show=True)])
    st.put("brit", at=[119.5, 32.24], move="sail", via=I[1:-1])
    st.put("troops", at=[119.43, 32.19], move="sail", via=[WUSONG] + I[:-1])
    st.put("qingy", at=[119.38, 32.19])
    conj(st)
    st.state("route3", line=chain(G, H, I))
    st.state("yangtze", active=True)
    st.state("chinkiangsite", active=True, state="captured", held_by="gb")

    st.step("nanjing", "Treaty of Nanking", "August 1842", """The fleet left Zhenjiang on 3 August and was off Nanjing by 9 August, ready to attack by the
        11th. Qing officials in the city agreed to talk, and Keying and Yilibu went out on 14 August. On 21 August the emperor
        authorised signing. The Treaty of Nanking, signed aboard HMS Cornwallis on 29 August, ceded Hong Kong Island, ended
        the Canton system, and opened five treaty ports. A further treaty in 1843 added extraterritoriality and most-favoured
        nation status.""",
        date=when(1842, 8), camera={"center": [118.9, 32.1], "zoom": 8.5},
        entities=[ent("Treaty of Nanjing", "Q238262", role="ended the war"), ent("Keying", "Q697733", role="Qing signatory"),
                  ent("Henry Pottinger", "Q1607189", role="British signatory"), ent("Hong Kong Island", "Q19483", role="ceded"),
                  ent("Nanjing", "Q16666", role="city"), ent(*QING, show=True), ent(*UK, show=True)])
    st.hide("qingy")
    st.put("brit", at=[118.74, 32.10], move="sail", via=J[1:-1])
    st.put("troops", at=[118.80, 32.12], move="sail", via=[(119.30, 32.245), (119.0, 32.2)])
    conj(st)
    st.state("route3", line=chain(G, H, I, J))
    st.state("yangtze", area=YANGTZE_ALL)
    st.state("nanjing", active=True)

    P = lambda *a: [list(x) for x in a]
    features = [
        city("guangzhou", GUANGZHOU, "Guangzhou (Canton)", name="Guangzhou", qid="Q16572", kind="port"),
        city("macau", MACAU, "Macau", name="Macau", kind="port"),
        city("hongkong", HONGKONG, "Hong Kong Island", name="Hong Kong Island", qid="Q19483", kind="port"),
        city("dinghai", DINGHAI, "Dinghai", name="Dinghai", qid="Q113491288", kind="port"),
        city("xiamen", XIAMEN, "Amoy (Xiamen)", name="Xiamen", qid="Q68744", kind="port"),
        city("ningbo", NINGBO, "Ningbo", name="Ningbo", qid="Q42780", kind="port"),
        city("shanghai", SHANGHAI, "Shanghai", name="Shanghai", qid="Q8686", kind="port"),
        city("nanjing", NANJING, "Nanjing", name="Nanjing", qid="Q16666", kind="city"),
        city("tianjin", TIANJIN, "Tianjin", name="Tianjin", qid="Q11736", kind="city"),
        city("singapore", SINGAPORE, "Singapore", name="Singapore", kind="port"),
        site("kowloonsite", KOWLOON, "Battle of Kowloon, 1839", "Battle of Kowloon", "Q4871489"),
        site("chuenpisite", CHUENPI, "Second Battle of Chuenpi, 1841", "Second Battle of Chuenpee", "Q7443080"),
        site("chapusite", (121.096, 30.606), "Battle of Chapu, 1842", "Battle of Chapoo", "Q4870711"),
        site("woosungsite", WUSONG, "Battle of Woosung, 1842", "Battle of Woosung", "Q4087474"),
        site("chinkiangsite", (119.4197, 32.1864), "Battle of Chinkiang, 1842", "Battle of Chinkiang", "Q4870730"),
        march("route1", "British fleet: Singapore to Zhoushan, then the Pearl River", sea_chain(A, B, C), route_kind="campaign"),
        march("routen", "Squadron to the Hai River, 1840", sea_chain(N), route_kind="campaign"),
        march("route2", "Hong Kong to Amoy, then Zhoushan and Ningbo", sea_chain(D, E), route_kind="campaign"),
        march("route3", "Zhapu, Shanghai and up the Yangtze to Nanjing", sea_chain(G, H, I, J), route_kind="campaign"),
        region("pearl", "front", "Pearl River front, 1841", hull(HUMEN, WHAMPOA, GUANGZHOU, km=10), side="gb"),
        region("yangtze", "front", "Lower Yangtze under British guns, 1842", YANGTZE_LOW, side="gb"),
    ]
    return st.doc(
        schema=3, slug="first-opium-war", kind="war",
        entity={"name": "First Opium War", "wikidata": "Q191282"},
        title="First Opium War, 1839–1842", date_label="1839–1842", year=1839,
        period={"start": {"year": 1839, "month": 3}, "end": {"year": 1842, "month": 8}},
        camera={"center": [115.0, 27.0], "zoom": 4.5},
        intro="""The First Opium War began when Qing China tried to end the opium trade by force and ended when British warships lay off
            Nanjing. In 1839 Commissioner Lin Zexu seized more than 20,000 chests of opium at Guangzhou; London treated the
            demand for compensation and for equal diplomatic standing as grounds for war. The British were a naval force with
            steamers and shore parties, drawn from Britain and India, and struck in turn at Zhoushan, the Pearl River, Amoy, Ningbo,
            Shanghai and the Yangtze. The story follows the fighting from the seizure at Guangzhou to the Treaty of Nanking, which
            ceded Hong Kong Island and opened further ports to trade.""",
        outcome="British victory. The Treaty of Nanking of 29 August 1842 ceded Hong Kong Island, ended the Canton system and opened five ports.",
        uncertainty="""All sailing lines, anchorages and the unit positions are reconstructed from the order of events, not traced by the sources, as are the
            Pearl River and Yangtze front regions. The sources give no dates for the squadron's voyage to the Hai River: its months are
            inferred from the fall of Dinghai in July 1840 and the move south five months later, and its route is conjectural. Qing
            reports to the court claimed victories at Kowloon, Chuenpi and Amoy, Yishan called the defence of Guangzhou a diplomatic
            success, and in late 1841 the emperor found that his officials had sent him embellished accounts. The 197 executed and 87 who died in captivity, 284 in all, were survivors of
            both the Nerbudda and the brig Ann.""",
        legend=[{"swatch": "#b91c1c", "label": "British fleet route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "British-held reach (reconstructed)", "style": "fill"},
                {"swatch": "#ca8a04", "label": "Qing forces", "style": "dot"}],
        sources=[{"title": "First Opium War — Wikipedia", "url": "https://en.wikipedia.org/wiki/First_Opium_War", "kind": "web"},
                 {"title": "Battle of Chuenpi — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Chuenpi", "kind": "web"},
                 {"title": "Treaty of Nanking — Wikipedia", "url": "https://en.wikipedia.org/wiki/Treaty_of_Nanking", "kind": "web"}],
        sides=[{"id": "gb", "name": "Britain and the East India Company", "color": "#b91c1c", "polity": {"name": UK[0], "wikidata": UK[1]}},
               {"id": "qing", "name": "Qing China", "color": "#ca8a04", "polity": {"name": QING[0], "wikidata": QING[1]}}],
        units=[{"id": "brit", "side": "gb", "kind": "fleet", "label": "British main fleet"},
               {"id": "britn", "side": "gb", "kind": "fleet", "label": "Squadron to the Hai River"},
               {"id": "troops", "side": "gb", "kind": "army", "label": "British and Indian troops"},
               {"id": "traders", "side": "gb", "kind": "merchant_ship", "label": "British merchant ships"},
               {"id": "qingnavy", "side": "qing", "kind": "fleet", "label": "Guan Tianpei's war junks"},
               {"id": "qings", "side": "qing", "kind": "army", "label": "Qing army at Guangzhou"},
               {"id": "qingn", "side": "qing", "kind": "army", "label": "Qing army at Ningbo"},
               {"id": "qingy", "side": "qing", "kind": "army", "label": "Qing garrison at Zhenjiang"}],
        features=features,
    )
