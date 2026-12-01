"""Mexican-American War, 1846-1848 — map story builder (schema 3, war).

Sources: Wikipedia articles read through `brief` and `research`: Mexican-American War and the articles on its
battles (Palo Alto, Monterrey, Buena Vista, Veracruz, Cerro Gordo, San Pasqual, Treaty of Guadalupe Hidalgo).
Anchors: battle sites and towns from their P625 or OSM point (`places`); Cerro Gordo's Wikidata point lies near Jalapa,
so the site is set by hand and marked conjectural. Reconstructed: every march and sail line, the regions held by
each side, the starting points of Santa Anna's army and the Pacific Squadron's course.

SUPPORT:
rio-grande: Mexican-American War > Thornton Affair; Thornton Affair > lead; Thornton Affair > Battle; Thornton Affair > Aftermath
palo-alto: Mexican-American War > Battle of Palo Alto; Mexican-American War > Battle of Resaca de la Palma; Mexican-American War > Siege of Fort Texas; Battle of Palo Alto > lead; Battle of Palo Alto > Background
bear-flag: Mexican-American War > California campaign
santa-fe: Mexican-American War > New Mexico campaign
monterrey: Mexican-American War > Battle of Monterrey
los-angeles-lost: Mexican-American War > California campaign
san-pasqual: Mexican-American War > California campaign; Battle of San Pasqual > lead; Battle of San Pasqual > Battle
cahuenga: Mexican-American War > California campaign
taos: Mexican-American War > New Mexico campaign
buena-vista: Mexican-American War > Battle of Buena Vista; Mexican-American War > General Santa Anna's return
veracruz: Mexican-American War > Landings and siege of Veracruz; Siege of Veracruz > Investment; Siege of Veracruz > Surrender
cerro-gordo: Mexican-American War > Advance on Puebla
mexico-city: Mexican-American War > Advance on Mexico City and its capture
occupation: Mexican-American War > Occupation of Mexico City
treaty: Mexican-American War > Treaty of Guadalupe Hidalgo
"""
from pipeline.map_stories.geo import merge_rings, offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

# ── places (lon, lat) ──
MATAMOROS = (-97.506, 25.881)      # OSM place=city
FORT_TEXAS = (-97.492, 25.898)     # P625 Siege of Fort Texas
PALO_ALTO = (-97.465, 26.020)      # P625
RESACA = (-97.486, 25.937)         # P625
POINT_ISABEL = (-97.209, 26.078)   # DB point of Point Isabel Lighthouse: Taylor's supply base
THORNTON = (-97.784, 26.062)       # P625 Thornton Affair, 20 miles upriver from Taylor's camp
CAMARGO = (-98.83, 26.30)          # OSM town (approximate point on the march)
MONTERREY = (-100.315, 25.680)     # OSM city
SALTILLO = (-100.993, 25.423)      # OSM city
ANGOSTURA = (-101.046, 25.337)     # P625 Buena Vista
VERACRUZ = (-96.138, 19.200)       # OSM city
VERACRUZ_SIEGE = (-96.153, 19.190) # P625 siege
CERRO_GORDO = (-96.80, 19.37)      # set by hand: Wikidata's point (-96.91,19.53) lies near Jalapa
JALAPA = (-96.92, 19.53)           # approximate
PEROTE = (-97.269, 19.511)         # OSM
PUEBLA = (-98.198, 19.044)         # OSM city
RIO_FRIO = (-98.66, 19.35)         # pass on the Puebla road, approximate
MEXICO_CITY = (-99.133, 19.433)    # OSM city centre
CHURUBUSCO = (-99.149, 19.356)     # P625
MOLINO = (-99.191, 19.419)         # P625
CHAPULTEPEC = (-99.182, 19.421)    # P625
QUERETARO = (-100.392, 20.592)     # OSM
ATLIXCO = (-98.438, 18.909)        # OSM
SANTA_FE = (-105.938, 35.688)      # OSM
TAOS = (-105.573, 36.407)          # OSM
LEAVENWORTH = (-94.925, 39.360)    # OSM
SONOMA = (-122.458, 38.292)        # OSM
MONTEREY = (-121.895, 36.600)      # OSM
LOS_ANGELES = (-118.243, 34.054)   # OSM
SAN_DIEGO = (-117.164, 32.716)     # OSM
SAN_PEDRO = (-118.292, 33.736)     # OSM suburb
SAN_PASQUAL = (-116.99, 33.086)    # P625
YUMA = (-114.620, 32.721)          # Colorado River crossing area
SLO = (-120.66, 35.28)             # San Luis Obispo, approximate
SANTA_BARBARA = (-119.703, 34.422) # OSM
SAN_FERNANDO = (-118.438, 34.285)  # OSM
CAHUENGA = (-118.343, 34.124)      # OSM pass
MAZATLAN = (-106.421, 23.204)      # OSM city

US = ("United States", "Q30")
MX = ("Second Federal Republic of Mexico", "Q7443295")
MXC = ("Centralist Republic of Mexico", "Q5062192")  # Mexico's regime until August 22, 1846
CALREP = ("California Republic", "Q17557")

# ── route segments ──
TAYLOR1 = [FORT_TEXAS, POINT_ISABEL, PALO_ALTO, RESACA, FORT_TEXAS]
TAYLOR2 = [MATAMOROS, CAMARGO, (-99.6, 25.95), MONTERREY]
TAYLOR3 = [MONTERREY, (-100.7, 25.55), SALTILLO]
KEARNY1 = [LEAVENWORTH, (-98.5, 38.4), (-102.0, 37.7), (-104.4, 36.7), SANTA_FE]
KEARNY2 = [SANTA_FE, (-108.0, 33.4), (-111.0, 32.2), (-113.0, 32.5), YUMA, (-115.9, 32.9), SAN_PASQUAL]
PACIFIC = [MAZATLAN, (-107.5, 22.6), (-109.9, 22.6), (-112.3, 24.2), (-115.9, 27.5), (-117.8, 31.0), (-118.9, 33.0),
           (-120.9, 34.2), (-122.1, 36.6)]
SCOTT1 = [VERACRUZ, (-96.5, 19.3), CERRO_GORDO]
SCOTT2 = [CERRO_GORDO, JALAPA, PEROTE, PUEBLA]
SCOTT3 = [PUEBLA, RIO_FRIO, (-99.0, 19.38), CHURUBUSCO]
GULF = [(-93.5, 20.2), (-95.2, 19.6), (-96.02, 19.17)]
SA_LINE = [(-101.2, 23.4), (-101.15, 24.4), (-101.06, 25.3)]


def build() -> dict:
    st = Story()

    # 1 ──
    st.step("rio-grande", "Taylor on the Rio Grande", "April 1846", """Texas had been annexed by the United States in
        1845, but Mexico still held the border to be the Nueces River, while the Americans and Texans claimed the Rio
        Grande. President Polk ordered General Zachary Taylor south to the river, and Taylor ignored Mexican demands to
        withdraw. He built a makeshift fort, later Fort Brown, opposite Matamoros. On April 25 a Mexican cavalry
        force of 1,600 to 2,000 men attacked an American patrol of 70 to 80 men under Captain Seth Thornton about
        20 miles upriver, in the disputed ground between the Nueces and the Rio Grande, killing 11 to 14 and
        capturing 52 to 59. This clash opened the war.""",
            date=when(1846, 4, end=(1846, 4)),
            camera={"center": [-97.5, 26.2], "zoom": 7.5},
            entities=[ent(*US, role="sent Taylor to the Rio Grande", show=True),
                      ent(*MXC, role="claimed the Nueces as the border", show=True),
                      ent("Zachary Taylor", "Q11896", role="commanded the American army on the river"),
                      ent("James K. Polk", "Q11891", role="President of the United States")])
    st.state("fort-texas", active=True)
    st.state("matamoros", active=True)
    st.put("taylor", at=list(FORT_TEXAS))
    st.put("mexnorth", at=list(MATAMOROS))
    st.note(THORNTON, "Thornton Affair, April 25", "clash")

    # 2 ──
    st.step("palo-alto", "Palo Alto and Resaca de la Palma", "May 1846", """On May 1 Taylor marched to his supply base at Point
        Isabel on the coast, and on May 3 Mexican guns at Matamoros opened fire on the fort. He set out on May 7 to relieve it
        with some 2,300 to 2,400 men. General Mariano Arista, with some 3,400 to 3,700, rushed north and intercepted
        him at Palo Alto on May 8, where the American horse artillery, the flying artillery, outshot the Mexican guns, whose poorer powder
        gave slow shot. That night the Mexicans fell back to a dry riverbed, the resaca. On May 9 the fighting
        there was hand to hand; American cavalry took the Mexican guns, the retreat turned into a rout, and some men
        drowned trying to swim the Rio Grande. Taylor then crossed the Rio Grande into Mexican territory.""",
            date=when(1846, 5, end=(1846, 5)),
            entities=[ent("Siege of Fort Texas", "Q815139", role="the fort Taylor marched to relieve"),
                      ent("Battle of Palo Alto", "Q2736004", role="first major battle, May 8"),
                      ent("Battle of Resaca de la Palma", "Q2890818", role="Mexican rout, May 9"),
                      ent("Mariano Arista", "Q431576", role="Mexican commander"),
                      ent(*US, show=True), ent(*MXC, show=True)])
    st.state("taylor-route", active=True, line=chain(TAYLOR1))
    st.put("taylor", at=list(RESACA), move="advance", via=[POINT_ISABEL, PALO_ALTO])
    st.put("mexnorth", start=[-97.47, 26.005], at=list(MATAMOROS), move="retreat", via=[RESACA])
    conj(st)
    st.state("palo-alto", active=True)
    st.state("resaca", active=True)
    st.state("zone-ne", active=True, area=hull(MATAMOROS, FORT_TEXAS, PALO_ALTO, POINT_ISABEL, km=14))

    # 3 ──
    st.step("bear-flag", "The Bear Flag and the Pacific Squadron", "June-July 1846", """American settlers in the
        Sacramento Valley, fearing that General José Castro was massing an army, seized the undefended outpost of
        Sonoma on June 14 and raised the Bear Flag, led by William B. Ide. John C. Frémont arrived with his survey
        party to back them. Commodore John Sloat, who had waited off Mazatlán for word that war had begun, reached
        Monterey on July 1 and had it occupied on July 7. On July 9 sailors and Marines raised the flag at Yerba
        Buena, now San Francisco, and the Bear Flag at Sonoma came down. Stockton succeeded Sloat on July 15.""",
            date=when(1846, 6, end=(1846, 7)),
            camera={"center": [-120.5, 36.5], "zoom": 5.2},
            entities=[ent(*CALREP, role="the Bear Flag settlers' short-lived republic", show=True),
                      ent(*US, show=True), ent(*MXC, show=True),
                      ent("John C. Frémont", "Q169011", role="led the California Battalion"),
                      ent("Robert F. Stockton", "Q878374", role="took over the Pacific Squadron on July 15")])
    st.hide("taylor")
    st.hide("mexnorth")
    st.state("sonoma", active=True, state="captured", by="us")
    st.state("monterey", active=True, state="captured", by="us")
    st.state("pacific-route", active=True, line=chain(PACIFIC))
    st.put("pacific", start=list(MAZATLAN), at=[-122.1, 36.6], move="sail", via=PACIFIC[1:-1])
    conj(st)
    st.put("fremont", start=list(SONOMA), at=list(MONTEREY), move="march", via=[(-122.0, 37.6)])
    conj(st)
    st.state("zone-ca", active=True, area=hull(SONOMA, MONTEREY, (-122.4, 37.78), km=18))

    # 4 ──
    st.step("santa-fe", "Kearny takes Santa Fe", "June-August 1846", """General Stephen Kearny set out from
        Fort Leavenworth in June with about 1,700 men, the Army of the West, ordered to secure New Mexico and Alta
        California. Governor Manuel Armijo drew up a defence in Apache Canyon, then abandoned it on August 14 before
        the Americans were in view and fled to Chihuahua. One story says an American, James Magoffin, bribed him;
        the claim is unverified. Kearny entered Santa Fe unopposed on August 15, declared himself military governor on
        August 18 and set up a civilian government, with a temporary legal code drawn up by American officers, the
        Kearny Code.""",
            date=when(1846, 6, end=(1846, 8)),
            camera={"center": [-101.0, 37.0], "zoom": 4.6},
            entities=[ent("Stephen W. Kearny", "Q518351", role="led the Army of the West"),
                      ent(*US, show=True), ent(*MXC, show=True)])
    st.state("kearny-route", active=True, line=chain(KEARNY1))
    st.hide("pacific")
    st.hide("fremont")
    st.state("santa-fe-city", active=True, state="captured", by="us")
    st.put("kearny", start=list(LEAVENWORTH), at=list(SANTA_FE), move="march", via=KEARNY1[1:-1])
    conj(st)
    st.state("zone-nm", active=True, area=hull(SANTA_FE, TAOS, (-106.6, 35.1), (-105.2, 35.2), km=25))

    # 6 ──
    st.step("los-angeles-lost", "California rises", "August-October 1846", """Stockton's 360 men entered Los Angeles
        unopposed on August 13, and he reported California free of Mexican rule. He left a small force under an
        officer described as tyrannical. Under José María Flores the Californios rose on their own and forced the
        garrison out on September 29, along with the small garrisons at San Diego and Santa Barbara. On October 7
        Captain William Mervine landed 350 sailors and Marines at San Pedro, and Flores' men repulsed them at
        Dominguez Rancho in under an hour. Stockton arrived with reinforcements, bringing the Americans at San
        Pedro to 800, and he and Mervine set up a base at San Diego.""",
            date=when(1846, 8, end=(1846, 10)),
            camera={"center": [-118.0, 33.8], "zoom": 7.2},
            entities=[ent("Robert F. Stockton", "Q878374", role="entered Los Angeles, later based at San Diego"),
                      ent(*US, show=True), ent(*MX, show=True)])
    st.hide("kearny")
    st.state("sonoma", state="held")
    st.state("monterey", state="held")
    st.state("los-angeles", active=True, state="contested")
    st.state("san-diego", active=True)
    st.put("stockton", start=list(SAN_PEDRO), at=list(SAN_DIEGO), move="march",
           via=[(-117.9, 33.85), (-117.4, 33.5), (-117.15, 33.0)])
    conj(st)
    st.put("californios", at=list(LOS_ANGELES))
    st.state("zone-ca", area=hull(SONOMA, MONTEREY, (-122.4, 37.78), km=18))

    # 5 ──
    st.step("monterrey", "Monterrey", "September 1846", """Taylor led his army across the Rio Grande, took Matamoros
        and Camargo, where disease first thinned his ranks, and besieged Monterrey, held by General Pedro de Ampudia.
        The American assaults down open streets were cut up by defenders in adobe houses, but after two days the
        Americans, advised by Texans who had fought at Béxar, broke through the walls from house to house and drove Ampudia into the
        central plaza. Ampudia surrendered on terms: his army marched out, with an eight-week armistice. Taylor later
        broke it and took Saltillo, and Polk blamed him for the losses and for the armistice.""",
            date=when(1846, 9, end=(1846, 9)),
            camera={"center": [-99.2, 26.0], "zoom": 6.2},
            entities=[ent("Battle of Monterrey", "Q1628057", role="siege and street fighting, September 21-24"),
                      ent("Pedro de Ampudia", "Q727321", role="Mexican commander at Monterrey"),
                      ent("Zachary Taylor", "Q11896", role="American commander"),
                      ent(*US, show=True), ent(*MX, show=True)])
    st.state("taylor-route", line=chain(TAYLOR1, TAYLOR2))
    st.hide("stockton")
    st.hide("californios")
    st.state("monterrey-city", active=True)
    st.put("taylor", start=list(MATAMOROS), at=list(MONTERREY), move="advance", via=TAYLOR2[1:-1])
    conj(st)
    st.put("mexmonterrey", at=list(MONTERREY))
    st.state("zone-ne", area=hull(MATAMOROS, CAMARGO, MONTERREY, km=30))

    # 7 ──
    st.step("san-pasqual", "San Pasqual", "November-December 1846", """Kearny left Santa Fe for California with a small
        force. After a grueling march across the Sonoran Desert, about 115 men crossed the Colorado River in late
        November, and a patrol sent from San Diego met them. At San Pasqual on December 6-7 Kearny's roughly 150 men
        advanced on the lancers of Andrés Pico, brother of the governor, who had been warned and lay in wait; the
        lancers caught the strung-out column and killed 18 to 22 Americans. Both
        sides claimed victory. The wounded Kearny dug in on Mule Hill, which Pico kept under siege for four days until
        a relief force of 215 Americans arrived.""",
            date=when(1846, 11, end=(1846, 12)),
            camera={"center": [-114.0, 33.8], "zoom": 5.0},
            entities=[ent("Battle of San Pasqual", "Q4872288", role="Kearny's clash with Andrés Pico's lancers, December 6-7"),
                      ent("Stephen W. Kearny", "Q518351", role="commanded the column from Santa Fe"),
                      ent("Andrés Pico", "Q2806243", role="Californio commander"),
                      ent(*US, show=True), ent(*MX, show=True)])
    st.hide("mexmonterrey")
    st.state("kearny-desert", active=True, line=chain(KEARNY2))
    st.state("san-pasqual", active=True)
    st.put("kearny", start=list(SANTA_FE), at=list(SAN_PASQUAL), move="march", via=KEARNY2[1:-1])
    conj(st)
    st.put("californios", at=[-117.0, 33.12], move="march", via=[(-117.6, 33.6)], start=list(LOS_ANGELES))
    conj(st)

    # 8 ──
    st.step("cahuenga", "Los Angeles retaken", "January 1847", """Frémont's 428-man California Battalion reached San Luis
        Obispo on December 14 and Santa Barbara on December 27. On December 28 a force of 600 under Kearny began a
        150-mile march to Los Angeles. On January 8 the Stockton-Kearny army beat Flores' Californios on the San
        Gabriel River in two hours, and on January 9 it won again at La Mesa. The army entered Los Angeles on January
        10. At Cahuenga Pass on January 13 Frémont and Andrés Pico signed the Articles of Capitulation, which ended
        armed resistance in California.""",
            date=when(1847, 1, end=(1847, 1)),
            camera={"center": [-118.9, 34.2], "zoom": 7.2},
            entities=[ent("John C. Frémont", "Q169011", role="signed the capitulation at Cahuenga"),
                      ent("Andrés Pico", "Q2806243", role="signed for the Californios"),
                      ent(*US, show=True), ent(*MX, show=True)])
    st.state("los-angeles", state="captured", by="us")
    st.state("cahuenga-pass", active=True)
    st.put("kearny", start=list(SAN_DIEGO), at=list(LOS_ANGELES), move="march", via=[(-117.0, 33.6)])
    conj(st)
    st.put("stockton", at=list(LOS_ANGELES), move="march", via=[(-117.0, 33.6)])
    conj(st)
    st.put("fremont", start=list(MONTEREY), at=list(CAHUENGA), move="march", via=[SLO, SANTA_BARBARA, SAN_FERNANDO])
    conj(st)
    st.put("californios", at=list(CAHUENGA), move="retreat", via=[(-118.1, 34.0)], start=list(SAN_PASQUAL))
    conj(st)
    st.hide("pacific")
    st.state("zone-ca", area=hull(SONOMA, MONTEREY, SLO, SAN_DIEGO, (-117.0, 33.5), km=22))

    # 9 ──
    st.step("taos", "The Taos Revolt", "January 1847", """Dissenters in Santa Fe had planned a Christmas uprising, then
        postponed it when the plot was discovered. On January 19 insurgents, joined by Puebloans and led by Pablo
        Montoya and Tomás Romero, rose in Taos and killed Charles Bent, the governor Kearny had appointed. The next
        day some 500 New Mexicans and Pueblo attacked Turley's mill at Arroyo Hondo, and seven American traders were
        killed at Mora; at most 15 Americans died in the two actions. Colonel Sterling Price marched from Santa Fe
        with over 300 men and 65 volunteers, beat 1,500 insurgents at Santa Cruz de la Cañada and Embudo Pass, and
        breached the adobe church at Taos Pueblo, killing about 150 rebels and capturing 400 at a cost of seven
        Americans.""",
            date=when(1847, 1, end=(1847, 2)),
            camera={"center": [-105.8, 36.0], "zoom": 7.0},
            entities=[ent("Sterling Price", "Q532248", role="led the American force that put down the revolt"),
                      ent("Ceran St. Vrain", "Q2946348", role="raised 65 volunteers"),
                      ent(*US, show=True), ent(*MX, show=True)])
    st.state("taos-city", active=True, state="contested")

    st.put("price", start=list(SANTA_FE), at=list(TAOS), move="march", via=[(-105.9, 35.9), (-105.7, 36.2)])
    conj(st)

    # 10 ──
    st.step("buena-vista", "Buena Vista", "February 1847", """Santa Anna, back from exile in Cuba, learned from papers
        taken from an ambushed American scout how weak Taylor's army had become, now that Scott was drawing off its
        troops. He marched north with about 20,000 men, arriving after desertions with roughly 15,000. Taylor,
        with 4,600, held the pass of La Angostura. Santa Anna demanded surrender, was refused, and attacked the next
        morning, sending cavalry and infantry up the slopes to turn the flank. The Americans were nearly routed
        but held, helped by the Mississippi Rifles under Jefferson Davis and by canister fire. Santa Anna retreated
        instead of renewing the attack.""", date=when(1847, 2, end=(1847, 2)),
            camera={"center": [-100.8, 25.6], "zoom": 7.6},
            entities=[ent("Battle of Buena Vista", "Q1808450", role="largest battle of the war, February 22-23"),
                      ent("Antonio López de Santa Anna", "Q189145", role="led the Mexican army"),
                      ent("Zachary Taylor", "Q11896", role="held La Angostura"),
                      ent(*US, show=True), ent(*MX, show=True)])
    st.hide("price")
    st.state("taylor-route", line=chain(TAYLOR1, TAYLOR2, TAYLOR3))
    st.state("saltillo", active=True)
    st.state("angostura", active=True)
    st.put("taylor", at=list(ANGOSTURA), move="advance", via=[(-100.7, 25.55), SALTILLO])
    conj(st)
    st.put("santaanna", start=[-101.2, 23.4], at=[-101.06, 25.28], move="march", via=SA_LINE[1:-1])
    conj(st)

    # 11 ──
    st.step("veracruz", "Scott lands at Veracruz", "March 1847", """Polk chose to strike the Mexican heartland from the
        sea rather than reinforce Taylor. On March 9 General Winfield Scott put his army ashore near Veracruz, the
        first major amphibious landing in American history, using specially built landing craft. General Juan Morales
        held the walled city with 3,400. Mortars and naval guns under Commodore Matthew Perry opened a thirty-foot gap
        in the walls on March 24, and the city formally surrendered on March 29. Many
        civilians were killed in the bombardment. During the siege yellow fever began to strike the American
        army.""", date=when(1847, 3, end=(1847, 3)),
            camera={"center": [-96.2, 19.3], "zoom": 8.2},
            entities=[ent("Siege of Veracruz", "Q2745368", role="amphibious landing and siege, March 9-29"),
                      ent("Winfield Scott", "Q354759", role="commanded the invasion"),
                      ent("Matthew C. Perry", "Q61855", role="naval support"),
                      ent(*US, show=True), ent(*MX, show=True)])
    st.hide("taylor")
    st.hide("santaanna")
    st.state("veracruz-city", active=True, state="captured", by="us")
    st.put("gulf", start=[-93.5, 20.2], at=[-96.02, 19.17], move="sail", via=GULF[1:-1])
    conj(st)
    st.put("scott", at=[-96.15, 19.17])
    st.state("siege-site", active=True)
    st.state("zone-heart", active=True, area=hull(VERACRUZ, (-96.4, 19.1), km=15))

    # 12 ──
    st.step("cerro-gordo", "Cerro Gordo and the road to Puebla", "April-May 1847", """Santa Anna let Scott march inland,
        counting on yellow fever, and chose Cerro Gordo, a canyon on the main road, as his ground. Scott left on
        April 2 with 8,500 healthy troops. Mexican guns fired too early on his advance dragoons on April 12 and gave away
        their positions. Instead of using the road, Scott's men cut a path through the rough ground to the north,
        and on April 18 flanked and routed the Mexicans, who lost over 1,000 casualties and 3,000 prisoners; the
        Americans lost 400 casualties. Scott's army went on through Jalapa and Perote to Puebla.""",
            date=when(1847, 4, end=(1847, 5)),
            camera={"center": [-97.2, 19.4], "zoom": 7.2},
            entities=[ent("Battle of Cerro Gordo", "Q2888281", role="Scott's flanking victory, April 18"),
                      ent("Antonio López de Santa Anna", "Q189145", role="held the canyon"),
                      ent("Winfield Scott", "Q354759", role="commanded the American army"),
                      ent(*US, show=True), ent(*MX, show=True)])
    st.state("scott-route", active=True, line=chain(SCOTT1, SCOTT2))
    st.state("cerro-gordo", active=True)
    st.state("puebla", active=True, state="captured", by="us")
    st.hide("gulf")
    st.put("scott", at=list(PUEBLA), move="march", via=[CERRO_GORDO, JALAPA, PEROTE])
    conj(st)
    st.put("santaanna", at=[-96.77, 19.40])
    st.state("zone-heart", area=hull(VERACRUZ, JALAPA, PEROTE, PUEBLA, km=20))

    # 13 ──
    st.step("mexico-city", "Contreras to Chapultepec", "August-September 1847", """Leaving a garrison at Puebla, Scott
        advanced on Mexico City on August 7 and turned the right flank of its defences in the battles of Contreras and
        Churubusco. An armistice and talks followed and broke down on September 6. The Americans then fought at
        Molino del Rey and besieged the castle of Chapultepec, a military school, before the city gates were stormed
        and the capital occupied. Mexican tradition holds that six cadets stayed to fight as the Niños Héroes;
        historians have not confirmed it. Scott became military governor of the occupied city.""",
            date=when(1847, 8, end=(1847, 9)),
            camera={"center": [-98.9, 19.3], "zoom": 8.4},
            entities=[ent("Battle of Contreras", "Q2399696", role="August 19-20"),
                      ent("Battle of Churubusco", "Q2333407", role="August 20"),
                      ent("Battle of Molino del Rey", "Q2689975", role="September 8"),
                      ent("Battle of Chapultepec", "Q1536618", role="September 12-13"),
                      ent("Battle for Mexico City", "Q2546566",
                          role="engagements of September 8-15, ending in the fall of the city"),
                      ent("Winfield Scott", "Q354759", role="military governor of the occupied city"),
                      ent(*US, show=True), ent(*MX, show=True)])
    st.hide("santaanna")
    st.state("scott-route", line=chain(SCOTT1, SCOTT2, SCOTT3))
    st.state("mexico-city-pt", active=True, state="captured", by="us")
    st.state("churubusco", active=True)
    st.state("molino", active=True)
    st.state("chapultepec", active=True)
    st.put("scott", at=list(MEXICO_CITY), move="advance", via=[RIO_FRIO, (-99.0, 19.38), CHURUBUSCO])
    conj(st)
    st.state("zone-heart", area=hull(VERACRUZ, JALAPA, PUEBLA, MEXICO_CITY, km=22))

    # 14 ──
    st.step("occupation", "Occupation and guerrilla war", "October 1847-February 1848", """The Mexican government moved to
        Querétaro, and conventional war gave way to guerrilla attacks on the American line back to Veracruz. Scott
        answered by threatening the property of villages that sheltered the guerrillas and ordering captured
        guerrillas shot; the historian Peter Guardino argues that the army command was complicit in attacks on
        civilians. Scott put garrisons along the road and sent a brigade under Joseph Lane after General Joaquín Rea's Light
        Corps, which Lane beat at Atlixco on October 18, 1847 and again in November. A raid at Zacualtipan on February
        25, 1848 hit the guerrillas of Padre Jarauta.""",
            date=when(1847, 10, end=(1848, 2)),
            camera={"center": [-98.4, 19.7], "zoom": 7.3},
            entities=[ent("Joaquín Rea", "Q6206522", role="led the Light Corps guerrillas"),
                      ent("Winfield Scott", "Q354759", role="military governor of Mexico City"),
                      ent(*US, show=True), ent(*MX, show=True)])
    st.state("queretaro", active=True)
    st.put("guerrillas", at=list(ATLIXCO))

    # 15 ──
    st.step("treaty", "The Treaty of Guadalupe Hidalgo", "February 1848", """The treaty was signed on February 2, 1848, by
        the American envoy Nicholas Trist and Mexican commissioners Luis G. Cuevas, Bernardo Couto and Miguel
        Atristain. It gave the United States undisputed control of Texas with the Rio Grande border and ceded present-day
        California, Nevada and Utah, most of New Mexico, Arizona and Colorado, and parts of other states. Mexico
        received $15 million, and the United States assumed $3.25 million in debts the Mexican government owed to
        American citizens. The Senate ratified it on March 10, after changing Article IX and striking Article X, and
        Mexico ratified on May 19.
        Formal hostilities ended on March 6.""",
            date=when(1848, 2, end=(1848, 5)),
            camera={"center": [-108.0, 33.0], "zoom": 3.9},
            entities=[ent("Treaty of Guadalupe Hidalgo", "Q616109", role="peace treaty, February 2"),
                      ent(*US, role="gained the Mexican Cession", show=True),
                      ent(*MX, role="ceded about a third of its original territory", show=True)])
    st.hide("guerrillas")
    st.hide("scott")
    st.state("cession", active=True)
    st.state("queretaro", state="held")

    features = [
        city("matamoros", MATAMOROS, "Matamoros", name="Matamoros", kind="city"),
        site("fort-texas", FORT_TEXAS, "Fort Texas (Fort Brown)", "Siege of Fort Texas", "Q815139"),
        site("palo-alto", PALO_ALTO, "Palo Alto, May 8 1846", "Battle of Palo Alto", "Q2736004"),
        site("resaca", RESACA, "Resaca de la Palma, May 9 1846", "Battle of Resaca de la Palma", "Q2890818"),
        city("monterrey-city", MONTERREY, "Monterrey", name="Monterrey", kind="city"),
        city("saltillo", SALTILLO, "Saltillo", name="Saltillo", kind="city"),
        site("angostura", ANGOSTURA, "La Angostura, Buena Vista", "Battle of Buena Vista", "Q1808450"),
        city("veracruz-city", VERACRUZ, "Veracruz", name="Veracruz", kind="port"),
        site("siege-site", VERACRUZ_SIEGE, "Siege of Veracruz, 1847", "Siege of Veracruz", "Q2745368"),
        site("cerro-gordo", CERRO_GORDO, "Cerro Gordo, April 18 1847", "Battle of Cerro Gordo", "Q2888281", conjectural=True),
        city("puebla", PUEBLA, "Puebla", name="Puebla", kind="city"),
        city("mexico-city-pt", MEXICO_CITY, "Mexico City", name="Mexico City", kind="city"),
        site("churubusco", CHURUBUSCO, "Churubusco, August 20 1847", "Battle of Churubusco", "Q2333407"),
        site("molino", MOLINO, "Molino del Rey, September 8 1847", "Battle of Molino del Rey", "Q2689975"),
        site("chapultepec", CHAPULTEPEC, "Chapultepec, September 12-13 1847", "Battle of Chapultepec", "Q1536618"),
        city("queretaro", QUERETARO, "Querétaro", name="Querétaro", kind="city"),
        city("santa-fe-city", SANTA_FE, "Santa Fe", name="Santa Fe", kind="city"),
        city("taos-city", TAOS, "Taos", name="Taos", kind="town"),
        city("sonoma", SONOMA, "Sonoma", name="Sonoma", kind="town"),
        city("monterey", MONTEREY, "Monterey", name="Monterey", kind="port"),
        city("los-angeles", LOS_ANGELES, "Los Angeles", name="Los Angeles", kind="town"),
        city("san-diego", SAN_DIEGO, "San Diego", name="San Diego", kind="port"),
        site("san-pasqual", SAN_PASQUAL, "San Pasqual, December 7 1846", "Battle of San Pasqual", "Q4872288"),
        site("cahuenga-pass", CAHUENGA, "Cahuenga Pass, January 13 1847", "Cahuenga Pass", None),
        march("taylor-route", "Taylor's advance, 1846-47", chain(TAYLOR1), route_kind="campaign"),
        march("kearny-route", "Kearny to Santa Fe, 1846", chain(KEARNY1), route_kind="campaign"),
        march("kearny-desert", "Kearny to California, 1846", chain(KEARNY2), route_kind="campaign"),
        march("pacific-route", "Sloat's course to Monterey, 1846", sea_chain(PACIFIC), route_kind="voyage"),
        march("scott-route", "Scott from Veracruz to Mexico City, 1847", chain(SCOTT1), route_kind="campaign"),
        region("zone-ne", "extent", "American hold in the north-east", hull(MATAMOROS, FORT_TEXAS, km=12), side="us"),
        region("zone-ca", "extent", "American hold in California", hull(SONOMA, MONTEREY, km=12), side="us"),
        region("zone-nm", "extent", "American hold in New Mexico", hull(SANTA_FE, TAOS, km=12), side="us"),
        region("zone-heart", "extent", "American hold along the Veracruz road", hull(VERACRUZ, JALAPA, km=12), side="us"),
        region("cession", "extent", "Mexican Cession, 1848", hull(
            (-124.2, 42.0), (-110.0, 42.0), (-106.5, 41.0), (-105.5, 37.5), (-106.6, 32.0),
            (-114.7, 32.7), (-117.1, 32.6), (-118.4, 34.1), (-120.5, 34.6), (-121.9, 36.6), (-122.5, 37.9),
            (-123.8, 39.0), km=0), side="us"),
    ]
    return st.doc(
        schema=3, slug="mexicanamerican-war", kind="war",
        entity={"name": "Mexican-American War", "wikidata": "Q6683"},
        title="The Mexican-American War, 1846-1848", date_label="1846-1848", year=1846,
        period={"start": {"year": 1846, "month": 4}, "end": {"year": 1848, "month": 5}},
        camera={"center": [-103.0, 29.0], "zoom": 3.4},
        intro="""The United States annexed Texas in 1845. Mexico had never recognised its independence and would not
        accept the Rio Grande as the border, holding that it ran along the Nueces. President James K. Polk, elected on
        a promise to expand to Texas, Oregon and California, sent General Zachary Taylor to the river, and a clash on April
        25, 1846 began the war. American forces then beat Mexico's armies on three fronts: Taylor in the north-east, a
        column under Stephen Kearny to Santa Fe and California, helped by naval forces and settlers on the Pacific coast,
        and Winfield Scott's seaborne army from Veracruz to Mexico City. Disease killed far more American soldiers than
        battle did. Peace came by the Treaty of Guadalupe Hidalgo, which gave the United States about a third of
        Mexico's original territory.""",
        outcome="American victory: the Treaty of Guadalupe Hidalgo, signed February 2, 1848, gave the United States the Mexican Cession for $15 million.",
        uncertainty="""March and sail lines are reconstructed between named places; the held regions and the Mexican
        Cession are schematic hulls. The start points of Santa Anna's army at
        Buena Vista and of the Californio units are reconstructed, and the Cerro Gordo defile near Jalapa is placed
        approximately. Accounts differ: the Thornton Affair is told as 2,000 cavalry against 70 men, with 11 killed
        and 52 captured, and as 1,600 against 80, with 14 killed and 59 captured; Palo Alto as 2,400 Americans
        against 3,400 and as about 2,300 against 3,700. San Pasqual is dated December 7, and also to a dawn attack on
        December 6; Pico's lancers are put at 100 and at 75, the American dead at 22 and at 18, and who won is still
        debated. Scott's force at Veracruz is put at 12,000 and at 8,600; the city surrendered after 12 days under
        siege by one count, twenty days after the landing by another. Losses there are given as 80 American
        casualties, about 180 Mexican soldiers killed and wounded and hundreds of civilians killed, and as 13
        Americans killed and 55 wounded, 80 to 350 Mexican soldiers killed and 1,000 to 10,000 civilians killed. At
        Cerro Gordo the Americans believed 12,000 Mexicans were entrenched; the force was around 9,000. The Senate
        vote on the treaty is given as 38 to 14 and as 38 to 16, and the land ceded as a third of Mexico's territory
        at independence and as 55 percent of its territory.""",
        legend=[{"swatch": "#1d4ed8", "label": "American advance (reconstructed)", "style": "line"},
                {"swatch": "#1d4ed8", "label": "American hold (schematic)", "style": "fill"},
                {"swatch": "#15803d", "label": "Mexican forces", "style": "dot"}],
        sources=[{"title": "Mexican-American War - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mexican%E2%80%93American_War", "kind": "web"},
                 {"title": "Treaty of Guadalupe Hidalgo - Wikipedia", "url": "https://en.wikipedia.org/wiki/Treaty_of_Guadalupe_Hidalgo", "kind": "web"},
                 {"title": "Thornton Affair - Wikipedia", "url": "https://en.wikipedia.org/wiki/Thornton_Affair", "kind": "web"},
                 {"title": "Battle of Palo Alto - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Palo_Alto", "kind": "web"},
                 {"title": "Battle of San Pasqual - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_San_Pasqual", "kind": "web"},
                 {"title": "Siege of Veracruz - Wikipedia", "url": "https://en.wikipedia.org/wiki/Siege_of_Veracruz", "kind": "web"}],
        sides=[{"id": "us", "name": "United States", "color": "#1d4ed8", "polity": {"name": US[0], "wikidata": US[1]}},
               {"id": "mx", "name": "Mexico", "color": "#15803d", "polity": {"name": MX[0], "wikidata": MX[1]}}],
        units=[{"id": "taylor", "side": "us", "kind": "army", "label": "Taylor's army"},
               {"id": "mexnorth", "side": "mx", "kind": "army", "label": "Arista's army"},
               {"id": "mexmonterrey", "side": "mx", "kind": "army", "label": "Ampudia's garrison"},
               {"id": "kearny", "side": "us", "kind": "army", "label": "Kearny's Army of the West"},
               {"id": "price", "side": "us", "kind": "army", "label": "Price's column"},
               {"id": "pacific", "side": "us", "kind": "fleet", "label": "Pacific Squadron"},
               {"id": "fremont", "side": "us", "kind": "army", "label": "California Battalion"},
               {"id": "stockton", "side": "us", "kind": "army", "label": "Stockton's force"},
               {"id": "californios", "side": "mx", "kind": "army", "label": "Californio forces"},
               {"id": "santaanna", "side": "mx", "kind": "army", "label": "Santa Anna's army"},
               {"id": "gulf", "side": "us", "kind": "fleet", "label": "Gulf squadron and transports"},
               {"id": "scott", "side": "us", "kind": "army", "label": "Scott's army"},
               {"id": "guerrillas", "side": "mx", "kind": "group", "label": "Guerrillas"}],
        features=features,
    )
