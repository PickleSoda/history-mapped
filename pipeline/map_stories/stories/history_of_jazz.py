"""Jazz, 1895-1960 — map story builder (schema 3, diffusion).
Sources: the Wikipedia article "Jazz", read through `brief` and `research`.
Anchors: city points are the well-known city centres (New Orleans, New York and Cotton Club from P625 in the brief);
reconstructed: the touring and migration lines, the spread regions.

SUPPORT:
origins: Jazz > New Orleans origins, Syncopation
storyville: Jazz > New Orleans origins; Storyville, New Orleans > Music, Closure
winnipeg: Jazz > New Orleans origins; Freddie Keppard > Original Creole Orchestra
westcoast: Jazz > The Jazz Age
chicago: Jazz > The Jazz Age; Louis Armstrong > Chicago period recordings; Bix Beiderbecke > Wolverines
harlem: Jazz > The Jazz Age; Jazz > The influence of Duke Ellington; Louis Armstrong > Fletcher Henderson Orchestra; Fletcher Henderson > Career
britain: Jazz > Beginnings of European jazz; Jazz > The Jazz Age
france: Jazz > Beginnings of European jazz; Quintette du Hot Club de France > History
uncertainty: Bix Beiderbecke > Wolverines; Bessie Smith > Career; Freddie Keppard > Original Creole Orchestra; Jazz > Syncopation
swing: Jazz > Swing in the 1920s and 1930s
bebop: Jazz > Bebop
clave: Jazz > Bebop > Machito and Mario Bauza; Jazz > Bebop > Dizzy Gillespie and Chano Pozo
revival: Jazz > Dixieland revival; Louis Armstrong > A jazz ambassador
"""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

NOLA = (-90.078, 29.976)       # P625
CHICAGO = (-87.63, 41.88)
NYC = (-74.006, 40.713)
HARLEM_CC = (-73.937, 40.8185)  # Cotton Club P625
KC = (-94.58, 39.10)
LA = (-118.24, 34.05)
SF = (-122.42, 37.77)
WINNIPEG = (-97.14, 49.90)
LONDON = (-0.128, 51.507)
PARIS = (2.352, 48.857)
WASH = (-77.04, 38.90)

TO_CHI = [NOLA, (-90.2, 33.5), (-89.5, 37.0), CHICAGO]
TO_NYC = [CHICAGO, (-82.5, 41.2), (-78.0, 41.0), NYC]
TO_WPG = [SF, (-112.0, 41.5), (-104.0, 46.5), WINNIPEG]  # the band toured out of San Francisco from 1913 (Keppard)
TO_LA = [NOLA, (-98.0, 31.0), (-108.0, 33.0), LA]
ATL = [NYC, (-50.0, 42.0), (-20.0, 48.0), (-6.0, 49.6), (-2.0, 49.8), (0.9, 50.6), (1.7, 51.0), (1.7, 51.5), LONDON]

US = ("United States", "Q30")


def build() -> dict:
    st = Story()
    st.step("origins", "Bands in the Crescent City", "1895-1906", """In New Orleans, marching bands played at lavish funerals, later called jazz funerals, alongside dance bands; small bands of self-taught and formally educated musicians, many from the funeral tradition, travelled in the Black communities of the Deep South. Cornetist Buddy Bolden played in the city from 1895 to 1906; no recording of him exists, but his band is credited with the big four, a bass-drum pattern that broke from the plain on-the-beat march, its second half the habanera rhythm. The instruments of the marching and dance bands became the instruments of jazz. Jazz did not begin as a single musical tradition, but the music of New Orleans had a profound effect on its creation.""",
            date=when(1895, end=(1906,)), camera={"center": [-90.0, 31.0], "zoom": 5.0},
            entities=[ent("New Orleans", "Q34404", role="cradle of early jazz"), ent(*US, role="home country", show=True),
                      ent("Papa Jack Laine", "Q353372", role="bandleader who mixed Black and white players")])
    st.state("nola", active=True)
    st.state("south", active=True, area=hull(NOLA, (-93.0, 32.0), (-88.0, 33.5), km=120))
    st.put("band", start=list(NOLA), at=list(NOLA), move="march")

    st.step("storyville", "Storyville and the red-light bars", "1900s-1917", """Many early players worked in the bars and brothels of Storyville, the red-light district around Basin Street, which brought jazz to a wider audience through the tourists who visited the port city. Jelly Roll Morton, Buddy Bolden, Lorenzo Tio and Alcide Nunez were among those hired there; Louis Armstrong began his career in the district. Segregation laws kept most early jazz inside African-American and mixed-heritage communities. During the First World War the Army and Navy demanded that Storyville be closed, and despite the city government's protests the mayor ordered it shut by midnight on 12 November 1917. Musicians who had relied on the district could still develop their style in the city's tourist trade, with chances to play on riverboats and tours; some left for other cities such as Chicago.""",
            date=when(1900, end=(1917,)), camera={"center": [-90.0, 31.0], "zoom": 5.0},
            entities=[ent("Jelly Roll Morton", "Q317128", role="pianist"), ent("Louis Armstrong", "Q1779", role="began his career there")])
    st.state("nola", state="peak")
    st.note(NOLA, "Storyville closed, 1917", "event")

    st.step("winnipeg", "Vaudeville carries it north", "1914", """From 1914, Louisiana Creole and African-American musicians played in vaudeville shows that took jazz to the northern and western cities of the United States. The Creole Band had been organised by the bassist Bill Johnson, who had made his career in Los Angeles since 1909, with players from his hometown of New Orleans, among them the cornettist Freddie Keppard; from 1913 it toured the Orpheum circuit out of San Francisco. In 1914 it gave the first jazz concert outside the United States, at the Pantages Playhouse Theatre in Winnipeg, Canada.""",
            date=when(1914), camera={"center": [-108.0, 43.5], "zoom": 3.6},
            entities=[ent(*US, show=True)])
    st.state("routewpg", active=True, line=chain(TO_WPG))
    st.state("winnipeg", active=True)
    st.state("sf", active=True)
    st.put("creole", start=list(SF), at=list(WINNIPEG), move="march", via=TO_WPG[1:-1])
    conj(st)
    st.hide("band")

    st.step("westcoast", "New Orleans bands reach California", "1919-1922", """In 1919 Kid Ory's Original Creole Jazz Band, musicians from New Orleans, began playing in San Francisco and Los Angeles. In 1922 they became the first Black jazz band of New Orleans origin to make recordings. On the Pacific coast, Paul Whiteman and his orchestra had become a hit in San Francisco in 1918; Whiteman then signed with Victor and became the top bandleader of the 1920s.""",
            date=when(1919, end=(1922,)), camera={"center": [-105.0, 37.0], "zoom": 3.4},
            entities=[ent(*US, show=True)])
    st.state("routela", active=True, line=chain(TO_LA))
    st.state("la", active=True)
    st.state("sf", active=True)
    st.put("ory", start=list(NOLA), at=list(LA), move="march", via=TO_LA[1:-1])
    conj(st)
    st.hide("creole")

    st.step("britain", "Across the Atlantic", "1919-1926", """European jazz traces much of its roots to American artists such as James Reese Europe, Paul Whiteman and Lonnie Johnson, who visited Europe during and after the First World War; few American records were released there, so live performance mattered most. British jazz began with a tour by the Original Dixieland Jazz Band in 1919. In 1926 Fred Elizalde and His Cambridge Undergraduates began broadcasting on the BBC, and thereafter jazz became an important element in many leading dance orchestras. Whiteman's band also toured Europe successfully.""",
            date=when(1919, end=(1926,)), camera={"center": [-30.0, 46.0], "zoom": 2.8},
            entities=[ent("London", "Q84", role="first British tour, 1919")])
    st.state("routeatl", active=True, line=chain(ATL))
    st.state("london", active=True)
    st.put("odjb", start=list(NYC), at=list(LONDON), move="sail", via=ATL[1:-1])
    conj(st)
    st.hide("ory")
    st.hide("odjb")

    st.step("chicago", "Hot jazz in Chicago", "1920s", """Chicago was developing hot jazz, and King Oliver joined Bill Johnson. In 1922 Louis Armstrong, who had started in Storyville, moved to Chicago at Oliver's invitation and found his success in the city. The cornetist Bix Beiderbecke learned from the hotter Chicago style of the New Orleans Rhythm Kings and the South Side bands of King Oliver and other Black artists; in February 1924 the Wolverines, with Beiderbecke, made their first recordings, at the Gennett studios in Richmond, Indiana. Prohibition, in force from 1920 to 1933, made illicit speakeasies lively venues of the Jazz Age, and jazz began to get a reputation as immoral; many of the older generation saw it as a threat to old cultural values.""",
            date=when(1920, end=(1924,)), camera={"center": [-86.0, 38.0], "zoom": 4.2},
            entities=[ent("Chicago", "Q1297", role="centre of hot jazz"), ent("Louis Armstrong", "Q1779", role="moved to Chicago, 1922"),
                      ent("Bix Beiderbecke", "Q225131", role="cornetist with the Wolverines"), ent(*US, show=True)])
    st.state("routechi", active=True, line=chain(TO_CHI))
    st.state("chicago", active=True)
    st.state("north", active=True, area=hull(NOLA, CHICAGO, NYC, KC, km=100))
    st.put("armstrong", start=list(NOLA), at=list(CHICAGO), move="march", via=TO_CHI[1:-1])
    conj(st)
    st.hide("ory")

    st.step("harlem", "Harlem and the big bands", "1924-1928", """Whiteman's success caused Black artists to follow: Earl Hines opened at the Grand Terrace Cafe in Chicago in 1928, and Duke Ellington opened at the Cotton Club in Harlem in 1927. In 1924 Armstrong parted from Oliver and went to New York to join Fletcher Henderson's dance band for a year as featured soloist; Henderson's orchestra played venues such as the Roseland Ballroom with arrangements by Don Redman, and Henderson and Redman developed the 'talking to one another' formula for hot swing. Ellington, a native of Washington, D.C., spent the late 1920s and 1930s developing an idiom of his own for his orchestra. In 1924 Whiteman had also commissioned George Gershwin's Rhapsody in Blue.""",
            date=when(1924, end=(1928,)), camera={"center": [-80.0, 40.0], "zoom": 4.6},
            entities=[ent("Duke Ellington", "Q4030", role="bandleader at the Cotton Club"), ent("New York", "Q60", role="home of Henderson's band and the Cotton Club"),
                      ent("Louis Armstrong", "Q1779", role="featured soloist with Henderson, 1924"), ent("Fletcher Henderson", "Q505559", role="bandleader"),
                      ent("Cotton Club", "Q1136776", role="Harlem club"), ent(*US, show=True)])
    st.state("routenyc", active=True, line=chain(TO_CHI, TO_NYC))
    st.state("nyc", active=True)
    st.state("cotton", active=True)
    st.put("armstrong", at=list(NYC), move="march", via=TO_NYC[1:-1])
    conj(st)

    st.step("swing", "Swing and Kansas City", "1930s", """The 1930s belonged to popular swing big bands led by figures such as Count Basie, Benny Goodman, Duke Ellington, Fletcher Henderson, Glenn Miller and Artie Shaw. Segregation began to ease: in the mid-1930s Goodman hired pianist Teddy Wilson, vibraphonist Lionel Hampton and guitarist Charlie Christian. Kansas City jazz, a hard-swinging, bluesy style exemplified by tenor saxophonist Lester Young, marked the transition from big bands towards the bebop of the 1940s. Ellington called his music American Music rather than jazz, and his popularity ran from the United States to Europe.""",
            date=when(1930, end=(1939,)), camera={"center": [-86.0, 39.5], "zoom": 4.2},
            entities=[ent("Benny Goodman", "Q46755", role="swing bandleader"), ent("Kansas City", "Q41819", role="home of Kansas City jazz"), ent(*US, show=True)])
    st.state("kc", active=True)
    st.state("north", area=hull(NOLA, CHICAGO, NYC, KC, WASH, km=120))
    st.hide("odjb")
    st.put("armstrong", at=list(NYC), move="march")

    st.step("france", "The Hot Club of France", "1934", """A distinct European style of jazz began to emerge between the wars, and in France it got fully under way with the Quintette du Hot Club de France, which began in 1934. Much of this French jazz combined African-American jazz with the symphonic styles in which French musicians were well trained. The Belgian guitarist Django Reinhardt popularised gypsy jazz, a mix of 1930s American swing, French dance-hall musette and Eastern European folk, built on steel-string guitar, violin and double bass. Some researchers believe Eddie Lang and Joe Venuti pioneered the guitar-violin partnership, which reached France through live hearing and Okeh records in the late 1920s.""",
            date=when(1934), camera={"center": [2.0, 49.5], "zoom": 5.0},
            entities=[ent("Paris", "Q90", role="where the quintet formed, 1934")])
    st.state("paris", active=True)
    st.state("europe", active=True, area=hull(LONDON, PARIS, km=80))
    st.hide("armstrong")

    st.step("bebop", "Bebop in New York", "1940-1945", """In the early 1940s, bebop musicians began to shift jazz from danceable popular music towards a more challenging musician's music; the most influential included Charlie Parker, Bud Powell, Thelonious Monk, Dizzy Gillespie, Clifford Brown and Max Roach. Faster tempos, abstract chord-based improvisation and the flatted fifth marked it. Its harmonic development is often traced to a moment when Parker was playing 'Cherokee' at Clark Monroe's Uptown House in New York in early 1942. Gillespie wrote that people talked of Earl Hines's band as 'the incubator of bop', where the leading players ended up, but insisted the music was not new and had evolved from what went before. The new style met a divided, sometimes hostile response, especially from swing players.""",
            date=when(1940, end=(1945,)), camera={"center": [-76.0, 40.5], "zoom": 6.0},
            entities=[ent("Dizzy Gillespie", "Q49575", role="bebop trumpeter"), ent("Thelonious Monk", "Q109612", role="bebop pianist"),
                      ent("Bud Powell", "Q312692", role="bebop pianist"), ent("New York", "Q60", role="home of bebop")])
    st.state("nyc", state="peak")

    st.step("clave", "Afro-Cuban jazz", "1943-1947", """The general consensus among musicians and musicologists is that the first original jazz piece overtly based in clave was 'Tanga' (1943), composed by Cuban-born Mario Bauza and recorded in New York City by Machito and his Afro-Cubans; it began as a spontaneous Cuban jam session with jazz solos on top. Bauza introduced Dizzy Gillespie to the Cuban conga player and composer Chano Pozo. Their brief collaboration produced some of the most enduring Afro-Cuban jazz standards; 'Manteca' (1947) is the first jazz standard rhythmically based on clave.""",
            date=when(1943, end=(1947,)), camera={"center": [-76.0, 40.5], "zoom": 6.0},
            entities=[ent("Dizzy Gillespie", "Q49575", role="co-wrote Afro-Cuban standards"), ent("New York", "Q60", role="where 'Tanga' was recorded")])
    st.note(NYC, "'Tanga', 1943", "event")

    st.step("revival", "Dixieland revival at home and abroad", "late 1940s-1960", """In the late 1940s a revival of Dixieland looked back to the contrapuntal New Orleans style, driven largely by record-company reissues of classics by the Oliver, Morton and Armstrong bands. Two groups of musicians took part: players who had begun in the traditional style and were returning to it, such as Bob Crosby's Bobcats, Max Kaminsky, Eddie Condon and Wild Bill Davison, most of them originally Midwesterners; and younger musicians, such as those in the Lu Watters band. By the late 1940s Louis Armstrong's All Stars had become a leading ensemble, and by the 1950s Armstrong was an American cultural ambassador with an international following and an intense international touring schedule. Through the 1950s and 1960s Dixieland was among the most commercially popular jazz styles in the United States, Europe and Japan, though critics paid it little attention.""",
            date=when(1948, end=(1960,)), camera={"center": [-45.0, 42.0], "zoom": 2.4},
            entities=[ent("Louis Armstrong", "Q1779", role="led the All Stars"), ent("Eddie Condon", "Q1282743", role="revivalist"), ent(*US, show=True)])
    st.state("routeatl", line=chain(ATL))
    st.put("armstrong", at=list(NYC), move="march")
    conj(st)

    features = [
        city("nola", NOLA, "New Orleans", name="New Orleans", qid="Q34404", kind="city"),
        city("chicago", CHICAGO, "Chicago", name="Chicago", qid="Q1297", kind="city"),
        city("nyc", NYC, "New York", name="New York", qid="Q60", kind="port"),
        city("kc", KC, "Kansas City", name="Kansas City", qid="Q41819", kind="city"),
        city("la", LA, "Los Angeles", name="Los Angeles", kind="city"),
        city("sf", SF, "San Francisco", name="San Francisco", kind="city"),
        city("winnipeg", WINNIPEG, "Winnipeg", name="Winnipeg", kind="city"),
        city("london", LONDON, "London", name="London", qid="Q84", kind="port"),
        city("paris", PARIS, "Paris", name="Paris", qid="Q90", kind="city"),
        site("cotton", HARLEM_CC, "Cotton Club", "Cotton Club", "Q1136776"),
        march("routewpg", "Creole Band to Winnipeg, 1914", chain(TO_WPG), route_kind="migration"),
        march("routela", "New Orleans players to California", chain(TO_LA), route_kind="migration"),
        march("routechi", "Northward to Chicago", chain(TO_CHI), route_kind="migration"),
        march("routenyc", "Chicago to New York", chain(TO_CHI, TO_NYC), route_kind="migration"),
        march("routeatl", "Across the Atlantic", chain(ATL), route_kind="voyage"),
        region("south", "spread", "Early jazz country", hull(NOLA, (-93.0, 32.0), (-88.0, 33.5), km=120), side="j"),
        region("north", "spread", "Northern and western cities", hull(NOLA, CHICAGO, NYC, KC, km=100), side="j"),
        region("europe", "spread", "European jazz", hull(LONDON, PARIS, km=80), side="j"),
    ]
    return st.doc(
        schema=3, slug="history-of-jazz", kind="diffusion",
        entity={"name": "jazz", "wikidata": "Q8341"},
        title="Jazz", date_label="1895-1960", year=1895,
        period={"start": {"year": 1895}, "end": {"year": 1960}},
        camera={"center": [-60.0, 40.0], "zoom": 2.8},
        intro="Jazz originated in the African-American communities of New Orleans in the late nineteenth and early twentieth centuries, with roots in blues, ragtime, marches, spirituals, European harmony and African rhythmic rituals; it did not begin as a single musical tradition, in New Orleans or elsewhere. From 1914 vaudeville shows carried it to cities in the north and west of the United States, and after Storyville closed in 1917 some musicians left New Orleans for cities such as Chicago; from 1919 New Orleans players worked in California, and in the 1920s in Chicago and New York. European jazz traced many of its roots to the live performances of American musicians who visited Europe during and after the First World War, and a distinct European style began to emerge between the wars. In the 1940s bebop made jazz music to be listened to rather than danced to, and Cuban musicians in New York joined clave to it. A revival of Dixieland followed in the late 1940s.",
        outcome="By 1960 jazz had spread around the world and given rise to different styles: bebop had become an accepted part of the jazz vocabulary, and Dixieland was among the most commercially popular jazz styles in the United States, Europe and Japan.",
        uncertainty="All routes (the Creole Band from San Francisco to Winnipeg, players to California, Chicago and New York, the Atlantic crossing) and the spread regions are reconstructed from the places named, not traced from the musicians' journeys. Jazz did not begin as a single musical tradition; following the New Orleans bands first simplifies its several roots. Bix Beiderbecke is said in one account to have formed the Wolverines in 1924, and in another to have joined the Wolverine Orchestra late in 1923, when it played at the Stockton Club near Hamilton, Ohio. Bessie Smith's first recordings are placed in one account in 1922, the year Kid Ory's band first recorded, and in another at her first Columbia session, on 15 February 1923. The spread of jazz through vaudeville is dated from 1914 in one account, but the Creole Band was on the Orpheum circuit out of San Francisco in 1913, and Jelly Roll Morton toured with vaudeville shows to southern cities, Chicago and New York from 1904. Individual journeys are dated only where a date is known.",
        legend=[{"swatch": "#b45309", "label": "Spread of jazz (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Players' routes (reconstructed)", "style": "line"}],
        sources=[{"title": "Jazz - Wikipedia", "url": "https://en.wikipedia.org/wiki/Jazz", "kind": "web"},
                 {"title": "Freddie Keppard - Wikipedia", "url": "https://en.wikipedia.org/wiki/Freddie_Keppard", "kind": "web"},
                 {"title": "Storyville, New Orleans - Wikipedia", "url": "https://en.wikipedia.org/wiki/Storyville,_New_Orleans", "kind": "web"},
                 {"title": "Louis Armstrong - Wikipedia", "url": "https://en.wikipedia.org/wiki/Louis_Armstrong", "kind": "web"},
                 {"title": "Bix Beiderbecke - Wikipedia", "url": "https://en.wikipedia.org/wiki/Bix_Beiderbecke", "kind": "web"},
                 {"title": "Fletcher Henderson - Wikipedia", "url": "https://en.wikipedia.org/wiki/Fletcher_Henderson", "kind": "web"},
                 {"title": "Bessie Smith - Wikipedia", "url": "https://en.wikipedia.org/wiki/Bessie_Smith", "kind": "web"},
                 {"title": "Quintette du Hot Club de France - Wikipedia", "url": "https://en.wikipedia.org/wiki/Quintette_du_Hot_Club_de_France", "kind": "web"}],
        sides=[{"id": "j", "name": "Jazz musicians", "color": "#b45309"}],
        units=[{"id": "band", "side": "j", "kind": "group", "label": "New Orleans bands"},
               {"id": "creole", "side": "j", "kind": "group", "label": "Creole Band"},
               {"id": "ory", "side": "j", "kind": "group", "label": "Kid Ory's band"},
               {"id": "armstrong", "side": "j", "kind": "group", "label": "Armstrong and Chicago players"},
               {"id": "odjb", "side": "j", "kind": "group", "label": "Touring American bands"}],
        features=features,
    )
