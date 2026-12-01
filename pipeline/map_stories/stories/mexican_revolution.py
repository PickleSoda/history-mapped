"""Mexican Revolution, 1910-1920 - map story builder (schema 3, war).
Sources: Mexican Revolution (Q214426); Battle of Zacatecas (1914); Pancho Villa Expedition; First Battle of Ciudad Juarez.
Anchors: cities from OSM/Wikidata points (places); Celaya from its town point.
Reconstructed: every army march, the Morelos and northern areas of control, the Columbus-Parral track, Carranza's flights.

SUPPORT:
revolt-1910: Mexican Revolution > End of the Porfiriato: November 1910 - May 1911
north-1911: Mexican Revolution > End of the Porfiriato: November 1910 - May 1911; First Battle of Ciudad Juarez > lead
diaz-falls: Mexican Revolution > End of the Porfiriato: November 1910 - May 1911; Interim presidency: May-November 1911; First Battle of Ciudad Juarez > lead
ayala-orozco: Mexican Revolution > Madero presidency: November 1911 - February 1913; Huerta regime and civil war: February 1913 - July 1914
coup-1913: Mexican Revolution > A military coup overthrows Madero: 9-22 February 1913
guadalupe: Mexican Revolution > Huerta regime and civil war: February 1913 - July 1914
veracruz-1914: Mexican Revolution > Huerta regime and civil war: February 1913 - July 1914
zacatecas: Battle of Zacatecas (1914) > lead; Mexican Revolution > Meeting of the winners, then civil war: 1914-1915
aguascalientes: Mexican Revolution > Meeting of the winners, then civil war: 1914-1915
capital-1914: Mexican Revolution > Meeting of the winners, then civil war: 1914-1915
celaya: Mexican Revolution > Meeting of the winners, then civil war: 1914-1915
columbus: Mexican Revolution > Meeting of the winners, then civil war: 1914-1915; Pancho Villa Expedition > lead
zapata-1919: Mexican Revolution > Constitutionalists in power under Carranza: 1915-1920
agua-prieta: Mexican Revolution > The last successful coup: 1920
"""
from pipeline.map_stories.geo import offset
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

CHIHUAHUA = (-106.077, 28.637)
JUAREZ = (-106.483, 31.739)
MEXICO = (-99.133, 19.433)
CUERNAVACA = (-99.234, 18.922)
ANENECUILCO = (-98.981, 18.779)
CHINAMECA = (-98.998, 18.624)
VERACRUZ = (-96.138, 19.200)
TORREON = (-103.411, 25.543)
ZACATECAS = (-102.572, 22.775)
AGUAS = (-102.297, 21.880)
CELAYA = (-100.814, 20.522)
COLUMBUS = (-107.640, 31.833)
PARRAL = (-105.667, 26.929)
AGUA_PRIETA = (-109.546, 31.327)
HERMOSILLO = (-110.969, 29.095)
SALTILLO = (-100.993, 25.423)
MONTERREY = (-100.315, 25.680)
PUEBLA = (-98.198, 19.044)
MEXICALI = (-115.475, 32.639)
CUAUTLA = (-98.944, 18.816)
OJINAGA = (-104.416, 29.565)
CASAS = (-107.95, 30.37)

MEX = ("Mexico", "Q96")
R_NORTH11 = [CHIHUAHUA, (-106.2, 30.0), JUAREZ]
R_VILLA14 = [CHIHUAHUA, (-104.5, 27.0), TORREON, (-102.9, 24.2), ZACATECAS]
R_FLIGHT = [MEXICO, (-98.6, 19.2), PUEBLA, (-97.3, 19.1), VERACRUZ]
R_CELAYA = [MEXICO, (-99.6, 19.9), CELAYA]
R_VILLA15 = [MEXICO, (-100.9, 21.2), AGUAS, (-101.8, 21.2), CELAYA]
R_PUN = [COLUMBUS, CASAS, (-107.2, 28.7), (-106.3, 27.6), PARRAL]
R_FLIGHT20 = [MEXICO, (-98.6, 19.2), PUEBLA]


def build() -> dict:
    st = Story()

    st.step("revolt-1910", "The call to rise, November 1910", "October-November 1910", """
        Madero, a rich northern landowner, wrote the Plan de San Luis Potosi in October 1910 from jail. It called the Diaz presidency illegal and summoned a revolt for 20 November, under the slogan of effective voting and no re-election. The plan did not outline a major social revolution and its promises of land reform were vague, but it raised hopes among poor Mexicans. Madero's family money and an effort to win American opinion backed it. Rebellions broke out first in Morelos and then, on a larger scale, in the north, and the Federal Army proved too weak to put them down.
        """, date=when(1910, 10, end=(1910, 12)), camera={"center": [-103.0, 25.0], "zoom": 4.0},
        entities=[ent(*MEX, role="ruled by Porfirio Diaz", show=True),
                  ent("Francisco I. Madero", "Q216766", role="leader of the revolt"),
                  ent("Porfirio Díaz", "Q150688", role="president")])
    st.state("morelos", active=True, area=hull(CUERNAVACA, ANENECUILCO, CUAUTLA, km=18))
    st.state("chihuahua", active=True)
    st.put("maderistas", start=list(CHIHUAHUA), at=list(CHIHUAHUA))
    st.put("zapatistas", start=list(ANENECUILCO), at=list(ANENECUILCO))
    st.put("federales", start=list(MEXICO), at=list(MEXICO))

    st.step("north-1911", "Orozco and Villa in the north", "Winter-spring 1911", """
        In the north, Pascual Orozco and Chihuahua's governor Abraham Gonzalez built a strong force that took Chihuahua City, and Mexicali fell to rebels as well. These victories drew in Pancho Villa. Against Madero's wishes, Orozco and Villa then fought for Ciudad Juarez, opposite El Paso, besieging it in April and May. The garrison surrendered after two days of fighting. Madero's call also had effects he had not planned, such as the Magonista rising in Baja California.
        """, date=when(1911, 2, end=(1911, 5)), camera={"center": [-108.0, 30.0], "zoom": 4.6},
        entities=[ent("Pascual Orozco", "Q2722826", role="rebel commander"),
                  ent("Pancho Villa", "Q192278", role="rebel commander"),
                  ent("Ricardo Flores Magón", "Q146948", role="Magonista leader")])
    st.state("route-north11", active=True, line=chain(R_NORTH11))
    st.state("juarez-battle", active=True, state="contested")
    st.state("mexicali", active=True)
    st.put("maderistas", at=list(JUAREZ), move="march", via=[(-106.2, 30.0)])
    conj(st)

    st.step("diaz-falls", "Diaz resigns and goes into exile", "May 1911", """
        The fall of Ciudad Juarez, together with Zapata's capture of Cuautla in Morelos, persuaded Diaz that he could not defeat the rebels. He agreed to the Treaty of Ciudad Juarez, resigned, and left for exile in France. The treaty kept the Federal Army and the structure of the old regime in place. Madero called on his revolutionary fighters to lay down their arms, which Zapata's men in Morelos refused to do, and his decision to dismiss them left him politically isolated. He was elected president in October 1911.
        """, date=when(1911, 5, end=(1911, 11)), camera={"center": [-101.0, 24.0], "zoom": 4.2},
        entities=[ent(*MEX, role="Diaz era ends", show=True),
                  ent("Porfirio Díaz", "Q150688", role="resigned"),
                  ent("Francisco I. Madero", "Q216766", role="elected president")])
    st.state("juarez-battle", state="captured", by="maderistas")
    st.state("cuautla", active=True, state="captured", by="zapatistas")
    st.state("mexico-city", active=True)

    st.step("ayala-orozco", "Zapata and Orozco turn on Madero", "November 1911 - 1912", """
        Zapata, who wanted land reform, promulgated the Plan de Ayala in November 1911 and rose against President Madero. He renewed guerrilla war in Morelos, and the Federal Army sent against him failed. Orozco had expected the governorship of Chihuahua and was given command of the rurales instead; he also felt betrayed and rebelled in the north. Madero leaned increasingly on the Federal Army, the force he had kept in place and the one that would soon remove him.
        """, date=when(1911, 11, end=(1912, 12)), camera={"center": [-102.0, 24.0], "zoom": 4.2},
        entities=[ent("Emiliano Zapata", "Q41718", role="Plan de Ayala"),
                  ent("Liberation Army of the South", "Q1865323", role="Zapatista army"),
                  ent("Federal Army", "Q2939552", role="sent against both")])
    st.state("morelos", intensity=0.8)
    st.state("anenecuilco", active=True)
    st.put("federales", at=list(CUERNAVACA), start=list(MEXICO), move="march")
    st.hide("maderistas")
    st.put("orozquistas", start=list(CHIHUAHUA), at=list(CHIHUAHUA))

    st.step("coup-1913", "The coup in Mexico City", "9-22 February 1913", """
        Rebels under Felix Diaz held the Ciudadela armoury in Mexico City while General Victoriano Huerta, formally in charge of defending Madero, let them stay and built up his own political power. Bernardo Reyes was killed on the first day of open fighting. The US ambassador brokered the Pact of the Embassy between Huerta and Diaz. Madero and his vice president Pino Suarez resigned and were murdered while being moved to prison, and Huerta became president.
        """, date=when(1913, 2, end=(1913, 2)), camera={"center": [-99.13, 19.43], "zoom": 7.0},
        entities=[ent("Victoriano Huerta", "Q299168", role="seized the presidency"),
                  ent("Félix Díaz", "Q2394953", role="rebel leader"),
                  ent("Bernardo Reyes", "Q2159676", role="killed on the first day")])
    st.state("ciudadela", active=True, state="contested")
    st.state("mexico-city", state="captured", by="federales")
    st.hide("orozquistas")
    st.put("federales", at=list(MEXICO), start=list(CUERNAVACA), move="march")

    st.step("guadalupe", "Carranza's Plan of Guadalupe", "March 1913 onward", """
        Within a month of the coup rebellions spread. Coahuila's governor Venustiano Carranza issued the Plan of Guadalupe, a purely political rejection of Huerta, and called for arms. Pancho Villa answered, as did Alvaro Obregon of Sonora, and they joined the Constitutionalist Army under Carranza as First Chief. Huerta had Chihuahua's governor Abraham Gonzalez arrested and murdered. Zapata kept fighting in Morelos. The United States lifted its arms embargo for the rebels.
        """, date=when(1913, 3, end=(1913, 12)), camera={"center": [-105.0, 26.0], "zoom": 4.2},
        entities=[ent("Venustiano Carranza", "Q313122", role="First Chief"),
                  ent("Álvaro Obregón", "Q217498", role="Sonoran general"),
                  ent("Constitutional Army", "Q1929386", role="rebel army")])
    st.state("saltillo", active=True)
    st.state("hermosillo", active=True)
    st.state("north-area", active=True, area=hull(CHIHUAHUA, TORREON, HERMOSILLO, OJINAGA, km=80))
    st.put("villistas", start=list(CHIHUAHUA), at=list(CHIHUAHUA))
    st.put("obregonistas", start=list(HERMOSILLO), at=list(HERMOSILLO))
    st.put("carranza", start=list(SALTILLO), at=list(SALTILLO))

    st.step("veracruz-1914", "US forces seize Veracruz", "April 1914", """
        In April 1914 United States Marines and sailors seized and occupied the port of Veracruz. The operation began as a move to stop a German merchant ship from delivering arms to Huerta and turned into a seven-month stalemate in which 193 Mexican soldiers, 19 American servicemen and an unknown number of civilians died. The ship landed its cargo, largely American-made rifles, at a different port. President Wilson had refused to recognise Huerta from the start.
        """, date=when(1914, 4, end=(1914, 11)), camera={"center": [-97.5, 20.5], "zoom": 5.4},
        entities=[ent("Woodrow Wilson", "Q34296", role="US president"),
                  ent("Victoriano Huerta", "Q299168", role="denied recognition")])
    st.state("veracruz", active=True, state="captured", by="us")
    st.put("usforce", start=list(VERACRUZ), at=list(VERACRUZ))

    st.step("zacatecas", "Villa breaks the Federal Army at Zacatecas", "June-July 1914", """
        On 23 June 1914 Villa's Division of the North defeated the federal troops of General Luis Medina Barron at Zacatecas, the bloodiest battle of the campaign against Huerta. The victory demoralised Huerta's supporters, and he resigned on 15 July. Villa and Pablo Gonzalez had drawn up the Pact of Torreon in early July, pushing a more radical programme than Carranza's. The Federal Army was dissolved in August 1914.
        """, date=when(1914, 6, end=(1914, 8)), camera={"center": [-103.0, 24.5], "zoom": 5.2},
        entities=[ent("Pancho Villa", "Q192278", role="commander, Division of the North"),
                  ent("Federal Army", "Q2939552", role="defeated and dissolved"),
                  ent("Victoriano Huerta", "Q299168", role="resigned"),
                  ent("Pablo González Garza", "Q2562974", role="Division of the Northeast")])
    st.state("route-villa14", active=True, line=chain(R_VILLA14))
    st.state("torreon", active=True)
    st.state("zacatecas-city", active=True, state="captured", by="villistas")
    st.put("villistas", at=list(ZACATECAS), move="march", via=R_VILLA14[1:-1])
    conj(st)

    st.step("aguascalientes", "The Convention splits the victors", "October-November 1914", """
        Carranza called the revolutionary generals to Mexico City in October 1914, but his opponents moved the meeting to Aguascalientes. There the break between Carranza and Villa became definitive, and Villa emerged as the real power of the Convention. The Convention named Eulalio Gutierrez president for 20 days and declared Carranza in rebellion. Obregon, who carried the call for Carranza to resign, sided with Carranza. The victors of 1914 were now at war with each other.
        """, date=when(1914, 10, end=(1914, 11)), camera={"center": [-101.0, 22.0], "zoom": 5.4},
        entities=[ent("Venustiano Carranza", "Q313122", role="First Chief, declared in rebellion"),
                  ent("Pancho Villa", "Q192278", role="dominated the Convention"),
                  ent("Álvaro Obregón", "Q217498", role="went with Carranza")])
    st.state("aguascalientes", active=True, state="contested")
    st.state("north-area", active=False)
    st.state("mexico-city", state="captured", by="const")
    st.hide("federales")
    st.put("carranza", at=list(MEXICO), start=list(SALTILLO), move="march", via=[(-100.0, 22.5)])
    st.put("obregonistas", at=list(MEXICO), start=list(HERMOSILLO), move="march", via=[(-107.0, 25.0), (-102.0, 21.5)])
    conj(st)

    st.step("capital-1914", "Villa and Zapata in the capital", "December 1914", """
        Carranza's forces left Mexico City for Veracruz in December 1914 and Villa and Zapata, advancing separately, took the capital. The photograph of the two in the National Palace, with Villa in the presidential chair, became one of the best-known images of the Revolution. Their alliance as the Army of the Convention did not work beyond that first victory. Zapata went back to Morelos and Villa prepared to seek a decisive battle with the Constitutionalists.
        """, date=when(1914, 12, end=(1914, 12)), camera={"center": [-98.5, 19.6], "zoom": 6.0},
        entities=[ent("Emiliano Zapata", "Q41718", role="entered the capital"),
                  ent("Pancho Villa", "Q192278", role="entered the capital")])
    st.state("route-flight14", active=True, line=chain(R_FLIGHT))
    st.state("mexico-city", state="captured", by="villistas")
    st.state("veracruz", state="captured", by="const")
    st.hide("usforce")
    st.put("villistas", at=list(MEXICO), start=list(ZACATECAS), move="march", via=[(-101.5, 21.5), (-100.5, 20.5)])
    st.put("zapatistas", at=list(MEXICO), start=list(ANENECUILCO), move="march", via=[(-99.1, 19.0)])
    st.put("carranza", at=list(VERACRUZ), start=list(MEXICO), move="march", via=R_FLIGHT[1:-1])
    st.hide("obregonistas")
    conj(st)

    st.step("celaya", "Obregon beats Villa at Celaya", "6-15 April 1915", """
        The rival armies of Villa and Obregon met at Celaya in April 1915. Villa's frontal cavalry charges ran into the modern tactics of Obregon, and the Constitutionalist victory was complete. Carranza emerged as the political leader of Mexico with an army to keep him there, and Villa retreated north. The Constitutionalists held Veracruz, and the United States granted Carranza's government diplomatic recognition in October 1915, which opened the legal flow of arms.
        """, date=when(1915, 4, end=(1915, 10)), camera={"center": [-100.5, 21.0], "zoom": 6.0},
        entities=[ent("Battle of Celaya", "Q8244123", role="decisive battle", show=False),
                  ent("Álvaro Obregón", "Q217498", role="victor"),
                  ent("Pancho Villa", "Q192278", role="defeated")])
    st.state("celaya", active=True, state="contested")
    st.state("route-celaya", active=True, line=chain(R_CELAYA))
    st.put("obregonistas", start=list(MEXICO), at=list(CELAYA), move="march", via=R_CELAYA[1:-1])
    st.put("villistas", at=list(CELAYA), start=list(MEXICO), move="march", via=R_VILLA15[1:-1])
    conj(st)

    st.step("columbus", "Villa's raid and the American expedition", "March 1916 - February 1917", """
        Elements of Villa's forces raided Columbus, New Mexico, in March 1916. The United States answered with a punitive expedition, which began on 14 March, in an unsuccessful attempt to capture Villa. It located and defeated the main body of the Columbus raiders but never got Villa. The active search ended after about a month, when Carranza's troops resisted a US column at Parral. War was avoided diplomatically and the expedition stayed until February 1917.
        """, date=when(1916, 3, end=(1917, 2)), camera={"center": [-106.5, 29.5], "zoom": 5.0},
        entities=[ent("John J. Pershing", "Q272383", role="expedition commander"),
                  ent("Woodrow Wilson", "Q34296", role="ordered the expedition"),
                  ent("Pancho Villa", "Q192278", role="the target")])
    st.state("columbus", active=True, state="contested")
    st.state("parral", active=True)
    st.state("route-pun", active=True, line=chain(R_PUN))
    st.hide("obregonistas")
    st.put("villistas", at=list(CHIHUAHUA), start=list(CELAYA), move="retreat", via=[(-102.0, 23.0), (-103.4, 25.5)])
    st.state("mexico-city", state="captured", by="const")
    st.put("zapatistas", at=list(ANENECUILCO), start=list(MEXICO), move="retreat", via=[(-99.1, 19.0)])
    st.put("carranza", at=list(MEXICO), start=list(VERACRUZ), move="march", via=R_FLIGHT[1:-1][::-1])
    st.put("usforce", start=list(COLUMBUS), at=list(PARRAL), move="march", via=R_PUN[1:-1])
    conj(st)

    st.step("zapata-1919", "The death of Zapata", "April 1919", """
        Zapata remained a threat to Carranza because Morelos lies close to Mexico City, even as he lost support. Carranza sent General Pablo Gonzalez to fight his Liberating Army of the South. On 10 April 1919 Constitutionalist soldiers ambushed and killed Zapata, after their commanding officer tricked him by pretending to defect. Carranza also sent generals after Villa without success, but they captured and executed General Felipe Angeles, the one Federal Army general who had joined the revolutionaries.
        """, date=when(1919, 4, end=(1919, 4)), camera={"center": [-99.0, 18.9], "zoom": 8.0},
        entities=[ent("Emiliano Zapata", "Q41718", role="assassinated"),
                  ent("Pablo González Garza", "Q2562974", role="sent against Zapata"),
                  ent("Venustiano Carranza", "Q313122", role="ordered the killing")])
    st.state("chinameca", active=True, state="contested")
    st.hide("usforce")
    st.put("zapatistas", at=list(CHINAMECA), start=list(ANENECUILCO), move="march")
    st.state("morelos", intensity=0.4)
    conj(st)

    st.step("agua-prieta", "Agua Prieta and the fall of Carranza", "1920", """
        When Carranza tried to impose Ignacio Bonillas as his successor, the Sonoran generals Obregon, Calles and Adolfo de la Huerta rose against him in the last successful coup of the Revolution, under the Plan of Agua Prieta, proclaimed in April 1920 in the Sonoran border town of that name. Carranza left Mexico City by train toward Veracruz in May 1920, went on horseback and died in an ambush, perhaps assassinated or perhaps a suicide. The interim government negotiated Villa's surrender, and Obregon was elected president in October 1920.
        """, date=when(1920, 4, end=(1920, 12)), camera={"center": [-103.0, 24.0], "zoom": 4.2},
        entities=[ent(*MEX, role="Sonoran generals take power", show=True),
                  ent("Álvaro Obregón", "Q217498", role="elected president"),
                  ent("Plutarco Elías Calles", "Q315066", role="Sonoran general"),
                  ent("Adolfo de la Huerta", "Q137865", role="interim president")])
    st.state("agua-prieta", active=True)
    st.state("route-flight20", active=True, line=chain(R_FLIGHT20))
    st.put("sonorans", start=list(AGUA_PRIETA), at=list(MEXICO), move="march", via=[(-106.0, 28.0), (-102.0, 23.0)])
    st.put("carranza", at=list(PUEBLA), start=list(MEXICO), move="retreat", via=R_FLIGHT20[1:-1][:1])
    conj(st)

    features = [
        city("mexico-city", MEXICO, "Mexico City", name="Mexico City", qid="Q1489", kind="city"),
        city("chihuahua", CHIHUAHUA, "Chihuahua", name="Chihuahua", kind="city"),
        city("mexicali", MEXICALI, "Mexicali", name="Mexicali", kind="city"),
        city("saltillo", SALTILLO, "Saltillo", name="Saltillo", kind="city"),
        city("hermosillo", HERMOSILLO, "Hermosillo", name="Hermosillo", kind="city"),
        city("veracruz", VERACRUZ, "Veracruz", name="Veracruz", kind="port"),
        city("torreon", TORREON, "Torreon", name="Torreón", kind="city"),
        city("zacatecas-city", ZACATECAS, "Zacatecas", name="Zacatecas", kind="city"),
        city("aguascalientes", AGUAS, "Aguascalientes", name="Aguascalientes", kind="city"),
        city("columbus", COLUMBUS, "Columbus", name="Columbus", kind="town"),
        city("parral", PARRAL, "Parral", name="Hidalgo del Parral", kind="town"),
        city("agua-prieta", AGUA_PRIETA, "Agua Prieta", name="Agua Prieta", kind="town"),
        city("cuautla", CUAUTLA, "Cuautla", name="Cuautla", kind="town"),
        city("anenecuilco", ANENECUILCO, "Anenecuilco", name="Anenecuilco", kind="village"),
        city("chinameca", CHINAMECA, "Chinameca", name="Chinameca", kind="town"),
        site("juarez-battle", JUAREZ, "Ciudad Juarez, 1911", "First Battle of Ciudad Juárez", "Q4870757"),
        site("celaya", CELAYA, "Celaya, 1915", "Battle of Celaya", "Q8244123"),
        site("ciudadela", offset(MEXICO, east=-1200, north=-400), "Ciudadela, 1913", "Ciudadela", None),
        march("route-north11", "Maderista march on Ciudad Juarez, 1911", chain(R_NORTH11), route_kind="campaign"),
        march("route-villa14", "Division of the North to Zacatecas, 1914", chain(R_VILLA14), route_kind="campaign"),
        march("route-flight14", "Carranza's withdrawal to Veracruz, 1914", chain(R_FLIGHT), route_kind="campaign"),
        march("route-celaya", "Obregon's march to Celaya, 1915", chain(R_CELAYA), route_kind="campaign"),
        march("route-pun", "US punitive expedition, 1916", chain(R_PUN), route_kind="campaign"),
        march("route-flight20", "Carranza's flight, 1920", chain(R_FLIGHT20), route_kind="campaign"),
        region("morelos", "influence", "Zapatista Morelos", hull(CUERNAVACA, ANENECUILCO, CUAUTLA, km=18), side="zapata", conjectural=True),
        region("north-area", "influence", "Constitutionalist north, 1913-1914", hull(CHIHUAHUA, TORREON, HERMOSILLO, OJINAGA, km=80), side="const", conjectural=True),
    ]
    return st.doc(
        schema=3, slug="mexican-revolution", kind="war",
        entity={"name": "Mexican Revolution", "wikidata": "Q214426"},
        title="Mexican Revolution, 1910-1920", date_label="1910-1920", year=1910,
        period={"start": {"year": 1910, "month": 10}, "end": {"year": 1920, "month": 12}},
        camera={"center": [-102.0, 24.0], "zoom": 4.2},
        intro="""The Mexican Revolution was a long series of regional armed conflicts that ran from 20 November 1910 to 1 December 1920 and destroyed the Federal Army that had upheld the regime of Porfirio Diaz. It began when Francisco Madero called a revolt against Diaz, and it was carried on by the armies of Pancho Villa in the north, Emiliano Zapata in Morelos, and later Venustiano Carranza and Alvaro Obregon. The victors turned on each other after 1914, and the northern Constitutionalists prevailed and wrote the present constitution. Foreign powers, above all the United States, took part. Around one million people died, mostly non-combatants, by one estimate; other estimates run higher. Follow the armies from the northern border to Morelos, the capital and the south.""",
        outcome="The Constitutionalists won; Diaz fell in 1911, Madero, Huerta, Zapata and Carranza were removed or killed, and Obregon was elected president in October 1920.",
        uncertainty="""Every march, the extent of Zapatista Morelos and of the Constitutionalist north, and the Columbus-Parral track are reconstructions, not traced lines. Carranza's 1913 headquarters at Saltillo and the first stage of his 1920 flight, as far as Puebla, are also reconstructed. The Battle of Celaya is dated 6-15 April 1915, though its second engagement is given as 15-16 April. Carranza died in an ambush in 1920, perhaps an assassination, but also possibly by suicide. Estimates of the dead vary: around one million, mostly non-combatants; perhaps 1.5 million; and 1.7 to 2.7 million Mexican deaths, civilian and military, of whom 700,000 to 1,117,000 were civilians on the 2.7 million figure.""",
        legend=[{"swatch": "#b91c1c", "label": "Army march (reconstructed)", "style": "line"},
                {"swatch": "#16a34a", "label": "Zapatista Morelos (approximate)", "style": "fill"},
                {"swatch": "#2563eb", "label": "Constitutionalist north (approximate)", "style": "fill"}],
        sources=[{"title": "Mexican Revolution - Wikipedia", "url": "https://en.wikipedia.org/wiki/Mexican_Revolution", "kind": "web"},
                 {"title": "Battle of Ciudad Juárez (1911) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Ciudad_Juárez_(1911)", "kind": "web"},
                 {"title": "Battle of Zacatecas (1914) - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Zacatecas_(1914)", "kind": "web"},
                 {"title": "Battle of Celaya - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Celaya", "kind": "web"},
                 {"title": "Pancho Villa Expedition - Wikipedia", "url": "https://en.wikipedia.org/wiki/Pancho_Villa_Expedition", "kind": "web"},
                 {"title": "Plan of Agua Prieta - Wikipedia", "url": "https://en.wikipedia.org/wiki/Plan_of_Agua_Prieta", "kind": "web"}],
        sides=[{"id": "federal", "name": "Federal Army", "color": "#6b7280"},
               {"id": "madero", "name": "Maderistas and Orozquistas", "color": "#d97706"},
               {"id": "zapata", "name": "Zapatistas", "color": "#16a34a"},
               {"id": "villa", "name": "Villistas", "color": "#b91c1c"},
               {"id": "const", "name": "Constitutionalists", "color": "#2563eb"},
               {"id": "us", "name": "United States", "color": "#7c3aed"}],
        units=[{"id": "federales", "side": "federal", "kind": "army", "label": "Federal Army"},
               {"id": "maderistas", "side": "madero", "kind": "army", "label": "Orozco and Villa's column"},
               {"id": "orozquistas", "side": "madero", "kind": "army", "label": "Orozco's rebels"},
               {"id": "zapatistas", "side": "zapata", "kind": "army", "label": "Army of the South"},
               {"id": "villistas", "side": "villa", "kind": "army", "label": "Division of the North"},
               {"id": "obregonistas", "side": "const", "kind": "army", "label": "Obregon's army"},
               {"id": "carranza", "side": "const", "kind": "commander", "label": "Carranza"},
               {"id": "sonorans", "side": "const", "kind": "army", "label": "Sonoran rebels"},
               {"id": "usforce", "side": "us", "kind": "expedition", "label": "US forces"}],
        features=features,
    )
