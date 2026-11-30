"""Pancho Villa's campaigns across northern Mexico, 1910-1920 — map story builder (schema 3, campaign).
Sources: the Wikipedia articles on Pancho Villa and on the battles of Ciudad Juárez (1913, 1919), Guerrero,
Second Agua Prieta and Columbus, read through `brief` and `research`.
Anchors: towns from their OSM/Wikidata points (Parral, Columbus, Ciudad Juárez from Wikidata P625);
Guerrero from the battle's P625. Reconstructed: every route line (railway and trail waypoints), the field
sites of Tierra Blanca and Canutillo, and the three hand-made regions."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

# ── places (lon, lat) ──
JUAREZ = (-106.42, 31.6685)       # Q26590 P625
CHIH = (-106.077, 28.637)         # OSM place=city
NAICA = (-105.492, 27.856)        # OSM
PARRAL = (-105.667, 26.928)       # Q771214 P625
TORREON = (-103.411, 25.543)      # OSM
SALTILLO = (-100.993, 25.423)     # OSM
ZACATECAS = (-102.572, 22.775)    # OSM
AGUASCAL = (-102.297, 21.880)     # OSM
CELAYA = (-100.831, 20.522)       # OSM
MEXCITY = (-99.136, 19.354)       # Q1489 P625
OJINAGA = (-104.416, 29.565)      # OSM place=city
TIERRA = (-106.45, 31.40)         # Tierra Blanca station, "~30 km south of Juárez" (Battle of Ciudad Juárez (1913), Aftermath)
ELPASO = (-106.4886, 31.7592)     # Q16562 DB point
NOGALES = (-110.939, 31.354)      # Nogales, Arizona, Q79783 DB point
CASAS = (-107.956, 30.377)        # OSM Casas Grandes
AGUAPRIETA = (-109.546, 31.327)   # OSM
COLUMBUS = (-107.641, 31.831)     # Q1112742 P625
GUERRERO = (-107.486, 28.548)     # Q4871160 P625
CANUTILLO = (-105.68, 26.93)      # OSM point near Parral (conjectural for the hacienda)
SANANDRES = (-107.0, 28.97)       # conjectural: San Andrés, west of Chihuahua

MEXICO = ("Mexico", "Q96")
USA = ("United States", "Q30")

# ── route segments ──
S1 = [SANANDRES, NAICA, CHIH, (-106.5, 30.0), JUAREZ]
S2 = [CHIH, NAICA, PARRAL, (-104.9, 26.0), TORREON]
S3 = [JUAREZ, TIERRA, CHIH]
S3B = [CHIH, OJINAGA]
S4 = [OJINAGA, CHIH, (-104.9, 27.1), TORREON]
S5 = [TORREON, SALTILLO]
S6 = [SALTILLO, TORREON, (-103.7, 24.85), (-102.87, 23.17), ZACATECAS]
S7 = [ZACATECAS, AGUASCAL, (-101.7, 21.1), CELAYA, (-99.9, 19.9), MEXCITY]
S8 = [MEXCITY, CELAYA]
S9 = [CELAYA, AGUASCAL, ZACATECAS, TORREON, CHIH]
S10 = [CHIH, CASAS, (-108.8, 30.6), AGUAPRIETA]
S11 = [AGUAPRIETA, (-108.8, 30.6), CASAS]
S12 = [CASAS, (-107.7, 31.1), COLUMBUS]
S13 = [COLUMBUS, CASAS, GUERRERO]
S14 = [GUERRERO, PARRAL, JUAREZ]
S15 = [JUAREZ, CHIH, PARRAL]


def build() -> dict:
    st = Story()

    st.step("rising", "A bandit joins Madero's rising", "Nov 1910 – spring 1911",
            """Francisco Madero called Mexicans to arms against Porfirio Díaz in the Plan de San Luis Potosí, and in
            Chihuahua the anti-re-electionist leader Abraham González brought in Villa, a man who until then had lived
            as a bandit. Villa seized a hacienda, a train of Federal soldiers and the town of San Andrés, and beat
            Federal columns at Naica, Camargo and Pilar de Conchos before a defeat at Tecolote. In March 1911 he met
            Madero in person, and Madero made him a colonel. The war was fought mostly in the north, within reach of
            the American border.""",
            date=when(1910, 11, end=(1911, 3)), camera={"center": [-106.2, 29.3], "zoom": 5.2},
            entities=[ent(*MEXICO, role="country in revolt", show=True),
                      ent("Francisco Madero", "Q216766", role="leader of the rising"),
                      ent("Abraham González", "Q2104242", role="Chihuahua anti-re-electionist leader")])
    for c in ("sanandres", "naica", "chih", "juarez"):
        st.state(c, active=True)
    st.state("route", active=True, line=chain(S1))
    st.put("villa", start=list(SANANDRES), at=list(NAICA), move="march")
    conj(st)

    st.step("juarez1911", "Ciudad Juárez falls", "Apr – May 1911",
            """Fearing American intervention, Madero ordered his officers to lift the siege of the border city of
            Ciudad Juárez. Villa and Pascual Orozco attacked instead and took the city after two days of fighting.
            Díaz resigned on 25 May 1911 and went into exile. Madero signed the Treaty of Ciudad Juárez with the Díaz
            regime, which kept the old power structure, including the Federal Army, in place. Villa later said that
            at a banquet in Ciudad Juárez after the victory he told Madero, "You, sir, have destroyed the
            revolution.\"""",
            date=when(1911, 4, end=(1911, 5)), camera={"center": [-106.2, 30.4], "zoom": 5.6},
            entities=[ent(*MEXICO, role="country in revolt", show=True)])
    st.state("route", line=chain(S1))
    st.put("villa", at=list(JUAREZ), move="march", via=[list(CHIH)], mlabel="To Ciudad Juárez")
    conj(st)

    st.step("orozco", "Against Orozco, then prison", "1912",
            """Madero refused to hand seized hacienda land to the revolutionary soldiers, and once elected president in
            November 1911 he relied on the old power structure. When Orozco rebelled in March 1912,
            Villa answered González's call and rode for Madero again. With 400 cavalry he took Parral from the
            Orozquistas and joined General Victoriano Huerta's Federal Army at Torreón. Huerta accused him of
            stealing a horse and ordered him shot. Madero's brothers saved him, and he was sent to prison in Mexico
            City. He escaped on Christmas Day 1912 and crossed into the United States near Nogales, Arizona, on
            2 January 1913.""",
            date=when(1912, 3, end=(1913, 1)), camera={"center": [-104.5, 28.0], "zoom": 4.8},
            entities=[ent("Victoriano Huerta", "Q299168", role="Federal general"),
                      ent("Francisco Madero", "Q216766", role="president")])
    st.state("parral", active=True)
    st.state("torreon", active=True)
    st.state("route", line=chain(S1, S2))
    st.put("villa", at=list(TORREON), move="march", via=[list(NAICA), list(PARRAL)])
    conj(st)

    st.step("exile", "Exile in El Paso", "Jan – Apr 1913",
            """From El Paso, Villa tried through Abraham González to warn Madero of the coming coup, without success.
            Madero was murdered in February 1913 and Huerta became president. In March Huerta had González, the
            governor of Chihuahua and Villa's mentor, murdered; Villa later recovered his remains and gave his friend
            a proper funeral in Chihuahua. In response, Sonora and Coahuila raised militias in revolt and rebel bands
            appeared across the country. In April Villa crossed back into Mexico with just seven men, some mules and
            limited supplies.""",
            date=when(1913, 1, end=(1913, 4)), camera={"center": [-107.6, 30.6], "zoom": 5.0},
            entities=[ent("Victoriano Huerta", "Q299168", role="usurping president"),
                      ent("Abraham González", "Q2104242", role="murdered governor"),
                      ent(*USA, role="refuge across the border", show=True)])
    st.put("villa", at=list(ELPASO), move="march", via=[list(MEXCITY), list(NOGALES)], mlabel="Prison and escape")
    conj(st)

    st.step("guadalupe", "The Division of the North", "Mar – Oct 1913",
            """Venustiano Carranza, governor of Coahuila, refused to recognise Huerta and proclaimed the Plan of
            Guadalupe, creating the Constitutionalist Army. Villa joined him, though he thought little of Carranza,
            and recruited a large force that became the Division of the North. He paid for it with forced loans on
            hacendados and train robberies, and in late September 1913 captured Torreón.""",
            date=when(1913, 3, end=(1913, 10)), camera={"center": [-105.5, 28.0], "zoom": 4.8},
            entities=[ent("Venustiano Carranza", "Q313122", role="First Chief"),
                      ent("Constitutional Army", "Q1929386", role="Constitutionalist army", show=True),
                      ent(*MEXICO, role="civil war", show=True)])
    st.state("route", line=chain(S1, S2))
    st.put("villa", at=list(TORREON), move="march", via=[list(CHIH), list(PARRAL)])
    conj(st)

    st.step("trojan", "The coal train and Tierra Blanca", "Nov 1913",
            """Three days of frontal assaults on Chihuahua city failed, and on 12 November Villa ordered a retreat.
            Pulling back, his men seized a coal train at El Sauz, telegraphed Juárez that the line was blown up and
            were ordered to bring the train back. Two thousand of them hid in the cars and entered Ciudad Juárez
            around 2 a.m. on 15 November, and most of the Federal garrison surrendered by about 5 a.m. Villa then won
            what he considered his most spectacular victory at Tierra Blanca, a railway station about 30 km south of
            Juárez, on 23 and 24 November, and Chihuahua city fell. The American writer Ambrose Bierce rode with the
            army, saw the battle at Tierra Blanca and vanished on or after December 1913.""",
            date=when(1913, 11, end=(1913, 12)), camera={"center": [-106.3, 29.9], "zoom": 5.4},
            entities=[ent("Battle of Ciudad Juárez (1913)", "Q104845142", role="Villa's coal-train coup"),
                      ent(*MEXICO, role="civil war", show=True)])
    st.state("tierra", active=True)
    st.state("route", line=chain(S1, S2, S3))
    st.put("villa", at=list(CHIH), move="march", via=[list(CHIH), list(JUAREZ), list(TIERRA)], mlabel="Juárez, Tierra Blanca, Chihuahua")
    conj(st)

    st.step("governor", "Governor of Chihuahua", "Dec 1913 – Mar 1914",
            """Local commanders elected Villa provisional governor of Chihuahua against Carranza's wishes. He printed
            currency, forced loans, took gold from the banks and seized hacienda lands, whose income paid for the war
            and for pensions to people who had lost family members in the revolution. He promised land to veterans and built roads, bridges and water
            systems. After four weeks he stepped aside at Carranza's suggestion. The money bought arms, horses and
            mobile hospital trains, and a rebuilt railroad south, and Ojinaga fell to the army.""",
            date=when(1913, 12, end=(1914, 3)), camera={"center": [-105.7, 29.0], "zoom": 5.0},
            entities=[ent(*MEXICO, role="Chihuahua held by Villa", show=True),
                      ent("Venustiano Carranza", "Q313122", role="First Chief")])
    st.state("ojinaga", active=True)
    st.state("villazone", active=True)
    st.state("route", line=chain(S1, S2, S3, S3B))
    st.put("villa", at=list(OJINAGA), move="march", via=[list(CHIH)])
    conj(st)

    st.step("south", "South to Torreón and Saltillo", "Spring 1914",
            """With the railroad rebuilt, the Division of the North drove south and beat the Federal Army at Gómez
            Palacio and Torreón. Carranza then ordered Villa to turn aside and take Saltillo, threatening to cut off
            his coal. This was widely seen as a ploy to let Obregón's forces, driving in from the west, take Mexico
            City first. Each day of delay cost
            thousands of pesos, since Villa's men were paid a peso a day. Villa complied, took Saltillo and handed
            the land to Carranza, who refused any compromise.""",
            date=when(1914, 3, end=(1914, 6)), camera={"center": [-103.0, 26.5], "zoom": 5.0},
            entities=[ent("Venustiano Carranza", "Q313122", role="First Chief"),
                      ent("Álvaro Obregón", "Q217498", role="Carranza's general in the west")])
    st.state("saltillo", active=True)
    st.state("route", line=chain(S1, S2, S3, S3B, S4, S5))
    st.put("villa", at=list(SALTILLO), move="march", via=[list(CHIH), list(TORREON)])
    conj(st)

    st.step("zacatecas", "Zacatecas", "23 June 1914",
            """Carranza next ordered 5,000 of Villa's men to Zacatecas, a railway hub and silver centre where Federal
            artillery had already beaten off another Constitutionalist attack. Villa resigned, most of the
            revolutionary generals rallied behind him, Felipe Ángeles and his staff talked him into withdrawing the
            resignation, and the Division of the North attacked in defiance of Carranza. Fighting up steep slopes, it
            defeated a Federal force estimated at 7,000 to 15,000, most likely 12,000, and killed thousands of the
            defenders in the single bloodiest battle of the Revolution. Huerta resigned and left the country in mid-July.""",
            date=when(1914, 6, 23), camera={"center": [-102.6, 23.8], "zoom": 5.4},
            entities=[ent("Battle of Zacatecas", "Q1848264", role="Villa's decisive victory"),
                      ent("Victoriano Huerta", "Q299168", role="defeated president")])
    st.state("villazone", active=False)
    st.state("zacatecas", active=True, state="captured", by="villa")
    st.state("route", line=chain(S1, S2, S3, S3B, S4, S5, S6))
    st.put("villa", at=list(ZACATECAS), move="march", via=[list(TORREON), [-103.7, 24.85], [-102.87, 23.17]])
    conj(st)

    st.step("convention", "The Convention and Mexico City", "Aug 1914 – Jan 1915",
            """The American embargo and a lack of coal stopped Villa short of the capital, and Carranza entered Mexico
            City first in August 1914. Obregón failed to reconcile the two men. The Convention of Aguascalientes
            made Eulalio Gutiérrez interim president and rejected Carranza as First Chief, and Villa and Zapata
            joined forces as the Army of the Convention. Carranza and Obregón withdrew to Veracruz, and the allies
            held Mexico City, but Carranza kept the states of Veracruz and Tamaulipas, with Mexico's two largest
            ports, and collected more revenue than Villa. Villa left the capital in 1915 after incidents involving
            his troops.""",
            date=when(1914, 8, end=(1915, 1)), camera={"center": [-101.5, 21.5], "zoom": 5.0},
            entities=[ent("Emiliano Zapata", "Q41718", role="Villa's ally in the south"),
                      ent("Venustiano Carranza", "Q313122", role="rival First Chief"),
                      ent("Mexico City", "Q1489", role="the capital")])
    st.state("aguas", active=True)
    st.state("mexcity", active=True)
    st.state("route", line=chain(S1, S2, S3, S3B, S4, S5, S6, S7))
    st.put("villa", at=list(MEXCITY), move="march", via=[list(AGUASCAL), [-101.7, 21.1], list(CELAYA), [-99.9, 19.9]])
    conj(st)

    st.step("celaya", "Celaya and Trinidad", "Apr – Jul 1915",
            """Carranza sent Obregón north to meet Villa in the Bajío, where Obregón chose the ground and dug in with
            trenches, barbed wire and machine guns. At Celaya, fought from 6 to 15 April 1915, Villa kept to massed
            cavalry charges and his army was beaten badly. At Trinidad, near León, from 29 April to 5 June, he lost
            again, and a further meeting at Aguascalientes in July sealed the Constitutionalists' victory. Villa
            ceased to be a force to contend with on a national scale.""",
            date=when(1915, 4, end=(1915, 7)), camera={"center": [-101.8, 22.0], "zoom": 5.0},
            entities=[ent("Battle of Celaya", "Q8244123", role="Obregón's victory"),
                      ent("Álvaro Obregón", "Q217498", role="Carranza's general")])
    st.state("celaya", active=True, state="contested")
    st.put("obregon", at=list(CELAYA))
    st.state("route", line=chain(S1, S2, S3, S3B, S4, S5, S6, S7, S8))
    st.put("villa", at=list(CELAYA), move="march", via=[list(MEXCITY)])
    conj(st)

    st.step("sonora", "The gamble in Sonora", "Oct – Nov 1915",
            """In October 1915 Villa crossed the Sierra Madre into Sonora, the main stronghold of Obregón and
            Carranza's armies, hoping to crush Carranza's regime there; his officer Rodolfo Fierro was killed during
            the crossing. That month the United States recognised Carranza, and President Wilson let about 3,500
            Carrancista troops cross American territory to reinforce Agua Prieta. In Villa's night attack on the
            town on 1 November, searchlights lit his cavalry for the machine guns of Plutarco Elías Calles, and the
            attack was repulsed. Most accounts put the searchlights on the Mexican side of the border, but Villa
            believed they were on the American side and blamed Wilson for his defeat. About 1,500 of his survivors took
            Carranza's amnesty, and only some 200 men stayed with him.""",
            date=when(1915, 10, end=(1915, 11)), camera={"center": [-107.5, 30.0], "zoom": 5.4},
            entities=[ent("Second Battle of Agua Prieta", "Q7443066", role="the repulse"),
                      ent("Plutarco Elías Calles", "Q315066", role="Carrancista commander"),
                      ent(*USA, role="recognised Carranza", show=True)])
    st.hide("obregon")
    st.state("aguaprieta", active=True, state="contested")
    st.state("casas", active=True)
    st.state("route", line=chain(S1, S2, S3, S3B, S4, S5, S6, S7, S8, S9, S10))
    st.put("villa", start=list(CELAYA), at=list(AGUAPRIETA), move="march", via=[list(AGUASCAL), list(ZACATECAS), list(TORREON), list(CHIH), list(CASAS), [-108.8, 30.6]])
    st.put("carr", start=list(AGUAPRIETA), at=list(AGUAPRIETA))
    conj(st)

    st.step("columbus", "The Columbus raid", "9 March 1916",
            """Lacking supplies, money and munitions, Villa camped his men outside Palomas, three miles south of
            Columbus, New Mexico, and crossed the border around midnight. The raiders attacked at 4:15 a.m. on
            9 March 1916, while Villa watched most of the fight from Cootes Hill above the town. His motives were
            never established with certainty; those given include his need for supplies, American recognition of
            Carranza, defective cartridges bought in the United States, reprisal for Agua Prieta and, some historians
            believe, his concern over American interference in Mexico. The raiders looted and burned houses and
            shops and seized horses, mules and arms, but a detachment of the 13th Cavalry drove them back into Mexico
            with heavy losses.""",
            date=when(1916, 3, 9), camera={"center": [-107.7, 31.2], "zoom": 6.0},
            entities=[ent("Battle of Columbus", "Q2488483", role="the raid"),
                      ent(*USA, role="target of the raid", show=True)])
    st.hide("carr")
    st.state("columbus", active=True, state="contested")
    st.state("route", line=chain(S1, S2, S3, S3B, S4, S5, S6, S7, S8, S9, S10, S11, S12))
    st.put("villa", start=list(AGUAPRIETA), at=list(COLUMBUS), move="march", via=[[-108.8, 30.6], list(CASAS), [-107.7, 31.1]])
    st.put("raiders", start=list(CASAS), at=list(COLUMBUS), move="attack", via=[[-107.7, 31.1]])
    conj(st)

    st.step("punitive", "The Punitive Expedition", "Mar 1916 – early 1917",
            """President Wilson sent 5,000 U.S. Army soldiers under General Frederick Funston, who oversaw General
            John Pershing's pursuit of Villa through Mexico, and the force used trucks and aircraft for the first
            time in U.S. Army history. On 29 March 1916 men of the 7th Cavalry charged Villistas at Guerrero, the
            expedition's first clash with Villa's rebels, and routed them, though most of the defenders,
            Villa among them, got away. Carranza's government and the Mexican population opposed the incursion.
            Villa eluded the troops until they withdrew early in 1917, though 190 of his men were killed during the
            expedition.""",
            date=when(1916, 3, 15, end=(1917, 2)), camera={"center": [-107.4, 29.9], "zoom": 5.8},
            entities=[ent("Battle of Guerrero", "Q4871160", role="the expedition's first clash with Villa's rebels"),
                      ent("Woodrow Wilson", "Q34296", role="president who ordered the expedition"),
                      ent(*USA, role="invading force", show=True),
                      ent(*MEXICO, role="invaded; Carranza opposed it", show=True)])
    st.state("guerrero", active=True, state="contested")
    st.state("expzone", active=True)
    st.state("route", line=chain(S1, S2, S3, S3B, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13))
    st.hide("raiders")
    st.put("punitive", start=list(COLUMBUS), at=list(GUERRERO), move="march", via=[list(CASAS)])
    st.put("villa", at=list(GUERRERO), move="march", via=[list(CASAS)])
    conj(st)

    st.step("juarez1919", "Guerrilla years and the last raid", "1917 – Nov 1919",
            """With no army left, Villa became a guerrilla leader in Chihuahua while Carranza turned to Zapata in the
            south. By 1918 Villa had gathered several hundred men again; his bands took Parral and several smaller
            towns but left Chihuahua city, with its large garrison, alone. His last major battle was the attack on
            Ciudad Juárez on 15 June 1919. Villista sniping into El Paso drew American troops across the border, and
            they routed the Villistas. A siege of Ascención in Durango followed and failed, and Villa's
            second-in-command Martín López was killed in the fighting. After the Juárez raid Felipe Ángeles left
            Villa's small force; Carranza's forces captured him and executed him on 26 November 1919.""",
            date=when(1917, 3, end=(1919, 11)), camera={"center": [-106.8, 30.0], "zoom": 5.4},
            entities=[ent("Battle of Ciudad Juárez (1919)", "Q4870753", role="Villa's last major battle"),
                      ent(*USA, role="troops entered the fight", show=True)])
    st.hide("punitive")
    st.state("expzone", active=False)
    st.state("route", line=chain(S1, S2, S3, S3B, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14))
    st.put("villa", at=list(JUAREZ), move="march", via=[list(PARRAL)])
    conj(st)

    st.step("canutillo", "Peace and Canutillo", "May – Jul 1920",
            """On 21 May 1920 Carranza was assassinated by supporters of Álvaro Obregón. Villa telegraphed interim
            president Adolfo de la Huerta on 22 July, recognised his government and asked for amnesty, and six days
            later the two met and negotiated a peace. Villa retired from fighting in return for a 25,000-acre
            hacienda at Canutillo, just outside Parral. The last 200 loyal veterans settled there with him on a
            government pension, and the 50 men left in his small cavalry were allowed to serve as his bodyguard.""",
            date=when(1920, 5, end=(1920, 7)), camera={"center": [-106.0, 27.8], "zoom": 5.6},
            entities=[ent("Adolfo de la Huerta", "Q137865", role="interim president"),
                      ent("Hidalgo del Parral", "Q771214", role="town near Canutillo"),
                      ent(*MEXICO, role="at peace with Villa", show=True)])
    st.state("canutillo", active=True, state="founded")
    st.state("route", line=chain(S1, S2, S3, S3B, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15))
    st.put("villa", at=list(CANUTILLO), move="march", via=[list(CHIH)])
    conj(st)

    features = [
        city("sanandres", SANANDRES, "San Andrés", name="San Andrés", kind="town"),
        city("naica", NAICA, "Naica", name="Naica", kind="town"),
        city("chih", CHIH, "Chihuahua", name="Chihuahua", kind="city"),
        city("juarez", JUAREZ, "Ciudad Juárez", name="Ciudad Juárez", qid="Q26590", kind="city"),
        city("parral", PARRAL, "Parral", name="Parral", qid="Q771214", kind="city"),
        city("torreon", TORREON, "Torreón", name="Torreón", kind="city"),
        city("ojinaga", OJINAGA, "Ojinaga", name="Ojinaga", kind="town"),
        city("saltillo", SALTILLO, "Saltillo", name="Saltillo", kind="city"),
        city("zacatecas", ZACATECAS, "Zacatecas", name="Zacatecas", kind="city"),
        city("aguas", AGUASCAL, "Aguascalientes", name="Aguascalientes", kind="city"),
        city("mexcity", MEXCITY, "Mexico City", name="Mexico City", qid="Q1489", kind="city"),
        city("casas", CASAS, "Casas Grandes", name="Casas Grandes", kind="town"),
        city("columbus", COLUMBUS, "Columbus, New Mexico", name="Columbus, New Mexico", qid="Q1112742", kind="town"),
        site("tierra", TIERRA, "Tierra Blanca, Nov 1913", "Battle of Tierra Blanca", None),
        site("celaya", CELAYA, "Celaya, Apr 1915", "Battle of Celaya", "Q8244123"),
        site("aguaprieta", AGUAPRIETA, "Agua Prieta, 1 Nov 1915", "Second Battle of Agua Prieta", "Q7443066"),
        site("guerrero", GUERRERO, "Guerrero, Mar 1916", "Battle of Guerrero", "Q4871160"),
        site("canutillo", CANUTILLO, "Canutillo hacienda", "Canutillo hacienda", None),
        march("route", "Villa's campaigns, 1910–1920", chain(S1), route_kind="campaign"),
        region("villazone", "extent", "Chihuahua under Villa, 1913–14", hull(JUAREZ, OJINAGA, CHIH, PARRAL, km=60), side="villa"),
        region("expzone", "front", "Area of the Punitive Expedition, 1916", hull(COLUMBUS, CASAS, GUERRERO, km=45), side="us"),
    ]
    return st.doc(
        schema=3, slug="pancho-villa", kind="campaign",
        entity={"name": "Pancho Villa", "wikidata": "Q192278"},
        title="Pancho Villa's campaigns across northern Mexico, 1910–1920", date_label="1910–1920", year=1910,
        period={"start": {"year": 1910, "month": 11}, "end": {"year": 1920, "month": 7}},
        camera={"center": [-105.0, 28.0], "zoom": 4.4},
        intro="""Pancho Villa began the Mexican Revolution as a Chihuahua bandit who joined Francisco Madero's rising
        against Porfirio Díaz in 1910. By 1914 he commanded the Division of the North, the most powerful army in the
        country, and had helped to break Victoriano Huerta's regime at Zacatecas. His quarrel with Venustiano
        Carranza then led to a war of the winners, in which Álvaro Obregón beat him at Celaya and Trinidad and
        Plutarco Elías Calles threw him back at Agua Prieta. Reduced to a guerrilla, he raided Columbus, New Mexico in 1916, drew a U.S. Army
        expedition into Chihuahua that never caught him, and in 1920 took amnesty and the Canutillo hacienda.""",
        outcome="""By the end of 1915 the Division of the North was finished as a major military force, and Villa's
        guerrilla war ended with the amnesty of July 1920. Carranza was dead, Adolfo de la Huerta was interim
        president, and Villa retired near Parral.""",
        uncertainty="""Route lines are reconstructions along railways and roads. San Andrés and the Canutillo
        hacienda are placed by estimate, Tierra Blanca station from its stated distance of about 30 km south of
        Ciudad Juárez. The regions are hulls around named towns. Villa's escape
        from prison is dated to Christmas Day 1912 in one account and to November 1912 in another. At Zacatecas
        the Federal dead are put at about 7,000, with 5,000 wounded, or at 6,000 to 7,000. Accounts date Huerta's departure to 14 or 15 July
        1914. Villa's losses at Celaya are given as 4,000 killed and 6,000 captured, or as 6,000
        killed, 6,500 captured and 5,000 wounded; estimates vary widely, as Villa tried to soften the blow of his
        defeat. The Columbus raiders are given as nearly 100 or as 484 men; Maud Hawk Wright, a captive, said
        Villa came with 1,500 men and attacked with about 600. One account gives eighteen Americans and about 80
        Villistas killed there; another cites official reports of 8, 10 or 11 soldiers and 7 or 8 civilians dead,
        and gives 90 to 170 Villista dead. The haul is given as 100 horses and mules, or, as Villa proclaimed it,
        over 300 rifles and shotguns, 80 horses and 30 mules. The Punitive Expedition withdrew in February 1917 by one account and in
        January by another. One account has Villa surrender to the Carrancistas by August 1920 and places
        Canutillo in Durango, near the Chihuahua border.""",
        legend=[{"swatch": "#b91c1c", "label": "Villa's route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Area under Villa", "style": "fill"},
                {"swatch": "#2563eb", "label": "U.S. Punitive Expedition area", "style": "fill"}],
        sources=[{"title": "Pancho Villa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Pancho_Villa", "kind": "web"},
                 {"title": "Battle of Ciudad Juárez (1913) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Ciudad_Ju%C3%A1rez_(1913)", "kind": "web"},
                 {"title": "Battle of Zacatecas (1914) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Zacatecas_(1914)", "kind": "web"},
                 {"title": "Battle of Celaya — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Celaya", "kind": "web"},
                 {"title": "Second Battle of Agua Prieta — Wikipedia", "url": "https://en.wikipedia.org/wiki/Second_Battle_of_Agua_Prieta", "kind": "web"},
                 {"title": "Battle of Columbus — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Columbus_(1916)", "kind": "web"},
                 {"title": "Battle of Guerrero — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Guerrero", "kind": "web"},
                 {"title": "Battle of Ciudad Juárez (1919) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Ciudad_Ju%C3%A1rez_(1919)", "kind": "web"}],
        sides=[{"id": "villa", "name": "Villistas (Division of the North)", "color": "#b91c1c"},
               {"id": "carr", "name": "Carranza's Constitutionalists", "color": "#16a34a"},
               {"id": "us", "name": "United States Army", "color": "#2563eb",
                "polity": {"name": USA[0], "wikidata": USA[1]}}],
        units=[{"id": "villa", "side": "villa", "kind": "army", "label": "Villa and the Division of the North"},
               {"id": "raiders", "side": "villa", "kind": "group", "label": "Columbus raiders"},
               {"id": "obregon", "side": "carr", "kind": "army", "label": "Obregón's army"},
               {"id": "carr", "side": "carr", "kind": "army", "label": "Calles's garrison"},
               {"id": "punitive", "side": "us", "kind": "expedition", "label": "Pershing's Punitive Expedition"}],
        features=features,
    )
