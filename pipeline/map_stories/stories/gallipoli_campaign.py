"""Gallipoli campaign, 1915-1916 — map story builder (schema 3, campaign).
Sources: the Wikipedia article "Gallipoli campaign" (lead, Background, Landings, Land campaign), read through `brief` and `research`.
Anchors: Cape Helles landing and Istanbul from their Wikidata P625; Bigali (Boghali), Scimitar Hill, Walker's Ridge, Shell Green, Hill 60, V Beach and the strait outline from OSM via `places`.
Reconstructed: ship and troop routes, beachhead outlines, unit positions inside them."""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

MUDROS = (25.28, 39.874)
HELLES = (26.175, 40.043)
SEDDULBAHIR = (26.189, 40.045)
KUM_KALE = (26.199, 40.008)
KRITHIA = (26.227, 40.095)
ACHI_BABA = (26.255, 40.098)  # OSM natural=peak
ANZAC = (26.277, 40.236)
CHUNUK = (26.309, 40.252)
LONE_PINE = (26.287, 40.230)
SUVLA = (26.234, 40.303)
SCIMITAR = (26.297, 40.296)  # OSM natural=peak "Scimitar Hill"
CANAKKALE = (26.403, 40.146)
KILITBAHIR = (26.378, 40.147)
BULAIR = (26.75, 40.51)
BIGALI = (26.360, 40.236)  # Boghali, the 19th Division's reserve post near Maidos (OSM)
ISTANBUL = (28.960, 41.010)
ENTRANCE = (26.10, 39.98)
FLEET_LINE = (26.32, 40.06)  # the battle line below the Narrows, inside the strait
MINES = (26.30, 40.035)
V_BEACH = (26.184, 40.044)
WALKERS = (26.286, 40.243)  # Walker's Ridge (OSM), north end of the April perimeter
SHELL_GREEN = (26.280, 40.226)  # Shell Green (OSM), south end
HILL60 = (26.293, 40.273)
IMBROS = (25.83, 40.166)

FLEET_APPROACH = [MUDROS, (25.75, 39.90), (26.0, 39.95), ENTRANCE]
FLEET_NARROWS = [ENTRANCE, (26.19, 40.025), (26.26, 40.04), FLEET_LINE]
HELLES_FRONT = offset(KRITHIA, east=-500, north=-2_500)
HELLES_APRIL = hull(HELLES, SEDDULBAHIR, offset(HELLES, east=1_200, north=1_500), km=0.6)
HELLES_HELD = hull(HELLES, SEDDULBAHIR, offset(KRITHIA, east=-2_000, north=-1_500), offset(KRITHIA, east=1_500, north=-2_500), km=0.5)
ANZAC_APRIL = hull(ANZAC, WALKERS, offset(ANZAC, east=1_000), SHELL_GREEN, km=0.25)
SUVLA_AUG = hull(SUVLA, offset(SUVLA, east=3_000, north=1_500), offset(SUVLA, east=2_500, north=-2_000), km=1.0)
ANZAC_SEA = [MUDROS, (25.85, 40.05), (26.1, 40.2), (26.24, 40.24)]
SUVLA_SEA = [IMBROS, (26.0, 40.25), (26.15, 40.3)]
HELLES_SEA = [MUDROS, (25.7, 39.9), (26.0, 39.97), (26.12, 40.03)]

BRIT = ("British Empire", "Q8680")
FRA = ("French Third Republic", "Q70802")
OTT = ("Ottoman Empire", "Q12560")
GER = ("German Reich", "Q1206012")
KEMAL = ("Mustafa Kemal Atatürk", "Q5152")


def build() -> dict:
    st = Story()

    st.step("bombardment", "The fleet opens on the Dardanelles", "19 Feb – early Mar 1915",
            """The campaign began as a naval scheme. On 19 February an Anglo-French squadron, including the dreadnought Queen Elizabeth, opened a long-range bombardment of the Ottoman coastal batteries guarding the strait. By 25 February the outer forts had been reduced and the entrance cleared of mines, and Royal Marines went ashore at Kum Kale and Seddulbahir to wreck guns. Mobile Ottoman batteries, sited on the instructions of the German general Liman von Sanders, evaded the bombardment and threatened the minesweepers. Churchill, who had proposed the attack, pressed Admiral Carden for more effort.""",
            date=when(1915, 2, end=(1915, 3)), camera={"center": [26.3, 40.1], "zoom": 8.2},
            entities=[ent(*BRIT, role="sent the fleet", show=True), ent(*FRA, role="sent a squadron", show=True),
                      ent(*OTT, role="defended the straits", show=True),
                      ent("Winston Churchill", "Q8016", role="First Lord of the Admiralty")])
    st.state("searoute", active=True, line=chain(FLEET_APPROACH))
    st.state("mudros", active=True)
    st.state("canakkale", active=True)
    st.put("fleet", start=list(MUDROS), at=list(ENTRANCE), move="sail", via=FLEET_APPROACH[1:-1])
    conj(st)
    st.put("ott5", at=list(BULAIR))
    st.put("ott19", at=list(BIGALI))

    st.step("narrows", "18 March: the Narrows", "18 March 1915",
            """On 18 March eighteen battleships attacked the narrowest point of the strait, barely a mile wide. By the Ottoman official account the defenders' fire had slackened by early afternoon, but then the ships began to strike mines. The French Bouvet capsized in two minutes; the British Irresistible and Ocean were lost and Inflexible badly damaged; Suffren and Gaulois were damaged in a new line of mines laid secretly ten days earlier by the Ottoman minelayer Nusret. Admiral de Robeck, who had taken over from the sick Carden, sounded the general recall. The navy did not try again, and planning for an army landing began.""",
            date=when(1915, 3, 18),
            camera={"center": [26.3, 40.08], "zoom": 9.2},
            entities=[ent("John de Robeck", "Q940830", role="allied naval commander"),
                      ent(*OTT, show=True), ent(*FRA, show=True)])
    st.state("searoute", line=chain(FLEET_APPROACH, FLEET_NARROWS))
    st.state("kilitbahir", active=True)
    st.put("fleet", at=list(FLEET_LINE), move="sail", via=FLEET_NARROWS[1:-1])
    conj(st)
    st.note(MINES, "Mines sink Bouvet, Irresistible, Ocean", "event")

    st.step("prelude", "Armies gather", "Mar – 24 Apr 1915",
            """General Sir Ian Hamilton took command of the 78,000 men of the Mediterranean Expeditionary Force, gathered in Egypt and then at Mudros on Lemnos: the 29th Division, the Anzac corps under Birdwood, the Royal Naval Division and a French expeditionary corps. The Ottoman Fifth Army under Liman von Sanders, many of its senior officers German, had five divisions with a sixth on the way. It guarded both shores of the strait: a third at Besika Bay on the Asian side, two divisions at Bulair at the peninsula's neck, and the bulk inland in reserve, with few troops on the beaches. A five-week delay let the defenders build roads, wire the beaches and dig trenches.""",
            date=when(1915, 3, 18, end=(1915, 4, 24)),
            camera={"center": [26.0, 40.1], "zoom": 7.8},
            entities=[ent("Ian Hamilton", "Q699617", role="allied commander"),
                      ent("Otto Liman von Sanders", "Q57470", role="Ottoman Fifth Army commander"),
                      ent(*GER, role="sent officers and advice"),
                      ent(*BRIT, show=True), ent(*OTT, show=True)])
    st.put("fleet", at=list(MUDROS), start=list(FLEET_LINE), move="sail", via=[(26.26, 40.04), (26.19, 40.025), (26.0, 39.95), (25.75, 39.90)])
    st.put("hellesarmy", at=list(offset(MUDROS, east=2_000)))
    st.put("anzac", at=list(offset(MUDROS, east=-2_000, north=2_000)))
    conj(st)

    st.step("helles", "25 April: Helles landings", "25 April 1915",
            """At dawn the 29th Division landed on five beaches around the tip of the peninsula. At V Beach, beneath the old fort of Seddulbahir, troops came ashore from the grounded collier River Clyde and from open boats into heavy fire, and of the first 200 men to leave the ship only 21 reached the beach. At W Beach, afterwards called Lancashire Landing, the Lancashire Fusiliers took 600 casualties among 1,000 men but overwhelmed the defenders. At Y Beach troops landed unopposed but, lacking orders to press on, fell back to the beach. A foothold was won at heavy cost, and Krithia remained out of reach.""",
            date=when(1915, 4, 25), camera={"center": [26.2, 40.07], "zoom": 10.5},
            entities=[ent("Landing at Cape Helles", "Q1754797", role="the southern landing"),
                      ent(*BRIT, show=True), ent(*OTT, show=True)])
    st.state("hellesbeach", active=True, state="contested", area=HELLES_APRIL)
    st.state("searoute", active=False)
    st.state("hellessite", active=True)
    st.state("krithia", active=True)
    st.put("hellesarmy", at=list(offset(HELLES, east=1_000, north=1_000)), start=list(offset(MUDROS, east=2_000)), move="landing", via=HELLES_SEA[1:])
    conj(st)
    st.note(offset(V_BEACH, north=-1_500), "SS River Clyde grounded at V Beach", "event")

    st.step("anzac", "25 April: Anzac Cove", "25 April 1915",
            """Early on 25 April the Anzac covering force landed about two kilometres north of the intended beach, below steep ravines and scrub. Parties pushing inland lost touch and few reached their goals. Mustafa Kemal, commanding the Ottoman 19th Division, organised a counter-attack on the heights of Chunuk Bair and Sari Bair: the Australian right was driven in at 400 Plateau and the left pushed back from Baby 700 and the Nek. By evening the divisional generals advised re-embarking; the navy said it could not be done, and Hamilton ordered the troops to dig in. Anzac casualties on the first day were about 2,000, and the lodgement was less than two kilometres long.""",
            date=when(1915, 4, 25), camera={"center": [26.28, 40.24], "zoom": 11.8},
            entities=[ent(*KEMAL, role="commanded the Ottoman 19th Division"),
                      ent("William Birdwood", "Q336442", role="Anzac corps commander"),
                      ent(*BRIT, show=True), ent(*OTT, show=True)])
    st.state("anzacperimeter", active=True, state="contested", area=ANZAC_APRIL)
    st.state("anzaccove", active=True)
    st.state("chunuk", active=True)
    st.put("anzac", at=list(offset(ANZAC, east=500, north=500)), start=list(offset(MUDROS, east=-2_000, north=2_000)), move="landing", via=ANZAC_SEA[1:])
    st.put("ott19", at=list(offset(CHUNUK, east=-500, north=-300)), start=list(BIGALI), move="march")
    conj(st)

    st.step("krithia", "Krithia and the stalemate", "May – July 1915",
            """In the Second Battle of Krithia on 6 May the allies, reinforced by an Australian and a New Zealand brigade shifted from Anzac, tried to take the village and the hill of Achi Baba. About 20,000 men attacked and were stopped by machine guns the aerial scouts had not located; the Australian 2nd Brigade gained 600 metres at a cost of 1,000 casualties. Ammunition ran short. Both sides then dug in, with trenches only metres apart in places. At Anzac, General Bridges was fatally wounded by a sniper and died on 18 May. Summer heat, flies and dysentery began to wear down the armies.""",
            date=when(1915, 5, end=(1915, 7)), camera={"center": [26.22, 40.14], "zoom": 9.8},
            entities=[ent(*FRA, show=True), ent(*BRIT, show=True), ent(*OTT, show=True)])
    st.state("hellesbeach", state="held", area=HELLES_HELD)
    st.put("hellesarmy", at=list(HELLES_FRONT), move="advance")
    st.put("ott5", at=list(ACHI_BABA))
    conj(st)

    st.step("suvla", "6 August: the Suvla landing", "6–7 August 1915",
            """To break the deadlock Hamilton planned a thrust at the Sari Bair range from Anzac, with two new divisions of IX Corps landing at Suvla Bay, eight kilometres to the north. The Suvla landing on the night of 6 August met light opposition, but General Stopford limited his objectives and the beach was barely exceeded. The Ottomans occupied the Anafarta Hills and the Suvla front sank into static trench warfare. Diversions at Helles, in the Battle of Krithia Vineyard, became another costly stalemate.""",
            date=when(1915, 8, 6, end=(1915, 8, 7)), camera={"center": [26.25, 40.27], "zoom": 10.4},
            entities=[ent(*BRIT, show=True), ent(*OTT, show=True)])
    st.state("suvlabeach", active=True, state="contested", area=SUVLA_AUG)
    st.state("suvlabay", active=True)
    st.put("suvla", at=list(offset(SUVLA, east=1_500)), start=list(IMBROS), move="landing", via=SUVLA_SEA[1:])
    conj(st)

    st.step("saribair", "Lone Pine, the Nek and Chunuk Bair", "6–10 August 1915",
            """At Anzac the offensive opened with the diversion at Lone Pine, where the Australian 1st Brigade took the main Ottoman trench line. The attack on Sari Bair itself fared worse. The New Zealanders were within 500 metres of Chunuk Bair at dawn on 7 August and took the summit next day. At the Nek the artillery barrage lifted seven minutes early and the Light Horse attack was a costly failure. The attack on Hill 971 never took place after its brigades lost direction in the night. On 10 August Mustafa Kemal led a counter-attack that swept from the heights the two British battalions that had relieved the New Zealanders; of 760 men in the Wellington Battalion who reached the summit, 711 became casualties.""",
            date=when(1915, 8, 6, end=(1915, 8, 10)), camera={"center": [26.3, 40.25], "zoom": 11.4},
            entities=[ent(*KEMAL, role="led the counter-attack of 10 August"), ent(*BRIT, show=True), ent(*OTT, show=True)])
    st.state("anzacperimeter", state="contested", area=hull(ANZAC, offset(CHUNUK, east=-200), offset(LONE_PINE, east=300, north=-1_000), offset(ANZAC, east=-800, north=2_500), km=0.5))
    st.state("lonepine", active=True)
    st.put("anzac", at=list(offset(CHUNUK, east=-600, north=-800)), move="advance")
    st.put("ott19", at=list(offset(CHUNUK, east=800, north=700)), move="advance")
    conj(st)

    st.step("scimitar", "Scimitar Hill and the end of the offensive", "12–23 August 1915",
            """Reinforcements reached Suvla and Anzac: the Welsh and East Anglian divisions and dismounted yeomanry at Suvla, and the first brigade of the new Australian 2nd Division at Anzac. The 54th Division attacked towards Kavak Tepe and Tekke Tepe on 12 August and failed. The last effort came on 21 August, at Scimitar Hill and Hill 60, aiming to join the Anzac and Suvla fronts. It also failed. In London the Dardanelles Committee chose to back the French autumn offensive on the Western Front, leaving only about 25,000 reinforcements for the Dardanelles. On 23 August Hamilton went on the defensive.""",
            date=when(1915, 8, 12, end=(1915, 8, 23)), camera={"center": [26.26, 40.28], "zoom": 10.8},
            entities=[ent(*BRIT, show=True), ent(*OTT, show=True)])
    st.state("scimitarhill", active=True)
    st.put("suvla", at=list(offset(SCIMITAR, east=-1_500)), move="attack")
    conj(st)

    st.step("bulgaria", "Bulgaria joins, Hamilton goes", "Oct – Nov 1915",
            """Bulgaria's move to join the Central Powers changed the campaign. In early October the British and French opened a new front at Salonika with two divisions taken from Gallipoli, one of them French, and a land route through Bulgaria let Germany rearm the Ottomans with heavy guns and modern aircraft. When evacuation was raised on 11 October, Hamilton resisted it, fearing for British prestige, and was sacked soon afterwards. His replacement, General Sir Charles Monro, recommended leaving. Kitchener visited the eastern Mediterranean in early November, consulted the corps commanders and agreed; the cabinet confirmed the decision in early December.""",
            date=when(1915, 10, end=(1915, 11)), camera={"center": [26.5, 40.3], "zoom": 8.4},
            entities=[ent("Horatio Kitchener, 1st Earl Kitchener", "Q216129", role="Secretary of State for War"),
                      ent(*GER, role="rearmed the Ottomans via Bulgaria"), ent(*BRIT, show=True), ent(*OTT, show=True)])

    st.step("winter", "Rain, blizzard, decision", "26 Nov – Dec 1915",
            """A downpour that began on 26 November lasted three days at Suvla. It flooded trenches, drowned men and washed unburied bodies into the lines, and a blizzard in early December froze many more. The storm showed how weak the allied position was. Austro-Hungarian howitzer units reached the Ottoman lines in late November, adding to German-supplied heavy artillery that could crush the cramped Anzac trenches.""",
            date=when(1915, 11, 26, end=(1915, 12)), camera={"center": [26.27, 40.26], "zoom": 10.2},
            entities=[ent(*BRIT, show=True), ent(*OTT, show=True)])

    st.step("evacanzac", "Anzac and Suvla evacuated", "7–20 December 1915",
            """Troop numbers were quietly reduced from 7 December, and ruses covered the departure. William Scurry rigged a rifle to fire by water dripping into a pan, and at Anzac the men kept silent for an hour or more until curious Ottoman troops came to inspect the trenches and were fired on, which discouraged later inspections. A mine at the Nek killed 70 Ottoman soldiers. The Anzac and Suvla garrisons embarked, the last leaving before dawn on 20 December. The Australians had no casualties on the final night, though large quantities of supplies and stores fell to the Ottomans.""",
            date=when(1915, 12, 7, end=(1915, 12, 20)), camera={"center": [26.2, 40.2], "zoom": 9.8},
            entities=[ent(*BRIT, show=True), ent(*OTT, show=True)])
    st.state("anzacperimeter", state="abandoned")
    st.state("suvlabeach", state="abandoned")
    st.put("anzac", at=list(MUDROS), start=list(ANZAC), move="sail", via=[(26.1, 40.2), (25.8, 40.05)])
    st.put("suvla", at=list(offset(MUDROS, east=1_500, north=1_500)), start=list(SUVLA), move="sail", via=[(26.0, 40.25), (25.7, 40.1)])
    conj(st)

    st.step("evachelles", "Helles evacuated", "28 Dec 1915 – 9 Jan 1916",
            """Helles was held a little longer; the decision to leave it was made on 28 December. This time the Ottomans were watching for signs of withdrawal, and Sanders used the interval to bring up reinforcements, but his attack at Gully Spur on 7 January was a costly failure. On the night of 7/8 January, under a naval bombardment, British troops fell back about eight kilometres to the beaches and boarded boats from makeshift piers. The last left Lancashire Landing around 4 a.m. on 8 January; the Newfoundland Regiment, part of the rearguard, is recorded as withdrawing on 9 January. Despite predictions of up to 30,000 casualties, 35,268 troops were taken off. Shortly after dawn the Ottomans retook Helles.""",
            date=when(1915, 12, 28, end=(1916, 1, 9)), camera={"center": [26.15, 40.05], "zoom": 10.8},
            entities=[ent(*BRIT, show=True), ent(*OTT, show=True)])
    st.state("hellesbeach", state="abandoned")
    st.put("hellesarmy", at=list(offset(MUDROS, east=-1_500)), start=list(HELLES_FRONT), move="sail", via=[(26.12, 40.02), (25.8, 39.93)])
    st.put("ott5", at=list(offset(HELLES, east=2_000, north=2_000)), move="advance")
    conj(st)

    features = [
        city("mudros", MUDROS, "Mudros", name="Moudros", kind="port"),
        city("canakkale", CANAKKALE, "Canakkale", name="Canakkale", kind="port"),
        city("kilitbahir", KILITBAHIR, "Kilitbahir", name="Kilitbahir", kind="town"),
        city("krithia", KRITHIA, "Krithia", name="Krithia", kind="village"),
        city("suvlabay", SUVLA, "Suvla Bay", name="Suvla Bay", kind="port"),
        city("anzaccove", ANZAC, "Anzac Cove", name="Anzac Cove", kind="port"),
        site("hellessite", SEDDULBAHIR, "Landing at Cape Helles, 25 April 1915", "Landing at Cape Helles", "Q1754797"),
        site("chunuk", CHUNUK, "Chunuk Bair", "Chunuk Bair", None),
        site("lonepine", LONE_PINE, "Lone Pine", "Lone Pine", None),
        site("scimitarhill", SCIMITAR, "Scimitar Hill", "Scimitar Hill", None),
        march("searoute", "Allied fleet to the Dardanelles", sea_chain(FLEET_APPROACH), route_kind="voyage"),
        region("hellesbeach", "front", "Helles beachhead", HELLES_APRIL, side="a"),
        region("anzacperimeter", "front", "Anzac perimeter", ANZAC_APRIL, side="a"),
        region("suvlabeach", "front", "Suvla beachhead", SUVLA_AUG, side="a"),
    ]
    return st.doc(
        schema=3, slug="gallipoli-campaign", kind="campaign",
        entity={"name": "Gallipoli campaign", "wikidata": "Q164983"},
        title="The Gallipoli campaign, 1915-1916", date_label="1915–1916", year=1915,
        period={"start": {"year": 1915, "month": 2}, "end": {"year": 1916, "month": 1}},
        camera={"center": [26.3, 40.15], "zoom": 8.6},
        intro="In February 1915 Britain and France tried to knock the Ottoman Empire out of the First World War by forcing the Dardanelles with warships and opening the road to Constantinople. When the navy lost ships to mines on 18 March, an army was sent to seize the Gallipoli peninsula instead. Landings on 25 April at Cape Helles and Anzac Cove gained only narrow footholds beneath hills held by an alert defence. A second great effort in August, with a new landing at Suvla Bay, also stalled. After months of heat and disease, and then the first winter storms, the evacuation of Anzac and Suvla in December and of Helles in early January 1916 ended the campaign.",
        outcome="Ottoman victory: the fleet never forced the straits, and the allied force withdrew in January 1916. Each side suffered approximately 250,000 casualties; the British official history lists 205,000 British, 47,000 French and 251,000 Ottoman, sick included, and other estimates differ.",
        uncertainty="All ship routes, the beachhead and perimeter outlines, and the positions of units inside them are reconstructions from the narrative, not surveyed lines; Ottoman unit markers are schematic. Strengths and casualties differ between sources: the British official history lists 205,000 British, 47,000 French and 251,000 Ottoman casualties, sick included, against Liman von Sanders' 218,000 Ottoman casualties and some Turkish figures of 350,000. The campaign is dated from the first naval attack on 19 February 1915, not from the landings of 25 April. The last British troops left Helles around 04:00 on 8 January 1916, but the Newfoundland Regiment, part of the rearguard, withdrew on 9 January.",
        legend=[{"swatch": "#1d4ed8", "label": "Allied beachheads and routes (reconstructed)", "style": "fill"},
                {"swatch": "#b91c1c", "label": "Ottoman forces", "style": "dot"}],
        sources=[{"title": "Gallipoli campaign — Wikipedia", "url": "https://en.wikipedia.org/wiki/Gallipoli_campaign", "kind": "web"}],
        sides=[{"id": "a", "name": "Allied powers", "color": "#1d4ed8", "polity": {"name": BRIT[0], "wikidata": BRIT[1]}},
               {"id": "o", "name": "Ottoman Empire", "color": "#b91c1c", "polity": {"name": OTT[0], "wikidata": OTT[1]}}],
        units=[{"id": "fleet", "side": "a", "kind": "fleet", "label": "Anglo-French fleet"},
               {"id": "hellesarmy", "side": "a", "kind": "army", "label": "29th Division, Helles"},
               {"id": "anzac", "side": "a", "kind": "army", "label": "Anzac corps"},
               {"id": "suvla", "side": "a", "kind": "army", "label": "IX Corps, Suvla"},
               {"id": "ott5", "side": "o", "kind": "army", "label": "Fifth Army (Sanders)"},
               {"id": "ott19", "side": "o", "kind": "army", "label": "19th Division (Kemal)"}],
        features=features,
    )
