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
TIERRA = (-106.45, 30.35)         # conjectural: Tierra Blanca station on the Chihuahua-Juárez railway
CASAS = (-107.956, 30.377)        # OSM Casas Grandes
AGUAPRIETA = (-109.546, 31.327)   # OSM
COLUMBUS = (-107.641, 31.831)     # Q1112742 P625
GUERRERO = (-107.486, 28.548)     # Q4871160 P625
ASCENSION = (-107.997, 31.091)    # OSM (the sources say "Ascención, Durango"; the town of that name is in Chihuahua)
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
S14 = [GUERRERO, CHIH, ASCENSION]
S15 = [ASCENSION, JUAREZ, CHIH, PARRAL]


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
            Díaz resigned on 25 May 1911 and went into exile. Madero then signed the Treaty of Ciudad Juárez, which
            kept the old power structure and the Federal Army in place, and Villa was left to wonder what the
            revolution had won him.""",
            date=when(1911, 4, end=(1911, 5)), camera={"center": [-106.2, 30.4], "zoom": 5.6},
            entities=[ent(*MEXICO, role="country in revolt", show=True)])
    st.state("route", line=chain(S1))
    st.put("villa", at=list(JUAREZ), move="march", via=[list(CHIH)], mlabel="To Ciudad Juárez")
    conj(st)

    st.step("orozco", "Against Orozco, then prison", "1912",
            """Madero was elected in November 1911 and refused land to his veterans. When Orozco rebelled in March 1912,
            Villa answered González's call and rode for Madero again. With 400 cavalry he took Parral from the
            Orozquistas and joined General Victoriano Huerta's Federal Army at Torreón. Huerta accused him of
            stealing a horse and ordered him shot. Madero's brothers saved him, and he was sent to prison in Mexico
            City. He escaped on Christmas Day 1912 and crossed the border near Nogales on 2 January 1913.""",
            date=when(1912, 3, end=(1913, 1)), camera={"center": [-104.5, 28.0], "zoom": 4.8},
            entities=[ent("Victoriano Huerta", "Q299168", role="Federal general"),
                      ent("Francisco Madero", "Q216766", role="president")])
    st.state("parral", active=True)
    st.state("torreon", active=True)
    st.state("route", line=chain(S1, S2))
    st.put("villa", at=list(TORREON), move="march", via=[list(NAICA), list(PARRAL)])
    conj(st)

    st.step("exile", "Exile in El Paso", "Jan – Mar 1913",
            """In the United States, Villa watched the Ten Tragic Days from El Paso. Madero was murdered in February
            1913 and Huerta made himself president. In March he had Abraham González killed, the governor of
            Chihuahua and Villa's mentor. Villa had no army and no money. He later recovered González's remains and
            buried his friend in Chihuahua, and the murders turned the north against
            Huerta.""",
            date=when(1913, 1, end=(1913, 3)), camera={"center": [-106.4, 30.6], "zoom": 5.4},
            entities=[ent("Victoriano Huerta", "Q299168", role="usurping president"),
                      ent("Abraham González", "Q2104242", role="murdered governor"),
                      ent(*USA, role="refuge across the border", show=True)])
    st.put("villa", at=list(JUAREZ), move="march", via=[list(MEXCITY), list(CHIH)], mlabel="Prison and escape")
    conj(st)

    st.step("guadalupe", "The Division of the North", "Mar – Oct 1913",
            """Venustiano Carranza, governor of Coahuila, refused to recognise Huerta and proclaimed the Plan of
            Guadalupe, creating the Constitutionalist Army. Villa joined him, though he thought little of Carranza,
            and recruited a large force that became the Division of the North. He paid for it with forced loans on
            hacendados and train robberies, and in late September 1913 captured Torreón. His assault on Chihuahua
            city failed after three days of frontal attacks.""",
            date=when(1913, 3, end=(1913, 10)), camera={"center": [-105.5, 28.0], "zoom": 4.8},
            entities=[ent("Venustiano Carranza", "Q313122", role="First Chief"),
                      ent("Constitutional Army", "Q1929386", role="Constitutionalist army", show=True),
                      ent(*MEXICO, role="civil war", show=True)])
    st.state("route", line=chain(S1, S2))
    st.put("villa", at=list(TORREON), move="march", via=[list(CHIH), list(PARRAL)])
    conj(st)

    st.step("trojan", "The coal train and Tierra Blanca", "Nov 1913",
            """Pulling back from Chihuahua, Villa's men seized a coal train, telegraphed Juárez that the line was
            blown up and were ordered to bring the train home. Two thousand of them hid in the cars and entered Ciudad
            Juárez around 2 a.m. on 15 November, and the Federal garrison surrendered by morning. Villa then won
            what he called his finest victory at Tierra Blanca on 23 and 24 November, and Chihuahua city fell. The
            American writer Ambrose Bierce rode with the army and vanished after December 1913.""",
            date=when(1913, 11, end=(1913, 12)), camera={"center": [-106.3, 29.9], "zoom": 5.4},
            entities=[ent("Battle of Ciudad Juárez (1913)", "Q104845142", role="Villa's coal-train coup"),
                      ent(*MEXICO, role="civil war", show=True)])
    st.state("tierra", active=True)
    st.state("route", line=chain(S1, S2, S3))
    st.put("villa", at=list(CHIH), move="march", via=[list(JUAREZ), list(TIERRA)], mlabel="Juárez, Tierra Blanca, Chihuahua")
    conj(st)

    st.step("governor", "Governor of Chihuahua", "Dec 1913 – Mar 1914",
            """Local commanders elected Villa provisional governor of Chihuahua against Carranza's wishes. He printed
            currency, forced loans, took gold from the banks and seized hacienda lands, whose income paid for the war
            and for pensions to war widows. He promised land to veterans and built roads, bridges and water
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
            his coal. The sources read this as a ploy to let Obregón reach Mexico City first. Each day of delay cost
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
            """Carranza next ordered 5,000 of Villa's men to Zacatecas, a railway hub and silver centre that Federal
            artillery had already held against another Constitutionalist attack. Villa resigned, his generals rallied
            behind him, Felipe Ángeles and his staff talked him out of it, and the Division of the North stormed the
            hills on its own. It beat a force of 12,000 Federals and, by the sources' figures, killed about 7,000 of
            them: the bloodiest battle of the revolution. Huerta left the country on 14 July.""",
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
            held Mexico City. Villa left it in 1915 after incidents involving his troops.""",
            date=when(1914, 8, end=(1915, 1)), camera={"center": [-101.5, 21.5], "zoom": 5.0},
            entities=[ent("Emiliano Zapata", "Q41718", role="Villa's ally in the south"),
                      ent("Venustiano Carranza", "Q313122", role="rival First Chief"),
                      ent("Mexico City", "Q1489", role="the capital")])
    st.state("aguas", active=True)
    st.state("mexcity", active=True)
    st.state("route", line=chain(S1, S2, S3, S3B, S4, S5, S6, S7))
    st.put("villa", at=list(MEXCITY), move="march", via=[list(AGUASCAL), [-101.7, 21.1], list(CELAYA), [-99.9, 19.9]])
    conj(st)

    st.step("celaya", "Celaya and Trinidad", "Apr – Jun 1915",
            """Carranza sent Obregón north to meet Villa in the Bajío. At Celaya, fought from 6 to 15 April 1915,
            Villa's army was beaten badly, with about 4,000 killed and 6,000 captured. At Trinidad, from 29 April to
            5 June, he lost again. The Division of the North was broken in the field, and Carranza held the two
            ports of Veracruz and Tamaulipas and their revenue. Villa fell back toward Chihuahua.""",
            date=when(1915, 4, end=(1915, 6)), camera={"center": [-101.8, 22.0], "zoom": 5.0},
            entities=[ent("Battle of Celaya", "Q8244123", role="Obregón's victory"),
                      ent("Álvaro Obregón", "Q217498", role="Carranza's general")])
    st.state("celaya", active=True, state="contested")
    st.put("obregon", at=list(CELAYA))
    st.state("route", line=chain(S1, S2, S3, S3B, S4, S5, S6, S7, S8))
    st.put("villa", at=list(CELAYA), move="march", via=[list(MEXCITY)])
    conj(st)

    st.step("sonora", "The gamble in Sonora", "Oct – Nov 1915",
            """After Celaya and Trinidad, Villa led his remaining army north and crossed into Sonora, Obregón's
            stronghold, hoping to crush Carranza's regime there. His officer Rodolfo Fierro was killed during the
            crossing. At Agua Prieta on 1 November 1915 Plutarco Elías Calles repulsed the attack. Villa believed
            the Americans had helped the defenders across the border from Douglas. About 1,500 of his survivors
            took Carranza's amnesty, and only some 200 men stayed. The United States recognised Carranza.""",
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
            """Hunted and short of equipment, Villa sent nearly 100 men across the border to attack Columbus, New
            Mexico, on 9 March 1916. The sources give several motives: the need for supplies, American recognition
            of Carranza, bad cartridges bought in the United States and a belief in American meddling. The raiders
            attacked a detachment of the 13th Cavalry, burned the town and took about 100 horses and mules. Eighteen
            Americans and about 80 Villistas died.""",
            date=when(1916, 3, 9), camera={"center": [-107.7, 31.2], "zoom": 6.0},
            entities=[ent("Battle of Columbus", "Q2488483", role="the raid"),
                      ent(*USA, role="target of the raid", show=True)])
    st.hide("carr")
    st.state("columbus", active=True, state="captured", by="villa")
    st.state("route", line=chain(S1, S2, S3, S3B, S4, S5, S6, S7, S8, S9, S10, S11, S12))
    st.put("villa", start=list(AGUAPRIETA), at=list(CASAS), move="march", via=[[-108.8, 30.6]])
    st.put("raiders", start=list(CASAS), at=list(COLUMBUS), move="attack", via=[[-107.7, 31.1]])
    conj(st)

    st.step("punitive", "The Punitive Expedition", "Mar 1916 – Feb 1917",
            """President Wilson sent soldiers under General Pershing into Mexico, with 5,000 men under General Funston
            supervising, and the force used trucks and aircraft for the first time in U.S. Army history. In late
            March 1916 men of the 7th Cavalry charged Villistas at Guerrero, the first clash with Villa's rebels and
            a rout for the Mexicans. Carranza's government and most Mexicans opposed the invasion. Villa eluded the
            column until the troops withdrew in February 1917, though about 190 of his men were killed.""",
            date=when(1916, 3, 15, end=(1917, 2)), camera={"center": [-107.4, 29.9], "zoom": 5.8},
            entities=[ent("Battle of Guerrero", "Q4871160", role="first clash with Villa's rebels"),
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

    st.step("juarez1919", "Guerrilla years and the last raid", "1917 – Jun 1919",
            """With no army left, Villa became a guerrilla leader in Chihuahua while Carranza turned to Zapata in the
            south. Felipe Ángeles left Villa's small force and was captured and executed on 26 November 1919. Villa's
            last major battle was the attack on Ciudad Juárez on 15 June 1919. American troops from El Paso
            joined in against the Villistas, and he retreated. A siege of Ascensión failed, and his second-in-command
            Martín López died in the fighting.""",
            date=when(1917, 3, end=(1919, 11)), camera={"center": [-106.8, 30.0], "zoom": 5.4},
            entities=[ent("Battle of Ciudad Juárez (1919)", "Q4870753", role="Villa's last major battle"),
                      ent(*USA, role="troops entered the fight", show=True)])
    st.hide("punitive")
    st.state("expzone", active=False)
    st.state("ascension", active=True)
    st.state("route", line=chain(S1, S2, S3, S3B, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14))
    st.put("villa", at=list(ASCENSION), move="march", via=[list(CHIH)])
    conj(st)

    st.step("canutillo", "Peace and Canutillo", "May – Jul 1920",
            """On 21 May 1920 Carranza was murdered by supporters of Álvaro Obregón. Villa telegraphed interim
            president Adolfo de la Huerta on 22 July, recognised his government and asked for amnesty, and six days
            later the two met. Villa laid down his arms in return for a 25,000-acre hacienda at Canutillo near Parral.
            About 200 loyal veterans settled with him on a pension, and 50 of them stayed as his bodyguard.""",
            date=when(1920, 5, end=(1920, 7)), camera={"center": [-106.0, 27.8], "zoom": 5.6},
            entities=[ent("Adolfo de la Huerta", "Q137865", role="interim president"),
                      ent("Hidalgo del Parral", "Q771214", role="town near Canutillo"),
                      ent(*MEXICO, role="at peace with Villa", show=True)])
    st.state("canutillo", active=True, state="founded")
    st.state("route", line=chain(S1, S2, S3, S3B, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15))
    st.put("villa", at=list(CANUTILLO), move="march", via=[list(JUAREZ), list(CHIH)])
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
        city("ascension", ASCENSION, "Ascensión", name="Ascensión", kind="town"),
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
        Carranza then led to a war of the winners, in which Álvaro Obregón beat him at Celaya, Trinidad and, by
        proxy, Agua Prieta. Reduced to a guerrilla, he raided Columbus, New Mexico in 1916, drew a U.S. Army
        expedition into Chihuahua that never caught him, and in 1920 took amnesty and the Canutillo hacienda.""",
        outcome="""Villa's army was destroyed by 1915 and his guerrilla war ended with the amnesty of July 1920. Carranza
        was dead, Obregón's group held power, and Villa retired to a hacienda near Parral.""",
        uncertainty="""All route lines follow railways and roads as a reconstruction, not recorded marches, and the
        waypoints between towns are approximate. The Tierra Blanca site, San Andrés and the Canutillo hacienda are
        placed by estimate. The Wikidata point for the Battle of Columbus lies about 60 km east of the town and is
        not used. The regions are hulls around named towns, not recorded frontiers. The sources name Ascensión as
        'Ascención, Durango' while the town of that name is in Chihuahua.  Casualty figures are the articles' own and vary by
        historian.""",
        legend=[{"swatch": "#b91c1c", "label": "Villa's route (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "Area under Villa", "style": "fill"},
                {"swatch": "#2563eb", "label": "U.S. Punitive Expedition area", "style": "fill"}],
        sources=[{"title": "Pancho Villa — Wikipedia", "url": "https://en.wikipedia.org/wiki/Pancho_Villa", "kind": "web"},
                 {"title": "Battle of Ciudad Juárez (1913) — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Ciudad_Ju%C3%A1rez_(1913)", "kind": "web"},
                 {"title": "Battle of Columbus — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Columbus_(1916)", "kind": "web"}],
        sides=[{"id": "villa", "name": "Villistas (Division of the North)", "color": "#b91c1c",
                "polity": {"name": MEXICO[0], "wikidata": MEXICO[1]}},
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
