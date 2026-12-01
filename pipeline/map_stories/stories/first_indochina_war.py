"""First Indochina War, 1946-1954 — Viet Minh campaigns from Cao Bang to Dien Bien Phu (schema 3, war).

Sources: the Wikipedia article "First Indochina War" and the articles on the Battle of Route Coloniale 4,
Operation Lea, the Battle of Hoa Binh, the Battle of Na San and the Battle of Mang Yang Pass, read through
`brief` and `research`.
Anchors: Hanoi, Haiphong, Hue, Saigon, Cao Bang, Dong Khe, That Khe, Lang Son, Lao Cai, Vinh Yen, Mao Khe, Phu Ly,
Ninh Binh, Phat Diem, Nghia Lo, Phu Tho, Tuyen Quang, Kampot from OSM place points (`places`); Dien Bien Phu, Hoa Binh,
Na San, Operation Lea and Mang Yang Pass from Wikidata P625. Reconstructed: every march and relief route, the
base-area and delta regions, the sea lane of Operation Passage to Freedom, the position of Muong Khoua and Viengxay.

SUPPORT:
haiphong-1946: First Indochina War > After the surrender of Japan; First Indochina War > War breaks out (1946)
viet-bac: First Indochina War > War breaks out (1946); First Indochina War > French offensives, creation of the State of Vietnam (1947-1949)
operation-lea: First Indochina War > French offensives, creation of the State of Vietnam (1947-1949); Operation Léa > lead; Operation Léa > Operation Léa
bao-dai-state: First Indochina War > French offensives, creation of the State of Vietnam (1947-1949); First Indochina War > Việt Minh reorganization (1949-1950)
border-1950: First Indochina War > Việt Minh reorganization (1949-1950)
allies-1950: First Indochina War > United Issarak Front; First Indochina War > Pathet Lao
rc4: First Indochina War > Việt Minh reorganization (1949-1950); Battle of Route Coloniale 4 > lead
vinh-yen: First Indochina War > Renewed French success (January-June 1951)
delta-1951: First Indochina War > Renewed French success (January-June 1951)
hoa-binh: First Indochina War > Stalemate (July 1951-1953); Battle of Hòa Bình > lead
black-river: First Indochina War > Stalemate (July 1951-1953); Battle of Nà Sản > lead
laos-1953: First Indochina War > Stalemate (July 1951-1953); First Indochina War > Pathet Lao
castor: First Indochina War > Stalemate (July 1951-1953)
dien-bien-phu: First Indochina War > French defeat at Dien Bien Phu (1954); Battle of Dien Bien Phu > lead
armistice: First Indochina War > End of the war; First Indochina War > Geneva Conference; Battle of Mang Yang Pass > lead
partition: First Indochina War > Partition of Vietnam; First Indochina War > Operation Passage to Freedom (1954)
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
HANOI = (105.854, 21.028)        # OSM place point
HAIPHONG = (106.679, 20.883)
BACKAN = (105.833, 22.133)       # Operation Léa P625
CAOBANG = (106.259, 22.666)
DONGKHE = (106.432, 22.430)
THATKHE = (106.476, 22.256)
LANGSON = (106.762, 21.851)
LAOCAI = (103.966, 22.500)
VINHYEN = (105.599, 21.306)
MAOKHE = (106.599, 21.058)
PHULY = (105.919, 20.531)
NINHBINH = (105.972, 20.257)
PHATDIEM = (106.081, 20.090)
HOABINH = (105.338, 20.813)      # Battle of Hòa Bình P625
NASAN = (104.036, 21.215)        # Battle of Nà Sản P625
NGHIALO = (104.514, 21.596)
PHUTHO = (105.214, 21.403)
TUYENQUANG = (105.218, 21.820)
THAINGUYEN = (105.84, 21.59)     # approximate, on the road north from Hanoi
DBP = (103.016, 21.387)          # Battle of Dien Bien Phu P625
MUONGKHOUA = (102.52, 21.07)     # conjectural: approximate
VIENGXAY = (104.284, 20.389)     # OSM point, 12 km from the search centre; conjectural
NGUYENBINH = (105.960, 22.650)   # OSM boundary point (Operation Lea's column route)
KAMPOT = (104.133, 10.631)
SAIGON = (106.717, 10.774)
HUE = (107.586, 16.464)
ANKHE = (108.657, 13.953)
MANGYANG = (108.25, 14.0)        # Battle of Mang Yang Pass P625
BENHAI = (107.05, 17.0)          # conjectural: the 17th parallel near the coast

POLITY_DRV = ("Democratic Republic of Vietnam", "Q172640")
POLITY_FU = ("French Union", "Q848478")
POLITY_SOV = ("State of Vietnam", "Q1193879")
POLITY_LAOS = ("Kingdom of Laos", "Q870055")
VM = ("Viet Minh", "Q190949")
PL = ("Pathet Lao", "Q858887")

# Waypoint segments
RETREAT = [HANOI, (105.9, 21.3), THAINGUYEN, (105.7, 21.9)]
LEA = [LANGSON, THATKHE, DONGKHE, CAOBANG, NGUYENBINH, BACKAN]  # Lang Son to Cao Bang, then via Nguyen Binh
BORDER_ZONE = (LAOCAI, (104.9, 22.85), (105.8, 23.05), (105.95, 22.8))   # stops short of French-held Cao Bang
BORDER = [(105.7, 21.9), (105.3, 22.3), (104.6, 22.45), LAOCAI]
RC4_VM = [LAOCAI, (104.9, 22.7), (105.9, 22.8), DONGKHE]
RC4_COL = [CAOBANG, (106.35, 22.52), (106.38, 22.46)]   # ends in the hills north-west of Dong Khe
RC4_REL = [THATKHE, (106.44, 22.36), (106.39, 22.41)]   # bypasses Dong Khe to the west
DELTA1 = [DONGKHE, (105.9, 21.8), VINHYEN]
DELTA2 = [VINHYEN, (106.2, 21.2), MAOKHE]
DAY = [(105.5, 20.65), PHULY, NINHBINH, PHATDIEM]   # Day River attacks from the west, not across the delta
HB_FR = [HANOI, (105.6, 20.9), HOABINH]
LORRAINE = [HANOI, PHUTHO, (104.95, 21.55)]
BLACK_RIVER = [HOABINH, (104.9, 21.1), NGHIALO]
LAOS = [NGHIALO, (103.7, 21.1), (103.1, 20.95), MUONGKHOUA]
PL_ROUTE = [NGHIALO, (104.45, 21.0), VIENGXAY]   # with the Viet Minh invasion
DBP_VM = [VINHYEN, (104.8, 21.45), (103.7, 21.3), (103.3, 21.38)]
GM100 = [ANKHE, MANGYANG]
PASSAGE = [(106.85, 20.75), (107.5, 19.5), (108.7, 16.2), (109.5, 13.0), (109.3, 10.5), (107.5, 10.0), (107.05, 10.33)]


def build() -> dict:
    st = Story()
    drv = lambda: ent(*POLITY_DRV, role="Viet Minh government", show=True)
    fu = lambda: ent(*POLITY_FU, role="French Union", show=True)

    # 1
    st.step("haiphong-1946", "Haiphong and Hanoi, late 1946", "November-December 1946", """
        After the Japanese surrender in 1945, France set out to restore its rule in Indochina while Ho Chi Minh's
        government held Hanoi. Talks produced the March 1946 accord and a September modus vivendi, but neither settled
        the status of Cochinchina. In November a dispute over customs at Haiphong turned into fighting, and on 23
        November the French fleet bombarded the Vietnamese quarters of the port. On 19 December hostilities broke out
        in Hanoi, and Ho Chi Minh and his government left the capital for remote forested uplands.""",
            date=when(1946, 11, end=(1946, 12)), camera={"center": [106.2, 21.0], "zoom": 7.0},
            entities=[drv(), ent("French Fourth Republic", "Q69829", role="colonial power", show=True), ent("Ho Chi Minh", "Q36014", role="president of the DRV"),
                      ent(*VM, role="national front")])
    st.state("hanoi", active=True)
    st.state("haiphong", active=True, state="contested")
    st.put("fr-delta", at=list(HAIPHONG))
    st.put("vm-main", at=list(HANOI))

    # 2
    st.step("viet-bac", "Into the Viet Bac, 1947", "1947", """
        By January 1947 most provincial capitals were in French hands, and Hue fell in February after a six-week siege.
        Ho Chi Minh and Vo Nguyen Giap withdrew with their command into the Viet Bac, the mountain forests of the
        north, and by March France held the main population centres. The French did not pursue before the seasonal
        rains began in May, so large operations waited until the rains ended.""",
            date=when(1947, 1, end=(1947, 9)), camera={"center": [106.0, 21.6], "zoom": 7.0},
            entities=[drv(), fu(), ent("Võ Nguyên Giáp", "Q179910", role="Viet Minh commander")])
    st.state("hue", active=True, state="captured", by="fr")
    st.state("rt-retreat", active=True, line=chain(RETREAT))
    st.state("viet-bac", active=True, area=hull(THAINGUYEN, BACKAN, TUYENQUANG, (105.7, 22.4), km=25))
    st.put("fr-delta", at=list(HANOI), move="advance", via=[(106.3, 20.95)])
    st.put("vm-main", at=[105.7, 21.9], move="retreat", via=RETREAT[1:-1])
    conj(st)

    # 3
    st.step("operation-lea", "Operations Lea and Ceinture", "October-November 1947", """
        In October the French launched Operation Lea to destroy the main Viet Minh units and capture the leadership at
        its base around Bac Kan, and followed it in November with Operation Ceinture. The Viet Minh lost supplies and
        suffered heavy losses. Yet neither operation caught Ho Chi Minh or his senior colleagues, and the main battle
        units survived. Lea was soon called off and the French withdrew to the lowlands.""",
            date=when(1947, 10, end=(1947, 11)), camera={"center": [106.1, 22.1], "zoom": 7.4},
            entities=[fu(), drv(), ent("Operation Léa", "Q3354762", role="French offensive on Bac Kan")])
    st.state("backan", active=True, state="contested")
    st.state("rt-lea", active=True, line=chain(LEA))
    st.put("fr-lea", start=list(LANGSON), at=list(BACKAN), move="attack", via=LEA[1:-1])
    st.put("vm-main", at=[105.4, 22.1], move="retreat", via=[(105.6, 22.0)])
    conj(st)

    # 4
    st.step("bao-dai-state", "A Vietnamese state under Bao Dai", "1948-1949", """
        Without a military decision, France looked for a political answer. In 1948 it backed a government led by the
        former emperor Bao Dai, with limited autonomy within the French Union, and in 1949 this became the State of Vietnam. It
        did not at first include the colony of Cochinchina, and many non-communist nationalists rejected it. Through
        1948 and 1949 the Viet Minh ambushed convoys and sabotaged roads while the French, short of manpower, mounted
        no major operations.""",
            date=when(1948, 1, end=(1949, 12)), camera={"center": [106.5, 17.5], "zoom": 4.9},
            entities=[fu(), ent(*POLITY_SOV, role="Bao Dai's state", show=True),
                      ent("Bảo Đại", "Q223771", role="head of state"), drv()])
    st.hide("fr-lea")
    st.state("viet-bac", active=False)
    st.state("saigon", active=True)
    st.state("backan", active=True, state="held")
    st.note(SAIGON, "Cochinchina, the French colony", "label")
    st.note(HUE, "Hue, French-held from 1947", "label")

    # 5
    st.step("border-1950", "Reaching the Chinese border", "February-April 1950", """
        The communist victory in China in October 1949 gave the Viet Minh a friendly neighbour, with advisers,
        weapons and training camps. In January 1950 Beijing and Moscow recognised Ho's government. In February
        Giap's Operation Le Hong Phong I took Lao Cai, and by April most of the north-eastern border was in Viet Minh
        hands apart from a chain of posts along Colonial Route 4: Cao Bang, Dong Khe, That Khe and Lang Son. In
        1950 and 1951 Giap shaped his local forces into five infantry divisions.""",
            date=when(1950, 2, end=(1950, 4)), camera={"center": [105.2, 22.0], "zoom": 7.2},
            entities=[drv(), ent("People's Army of Vietnam", "Q3936506", role="Giap's field army"),
                      ent("Võ Nguyên Giáp", "Q179910", role="commander")])
    st.state("laocai", active=True, state="captured", by="vm")
    st.state("caobang", active=True, state="held")
    st.state("dongkhe", active=True, state="held")
    st.state("thatkhe", active=True, state="held")
    st.state("langson", active=True, state="held")
    st.state("rt-border", active=True, line=chain(BORDER))
    st.state("border-zone", active=True, area=hull(*BORDER_ZONE, km=15))
    st.put("vm-main", at=list(LAOCAI), move="march", via=BORDER[1:-1])
    conj(st)

    # 6
    st.step("allies-1950", "Allies in Laos and Cambodia", "April-August 1950", """
        The Viet Minh helped its partners in the other two states. In April 1950 a Khmer resistance congress at Kampot
        founded the United Issarak Front, with Son Ngoc Minh at its head, and he later declared Cambodian independence.
        In August Prince Souphanouvong convened the first Pathet Lao congress at the Viet Minh headquarters in
        Tuyen Quang, where he was elected president. Supported by the Viet Minh, the Pathet Lao became the vehicle for
        the communist challenge to French rule.""",
            date=when(1950, 4, end=(1950, 8)), camera={"center": [105.0, 16.0], "zoom": 4.4},
            entities=[drv(), ent(*PL, role="Lao allies"), ent("Souphanouvong", "Q320103", role="Pathet Lao president"),
                      ent("Son Ngoc Minh", "Q2034851", role="Issarak leader"),
                      ent(*POLITY_LAOS, role="royal Laos"), fu()])
    st.state("kampot", active=True)
    st.state("tuyenquang", active=True)
    st.put("pl", at=list(TUYENQUANG))
    st.note(KAMPOT, "United Issarak Front founded, April 1950", "event")
    st.note(TUYENQUANG, "Pathet Lao congress, August 1950", "event")

    # 7
    st.step("rc4", "Cao Bang and Colonial Route 4", "September-October 1950", """
        On 16 September Hoang Van Thai's forces opened Operation Le Hong Phong II and took Dong Khe two days later.
        The French chose to evacuate the isolated Cao Bang, whose column, carrying its artillery, marched south at the
        start of October while a second force moved north from That Khe to retake Dong Khe. Both were encircled and
        defeated near it, and the operation cost the French about 6,000 soldiers. On 17 October they abandoned Lang Son and
        left much of their stores behind. The Viet Minh now held most of northern Tonkin.""",
            date=when(1950, 9, end=(1950, 10)), camera={"center": [106.3, 22.2], "zoom": 8.0},
            entities=[ent("Battle of Route Coloniale 4", "Q2748355", role="the Cao Bang road"),
                      ent("Hoàng Văn Thái", "Q700897", role="Viet Minh commander"), drv(), fu()])
    st.state("border-zone", active=False)
    st.state("dongkhe", active=True, state="captured", by="vm")
    st.state("langson", active=True, state="captured", by="vm")
    st.state("caobang", active=True, state="captured", by="vm")
    st.state("rt-rc4", active=True, line=chain(RC4_VM, [DONGKHE, THATKHE]))
    st.hide("fr-delta")
    st.put("vm-main", at=list(DONGKHE), move="attack", via=RC4_VM[1:-1])
    st.put("fr-rc4", start=list(CAOBANG), at=list(RC4_COL[-1]), move="retreat", via=[RC4_COL[1]])
    st.put("fr-relief", start=list(THATKHE), at=list(RC4_REL[-1]), move="advance", via=[RC4_REL[1]])
    conj(st)
    st.note(LANGSON, "Lang Son given up, 17 October", "event")

    # 8
    st.step("vinh-yen", "Vinh Yen, January 1951", "January 1951", """
        Jean de Lattre de Tassigny took command in December 1950 and began the De Lattre Line of fortifications
        around the Red River Delta. Giap decided on a general counter-offensive, and on 13 January 1951 sent the 308th
        and 312th Divisions, more than 20,000 men, against Vinh Yen, held by 6,000 French troops. The attack made early
        gains, but French air power, with reinforcements flown in and the largest aerial bombardment of the war, forced
        a Viet Minh withdrawal by noon on 17 January. Viet Minh losses were heavy, though Western and Viet Minh
        counts of them differ widely.""",
            date=when(1951, 1, end=(1951, 1)), camera={"center": [105.7, 21.3], "zoom": 8.0},
            entities=[ent("Battle of Vĩnh Yên", "Q4872690", role="first set-piece battle"),
                      ent("Jean de Lattre de Tassigny", "Q81114", role="French commander"), drv(), fu()])
    st.hide("fr-rc4")
    st.hide("fr-relief")
    st.state("vinhyen", active=True, state="contested")
    st.state("rt-delta", active=True, line=chain(DELTA1))
    st.put("vm-main", at=list(VINHYEN), move="attack", via=DELTA1[1:-1])
    st.put("fr-delta", start=list(HANOI), at=[105.75, 21.2], move="advance")
    conj(st)

    # 9
    st.step("delta-1951", "Mao Khe and the Day River", "March-June 1951", """
        Giap tried again on 23 March, sending the 316th Division, 11,000 men, at Mao Khe, to cut the French off from
        the port of Haiphong. Paratroopers and naval gunfire helped the French hold, and between 1,500 and
        3,000 Viet Minh were killed. On 29 May he struck at three points on the southern delta, at Phu Ly, Ninh Binh
        and Phat Diem, and lost heavily. De Lattre then counter-attacked and by 18 June had cleared the Viet Minh pockets
        in the delta, costing the Viet Minh over 10,000 killed.""",
            date=when(1951, 3, end=(1951, 6)), camera={"center": [106.1, 20.8], "zoom": 7.6},
            entities=[fu(), drv(), ent("Jean de Lattre de Tassigny", "Q81114", role="French commander")])
    st.state("vinhyen", active=True, state="held")
    st.state("maokhe", active=True, state="contested")
    st.state("phuly", active=True, state="contested")
    st.state("phatdiem", active=True, state="contested")
    st.state("delta-line", active=True, area=hull(VINHYEN, MAOKHE, HAIPHONG, PHATDIEM, PHULY, HANOI, km=15))
    st.state("rt-delta", line=chain(DELTA1, DELTA2))
    st.state("rt-day", active=True, line=chain(DAY))
    st.put("vm-main", at=list(NINHBINH), move="attack", via=[(105.35, 21.1), DAY[0], PHULY])
    conj(st)

    # 10
    st.step("hoa-binh", "Hoa Binh salient", "November 1951-February 1952", """
        After the Viet Minh defeats on the Hanoi perimeter, De Lattre decided to seize Hoa Binh, which he took
        by parachute drop on 14 November 1951, to cut supplies flowing from Tonkin to the centre and south and to keep
        the loyalty of the Muong troops. The battle grew costly. After De Lattre, mortally ill, returned to Paris, Raoul
        Salan withdrew from the salient. Historian Spencer Tucker puts French losses at 894 killed and missing, while
        Phillip Davidson gives nearly 5,000 French.""",
            date=when(1951, 11, end=(1952, 2)), camera={"center": [105.5, 20.9], "zoom": 8.2},
            entities=[ent("Battle of Hòa Bình", "Q4871237", role="Hoa Binh operation"),
                      ent("Raoul Salan", "Q241944", role="French commander from 1952"), fu(), drv()])
    st.hide("pl")
    st.state("rt-hb", active=True, line=chain(HB_FR))
    st.state("hoabinh", active=True, state="contested")
    st.put("fr-hb", start=list(HANOI), at=list(HOABINH), move="landing", via=HB_FR[1:-1])
    st.put("vm-main", at=[105.0, 20.6], move="march")
    conj(st)

    # 11
    st.step("black-river", "The Black River valley", "October-December 1952", """
        In October 1952 Giap attacked the French garrisons along Nghia Lo, north-west of Hanoi, and overran much of
        the Black River valley,
        except the airfield at Na San, where a strong French garrison dug in as a hedgehog meant to draw the Viet Minh
        into open battle. Salan answered with Operation Lorraine: on 29 October 30,000 French Union soldiers left the
        De Lattre Line, took Phu Tho on 5 November, and then took Phu Doan by parachute drop. He cancelled it on 14 November, and
        the Viet Minh ambushed the withdrawing column at Chan Muong.""",
            date=when(1952, 10, end=(1952, 12)), camera={"center": [104.9, 21.4], "zoom": 7.6},
            entities=[ent("Battle of Nà Sản", "Q2889446", role="hedgehog garrison"),
                      ent("Raoul Salan", "Q241944", role="French commander"), fu(), drv()])
    st.hide("fr-hb")
    st.state("nghialo", active=True, state="captured", by="vm")
    st.state("phutho", active=True, state="captured", by="fr")
    st.state("nasan", active=True, state="held")
    st.state("rt-lorraine", active=True, line=chain(LORRAINE))
    st.state("rt-blackriver", active=True, line=chain(BLACK_RIVER))
    st.put("vm-main", at=list(NGHIALO), move="attack", via=BLACK_RIVER[1:-1])
    st.put("fr-nasan", at=list(NASAN))
    st.put("fr-lor", start=list(HANOI), at=[104.95, 21.55], move="attack", via=[PHUTHO])
    conj(st)

    # 12
    st.step("laos-1953", "Invasion of Laos", "April 1953", """
        On 9 April 1953, having failed in direct assaults on French positions, Giap changed strategy and invaded Laos,
        surrounding and defeating several outposts such as Muong Khoua. Pathet Lao fighters accompanied the Viet Minh
        force, and set up a government at Viengxay in Houaphanh province. In May General Henri Navarre replaced Salan as
        French commander.""",
            date=when(1953, 4, end=(1953, 5)), camera={"center": [103.8, 20.6], "zoom": 6.8},
            entities=[ent(*POLITY_LAOS, role="Kingdom of Laos", show=True), ent(*PL, role="Lao communists"),
                      ent("Henri Navarre", "Q1354290", role="French commander from May"), drv(), fu()])
    st.hide("fr-nasan")
    st.hide("fr-lor")
    st.state("rt-laos", active=True, line=chain(LAOS))
    st.state("rt-pl", active=True, line=chain(PL_ROUTE))
    st.state("muongkhoua", active=True, state="captured", by="vm")
    st.state("viengxay", active=True, state="founded")
    st.put("vm-main", at=list(MUONGKHOUA), move="attack", via=LAOS[1:-1])
    st.put("pl", start=list(NGHIALO), at=list(VIENGXAY), move="march", via=PL_ROUTE[1:-1])
    conj(st)

    # 13
    st.step("castor", "Navarre and Operation Castor", "November 1953-March 1954", """
        Navarre told the government that victory could not be won and the best hope was stalemate. His plan was to hold
        key towns and roads. He fortified Dien Bien Phu, in a mountain-ringed valley on the route from Hanoi to
        Vientiane, to block the Viet Minh's connections with Laos. On 20 November 1953 Operation Castor dropped 1,800
        paratroopers into the valley. Giap saw the weakness of the position and moved most of his forces from the De
        Lattre Line, and by March more than 40,000 Viet Minh troops encircled the French garrison.""",
            date=when(1953, 11, end=(1954, 3)), camera={"center": [103.8, 21.3], "zoom": 7.4},
            entities=[ent("Henri Navarre", "Q1354290", role="French commander"),
                      ent("Battle of Dien Bien Phu", "Q604897", role="the valley fortress"),
                      ent(*POLITY_LAOS, role="the Lao front", show=True), fu(), drv()])
    st.hide("vm-main")
    st.state("dienbienphu", active=True, state="held")
    st.state("rt-dbp", active=True, line=chain(DBP_VM))
    st.put("fr-dbp", at=list(DBP))
    st.put("vm-dbp", start=list(VINHYEN), at=[103.3, 21.38], move="march", via=DBP_VM[1:-1])
    conj(st)

    # 14
    st.step("dien-bien-phu", "Dien Bien Phu", "13 March-8 May 1954", """
        The battle began on 13 March when the Viet Minh attacked to isolate the strongpoints, and their artillery
        damaged both airfields. Supply by air failed, made worse by the monsoon. By late April the French held three
        strongpoints; the last French offensive on 4 May was ineffective. On 6 May the Viet Minh began their final
        attack, and a huge frontal assault eventually overran the French; Cogny ordered de Castries to cease fire at
        5:30 pm. Most fighting ended on 7 May; Isabelle fought on until 1:00 am on 8 May. The Viet Minh took 11,721
        prisoners, a third of all they captured in the war.""",
            date=when(1954, 3, end=(1954, 5)), camera={"center": [103.2, 21.4], "zoom": 9.5},
            entities=[ent("Battle of Dien Bien Phu", "Q604897", role="decisive battle"),
                      ent("Võ Nguyên Giáp", "Q179910", role="Viet Minh commander"), fu(), drv()])
    st.hide("fr-delta")
    st.state("delta-line", active=False)
    st.state("dienbienphu", active=True, state="captured", by="vm")
    st.put("vm-dbp", at=[103.1, 21.4], move="attack")
    st.put("fr-dbp", state="destroyed")

    # 15
    st.step("armistice", "Mang Yang Pass and the ceasefire", "June-August 1954", """
        A month after Dien Bien Phu, Groupe Mobile 100 evacuated the An Khe outpost in the central highlands. A larger
        Viet Minh force ambushed it at Mang Yang Pass on 24 June and again at Chu Dreh Pass on 17 July, inflicting heavy
        losses. This was the last battle of the war. The Geneva Conference, opened on 26 April while Dien Bien Phu was
        still being fought, produced accords signed four days after the Chu Dreh ambush, and the final ceasefire took
        effect on 11 August 1954.""",
            date=when(1954, 6, end=(1954, 8)), camera={"center": [108.3, 14.2], "zoom": 8.2},
            entities=[ent("Battle of Mang Yang Pass", "Q4871659", role="one of the last battles"),
                      ent("Geneva Conference", "Q482407", role="peace conference"), fu(), drv()])
    st.hide("vm-dbp")
    st.hide("fr-dbp")
    st.state("ankhe", active=True, state="held")
    st.state("rt-gm100", active=True, line=chain(GM100))
    st.put("gm100", start=list(ANKHE), at=list(MANGYANG), move="retreat")
    conj(st)

    # 16
    st.step("partition", "Partition at the 17th parallel", "August 1954 onward", """
        Geneva set the 17th parallel as a provisional military demarcation line, dividing Vietnam into two zones, and
        promised elections for 1956. The United States and the State of Vietnam did not sign. From August, Operation
        Passage to Freedom carried up to a million civilians from north to south, about one-tenth that number going the
        other way. In 1955 Ngo Dinh Diem, Bao Dai's prime minister, staged a referendum that removed the former emperor
        and turned the regime into the Republic of Vietnam. When the elections failed to occur, Viet Minh forces left in
        the south took up arms against Diem's government, and the fighting escalated into the Second Indochina War.""",
            date=when(1954, 8, end=(1955, 10)), camera={"center": [108.0, 15.5], "zoom": 5.2},
            entities=[ent("Geneva Conference", "Q482407", role="set the line"),
                      ent("North Vietnam", "Q172640", role="north of the line", show=True),
                      ent("South Vietnam", "Q180573", role="from 1955"),
                      ent(*POLITY_SOV, role="signed no accord", show=True)])
    st.hide("gm100")
    st.state("benhai", active=True)
    st.state("rt-passage", active=True, line=sea_chain(PASSAGE))
    st.put("evac", start=list(HAIPHONG), at=[107.05, 10.4], move="sail", via=PASSAGE[1:-1])
    conj(st)
    st.note(BENHAI, "17th parallel", "label")

    features = [
        city("hanoi", HANOI, "Hanoi", name="Hanoi", qid="Q1858", kind="city"),
        city("haiphong", HAIPHONG, "Haiphong", name="Haiphong", kind="port"),
        city("hue", HUE, "Hue", name="Hue", kind="city"),
        city("saigon", SAIGON, "Saigon", name="Saigon", kind="city"),
        city("backan", BACKAN, "Bac Kan", name="Bac Kan", kind="town"),
        city("caobang", CAOBANG, "Cao Bang", name="Cao Bang", kind="town"),
        city("dongkhe", DONGKHE, "Dong Khe", name="Dong Khe", kind="town"),
        city("thatkhe", THATKHE, "That Khe", name="That Khe", kind="town"),
        city("langson", LANGSON, "Lang Son", name="Lang Son", kind="town"),
        city("laocai", LAOCAI, "Lao Cai", name="Lao Cai", kind="town"),
        city("vinhyen", VINHYEN, "Vinh Yen", name="Vinh Yen", kind="town"),
        city("maokhe", MAOKHE, "Mao Khe", name="Mao Khe", kind="town"),
        city("phuly", PHULY, "Phu Ly", name="Phu Ly", kind="town"),
        city("phatdiem", PHATDIEM, "Phat Diem", name="Phat Diem", kind="town"),
        city("hoabinh", HOABINH, "Hoa Binh", name="Hoa Binh", kind="town"),
        city("nghialo", NGHIALO, "Nghia Lo", name="Nghia Lo", kind="town"),
        city("phutho", PHUTHO, "Phu Tho", name="Phu Tho", kind="town"),
        city("tuyenquang", TUYENQUANG, "Tuyen Quang", name="Tuyen Quang", kind="town"),
        city("kampot", KAMPOT, "Kampot", name="Kampot", kind="town"),
        city("ankhe", ANKHE, "An Khe", name="An Khe", kind="town"),
        city("muongkhoua", MUONGKHOUA, "Muong Khoua", name="Muong Khoua", kind="town", conjectural=True),
        city("viengxay", VIENGXAY, "Viengxay", name="Viengxay", kind="town", conjectural=True),
        site("nasan", NASAN, "Na San garrison, 1952", "Battle of Nà Sản", "Q2889446"),
        site("dienbienphu", DBP, "Dien Bien Phu, 1953-54", "Battle of Dien Bien Phu", "Q604897"),
        city("benhai", BENHAI, "17th parallel demarcation line", kind="label", conjectural=True),
        march("rt-retreat", "Government withdraws into the Viet Bac", chain(RETREAT), route_kind="campaign"),
        march("rt-lea", "Operation Lea", chain(LEA), route_kind="campaign"),
        march("rt-border", "Viet Minh to the border, 1950", chain(BORDER), route_kind="campaign"),
        march("rt-rc4", "Viet Minh offensive on Colonial Route 4, 1950", chain(RC4_VM, [DONGKHE, THATKHE]), route_kind="campaign"),
        march("rt-delta", "Offensives on the Delta, 1951", chain(DELTA1, DELTA2), route_kind="campaign"),
        march("rt-day", "Day River offensive, 1951", chain(DAY), route_kind="campaign"),
        march("rt-hb", "Hoa Binh drop, 1951", chain(HB_FR), route_kind="campaign"),
        march("rt-lorraine", "Operation Lorraine, 1952", chain(LORRAINE), route_kind="campaign"),
        march("rt-blackriver", "Viet Minh into the Black River valley", chain(BLACK_RIVER), route_kind="campaign"),
        march("rt-laos", "Invasion of Laos, 1953", chain(LAOS), route_kind="campaign"),
        march("rt-pl", "Pathet Lao to Viengxay", chain(PL_ROUTE), route_kind="campaign"),
        march("rt-dbp", "Concentration on Dien Bien Phu", chain(DBP_VM), route_kind="campaign"),
        march("rt-gm100", "Groupe Mobile 100", chain(GM100), route_kind="campaign"),
        march("rt-passage", "Operation Passage to Freedom", sea_chain(PASSAGE), route_kind="voyage"),
        region("viet-bac", "extent", "Viet Bac base area", hull(THAINGUYEN, BACKAN, TUYENQUANG, (105.7, 22.4), km=25),
               side="vm"),
        region("border-zone", "extent", "Border zone taken, 1950",
               hull(*BORDER_ZONE, km=15), side="vm"),
        region("delta-line", "front", "De Lattre Line delta", hull(VINHYEN, MAOKHE, HAIPHONG, PHATDIEM, PHULY, HANOI, km=15),
               side="fr"),
    ]
    return st.doc(
        schema=3, slug="first-indochina-war", kind="war",
        entity={"name": "First Indochina War", "wikidata": "Q748780"},
        title="First Indochina War, 1946-1954", date_label="1946-1954", year=1946,
        period={"start": {"year": 1946, "month": 11}, "end": {"year": 1955, "month": 10}},
        camera={"center": [105.5, 21.0], "zoom": 5.8},
        intro="""The First Indochina War was fought from December 1946 to August 1954 between the French Union and the Viet
        Minh, with their respective allies, mostly in Vietnam. France sought to restore its colonial rule after
        1945; the Viet Minh, led by Ho Chi Minh, had proclaimed an independent republic. After the French held
        the towns in 1947, the Viet Minh sheltered in the northern mountains, then used the victory of the Chinese
        communists in 1949 to open a supply route. Under Vo Nguyen Giap it grew into a conventional army that won on
        Colonial Route 4 in 1950, was beaten in the Red River Delta in 1951, and finally destroyed the French
        position at Dien Bien Phu in 1954.""",
        outcome="Viet Minh victory: the Geneva Accords of 1954 ended French rule and split Vietnam at the 17th parallel.",
        uncertainty="""Every route and its end points, and the Viet Bac, border-zone and delta areas, are reconstructed from
        the operations described, not traced; Muong Khoua, Viengxay and the 17th parallel marker are placed
        approximately. One account dates the Haiphong bombardment to 23 October 1946, not 23 November, and has Ho's
        government leave Hanoi on 27 November. Viet Minh losses in Lea and Ceinture are given as 7,200 to 9,500 killed;
        for Lea alone a Western estimate gives 7,200 killed and 1,000 captured, another count 260 killed and 168
        wounded. The Cao Bang column left on 3 October or on 1 October. At Vinh Yen the French Union force in the battle
        is put at 9,000, and Viet Minh losses at 5,000 to 6,000 dead and 500 captured, in a Western estimate at 6,000 to 9,000
        killed, 8,000 wounded and 500 to 600 captured, and in Viet Minh figures at 815 killed or missing and 2,048
        wounded. Na San is dated from 2 October 1952 or to 23 November-2 December 1952. The Dien Bien Phu garrison is
        given as 15,000, as 20,000, or as about 10,800 on 13 March and 14,000 on 7 May; French losses there as at
        least 2,200 dead and 1,729 missing, or 1,142 to 2,293 killed in action, 429 died of wounds and 1,606 missing.
        Viet Minh dead or missing in the war are put at 175,000 to 300,000 by Western historians and 191,605 by the
        Vietnamese government; an estimated 400,000 to 842,707 soldiers died in all.""",
        legend=[{"swatch": "#b91c1c", "label": "Viet Minh route or area (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "French route or front (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Viet Minh base area", "style": "fill"}],
        sources=[{"title": "First Indochina War — Wikipedia", "url": "https://en.wikipedia.org/wiki/First_Indochina_War",
                  "kind": "web"}],
        sides=[{"id": "vm", "name": "Viet Minh", "color": "#b91c1c", "polity": {"name": POLITY_DRV[0], "wikidata": POLITY_DRV[1]}},
               {"id": "fr", "name": "French Union", "color": "#1d4ed8", "polity": {"name": POLITY_FU[0], "wikidata": POLITY_FU[1]}}],
        units=[{"id": "vm-main", "side": "vm", "kind": "army", "label": "Viet Minh main force (Giap)"},
               {"id": "vm-dbp", "side": "vm", "kind": "army", "label": "Viet Minh divisions at Dien Bien Phu"},
               {"id": "pl", "side": "vm", "kind": "group", "label": "Pathet Lao"},
               {"id": "fr-delta", "side": "fr", "kind": "army", "label": "French forces in the Delta"},
               {"id": "fr-lea", "side": "fr", "kind": "army", "label": "Operation Lea force"},
               {"id": "fr-rc4", "side": "fr", "kind": "army", "label": "Cao Bang column"},
               {"id": "fr-relief", "side": "fr", "kind": "army", "label": "That Khe column"},
               {"id": "fr-hb", "side": "fr", "kind": "army", "label": "Hoa Binh force"},
               {"id": "fr-nasan", "side": "fr", "kind": "army", "label": "Na San garrison"},
               {"id": "fr-lor", "side": "fr", "kind": "army", "label": "Operation Lorraine force"},
               {"id": "fr-dbp", "side": "fr", "kind": "army", "label": "Dien Bien Phu garrison"},
               {"id": "gm100", "side": "fr", "kind": "army", "label": "Groupe Mobile 100"},
               {"id": "evac", "side": "fr", "kind": "fleet", "label": "Passage to Freedom ships"}],
        features=features,
    )
