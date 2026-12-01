"""Second Boer War, 1899-1902 — map story builder (schema 3, war).
Sources: the Wikipedia article on the Second Boer War, read through `brief` and `research`.
Anchors: towns from OSM/Wikidata points via `places`; Paardeberg from its P625.
Reconstructed (conjectural): all march lines, unit positions, the occupied-area and
guerrilla/camp hulls, and the sites of Modder River, Magersfontein, Bergendal, the Brandwater Basin,
the Riet River ford and Klip Drift on the Modder (Paardeberg > Relief of Kimberley: march east, Riet fords,
then the Modder fords at Klip Drift; Tucker's division "turned west from Klip Drift" toward Jacobsdal).

SUPPORT:
outbreak: Second Boer War > lead; Second Boer War > Boers besiege Ladysmith, Mafeking and Kimberley
sieges: Second Boer War > Boers besiege Ladysmith, Mafeking and Kimberley
relief-attempts: Second Boer War > First British relief attempts
black-week: Second Boer War > First British relief attempts; Battle of Stormberg > lead; Battle of Stormberg > infobox
roberts-reliefs: Second Boer War > Roberts relieves the sieges; Battle of Paardeberg > British plans; Battle of Paardeberg > Relief of Kimberley; Christiaan de Wet > Second Boer War
bloemfontein: Second Boer War > Roberts relieves the sieges; Second Boer War > Capture of Pretoria; Robert Baden-Powell, 1st Baron Baden-Powell > Mafeking; Paul Kruger > Second Boer War
pretoria: Second Boer War > Capture of Pretoria; Paul Kruger > Second Boer War; Frederick Roberts, 1st Earl Roberts > Second Anglo-Boer War
kruger-flight: Second Boer War > Boers retreat; Frederick Roberts, 1st Earl Roberts > Second Anglo-Boer War; Battle of Bergendal > infobox
guerrilla: Second Boer War > Third phase: Guerrilla war, September 1900–May 1902; Second Boer War > Scorched earth campaign against civilians
camps: Second Boer War > Concentration camps; Second Boer War > Scorched earth campaign against civilians; Second Boer War concentration camps > Scorched-earth policy; Second Boer War concentration camps > The Fawcett Commission
blockhouses: Second Boer War > Use of blockhouses
west-and-cape: Second Boer War > Western Transvaal; Second Boer War > Cape Colony; Koos de la Rey > Guerrilla war
peace: Second Boer War > Conclusion; Treaty of Vereeniging > Peace Treaty
uncertainty: Second Boer War > lead; Second Boer War > Concentration camps; Second Boer War > Military legacy; Second Boer War concentration camps > The Fawcett Commission; Second Boer War concentration camps > Kitchener's policy change; Frederick Roberts, 1st Earl Roberts > Second Anglo-Boer War; Herbert Kitchener, 1st Earl Kitchener > Anglo-Boer War
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

LADYSMITH = (29.782, -28.558)
MAFEKING = (25.659, -25.864)
KIMBERLEY = (24.764, -28.738)
PRETORIA = (28.188, -25.746)
JOHANNESBURG = (28.050, -26.205)
BLOEM = (26.216, -29.116)
CAPE_TOWN = (18.417, -33.929)
DURBAN = (31.010, -29.862)
COLENSO = (29.825, -28.740)
MODDER = (24.628, -29.038)
MAGERS = (24.738, -29.009)
PAARDEBERG = (25.093, -28.983)
KROONSTAD = (27.236, -27.653)
KOMATI = (31.956, -25.433)
LM = (32.573, -25.969)
VEREENIGING = (27.926, -26.675)
DUNDEE = (30.235, -28.161)
STORMBERG = (26.291, -31.283)
SANNA = (26.536, -29.157)
DE_AAR = (24.01, -30.65)
BERGENDAL = (30.11, -25.73)
DIAMOND = (28.467, -25.783)
RIET = (24.88, -29.30)
KLIP = (24.94, -29.00)

BR = ("British Empire", "Q8680")
SAR = ("South African Republic", "Q550374")
OFS = ("Orange Free State", "Q218023")

BULLER = [DURBAN, (30.4, -29.3), COLENSO]
W1 = [DE_AAR, (24.4, -29.8), MODDER]
R1 = [MODDER, RIET, KLIP, PAARDEBERG]
R2 = [PAARDEBERG, (25.6, -29.0), BLOEM]
R3 = [BLOEM, (26.8, -28.4), KROONSTAD, VEREENIGING, JOHANNESBURG, PRETORIA]
R4 = [PRETORIA, (29.5, -25.7), (30.2, -25.7), KOMATI]
K1 = [PRETORIA, (29.5, -25.7), (30.2, -25.7), KOMATI, LM]
MAF = [KIMBERLEY, (25.2, -27.3), MAFEKING]
INV = (DUNDEE, LADYSMITH, COLENSO)


def build() -> dict:
    st = Story()

    st.step("outbreak", "The Boers strike first", "October 1899",
            """After the Bloemfontein Conference failed in June 1899 and Britain decided to send 10,000 troops, war broke out in October. The two republics, the South African Republic and the Orange Free State, moved first. On 12 October the Boers attacked at Kraaipan, and their commandos drove into Natal and the Cape Colony toward the British garrisons at Ladysmith, Mafeking and Kimberley. The quick mobilisation brought early successes against scattered British forces.""",
            date=when(1899, 10, end=(1899, 10)), camera={"center": [27.5, -27.8], "zoom": 5.2},
            entities=[ent(*BR, role="empire at war", show=True), ent(*SAR, role="Boer republic", show=True),
                      ent(*OFS, role="Boer republic", show=True)])
    for u, p in (("br-lady", offset(LADYSMITH, east=-8000, north=6000)), ("br-maf", offset(MAFEKING, east=9000, north=4000)),
                 ("br-kimb", offset(KIMBERLEY, east=8000, north=7000)), ("garr-l", LADYSMITH),
                 ("garr-m", MAFEKING), ("garr-k", KIMBERLEY)):
        st.put(u, at=list(p))
    st.state("kimberley", active=True)
    st.state("ladysmith", active=True)
    st.state("mafeking", active=True)
    st.state("invasion", active=True, area=hull(*INV, km=30))

    st.step("sieges", "Talana Hill, Elandslaagte and the sieges", "October to November 1899",
            """At Talana Hill on 20 October the British drove the Boers off the hill at a cost of 446 British casualties, including General Penn Symons. At Elandslaagte a British force under French and Hamilton won tactically, but White ordered a retreat, and the Dundee detachment had to make an exhausting march to rejoin him. White's sortie from Ladysmith ended with 140 killed and over 1,000 captured. Mafeking's siege began on 13 October; at Kimberley, with Robert Kekewich commanding and Rhodes prominent, about 7,500 Boers invested the town in early November.""",
            date=when(1899, 10, end=(1899, 11)),
            entities=[ent(*BR, show=True), ent(*SAR, show=True), ent(*OFS, show=True),
                      ent("Piet Cronjé", "Q591879", role="commanded the Boers at Mafeking")])
    st.state("talana", active=True)
    st.state("invasion", area=hull(*INV, km=30))

    st.step("relief-attempts", "Buller's army corps divides", "November to early December 1899",
            """Redvers Buller reached South Africa on 31 October and, finding garrisons under siege, split his army corps. Methuen followed the Western Railway toward Kimberley and won costly actions at Belmont (23 November), Graspan (25 November) and Modder River (28 November), where the British lost 71 dead and over 400 wounded. Gatacre, with about 3,000 men, advanced toward Stormberg. Buller himself took the main part to relieve Ladysmith. The raid at Enslin Station on 7 December showed how exposed the British supply line was.""",
            date=when(1899, 11, end=(1899, 12)),
            entities=[ent("Redvers Buller", "Q726293", role="commanded the army corps"),
                      ent("Paul Methuen, 3rd Baron Methuen", "Q336745", role="advanced on Kimberley")])
    st.put("b-west", start=list(DE_AAR), at=list(MODDER), move="march", via=W1[1:-1])
    conj(st)
    st.put("b-natal", at=list(DURBAN))
    st.put("bo-cronje", at=list(MAGERS))
    st.state("w-route", active=True, line=chain(W1))
    st.state("modder", active=True)
    st.state("invasion", area=hull(*INV, km=30))

    st.step("black-week", "Black Week", "10 to 15 December 1899",
            """Between 10 and 15 December the British were beaten on three fronts. At Stormberg Gatacre's attack, after a failed night march, was marked by blunders and ended in defeat; British losses are given as 135 killed and wounded, two guns and over 600 troops captured, or as 26 killed, 68 wounded and 696 captured. At Magersfontein on 11 December Methuen's 14,000 men attacked at dawn; the Highland Brigade was pinned down for nine hours and then broke, and the British lost 120 killed and 690 wounded. On 15 December at Colenso 21,000 men under Buller failed to cross the Tugela against Louis Botha's 8,000 Transvaalers. Magersfontein helped fix a doctrine of the strength of the defence.""",
            date=when(1899, 12, end=(1899, 12)),
            entities=[ent("Louis Botha", "Q159397", role="held the Tugela line"),
                      ent("Koos de la Rey", "Q380938", role="had the trenches dug at Magersfontein")])
    st.put("b-west", at=list(offset(MAGERS, east=-3000, north=-2000)), move="advance")
    st.put("b-natal", start=list(DURBAN), at=list(offset(COLENSO, east=2000, north=-4000)), move="march", via=BULLER[1:-1])
    conj(st)
    st.put("bo-botha", at=list(offset(COLENSO, east=-1500, north=3500)))
    st.state("stormberg", active=True)
    st.state("magersfontein", active=True)
    st.state("colenso", active=True)

    st.step("roberts-reliefs", "Roberts relieves Kimberley, Paardeberg and Ladysmith", "February 1900",
            """Roberts launched his main attack on 10 February by one account; by others the British advance began on 11 February, when his force marched east in secret. Swinging round the Boer left, across the Riet to the Modder fords at Klip Drift, it outflanked Magersfontein. French's cavalry broke the Boer line and entered Kimberley on the evening of 15 February, ending a 124-day siege. Roberts then caught Cronjé, whose force was about 7,000 strong, at Paardeberg, where fighting ran from 18 to 27 February; after uncoordinated assaults he bombarded the Boers until Cronjé surrendered with 4,000 men. Typhoid from the polluted Modder killed many British troops. In Natal, Buller's all-out attack across the Tugela relieved Ladysmith, which his troops entered on 28 February after a 118-day siege, at a total cost of 7,000 British casualties.""",
            date=when(1900, 2, end=(1900, 2)), camera={"center": [26.0, -28.8], "zoom": 6.0},
            entities=[ent("Battle of Paardeberg", "Q2237713", role="Cronjé surrendered here"),
                      ent("Frederick Roberts, 1st Earl Roberts", "Q335008", role="commander-in-chief"),
                      ent("Piet Cronjé", "Q591879", role="surrendered")])
    st.hide("br-kimb")
    st.state("invasion", active=False)
    st.hide("br-lady")
    st.hide("garr-l")
    st.hide("garr-k")
    st.put("b-roberts", start=list(MODDER), at=list(PAARDEBERG), move="march", via=R1[1:-1])
    conj(st)
    st.put("b-french", start=list(MODDER), at=list(KIMBERLEY), move="advance", via=[RIET, KLIP])
    conj(st)
    st.hide("b-west")
    st.put("bo-cronje", start=list(MAGERS), at=list(offset(PAARDEBERG, east=-3000)), move="retreat")
    st.put("b-natal", at=list(LADYSMITH), move="advance")
    st.state("kimberley", state="held")
    st.state("ladysmith", state="held")
    st.state("paardeberg", active=True)
    st.state("r-route", active=True, line=chain(R1))

    st.step("bloemfontein", "Bloemfontein falls; Mafeking relieved", "March to May 1900",
            """After Poplar Grove, Roberts took Bloemfontein unopposed on 13 March, and the Boer defenders scattered. On 31 March Christiaan de Wet, with about 1,500 men, struck at the waterworks east of the city and ambushed a convoy at Sanna's Post, causing 155 British casualties and taking seven guns, 117 wagons and 428 prisoners. A small force was sent to relieve Baden-Powell. Mafeking was relieved on 18 May, or on 17 May by another account, after a siege of 217 days, and the relief set off celebrations in Britain. The Orange Free State was annexed as the Orange River Colony on 28 May, or on 24 May by another account.""",
            date=when(1900, 3, end=(1900, 5)), camera={"center": [26.0, -27.8], "zoom": 5.4},
            entities=[ent(*OFS, role="capital taken", show=True), ent("Robert Baden-Powell", "Q12665", role="defended Mafeking"),
                      ent("Christiaan de Wet", "Q547828", role="led the attack at Sanna's Post")])
    st.put("b-roberts", at=list(BLOEM), move="march", via=R2[1:-1])
    conj(st)
    st.hide("b-french")
    st.hide("bo-cronje")
    st.hide("bo-botha")
    st.hide("br-maf")
    st.put("b-maf", start=list(KIMBERLEY), at=list(MAFEKING), move="march", via=MAF[1:-1])
    conj(st)
    st.hide("garr-m")
    st.put("bo-dewet", at=list(SANNA))
    st.state("bloem", active=True, state="captured", by="british")
    st.state("mafeking", state="held")
    st.state("sanna", active=True)
    st.state("r-route", line=chain(R1, R2))
    st.state("occupied", active=True, area=hull(KIMBERLEY, BLOEM, (26.0, -30.0), (24.0, -29.0), (22.0, -29.5), km=40))

    st.step("pretoria", "Johannesburg and Pretoria", "May to June 1900",
            """Held for several weeks at Bloemfontein by a shortage of supplies, typhoid and poor medical care, and for ten days at Kroonstad when his medical and supply systems collapsed, Roberts took Johannesburg on 31 May, or 30 May by another account, and Pretoria on 5 June, though one account dates its capture to 31 May. The Boers had removed the artillery from the forts south of Pretoria for field use and abandoned the capital without a fight. The Boers had already met at Kroonstad, the temporary Free State capital, and planned a guerrilla campaign against British supply and communication lines. At Diamond Hill on 11 and 12 June Roberts drove Botha's remnant field army from its position, though Botha, who inflicted 162 casualties against about 50 of his own, did not regard it as a defeat.""",
            date=when(1900, 5, end=(1900, 6)), camera={"center": [27.6, -27.0], "zoom": 5.6},
            entities=[ent(*SAR, role="capital taken", show=True), ent("Louis Botha", "Q159397", role="fought at Diamond Hill")])
    st.put("b-roberts", at=list(PRETORIA), move="march", via=R3[1:-1])
    conj(st)
    st.put("bo-botha", at=list(DIAMOND))
    st.state("pretoria", active=True, state="captured", by="british")
    st.state("joburg", active=True, state="captured", by="british")
    st.state("r-route", line=chain(R1, R2, R3))
    st.state("occupied", area=hull(KIMBERLEY, BLOEM, PRETORIA, JOHANNESBURG, KROONSTAD, (26.0, -30.0), (22.0, -29.5), km=40))

    st.step("kruger-flight", "Bergendal, Kruger's flight and the Brandwater Basin", "July to October 1900",
            """President Kruger and the Transvaal government had withdrawn to the eastern Transvaal. Roberts, joined by Buller's troops from Natal, broke the last Boer defensive position at Bergendal on 26 August, or 27 August by another account, in a battle dated 21 to 27 August, and Kruger sought asylum in Portuguese East Africa; in October he left aboard the Dutch warship De Gelderland. Botha's core of fighters broke back through the Drakensberg onto the highveld. In the Brandwater Basin Hunter trapped the Free State Boers, and 4,500 surrendered, but De Wet and President Steyn had already left. The hard core of the Boer armies and their most determined leaders remained at large.""",
            date=when(1900, 7, end=(1900, 10)), camera={"center": [29.2, -26.8], "zoom": 5.3},
            entities=[ent("Paul Kruger", "Q244407", role="left for Portuguese East Africa"),
                      ent("Martinus Theunis Steyn", "Q2355196", role="Free State president")])
    st.hide("b-maf")
    st.hide("bo-botha")
    st.put("b-roberts", at=list(KOMATI), move="march", via=R4[1:-1])
    conj(st)
    st.put("b-natal", start=list(LADYSMITH), at=list(offset(BERGENDAL, north=-8000)), move="march", via=[DUNDEE, (29.9, -27.0)])
    conj(st)
    st.put("kruger", start=list(PRETORIA), at=list(LM), move="march", via=K1[1:-1])
    conj(st)
    st.put("bo-dewet", start=list(SANNA), at=[27.0, -26.7], move="march", via=[(28.0, -28.5)])
    conj(st)
    st.state("k-route", active=True, line=chain(K1))
    st.state("lm", active=True)
    st.state("bergendal", active=True)

    st.step("guerrilla", "The guerrilla war begins", "September 1900 to 1901",
            """By September 1900 the British nominally held both republics, except the north Transvaal, but controlled only the ground their columns stood on. Roberts's declaration that the war was over proved premature. The Boers fought on in small mobile commandos, and Kitchener, who took over in late 1900, answered with mobile columns that swept the countryside. The British destroyed crops, poisoned wells, burned homesteads and farms, and interned Boer and African civilians in concentration camps. Many of the 90 or so mobile columns mixed British and colonial troops with a large minority of armed Africans, and Boers who changed sides enlisted as National Scouts. In late January 1901 De Wet led a renewed invasion of the Cape Colony, but no general uprising followed, and in March his men narrowly escaped across the Orange.""",
            date=when(1900, 9, end=(1901, 3)), camera={"center": [27.0, -27.5], "zoom": 5.3},
            entities=[ent("Herbert Kitchener, 1st Earl Kitchener", "Q216129", role="succeeded Roberts"),
                      ent("Christiaan de Wet", "Q547828", role="Free State guerrilla leader")])
    st.hide("b-roberts")
    st.hide("kruger")
    st.hide("b-natal")
    st.put("b-kitch", start=list(PRETORIA), at=list(offset(KROONSTAD, east=-5000)), move="march", via=[(27.8, -26.8)])
    conj(st)
    st.put("bo-dewet", start=[27.0, -26.7], at=[25.6, -30.1], move="march", via=[(26.0, -28.4)])
    conj(st)
    st.state("guerr", active=True, area=hull(PRETORIA, KROONSTAD, BLOEM, LADYSMITH, (30.5, -26.5), km=45))

    st.step("camps", "Concentration camps and scorched earth", "1900 to 1902",
            """The British Army first set up the camps as what it called "refugee camps" for families forced from home by the war. When Kitchener took over in late 1900 he brought in new tactics to break the guerrilla campaign, and the influx grew dramatically: as farms were burned and crops destroyed under the scorched-earth policy, many tens of thousands of women and children were forcibly moved into concentration camps. In all, 45 tented camps held Boer internees and 64 held black Africans. The camps were poorly administered and grew overcrowded, and conditions were terrible: neglect, bad sanitation and meagre rations led to malnutrition and to measles, typhoid and dysentery, to which children were especially vulnerable. A report after the war counted 27,927 Boer dead in the camps, 24,074 of them children under 16; about one in four Boer inmates died. Few records were kept of the black Africans interned, and the precise number of their dead is unknown. Emily Hobhouse made the conditions known in Britain. Most Boer prisoners of war were sent overseas to camps across the British Empire.""",
            date=when(1900, 11, end=(1902, 5)), camera={"center": [27.5, -27.5], "zoom": 5.4},
            entities=[ent("Herbert Kitchener, 1st Earl Kitchener", "Q216129", role="expanded the system")])
    st.state("campzone", active=True, area=hull(PRETORIA, KROONSTAD, BLOEM, (27.0, -29.8), (30.0, -27.0), km=50))

    st.step("blockhouses", "Blockhouses and drives", "1901 to early 1902",
            """To restrict the commandos' movement the British built over 8,000 blockhouses along railways and roads, each holding six to eight soldiers under a non-commissioned officer, costing 800 to 1,000 pounds and taking three months to build. More than 50,000 British troops did blockhouse duty, against roughly 30,000 Boers in the field, and up to 16,000 Africans served as armed guards. Barbed wire joined the lines, and the new drives swept areas the lines enclosed. By early 1902 better intelligence and these methods were reducing the Boers' fighting strength and freedom of manoeuvre.""",
            date=when(1901, 6, end=(1902, 3)), camera={"center": [27.3, -27.6], "zoom": 5.3},
            entities=[ent("Herbert Kitchener, 1st Earl Kitchener", "Q216129", role="directed the system")])
    st.state("blockline", active=True, line=chain([PRETORIA, JOHANNESBURG, VEREENIGING, KROONSTAD, BLOEM, (25.3, -29.1), KIMBERLEY]))

    st.step("west-and-cape", "Western Transvaal and the Cape", "September 1901 to March 1902",
            """In the western Transvaal the Boer commandos were very active after September 1901: Koos de la Rey's forces attacked British camps and outposts at Moedwil on 30 September and Driefontein on 24 October. Accounts of the outcome differ: in one, his forces were forced to withdraw when the British resisted strongly; in another, both are counted among De la Rey's victories. In the Cape Colony, where no general uprising had followed the early invasion, De Wet had left Kritzinger and Gideon Scheepers to carry on the guerrilla campaign, and the fighting there was among the least chivalrous of the war. Smuts entered the Cape in September 1901 and eventually led about 3,000 men, many of them Cape rebels. Several captured Boers, including Lotter and Scheepers, were executed by the British for treason or for capital crimes such as the murder of British prisoners or unarmed civilians.""",
            date=when(1901, 9, end=(1902, 3)), camera={"center": [25.0, -28.5], "zoom": 4.6},
            entities=[ent("Koos de la Rey", "Q380938", role="western Transvaal"), ent("Jan Smuts", "Q214321", role="raided the Cape")])
    st.put("bo-delarey", at=[26.2, -26.1])
    st.put("bo-smuts", at=[25.5, -31.4])
    st.state("westcape", active=True, area=hull((26.2, -26.1), (25.5, -31.4), (23.5, -30.0), (27.0, -29.5), km=30))

    st.step("peace", "Vereeniging", "May 1902",
            """By May 1902 about 15,000 Boer fighters, almost half the Boer strength, were still in the field, but Britain was running short of time, patience and money, and Boer women and children were dying in the camps. The British had offered terms before, notably in March 1901, but Botha and the bitter-enders rejected them. The last Boers surrendered in late May. Sixty Boer delegates debated the terms at Vereeniging and on 31 May voted 54 to 6 to accept them, and the Treaty of Vereeniging was signed that day at Melrose House in Pretoria. The republics were placed within the British Empire; the Boers received 3,000,000 pounds for reconstruction and the promise of limited self-government, granted in 1906 and 1907.""",
            date=when(1902, 5, end=(1902, 5)), camera={"center": [27.8, -26.8], "zoom": 5.8},
            entities=[ent("Treaty of Vereeniging", "Q927606", role="ended the war"), ent(*BR, show=True)])
    st.hide("bo-smuts")
    st.hide("bo-delarey")
    st.put("b-kitch", at=list(PRETORIA), move="march")
    conj(st)
    st.state("ver", active=True)

    features = [
        city("ladysmith", LADYSMITH, "Ladysmith", name="Ladysmith", kind="city"),
        city("mafeking", MAFEKING, "Mafeking", name="Mafikeng", kind="city"),
        city("kimberley", KIMBERLEY, "Kimberley", name="Kimberley", kind="city"),
        city("bloem", BLOEM, "Bloemfontein", name="Bloemfontein", kind="city"),
        city("pretoria", PRETORIA, "Pretoria", name="Pretoria", kind="city"),
        city("joburg", JOHANNESBURG, "Johannesburg", name="Johannesburg", kind="city"),
        city("lm", LM, "Lourenco Marques", name="Maputo", kind="port"),
        city("ver", VEREENIGING, "Vereeniging", name="Vereeniging", kind="city"),
        site("talana", DUNDEE, "Talana Hill, 20 Oct 1899", "Battle of Talana Hill", None),
        site("modder", MODDER, "Modder River, 28 Nov 1899", "Battle of Modder River", None),
        site("stormberg", STORMBERG, "Stormberg, 10 Dec 1899", "Battle of Stormberg", None),
        site("magersfontein", MAGERS, "Magersfontein, 11 Dec 1899", "Battle of Magersfontein", None),
        site("colenso", COLENSO, "Colenso, 15 Dec 1899", "Second Battle of Colenso", None),
        site("paardeberg", PAARDEBERG, "Paardeberg, Feb 1900", "Battle of Paardeberg", "Q2237713"),
        site("sanna", SANNA, "Sanna's Post, 31 Mar 1900", "Battle of Sanna's Post", None),
        site("bergendal", BERGENDAL, "Bergendal, Aug 1900", "Battle of Bergendal", None, conjectural=True),
        march("w-route", "Methuen's advance, Nov 1899", chain(W1), route_kind="campaign"),
        march("r-route", "Roberts's advance, 1900", chain(R1, R2, R3), route_kind="campaign"),
        march("k-route", "Kruger's route to the coast, 1900", chain(K1), route_kind="campaign"),
        region("invasion", "extent", "Boer invasion of Natal, 1899", hull(*INV, km=30), side="boer"),
        region("occupied", "extent", "British-held ground, 1900", hull(KIMBERLEY, BLOEM, (26.0, -30.0), (24.0, -29.0), km=40), side="british"),
        region("guerr", "front", "Guerrilla war zone", hull(PRETORIA, KROONSTAD, BLOEM, LADYSMITH, km=45), side="boer"),
        region("campzone", "affected", "Scorched earth and concentration camps", hull(PRETORIA, KROONSTAD, BLOEM, (27.0, -29.8), km=50), side="british"),
        region("westcape", "front", "Western Transvaal and Cape raids", hull((26.2, -26.1), (25.5, -31.4), (23.5, -30.0), km=30), side="boer"),
        march("blockline", "Blockhouse line (schematic)", chain([PRETORIA, JOHANNESBURG, VEREENIGING, KROONSTAD, BLOEM, KIMBERLEY]), route_kind="road"),
    ]
    return st.doc(
        schema=3, slug="second-boer-war", kind="war",
        entity={"name": "Second Boer War", "wikidata": "Q215112"},
        title="The Second Boer War, 1899-1902", date_label="1899-1902", year=1899,
        period={"start": {"year": 1899, "month": 10}, "end": {"year": 1902, "month": 5}},
        camera={"center": [27.0, -28.0], "zoom": 5.0},
        intro="""The Second Boer War was fought between 1899 and 1902 by the British Empire against the two Boer republics, the South African Republic and the Orange Free State. It followed the Witwatersrand gold rush and a dispute over the voting rights of British expatriates, the Uitlanders, and the failed Bloemfontein Conference of June 1899. The war falls into three phases. In the first, the Boers invaded Natal and the Cape and besieged Ladysmith, Mafeking and Kimberley, beating the British at Stormberg, Magersfontein, Colenso and Spion Kop. In the second, Roberts relieved the sieges and took both capitals. In the third, the Boers waged a guerrilla war that the British met with blockhouses, scorched earth and concentration camps for civilians.""",
        outcome="British victory; the Treaty of Vereeniging of 31 May 1902 brought the Boer republics into the British Empire.",
        uncertainty="""March lines, unit positions, area outlines, the blockhouse line and the sites of Modder River, Magersfontein and Bergendal are approximate reconstructions. Counts of the camp dead differ: for Boers, around 26,370 women and children; 26,000 of over 100,000 civilians relocated; at least 28,000 of 116,000 women, children and Boer soldiers confined; between 18,000 and 26,000 dead of disease; and 27,927 in a report after the war. For black and Coloured internees, around 20,000 deaths are reported of more than 120,000 held, or 20,000 or more of 115,000; another estimate is about 14,154, some 12 per cent of 107,000 Black Africans interned. The British saw scorched earth and the camps as a legitimate way of depriving the guerrillas of supplies and safe havens; the Boers saw them as an attempt to coerce surrender, with the inmates, mainly families of Boer fighters, deliberately kept in poor conditions. The first camps were "refugee camps" in the army's term, but are also described as conceived by Roberts to control the families whose farms he had destroyed. Niall Ferguson blames the deaths on a disastrous lack of foresight and incompetence by the military, not a deliberately genocidal policy. S. B. Spies and Thomas Pakenham see Kitchener's late-1901 refusal to bring more families into the camps as a deliberate move against the Boers. Boer prisoners sent overseas are given as 25,630 of 28,000 captured, or as 24,000. At the end of the war 21,256 bitter-enders surrendered.""",
        legend=[{"swatch": "#b91c1c", "label": "British forces and routes (reconstructed)", "style": "line"},
                {"swatch": "#15803d", "label": "Boer forces and areas (reconstructed)", "style": "fill"}],
        sources=[{"title": "Second Boer War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Second_Boer_War", "kind": "web"},
                 {"title": "Second Boer War concentration camps — Wikipedia", "url": "https://en.wikipedia.org/wiki/Second_Boer_War_concentration_camps", "kind": "web"}],
        sides=[{"id": "british", "name": "British Empire", "color": "#b91c1c", "polity": {"name": BR[0], "wikidata": BR[1]}},
               {"id": "boer", "name": "Boer republics", "color": "#15803d", "polity": {"name": SAR[0], "wikidata": SAR[1]}}],
        units=[
            {"id": "b-natal", "side": "british", "kind": "army", "label": "Buller's Natal army"},
            {"id": "b-west", "side": "british", "kind": "army", "label": "Methuen's column"},
            {"id": "b-roberts", "side": "british", "kind": "army", "label": "Roberts's main army"},
            {"id": "b-french", "side": "british", "kind": "army", "label": "French's cavalry"},
            {"id": "b-maf", "side": "british", "kind": "army", "label": "Mafeking relief force"},
            {"id": "b-kitch", "side": "british", "kind": "army", "label": "Kitchener's columns"},
            {"id": "garr-l", "side": "british", "kind": "army", "label": "Ladysmith garrison"},
            {"id": "garr-m", "side": "british", "kind": "army", "label": "Mafeking garrison"},
            {"id": "garr-k", "side": "british", "kind": "army", "label": "Kimberley garrison"},
            {"id": "br-lady", "side": "boer", "kind": "army", "label": "Boers at Ladysmith"},
            {"id": "br-maf", "side": "boer", "kind": "army", "label": "Boers at Mafeking"},
            {"id": "br-kimb", "side": "boer", "kind": "army", "label": "Boers at Kimberley"},
            {"id": "bo-cronje", "side": "boer", "kind": "army", "label": "Cronjé's force"},
            {"id": "bo-botha", "side": "boer", "kind": "army", "label": "Botha's Transvaalers"},
            {"id": "bo-dewet", "side": "boer", "kind": "army", "label": "De Wet's commando"},
            {"id": "bo-delarey", "side": "boer", "kind": "army", "label": "De la Rey's commandos"},
            {"id": "bo-smuts", "side": "boer", "kind": "army", "label": "Smuts's commando"},
            {"id": "kruger", "side": "boer", "kind": "group", "label": "Kruger and government"},
        ],
        features=features,
    )
