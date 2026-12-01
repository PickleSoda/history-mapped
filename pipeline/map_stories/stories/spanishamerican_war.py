"""The Spanish-American War, 1898 — map story builder (schema 3, war).
Sources: Wikipedia "Spanish-American War" (Q12583), read through `brief` and `research`.
Anchors: city points from `places` (OSM) and the brief; Manila Bay and San Juan Hill from their P625.
Reconstructed: every sea route and troop path, the Santiago harbour-mouth battle point, the area held by
the Philippine revolutionaries in June, the Aibonito approach, and the Santiago siege lines.

SUPPORT:
maine: Spanish-American War > USS Maine dispatch to Havana and loss; Historical background
dewey-sails: Spanish-American War > Pacific theater > Philippines
manila-bay: Spanish-American War > Pacific theater > Philippines
cienfuegos-san-juan: Spanish-American War > Caribbean theater > Action at Cienfuegos; Puerto Rico
santiago-bottled: Spanish-American War > Caribbean theater > Naval operations
aguinaldo: Spanish-American War > Pacific theater > Philippines
guam: Spanish-American War > Pacific theater > Guam
cuba-landings: Spanish-American War > Caribbean theater > Land campaign; Naval operations
camara-sails: Spanish-American War > Cámara's squadron
san-juan-hill: Spanish-American War > Caribbean theater > Land campaign
santiago-fleet: Spanish-American War > Caribbean theater > Naval operations
camara-recalled: Spanish-American War > Cámara's squadron
manila-reinforced: Spanish-American War > Pacific theater > Philippines; Cámara's squadron
puerto-rico: Spanish-American War > Caribbean theater > Puerto Rico
cuba-withdrawal: Spanish-American War > Caribbean theater > U.S. withdrawal; Medical disaster
armistice-manila: Spanish-American War > Making peace; Pacific theater > Philippines
treaty: Spanish-American War > Making peace
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
HAVANA = (-82.359, 23.135)          # places (OSM city)
CIENFUEGOS = (-80.453, 22.146)
SANTIAGO = (-75.829, 20.021)
DAIQUIRI = (-75.627, 19.947)
SIBONEY = (-75.706, 19.961)
GUANTANAMO = (-75.159, 19.919)
SAN_JUAN_HILL = (-75.796, 20.021)   # P625 of the battle
SANTIAGO_MOUTH = (-75.87, 19.95)    # harbour entrance, conjectural
SAN_JUAN = (-66.12, 18.46)
GUANICA = (-66.916, 17.98)
AIBONITO = (-66.26, 18.14)          # near Asomante; conjectural
KEY_WEST = (-81.802, 24.555)
MANILA = (120.98, 14.59)
MANILA_BAY = (120.93, 14.49)        # P625 of the battle
CAVITE = (120.909, 14.482)
HONG_KONG = (114.17, 22.29)
MIRS_BAY = (114.40, 22.49)
GUAM_APRA = (144.651, 13.426)
SAN_FRANCISCO = (-122.408, 37.788)
CADIZ = (-6.293, 36.53)
PORT_SAID = (32.306, 31.263)
SUEZ = (32.537, 29.974)
CARTAGENA = (-0.988, 37.616)
MAHON = (4.27, 39.88)
CAPE_VERDE = (-24.99, 16.88)

# ── routes (sea routes are reconstructed waypoints) ──
DEWEY = [HONG_KONG, MIRS_BAY, (116.0, 20.0), (119.4, 17.0), (119.6, 15.2), (120.0, 14.6), (120.35, 14.28), (120.75, 14.4), CAVITE]
ATL1 = [KEY_WEST, (-79.0, 24.0), (-77.0, 22.8), (-74.5, 21.9), (-72.0, 20.8), (-69.5, 20.5), (-67.0, 19.5), SAN_JUAN]
ATL2 = [SAN_JUAN, (-67.5, 19.4), (-70.0, 20.6), (-72.5, 20.7), (-73.7, 20.4), (-73.85, 19.7), (-74.5, 19.5), (-75.1, 19.55), (-75.6, 19.75), SANTIAGO_MOUTH]
CERVERA = [CAPE_VERDE, (-40.0, 15.0), (-61.5, 15.05), (-68.0, 14.0), (-73.0, 17.3), (-75.0, 17.8), (-75.6, 19.2), (-75.6, 19.6), SANTIAGO_MOUTH]
CONVOY1 = [SAN_FRANCISCO, (-140.0, 26.0), (-158.0, 24.0), (-170.0, 21.0), (-179.0, 18.5)]
CONVOY1B = [(-179.0, 18.5), (179.0, 17.0), (165.0, 15.0), (150.0, 14.0), GUAM_APRA]
CONVOY2 = [GUAM_APRA, (142.0, 17.0), (130.0, 19.5), (123.0, 20.2), (120.6, 19.6), (119.6, 18.6), (119.5, 16.0), (120.0, 14.6), (120.35, 14.28), (120.75, 14.4), MANILA_BAY]
CAMARA1 = [CADIZ, (-6.4, 36.45), (-6.15, 36.1), (-5.6, 35.95), (-5.0, 35.95), (-3.5, 36.2), (3.0, 37.7), (10.0, 38.2), (11.3, 37.6), (13.5, 36.8), (16.0, 35.3), (24.0, 34.0), (30.0, 32.6), PORT_SAID]
CAMARA2 = [PORT_SAID, (32.34, 30.8), (32.4, 30.3), SUEZ, (32.6, 29.6), (32.85, 29.0), (33.0, 28.6)]
CAMARA3 = [(33.0, 28.6), (32.85, 29.0), (32.6, 29.6), SUEZ, (32.4, 30.3), (32.34, 30.8), PORT_SAID,
           (30.0, 32.6), (24.0, 34.0), (16.0, 35.3), (13.5, 36.8), (11.3, 37.6), (10.0, 38.2), (3.0, 38.0), (4.36, 39.83), MAHON]
CAMARA4 = [MAHON, (4.36, 39.83), (2.0, 38.6), (-0.65, 37.55), (-0.98, 37.56), CARTAGENA, (-1.2, 36.6), (-4.0, 36.1), (-5.5, 36.0),
           (-5.6, 35.95), (-6.15, 36.1), (-6.4, 36.45), CADIZ]
MILES = [GUANICA, (-66.7, 18.05), (-66.36, 18.08), AIBONITO]

US = ("United States", "Q30")
ES = ("Spain under the Restoration", "Q1044536")
CUBA_CG = ("Captaincy General of Cuba", "Q2039931")
PH_REV = ("Revolutionary Government of the Philippines", "Q53553879")


def build() -> dict:
    st = Story()

    # 1 ──
    st.step("maine", "The Maine blows up at Havana", "February 1898", """Spanish rule in Cuba had been under attack since the revolt of 1895. In January the United States sent the armoured cruiser Maine to Havana, to protect American citizens and press for reform, and shifted part of its North Atlantic Squadron to Key West. At 9:40 in the evening of 15 February the ship blew up and sank in the harbour; of a crew of 355, 260 died at once and six more soon after. The American inquiry blamed an outside explosion, the Spanish one an internal blast, and later investigators have split. Public feeling made war very hard to avoid.""",
            date=when(1898, 2), camera={"center": [-80.5, 23.3], "zoom": 6.0},
            entities=[ent(*US, role="sent the Maine", show=True), ent(*CUBA_CG, role="Spanish colony", show=True),
                      ent("William McKinley", "Q35041", role="President"), ent("Valeriano Weyler", "Q732892", role="Governor-General of Cuba, 1896-97")])
    st.state("havana", active=True)
    st.state("maine-wreck", active=True, state="destroyed")
    st.put("us-atl", at=list(KEY_WEST))
    st.note(HAVANA, "Maine sinks, 15 Feb", "death")

    # 2 ──
    st.step("dewey-sails", "Dewey leaves Hong Kong", "27-30 April 1898", """War between the two states dated from late April. Assistant Navy Secretary Theodore Roosevelt had ordered Commodore George Dewey's Asiatic Squadron to keep full of coal and, if war came, to stop the Spanish squadron leaving the Asiatic coast and then act against the Philippines. The squadron left on 27 April and reached Manila Bay on the evening of 30 April. A revolution against Spain had been under truce there since the 1897 Pact of Biak-na-Bato, and its leaders were abroad. On 23 April Governor-General Basilio Augustin had called on Filipinos to stand with Spain.""",
            date=when(1898, 4, end=(1898, 4)), camera={"center": [117.5, 18.5], "zoom": 5.0},
            entities=[ent(*US, role="belligerent", show=True), ent(*ES, role="belligerent", show=True),
                      ent("George Dewey", "Q467093", role="commodore of the Asiatic Squadron"),
                      ent("Theodore Roosevelt", "Q33866", role="Assistant Secretary of the Navy"),
                      ent("Basilio Augustín", "Q3547520", role="Governor-General of the Philippines")])
    st.state("hongkong", active=True)
    st.state("manila", active=True)
    st.state("r-dewey", active=True, line=sea_chain(DEWEY[:4]))
    st.put("us-asia", start=list(HONG_KONG), at=list(DEWEY[3]), move="sail", via=DEWEY[1:3])
    conj(st)

    # 3 ──
    st.step("manila-bay", "Manila Bay, 1 May", "1 May 1898", """Aboard the Olympia, Dewey defeated Admiral Patricio Montojo's Spanish squadron in a matter of hours, with only nine Americans wounded, and took control of Manila's harbour. His force had no base of its own in the Far East and was short of coal and ammunition. Afterwards warships of other powers crowded the bay; a German squadron of eight ships behaved provocatively until the Americans threatened conflict and the Germans backed down. Dewey held the bay, but he had no troops to take Manila itself.""",
            date=when(1898, 5), camera={"center": [120.6, 14.5], "zoom": 8.0},
            entities=[ent("Battle of Manila Bay", "Q528550", role="decisive naval battle"),
                      ent("Patricio Montojo", "Q1506714", role="commanded the Spanish squadron"),
                      ent("George Dewey", "Q467093", role="commodore"), ent(*US, show=True), ent(*ES, show=True)])
    st.state("r-dewey", line=sea_chain(DEWEY))
    st.state("manila-bay-site", active=True)
    st.state("cavite", active=True)
    st.put("us-asia", at=[120.88, 14.47], move="sail", via=DEWEY[4:-1])
    conj(st)
    st.put("es-asia", at=[120.92, 14.5], state="sunk")

    # 4 ──
    st.step("cienfuegos-san-juan", "Blows at Cienfuegos and San Juan", "11-12 May 1898", """The first fighting between the two sides in the Caribbean came on 11 May in the harbour of Cienfuegos, the southern end of the undersea cables that linked Cuba to Spain; American boats cut two of the three cables there. The next day Rear Admiral William Sampson led a squadron of twelve ships to bombard San Juan, the capital of Puerto Rico. The damage to the city was small, but the Americans set up a blockade of San Juan Bay. On 22 June the cruiser Isabel II and the destroyer Terror came out to counterattack and failed to break it, Terror being damaged.""",
            date=when(1898, 5), camera={"center": [-73.5, 21.0], "zoom": 5.0},
            entities=[ent("William T. Sampson", "Q2004801", role="rear admiral commanding the North Atlantic Squadron"),
                      ent("United States Navy", "Q11220", role="blockading force"), ent(*US, show=True), ent(*CUBA_CG, show=True)])
    st.state("cienfuegos", active=True)
    st.state("sanjuan", active=True)
    st.state("r-atlantic", active=True, line=sea_chain(ATL1))
    st.put("us-atl", start=list(KEY_WEST), at=list(SAN_JUAN), move="sail", via=ATL1[1:-1])
    conj(st)

    # 5 ──
    st.step("santiago-bottled", "Cervera shut in at Santiago", "May-June 1898", """Spain's Admiral Pascual Cervera had sailed from the Cape Verde Islands with four armoured cruisers and three destroyers for the West Indies, after a council of admirals on 23 April. In May his fleet was found sheltering in Santiago harbour, and the American navy settled into a two-month standoff off the port. Lieutenant Richmond Hobson was sent by Sampson to sink the collier Merrimac in the harbour and so cork the fleet in. The attempt failed and he and his crew were captured, but he came home a hero. In June the navy took Guantanamo Bay as a sheltered base for the summer hurricane season.""",
            date=when(1898, 5, end=(1898, 6)), camera={"center": [-72.0, 19.0], "zoom": 5.0},
            entities=[ent("Pascual Cervera", "Q927043", role="Spanish admiral"), ent("William T. Sampson", "Q2004801", role="American admiral"),
                      ent(*US, show=True), ent(*ES, show=True)])
    st.state("santiago", active=True)
    st.state("r-cervera", active=True, line=sea_chain(CERVERA))
    st.state("r-atlantic", line=sea_chain(ATL1, ATL2))
    st.put("es-cervera", start=list(CAPE_VERDE), at=list(SANTIAGO_MOUTH), move="sail", via=CERVERA[1:-1])
    conj(st)
    st.put("us-atl", at=[-75.6, 19.75], move="sail", via=ATL2[1:-1])
    st.note((-74.0, 19.6), "Blockade from late May", "event")

    # 6 ──
    st.step("aguinaldo", "Aguinaldo rises again", "May-June 1898", """Dewey brought Emilio Aguinaldo from exile in Hong Kong to rally Filipinos against Spain. By 9 June his forces held the provinces of Bulacan, Cavite, Laguna, Batangas, Bataan, Zambales, Pampanga, Pangasinan and Mindoro and had besieged Manila. On 12 June Aguinaldo proclaimed the independence of the Philippines. Meanwhile the United States prepared an army to send out, and the revolutionaries would later resent being kept out of the capital. Their government is dated from 23 June.""",
            date=when(1898, 6), camera={"center": [120.7, 14.9], "zoom": 7.0},
            entities=[ent("Emilio Aguinaldo", "Q188939", role="revolutionary leader"), ent(*PH_REV, role="proclaimed 1898", show=True),
                      ent("Philippine Revolutionary Army", "Q3545231", role="besieging Manila"), ent(*ES, show=True)])
    st.state("rev-held", active=True, area=hull((120.5, 15.9), (121.2, 15.4), (121.2, 13.9), (120.9, 14.1), (120.3, 14.9), km=15))
    st.state("manila", state="contested")
    st.put("ph-army", at=[120.95, 14.45])

    # 7 ──
    st.step("guam", "Guam falls without a fight", "20-21 June 1898", """The protected cruiser Charleston, under Captain Henry Glass, and three transports carrying troops to the Philippines entered Apra Harbor on 20 June. Glass had opened sealed orders to take Guam on the way. He fired a few rounds at the empty Fort Santa Cruz; two local officials came out to apologise for having no powder to return what they took for a salute. Next day the governor and his small garrison surrendered, and the Spaniards were carried off as prisoners to the Philippines. No American force stayed on the island.""",
            date=when(1898, 6), camera={"center": [-178.0, 25.0], "zoom": 2.6},
            entities=[ent("Guam", "Q16635", role="taken en route"), ent(*US, show=True), ent(*ES, show=True)])
    st.state("guam", active=True, state="captured", by="us")
    st.state("r-convoy", active=True, line=sea_chain(CONVOY1, CONVOY1B))
    st.put("us-convoy", start=list(SAN_FRANCISCO), at=list(GUAM_APRA), move="sail", via=CONVOY1[1:] + CONVOY1B[1:-1])
    conj(st)

    # 8 ──
    st.step("cuba-landings", "Landings near Santiago", "10-24 June 1898", """The First Marine Battalion landed at Guantanamo Bay on 10 June. On 22-24 June General William Shafter's Fifth Army Corps landed at Daiquiri and Siboney, east of Santiago, to make a base. On 24 June an advance guard under former Confederate general Joseph Wheeler, including the Rough Riders, caught up with the Spanish rearguard, about 2,000 men under General Antero Rubin, who ambushed them at Las Guasimas. The fight was indecisive and the Spaniards fell back as planned toward Santiago. Cuban forces under Calixto Garcia helped the Americans.""",
            date=when(1898, 6, end=(1898, 6)), camera={"center": [-75.5, 20.0], "zoom": 9.0},
            entities=[ent("William Shafter", "Q582285", role="commanded the Fifth Corps"), ent("Joseph Wheeler", "Q1708240", role="led the advance guard"),
                      ent("Rough Riders", "Q2093017", role="volunteer cavalry"), ent("Calixto García", "Q935398", role="Cuban general"),
                      ent("Ejército Libertador Cubano", "Q3049553", role="allied with the Americans"), ent(*US, show=True), ent(*CUBA_CG, show=True)])
    st.state("guantanamo", active=True, state="captured", by="us")
    st.state("daiquiri", active=True)
    st.state("siboney", active=True)
    st.state("las-guasimas", active=True)
    st.put("us-marines", at=list(GUANTANAMO))
    st.put("us-army", at=list(DAIQUIRI))
    st.put("us-army", at=list(SIBONEY), move="advance")
    st.put("cu-army", at=[-75.95, 20.04])

    # 13 ──
    st.step("manila-reinforced", "American troops reach Manila", "30 June-5 August 1898", """Troops began leaving San Francisco on 25 May and reached Manila on 30 June; they were formed into the Eighth Army Corps on 21 June while still at sea. About 11,000 American ground troops were sent to the Philippines in all. Spanish defenders in Manila were now penned in between the American fleet and Aguinaldo's army outside the city. On 5 August, on Madrid's orders, Governor-General Augustin handed the command to his deputy, Fermin Jaudenes.""",
            date=when(1898, 6, end=(1898, 8)), camera={"center": [120.7, 14.6], "zoom": 8.0},
            entities=[ent("Wesley Merritt", "Q889233", role="American commander"), ent("Fermín Jáudenes", "Q5444427", role="deputy governor-general"),
                      ent("Emilio Aguinaldo", "Q188939", role="besieging from the countryside"), ent(*US, show=True), ent(*PH_REV, show=True)])
    st.state("r-convoy", line=sea_chain(CONVOY1, CONVOY1B, CONVOY2))
    st.put("us-convoy", start=list(GUAM_APRA), at=list(MANILA_BAY), move="sail", via=CONVOY2[1:-1])
    conj(st)
    st.state("manila", state="contested")

    # 9 ──
    st.step("camara-sails", "Camara's squadron heads east", "16 June-6 July 1898", """Shortly after the war began, Spain gathered a second squadron at Cadiz under Rear Admiral Manuel de la Camara, with the battleship Pelayo and the new armoured cruiser Emperador Carlos V, to guard the Spanish coast; it lay idle there while Montojo's squadron was destroyed and Cervera's bottled up at Santiago. On 15 June it was ordered to the Philippines to destroy Dewey, escorting two transports with 4,000 troops. It sailed on 16 June and reached Port Said on 26 June. American agents had bought the coal at Suez and Britain refused coaling in Egyptian waters. The ships passed through the Suez Canal on 5-6 July. Rumours of the plan, reported from mid-May, had already led Washington to arrange to send more troops and two monitors to Dewey.""",
            date=when(1898, 6, end=(1898, 7)), camera={"center": [16.0, 34.0], "zoom": 3.8},
            entities=[ent("Manuel de la Cámara", "Q16825346", role="rear admiral of the 2nd Squadron"), ent(*ES, show=True)])
    st.state("cadiz", active=True)
    st.state("portsaid", active=True)
    st.state("r-camara", active=True, line=sea_chain(CAMARA1, CAMARA2))
    st.put("es-camara", start=list(CADIZ), at=list(CAMARA2[-1]), move="sail", via=CAMARA1[1:] + CAMARA2[1:-1])
    conj(st)

    # 10 ──
    st.step("san-juan-hill", "El Caney and San Juan Hill", "1 July 1898", """On 1 July about 15,000 American regulars and volunteers, among them the four Black regular regiments and Roosevelt's Rough Riders, with rebel Cuban forces, attacked some 1,270 entrenched Spaniards at El Caney and San Juan Hill outside Santiago. The frontal assaults cost more than 200 American dead and close to 1,200 wounded, and Gatling gun fire was critical to success. Admiral Cervera decided two days later to break out of Santiago. After the battles the American advance halted, the Spaniards held Fort Canosa and the Americans and Cubans began a siege of the city. The Escario column from Manzanillo fought its way through Cuban resistance but arrived too late.""",
            date=when(1898, 7), camera={"center": [-75.75, 20.0], "zoom": 10.5},
            entities=[ent("Battle of San Juan Hill", "Q1215310", role="the main assault"), ent("Rough Riders", "Q2093017", role="took part"),
                      ent("William Shafter", "Q582285", role="commander"), ent(*US, show=True), ent(*CUBA_CG, show=True)])
    st.state("san-juan-hill", active=True, state="contested")
    st.state("el-caney", active=True)
    st.state("siege-line", active=True)
    st.put("us-army", at=[-75.78, 20.02], move="attack")
    st.put("cu-army", at=[-75.88, 20.03], move="advance")
    st.put("es-santiago", at=[-75.81, 20.03])

    # 11 ──
    st.step("santiago-fleet", "Cervera's squadron destroyed", "3 July 1898", """The battle off Santiago de Cuba on 3 July was the largest naval engagement of the war. When the Spanish squadron tried to leave the harbour, the American ships destroyed or drove aground five of the six Spanish ships. Only the new armoured cruiser Cristobal Colon survived the first run, and then her captain hauled down the flag and scuttled her when the Americans caught up. The 1,612 Spanish sailors captured were sent to Seavey's Island at Kittery, Maine, as prisoners of war. Cervera was held for a time at Annapolis.""",
            date=when(1898, 7), camera={"center": [-76.2, 19.75], "zoom": 8.5},
            entities=[ent("Pascual Cervera", "Q927043", role="Spanish admiral"), ent("William T. Sampson", "Q2004801", role="American admiral"),
                      ent(*US, show=True), ent(*ES, show=True)])
    st.state("santiago-battle", active=True)
    st.put("es-cervera", at=[-76.05, 19.9], move="retreat", via=[(-75.95, 19.9)], state="sunk")
    st.put("us-atl", at=[-75.95, 19.82], move="fire")
    conj(st)
    st.note((-76.0, 19.93), "Spanish ships run aground", "clash")

    # 12 ──
    st.step("camara-recalled", "Camara called home", "7-25 July 1898", """News of Cervera's destruction reached Spain just as Camara went through the canal, and the American navy announced that an armoured squadron would sail for the Spanish coast. Fearing for home waters, the Spanish Ministry of the Navy recalled Camara on 7 July, when his ships had reached the Red Sea. He called at Mahon on 18 July and at Cartagena on 20 or 23 July, and the squadron was dissolved at Cadiz on 25 July. No American ships threatened the Spanish coast, and his two best warships never saw combat in the war.""",
            date=when(1898, 7, end=(1898, 7)), camera={"center": [14.0, 34.0], "zoom": 3.4},
            entities=[ent("Manuel de la Cámara", "Q16825346", role="recalled"), ent(*ES, show=True)])
    st.state("mahon", active=True)
    st.state("cartagena", active=True)
    st.state("r-camara", line=sea_chain(CAMARA1, CAMARA2, CAMARA3, CAMARA4))
    st.put("es-camara", start=list(CAMARA2[-1]), at=list(CADIZ), move="sail", via=CAMARA3[1:] + CAMARA4[1:-1])
    conj(st)

    # 14 ──
    st.step("puerto-rico", "The invasion of Puerto Rico", "25 July-13 August 1898", """On 25 July 1,300 infantry under General Nelson Miles came ashore at Guanica, on the south coast. The first organised resistance came at Yauco. Fajardo was taken on 1 August and given up on 5 August when 200 Puerto Rican-Spanish soldiers regained it. Further clashes followed at Guayama, Coamo, Silva Heights and Asomante; on 9 August an American column pursuing men from Coamo met heavy resistance at Aibonito and fell back; it returned three days later with artillery and retreated again. All operations stopped on 13 August with the armistice.""",
            date=when(1898, 7, end=(1898, 8)), camera={"center": [-66.5, 18.2], "zoom": 8.5},
            entities=[ent("Nelson A. Miles", "Q549005", role="commanded the invasion"), ent(*US, show=True), ent(*ES, show=True)])
    st.state("guanica", active=True)
    st.state("aibonito", active=True)
    st.state("r-miles", active=True, line=chain(MILES))
    st.put("us-pr", at=list(GUANICA))
    st.put("us-pr", at=list(AIBONITO), move="advance", via=MILES[1:-1])
    conj(st)

    # 15 ──
    st.step("cuba-withdrawal", "An army of convalescents", "August 1898", """Yellow fever and other disease spread fast through the American force in Cuba. General Shafter called his men an army of convalescents, and by the time of his letter 75 percent of the force were unfit for service. Roosevelt drafted a request to Washington on behalf of the officers that the army be withdrawn. On 7 August the invasion force began to leave Cuba. Disease killed far more Americans than combat did: 2,061 of the 2,446 American dead were from disease. The black Ninth Cavalry stayed on, nicknamed the Immunes; 73 of its 984 soldiers caught the disease.""",
            date=when(1898, 8), camera={"center": [-75.8, 20.0], "zoom": 7.5},
            entities=[ent("William Shafter", "Q582285", role="army commander"), ent("Theodore Roosevelt", "Q33866", role="officer of the Rough Riders"),
                      ent(*US, show=True), ent(*CUBA_CG, show=True)])
    st.state("siege-line", active=False)
    st.hide("us-army")
    st.hide("cu-army")
    st.hide("es-santiago")
    st.hide("es-camara")

    # 16 ──
    st.step("armistice-manila", "Armistice and the fall of Manila", "12-14 August 1898", """A Protocol of Peace signed in Washington on 12 August halted hostilities, and McKinley and the French ambassador Jules Cambon, acting for Spain, signed an armistice. On 13 August, with their commanders unaware of the protocol, American forces captured Manila from the Spanish, keeping Filipino troops out of the city. Spanish captain-general Jaudenes capitulated on 14 August and General Wesley Merritt declared a US military government. Filipinos deeply resented being shut out, and this later led to the Philippine-American War.""",
            date=when(1898, 8, end=(1898, 8)), camera={"center": [120.85, 14.55], "zoom": 9.5},
            entities=[ent("Wesley Merritt", "Q889233", role="accepted the surrender"), ent("Fermín Jáudenes", "Q5444427", role="surrendered Manila"),
                      ent("Emilio Aguinaldo", "Q188939", role="leader of the excluded Filipinos"), ent(*US, show=True), ent(*ES, show=True), ent(*PH_REV, show=True)])
    st.state("manila", state="captured", by="us")
    st.state("rev-held", active=False)
    st.put("us-8corps", at=[120.985, 14.585])

    # 17 ──
    st.step("treaty", "The Treaty of Paris", "10 December 1898", """The Treaty of Paris was signed on 10 December. The United States acquired Puerto Rico, Guam and the Philippines, and Cuba became a United States protectorate. Spain was paid 20 million dollars for infrastructure. Cuba had been occupied since 17 July and under American military government. The treaty came into force in Cuba on 11 April 1899 with Cubans taking part only as observers. Cuba formed its own civil government and gained independence on 20 May 1902, though the United States kept a right to intervene and a lease of Guantanamo Bay.""",
            date=when(1898, 12), camera={"center": [-20.0, 25.0], "zoom": 1.5},
            entities=[ent("Treaty of Paris (1898)", "Q847137", role="ended the war"), ent(*US, show=True), ent(*ES, show=True)])

    features = [
        city("havana", HAVANA, "Havana", name="Havana", qid="Q1563", kind="port"),
        city("maine-wreck", (-82.35, 23.145), "Maine wreck", kind="site"),
        city("cienfuegos", CIENFUEGOS, "Cienfuegos", kind="port"),
        city("sanjuan", SAN_JUAN, "San Juan", kind="port"),
        city("santiago", SANTIAGO, "Santiago de Cuba", kind="port"),
        city("daiquiri", DAIQUIRI, "Daiquiri", kind="village"),
        city("siboney", SIBONEY, "Siboney", kind="village"),
        city("guantanamo", GUANTANAMO, "Guantanamo Bay", kind="port"),
        city("guanica", GUANICA, "Guanica", kind="town"),
        city("aibonito", AIBONITO, "Aibonito heights", kind="site", conjectural=True),
        city("hongkong", HONG_KONG, "Hong Kong", kind="port"),
        city("manila", MANILA, "Manila", name="Manila", qid="Q1461", kind="city"),
        city("cavite", CAVITE, "Cavite", kind="port"),
        city("guam", GUAM_APRA, "Apra Harbor, Guam", name="Guam", qid="Q16635", kind="port"),
        city("cadiz", CADIZ, "Cadiz", kind="port"),
        city("portsaid", PORT_SAID, "Port Said", kind="port"),
        city("mahon", MAHON, "Mahon", kind="port"),
        city("cartagena", CARTAGENA, "Cartagena", kind="port"),
        site("manila-bay-site", MANILA_BAY, "Battle of Manila Bay, 1 May 1898", "Battle of Manila Bay", "Q528550"),
        site("san-juan-hill", SAN_JUAN_HILL, "San Juan Hill, 1 July 1898", "Battle of San Juan Hill", "Q1215310"),
        site("el-caney", (-75.772, 20.056), "El Caney", "El Caney", None),
        site("las-guasimas", (-75.69, 20.0), "Las Guasimas, 24 June (approximate)", "Las Guasimas", None, conjectural=True),
        site("santiago-battle", SANTIAGO_MOUTH, "Battle of Santiago de Cuba, 3 July 1898", "Battle of Santiago de Cuba", None, conjectural=True),
        region("rev-held", "extent", "Provinces held by Aguinaldo's forces and the siege of Manila, June 1898", hull((120.5, 15.9), (121.2, 15.4), (121.2, 13.9), (120.9, 14.1), (120.3, 14.9), km=15), side="ph", conjectural=True),
        region("siege-line", "front", "Siege lines at Santiago, July 1898", hull((-75.85, 20.07), (-75.74, 20.05), (-75.76, 19.99), km=3), side="us", conjectural=True),
        march("r-dewey", "Dewey's squadron to Manila Bay", sea_chain(DEWEY), route_kind="voyage"),
        march("r-atlantic", "North Atlantic Squadron: Key West, San Juan, Santiago", sea_chain(ATL1, ATL2), route_kind="voyage"),
        march("r-cervera", "Cervera's squadron to Santiago", sea_chain(CERVERA), route_kind="voyage"),
        march("r-convoy", "American transports, San Francisco to Manila", sea_chain(CONVOY1, CONVOY1B, CONVOY2), route_kind="voyage"),
        march("r-camara", "Camara's squadron, June-July 1898", sea_chain(CAMARA1, CAMARA2, CAMARA3, CAMARA4), route_kind="voyage"),
        march("r-miles", "Miles's advance from Guanica", chain(MILES), route_kind="campaign"),
    ]
    return st.doc(
        schema=3, slug="spanishamerican-war", kind="war",
        entity={"name": "Spanish–American War", "wikidata": "Q12583"},
        title="The Spanish-American War, 1898", date_label="1898", year=1898,
        period={"start": {"year": 1898, "month": 2}, "end": {"year": 1898, "month": 12}},
        camera={"center": [-20.0, 22.0], "zoom": 1.6},
        intro="""The Spanish-American War was fought between the United States and Spain from April to August 1898. It grew out of the Cuban revolt that began in 1895 and the loss of the USS Maine in Havana harbour. Fighting took place in two oceans: Commodore Dewey's squadron destroyed Spain's squadron at Manila Bay, and in the Caribbean the war turned on Santiago de Cuba, where Admiral Cervera's fleet was shut in and then destroyed, and an American army fought its way to the city's outskirts. Puerto Rico was invaded in the last weeks, and Guam was taken in passing. The war ended almost four centuries of Spanish presence in the Americas, Asia and the Pacific; the United States gained Puerto Rico, Guam and the Philippines and a protectorate over Cuba.""",
        outcome="An American victory: by the Treaty of Paris of 10 December 1898 Spain gave up Cuba and ceded Puerto Rico, Guam and the Philippines.",
        uncertainty="Every sea route and troop path is a reconstruction between named places: Dewey's passage from Hong Kong, the Key West-San Juan-Santiago voyages, Cervera's crossing, the Pacific transport route (its mid-ocean waypoints and the approach to Luzon), Camara's voyage and Miles's march. The outline of the area held by Aguinaldo's forces in June and the Santiago siege lines are drawn around named places only. The Santiago naval battle, Las Guasimas and Aibonito points are approximate. Sources differ on the date of Camara's call at Cartagena (20 or 23 July). The blockade of Puerto Rico is dated from 8 May in one account and set up after the bombardment of San Juan on 12 May in another. Guam's surrender is dated 20 June in some accounts and the following day in others. Las Guasimas is described both as an indecisive fight in Spain's favour, after which the Spaniards withdrew as planned, and as a fight in which American forces drove back the first Spanish line of defence. The armistice is dated 12 August, with the Protocol of Peace signed in Washington, in some accounts and 13 August in others. The cause of the Maine explosion remains disputed: the American inquiry found an external explosion and later studies disagree.",
        legend=[{"swatch": "#1d4ed8", "label": "American forces and routes", "style": "line"},
                {"swatch": "#b91c1c", "label": "Spanish forces and routes", "style": "line"},
                {"swatch": "#15803d", "label": "Cuban forces", "style": "dot"},
                {"swatch": "#ca8a04", "label": "Philippine revolutionaries", "style": "fill"}],
        sources=[{"title": "Spanish–American War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Spanish–American_War", "kind": "web"}],
        sides=[{"id": "us", "name": "United States", "color": "#1d4ed8", "polity": {"name": US[0], "wikidata": US[1]}},
               {"id": "es", "name": "Spain", "color": "#b91c1c", "polity": {"name": ES[0], "wikidata": ES[1]}},
               {"id": "cu", "name": "Cuban Liberation Army", "color": "#15803d"},
               {"id": "ph", "name": "Philippine revolutionaries", "color": "#ca8a04", "polity": {"name": PH_REV[0], "wikidata": PH_REV[1]}}],
        units=[{"id": "us-atl", "side": "us", "kind": "fleet", "label": "North Atlantic Squadron"},
               {"id": "us-asia", "side": "us", "kind": "fleet", "label": "Asiatic Squadron"},
               {"id": "es-asia", "side": "es", "kind": "fleet", "label": "Montojo's squadron"},
               {"id": "es-cervera", "side": "es", "kind": "fleet", "label": "Cervera's squadron"},
               {"id": "es-camara", "side": "es", "kind": "fleet", "label": "Camara's squadron"},
               {"id": "us-convoy", "side": "us", "kind": "fleet", "label": "Charleston and the troop transports"},
               {"id": "us-marines", "side": "us", "kind": "army", "label": "First Marine Battalion"},
               {"id": "us-army", "side": "us", "kind": "army", "label": "Fifth Army Corps"},
               {"id": "cu-army", "side": "cu", "kind": "army", "label": "Cuban forces under Garcia"},
               {"id": "es-santiago", "side": "es", "kind": "army", "label": "Spanish garrison"},
               {"id": "ph-army", "side": "ph", "kind": "army", "label": "Aguinaldo's army"},
               {"id": "us-pr", "side": "us", "kind": "army", "label": "Miles's force"},
               {"id": "us-8corps", "side": "us", "kind": "army", "label": "Eighth Army Corps"}],
        features=features,
    )
