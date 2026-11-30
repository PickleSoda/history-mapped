"""Irish Rebellion of 1798, 1798 — map story builder (schema 3, war).
Sources: Wikipedia, Irish Rebellion of 1798 (sections Mobilisation, The risings, French epilogue, Casualties), read through `brief` and `research`.
Anchors: battle sites from their own P625 (Vinegar Hill, New Ross, Antrim, Ballynahinch, Killala, Ballinamuck, Scullabogue,
Tory Island); towns from OSM points via `places`. Reconstructed: the rebel and Crown unit positions between battles, the march lines,
Humbert's inland route, the landing point, the Wexford and Connacht held areas, the Tory Island approach."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

DUBLIN = (-6.261, 53.349)
BELFAST = (-5.93, 54.597)
NAAS = (-6.657, 53.221)
PROSPEROUS = (-6.752, 53.288)
CARLOW = (-6.926, 52.841)
TARA = (-6.612, 53.580)
OULART = (-6.392, 52.503)
WEXFORD = (-6.460, 52.337)
ENNISCORTHY = (-6.566, 52.505)
NEW_ROSS = (-6.945, 52.396)
SCULLABOGUE = (-6.772, 52.359)
BUNCLODY = (-6.652, 52.655)
ARKLOW = (-6.154, 52.798)
VINEGAR = (-6.570, 52.501)
CASTLECOMER = (-7.211, 52.806)
SALLINS = (-6.666, 53.249)
ANTRIM = (-6.231, 54.722)
SAINTFIELD = (-5.833, 54.460)
BALLYNAHINCH = (-5.895, 54.411)
PORTAFERRY = (-5.547, 54.381)
KILCUMMIN = (-9.212, 54.277)  # OSM Kilcummin, "north of Killala"; the exact beach is conjectural
KILLALA = (-9.222, 54.2125)
CASTLEBAR = (-9.298, 53.857)
BALLINAMUCK = (-7.717, 53.867)
TORY = (-8.5, 55.3)          # P625 of the naval battle
TUBBERNEERING = (-6.346, 52.629)  # OSM; the ambush before Arklow
GORESBRIDGE = (-6.99, 52.64)      # OSM; Kilcomney Hill is "near Goresbridge"

# Humbert's inland march (conjectural line; waypoints only keep it off Lough Conn, Gara, Key and Arrow)
H1 = [KILLALA, (-9.34, 54.09), (-9.35, 54.0), CASTLEBAR]
H2 = [CASTLEBAR, (-8.9, 53.95), (-8.55, 53.88), (-8.1, 53.95), BALLINAMUCK]
W1 = [OULART, ENNISCORTHY, WEXFORD]               # Oulart, then Enniscorthy, then south through Wexford town
WNR = [WEXFORD, (-6.75, 52.35), NEW_ROSS]         # Harvey's march west on New Ross
WN = [BUNCLODY, ENNISCORTHY, TUBBERNEERING, ARKLOW]  # the two thrusts north, Bunclody (1 June) and Arklow (9 June)
M1 = [VINEGAR, CASTLECOMER, GORESBRIDGE, (-6.9, 53.05), (-6.85, 53.5), SALLINS]  # Castlecomer, Kilcomney, Kildare, Meath, Sallins
TONE = [(-9.9, 55.0), (-9.2, 55.15), TORY]

SOC = ("Society of United Irishmen", "Q535030")
KOI = ("Kingdom of Ireland", "Q215530")
KGB = ("Kingdom of Great Britain", "Q161885")
FR = ("French First Republic", "Q58296")
REP = ("Irish Republic", "Q2712121")


def build() -> dict:
    st = Story()

    st.step("steporganised", "A rising planned, a leadership taken", "Early 1798", """By early 1798 the United Irishmen, begun in Belfast by Presbyterian reformers, had become a secret, drilled movement allied with the largely Catholic Defenders. A February return by Fitzgerald counted 269,896 members nationwide, but they had far more pikes than muskets and hesitated to act without French help. The informer Thomas Reynolds produced that report and told the government of a Leinster directory meeting set for 10 March. Almost the whole committee was seized at Oliver Bond's house in Dublin, Fitzgerald went into hiding, and martial law followed on 30 March.""",
            date=when(1798, 3), camera={"center": [-7.0, 53.6], "zoom": 6.0},
            entities=[ent(*SOC, role="organising force", show=True), ent(*KOI, role="the government", show=True),
                      ent("Lord Edward FitzGerald", "Q2605222", role="Leinster military leader")])
    st.state("dublin", active=True)
    st.state("belfast", active=True)
    st.put("crowndublin", start=list(DUBLIN), at=list(DUBLIN))
    st.put("rebelsdublin", start=[-6.30, 53.37], at=[-6.30, 53.37])

    st.step("stepcall", "The call from Dublin", "May 1798", """With the Dublin leadership broken, Fitzgerald, the Sheares brothers and Samuel Neilson fixed a general rising for 23 May: the city's strategic points would be seized and the surrounding counties would throw up a cordon, and the halting of the mail coaches would signal the rest of the country to rise. Fitzgerald was mortally wounded on the 19th, the Sheares were betrayed on the 21st, and Neilson was seized on the morning of the 23rd. The army occupied the assembly points and the Dublin rising dissolved, though the outer districts rose as planned. France's fleet had sailed on the 19th, but for Egypt.""",
            date=when(1798, 5), camera={"center": [-6.5, 53.3], "zoom": 8.0},
            entities=[ent(*SOC, show=True), ent(*KOI, show=True)])
    st.hide("rebelsdublin")

    st.step("stepkildare", "Naas, Prosperous and Tara", "24-26 May 1798", """The first fighting came just after dawn on 24 May, when between one and three thousand men with pikes advanced on Naas after the Munster mail coach had been attacked and were beaten by a garrison of under 200 using grapeshot. A smaller band under the physician John Esmonde took Prosperous the same day. Defeats at Carlow on 25 May and at the Hill of Tara on 26 May persuaded many Kildare rebels that the cause was lost, while the real fighting was about to open in the south-east.""",
            date=when(1798, 5), camera={"center": [-6.7, 53.2], "zoom": 8.0},
            entities=[ent(*SOC, show=True), ent(*KOI, show=True)])
    st.hide("crowndublin")
    st.state("naas", active=True, state="contested")
    st.state("carlow", active=True)
    st.state("tara", active=True)
    st.put("kildare", start=[-6.80, 53.18], at=list(NAAS), move="attack")
    conj(st)
    st.put("kildare", at=list(PROSPEROUS), move="march")
    conj(st)

    st.step("stepoulart", "Oulart Hill and the Wexford rising", "Late May 1798", """In Wexford the trigger is commonly said to be the arrival of the North Cork Militia on 26 May. On the 27th a militia and yeomanry party that underestimated the hilltop and resolve of a crowd gathered under the curate John Murphy was cut down at Oulart. The rebels next took Enniscorthy from its weak garrison, then swept south through Wexford town, freeing a local United leader, the Protestant barrister Bagenal Harvey, and making him their commander. Harvey meant to strike west through New Ross into County Kilkenny and find fresh support there.""",
            date=when(1798, 5), camera={"center": [-6.5, 52.5], "zoom": 8.6},
            entities=[ent("John Murphy", "Q6249901", role="priest, rebel commander"),
                      ent("Bagenal Harvey", "Q4841544", role="rebel commander at Wexford"), ent(*KOI, show=True)])
    st.hide("kildare")
    st.state("wexford", active=True, state="captured", by="r")
    st.state("enniscorthy", active=True)
    st.state("wexfordrep", active=True, area=hull(OULART, WEXFORD, ENNISCORTHY, km=12))
    st.state("wexroute", active=True, line=chain(W1))
    st.put("harvey", start=list(OULART), at=list(WEXFORD), move="march", via=[list(ENNISCORTHY)])
    conj(st)

    st.step("stepnewross", "New Ross, Scullabogue and Arklow", "1-9 June 1798", """Rebel pushes were checked on every side. A thrust north at Bunclody on 1 June and one at Arklow on 9 June, even with guns captured in an ambush at Tubberneering, were both beaten back. On 5 June Harvey's 3,000 failed to storm New Ross, whose capture might have opened the road to Defenders in Kilkenny and Waterford. Troops killed captured and wounded rebels there, and rebels at the rear killed up to 200 loyalist prisoners in the Scullabogue barn.""",
            date=when(1798, 6), camera={"center": [-6.6, 52.55], "zoom": 8.4},
            entities=[ent("Battle of New Ross", "Q4871883", role="5 June"), ent("Scullabogue Barn massacre", "Q7439416", role="5 June"),
                      ent(*KOI, show=True)])
    st.state("newross", active=True, state="contested")
    st.state("scullabogue", active=True, state="burning")
    st.state("arklow", active=True, state="contested")
    st.state("wexroute", line=chain(W1, WNR))
    st.state("wexnorth", active=True)
    st.put("harvey", at=list(NEW_ROSS), move="attack", via=[list(WNR[1])])
    conj(st)
    st.put("murphy", start=list(ENNISCORTHY), at=list(ARKLOW), move="attack", via=[list(TUBBERNEERING)])
    conj(st)

    st.step("stepantrim", "McCracken's rising in Antrim", "6-9 June 1798", """In the north there had been no answer to Dublin. On 29 May delegates at Armagh voted out the hesitant Ulster directory, and when Robert Simms refused to act without the French, his colonels turned to the young Henry Joy McCracken, who proclaimed the First Year of Liberty on 6 June. On the 7th there were musters across County Antrim, but four to six thousand men under McCracken were beaten with heavy losses at Antrim town, and by the next morning the rest had begun to dump their arms.""",
            date=when(1798, 6), camera={"center": [-6.1, 54.62], "zoom": 8.6},
            entities=[ent("Henry Joy McCracken", "Q1999719", role="rebel general in Antrim"),
                      ent("Battle of Antrim", "Q4870313", role="7 June"), ent(*SOC, show=True)])
    st.hide("harvey")
    st.hide("murphy")
    st.state("antrim", active=True, state="contested")
    st.put("antrimreb", start=[-6.10, 54.70], at=list(ANTRIM), move="attack")
    conj(st)

    st.step("stepdown", "Saintfield and Ballynahinch", "9-13 June 1798", """In Down, the arrest of the county's adjutant general and all his colonels had disrupted a rising planned for the 7th, but from the 9th younger officers took the initiative. An ambush near Saintfield, an attack on Newtownards and the seizure of guns from a ship in Bangor harbour led General Nugent to concentrate his forces. Rebels were repulsed from Portaferry on the 11th, and on the 12th and 13th Nugent routed the main force under the Lisburn draper Henry Munro at Ballynahinch. The Down republic had lasted three days.""",
            date=when(1798, 6), camera={"center": [-5.8, 54.5], "zoom": 8.8},
            entities=[ent("Henry Munro", "Q3132972", role="rebel commander in Down"),
                      ent("Battle of Ballynahinch", "Q2888096", role="12-13 June"),
                      ent("Sir George Nugent", "Q5475350", role="Crown commander in Ulster"), ent(*KOI, show=True)])
    st.hide("antrimreb")
    st.state("saintfield", active=True, state="contested")
    st.state("ballynahinch", active=True, state="contested")
    st.state("portaferry", active=True)
    st.put("downreb", start=list(SAINTFIELD), at=list(BALLYNAHINCH), move="march")
    conj(st)
    st.put("nugent", start=list(BELFAST), at=[-5.90, 54.43], move="attack", via=[[-5.92, 54.52]])
    conj(st)

    st.step("stepvinegarhill", "Vinegar Hill", "21 June 1798", """Beaten at New Ross and Arklow, the Wexford rebels fell back and formed a camp of some 16,000 on Vinegar Hill above Enniscorthy. On 21 June they were surrounded, bombarded and routed by about 13,000 under General Lake. Far to the south-west, in Munster, the province saw only two field actions in the whole rising, the first at Big Cross near Clonakilty on 19 June, where, according to one account, a column of Westmeath Militia fired on 300-400 lightly armed local men. In Wexford, remnants of the Republic of Wexford set up a base in Killaughrim Woods, in the north of the county, under James Corcoran.""",
            date=when(1798, 6), camera={"center": [-6.6, 52.55], "zoom": 9.0},
            entities=[ent("Battle of Vinegar Hill", "Q2890346", role="21 June"),
                      ent("Gerard Lake", "Q334092", role="Crown commander"), ent(*KOI, show=True)])
    st.hide("downreb")
    st.hide("nugent")
    st.state("enniscorthy", state="contested")
    st.state("vinegar", active=True, state="contested")
    st.state("wexfordrep", active=False)
    st.put("camp", start=[-6.60, 52.52], at=list(VINEGAR))
    st.put("lake", start=[-6.75, 52.55], at=[-6.62, 52.51], move="attack")
    conj(st)

    st.step("steplaststands", "Castlecomer, the bogs and the amnesty", "June-July 1798", """Others sought action elsewhere. On 24 June 8,000 men in two columns under Murphy and Myles Byrne converged on Castlecomer in Kilkenny, hoping its militant colliers would join them, but the unprepared miners did not tip the balance. Byrne led his men into the Wicklow Mountains, where Joseph Holt and Michael Dwyer led a guerrilla resistance. Routed on Kilcomney Hill on 28 June, Murphy's men passed into Kildare, then moved into Meath for a last stand at Knightstown bog on 14 July. A few hundred surrendered at Sallins on the 21st. The new Lord Lieutenant, Cornwallis, offered an amnesty to all but the leaders.""",
            date=when(1798, 6), camera={"center": [-6.85, 53.05], "zoom": 7.6},
            entities=[ent("Myles Byrne", "Q6947658", role="rebel column commander"),
                      ent("Michael Dwyer", "Q3308168", role="Wicklow guerrilla leader"),
                      ent("Charles Cornwallis", "Q164723", role="Lord Lieutenant, issued the amnesty"), ent(*KOI, show=True)])
    st.hide("camp")
    st.hide("lake")
    st.state("castlecomer", active=True, state="contested")
    st.state("sallins", active=True, state="captured", by="c")
    st.state("mroute", active=True, line=chain(M1))
    st.put("murphy", start=list(VINEGAR), at=list(SALLINS), move="retreat", via=M1[1:-1])
    conj(st)

    st.step("stephumbertlands", "The French land in Mayo", "22 August 1798", """Connacht, the poorest of the provinces, was drawn in only when about 1,000 French soldiers under General Humbert landed on 22 August at Kilcummin, north of Killala. By then the rebels elsewhere had been reduced to pockets of guerrilla resistance. Humbert was joined by up to 5,000 hastily assembled, ragged and shoeless peasants, and the Irish-speaking region would later recall the episode as Bliain na bhFrancach, the year of the French. Small and late, the expedition was never able to join a significant rebel force.""",
            date=when(1798, 8), camera={"center": [-9.1, 54.1], "zoom": 8.6},
            entities=[ent("Jean Joseph Amable Humbert", "Q2474206", role="French general"), ent(*FR, role="sent the force", show=True),
                      ent(*KOI, show=True)])
    st.hide("murphy")
    st.state("killala", active=True, state="captured", by="f")
    st.put("humbert", start=[-9.30, 54.48], at=list(KILCUMMIN), move="landing", via=[[-9.17, 54.30]])
    conj(st)

    st.step("stepcastlebar", "The Races of Castlebar", "Late August 1798", """Humbert marched inland and set to flight a militia force of 6,000 under Lake at Castlebar, an affair later called the Races of Castlebar. In its wake he proclaimed the Irish Republic, naming John Moore president of the government of Connacht. New risings were sparked in Longford, Meath and Cavan, but the French commander could not make timely contact with them, and on 27 August some 300 United men at Castle Lake near Bailieborough were bayoneted or drowned.""",
            date=when(1798, 8), camera={"center": [-9.1, 54.0], "zoom": 8.4},
            entities=[ent("John Moore", "Q963468", role="president of the Connacht government"), ent(*REP, role="proclaimed at Castlebar", show=True),
                      ent(*FR, show=True)])
    st.state("castlebar", active=True, state="captured", by="f")
    st.state("connachtrep", active=True, area=hull(KILLALA, CASTLEBAR, km=22))
    st.state("hroute", active=True, line=chain(H1))
    st.put("humbert", at=list(CASTLEBAR), move="march", via=H1[1:-1])
    conj(st)
    st.put("crownwest", start=[-9.24, 53.85], at=[-8.95, 53.80], move="retreat")
    conj(st)

    st.step("stepballinamuck", "Ballinamuck", "8 September 1798", """Humbert turned east, still without contact with the midland risings. At Ballinamuck, County Longford, he met British forces numbering some 26,000 and, after a token engagement, surrendered on 8 September along with 500 Irish under Bartholomew Teeling. Some 200 Irish, Tone's brother Matthew among them, were executed after the surrender. The French had never effected a junction with a significant rebel force, and the Irish they had rallied in Mayo were left to fight on alone.""",
            date=when(1798, 9), camera={"center": [-8.4, 53.95], "zoom": 8.0},
            entities=[ent("Battle of Ballinamuck", "Q2888086", role="8 September"), ent(*REP, show=True), ent(*KGB, show=True)])
    st.state("hroute", line=chain(H1, H2))
    st.put("humbert", at=list(BALLINAMUCK), move="march", via=H2[1:-1])
    conj(st)
    st.put("crownwest", start=[-8.95, 53.80], at=[-7.65, 53.84], move="attack", via=[[-8.4, 53.8]])
    st.state("ballinamuck", active=True, state="captured", by="c")
    conj(st)

    st.step("stepkillalaend", "The slaughter at Killala", "23 September 1798", """Humbert's surrender left the Mayo rebels alone. On 23 September about 2,000 poorly armed insurgents, led by James Joseph MacDonnell, a scion of Mayo's surviving Catholic gentry, were slaughtered outside Killala in the last open-field engagement of the rebellion. Terror followed, and the High Sheriff Denis Browne earned the nickname Donnchadh an Rópa, Denis the Rope. Remnants of the Republic of Connacht held out for some months in the hills of Erris and Tyrawley and in Connemara, from where MacDonnell escaped to France.""",
            date=when(1798, 9), camera={"center": [-9.2, 54.1], "zoom": 8.6},
            entities=[ent("Battle of Killala", "Q4871438", role="23 September"), ent(*KOI, show=True)])
    st.state("connachtrep", active=False)
    st.hide("humbert")
    st.state("killala", state="captured", by="c")
    st.put("crownwest", start=[-7.65, 53.84], at=[-9.15, 54.12], move="attack", via=[[-8.55, 53.85], [-9.0, 54.0]])
    conj(st)

    st.step("steptoryisland", "Tory Island and the death of Tone", "12 October 1798", """A second French expedition carrying 3,000 men, with Theobald Wolfe Tone aboard, was intercepted off the coast of County Donegal on 12 October in the Battle of Tory Island. Tone was taken captive. He regretted nothing done to raise three million of his countrymen to the ranks of citizen, and lamented only the atrocities committed on both sides. Sentenced to hang, he reportedly cut his own throat on the eve of execution and died on 19 November. Bartlett proposes perhaps 10,000 dead for the whole island; Pakenham wrote of 30,000.""",
            date=when(1798, 10), camera={"center": [-8.7, 55.05], "zoom": 7.5},
            entities=[ent("Wolfe Tone", "Q437962", role="aboard the French squadron"), ent("Battle of Tory Island", "Q1134191", role="12 October"),
                      ent(*FR, show=True)])
    st.hide("crownwest")
    st.state("tory", active=True, state="contested")
    st.state("toneroute", active=True, line=sea_chain(TONE))
    st.put("tonefleet", start=[-9.9, 55.0], at=[-8.6, 55.28], move="sail", via=[[-9.2, 55.15]])
    conj(st)

    features = [
        city("dublin", DUBLIN, "Dublin", name="Dublin"),
        city("belfast", BELFAST, "Belfast", name="Belfast", qid="Q10686"),
        city("naas", NAAS, "Naas", name="Naas", kind="town"),
        city("carlow", CARLOW, "Carlow", name="Carlow", kind="town"),
        city("tara", TARA, "Hill of Tara", name="Hill of Tara", kind="site"),
        city("wexford", WEXFORD, "Wexford", name="Wexford", kind="town"),
        city("enniscorthy", ENNISCORTHY, "Enniscorthy", name="Enniscorthy", kind="town"),
        city("arklow", ARKLOW, "Arklow", name="Arklow", kind="town"),
        city("castlecomer", CASTLECOMER, "Castlecomer", name="Castlecomer", kind="town"),
        city("sallins", SALLINS, "Sallins", name="Sallins", kind="town"),
        city("saintfield", SAINTFIELD, "Saintfield", name="Saintfield", kind="town"),
        city("portaferry", PORTAFERRY, "Portaferry", name="Portaferry", kind="town"),
        city("castlebar", CASTLEBAR, "Castlebar", name="Castlebar", kind="town"),
        site("newross", NEW_ROSS, "Battle of New Ross, 5 June", "Battle of New Ross", "Q4871883"),
        site("scullabogue", SCULLABOGUE, "Scullabogue barn, 5 June", "Scullabogue Barn massacre", "Q7439416"),
        site("antrim", ANTRIM, "Battle of Antrim, 7 June", "Battle of Antrim", "Q4870313"),
        site("ballynahinch", BALLYNAHINCH, "Battle of Ballynahinch, 12-13 June", "Battle of Ballynahinch", "Q2888096"),
        site("vinegar", VINEGAR, "Battle of Vinegar Hill, 21 June", "Battle of Vinegar Hill", "Q2890346"),
        site("killala", KILLALA, "Killala, 23 September", "Battle of Killala", "Q4871438"),
        site("ballinamuck", BALLINAMUCK, "Battle of Ballinamuck, 8 September", "Battle of Ballinamuck", "Q2888086"),
        site("tory", TORY, "Battle of Tory Island, 12 October", "Battle of Tory Island", "Q1134191"),
        region("wexfordrep", "extent", "Area held by the Wexford rebels (approximate)", hull(OULART, WEXFORD, ENNISCORTHY, km=12), side="r"),
        region("connachtrep", "extent", "Area held by Humbert and the Mayo rebels (approximate)", hull(KILLALA, CASTLEBAR, km=22), side="f"),
        march("wexroute", "Wexford rebels' marches", chain(W1), route_kind="campaign"),
        march("wexnorth", "Wexford rebels' thrusts north (Bunclody, Arklow)", chain(WN), route_kind="campaign"),
        march("mroute", "Murphy's column after Vinegar Hill", chain(M1), route_kind="campaign"),
        march("hroute", "Humbert's march", chain(H1), route_kind="campaign"),
        march("toneroute", "Tone's squadron", sea_chain(TONE), route_kind="voyage"),
    ]
    return st.doc(
        schema=3, slug="irish-rebellion-of-1798", kind="war",
        entity={"name": "Irish Rebellion of 1798", "wikidata": "Q944941"},
        title="The Irish Rebellion of 1798", date_label="March-October 1798", year=1798,
        period={"start": {"year": 1798, "month": 3}, "end": {"year": 1798, "month": 10}},
        camera={"center": [-7.6, 53.6], "zoom": 6.2},
        intro="""In 1798 the Society of United Irishmen tried to win a republic with a secret, drilled movement whose paper strength Fitzgerald put at over a quarter of a million. It had begun in Belfast among Presbyterians who despaired of reform and sought a union with the Catholic majority, and it allied with the Defender secret societies; the grievances of rack-rented tenants, weavers and market-town traders drove recruitment. When arrests and martial law forced it into the open in late May, the result was not one rising but several uncoordinated ones: in Kildare and Meath near Dublin, in Carlow and Wexford in the south-east, where the rebels had some success and held out longest, and in Antrim and Down. A small French force landed in Mayo in August, after the rebels had been reduced to pockets of guerrilla resistance, and could not join them. Crown forces crushed each in turn.""",
        outcome="British victory: the rebellion was put down by October 1798, at a cost in lives that Bartlett puts at perhaps 10,000 and Pakenham at 30,000, and the Act of Union followed in 1800.",
        uncertainty="""Unit positions between battles, the rebel columns' lines, Humbert's inland march, the landing beach at Kilcummin, the Tory Island approach and both held areas (Wexford and Connacht) are conjectural reconstructions. Death-toll figures conflict: Pakenham's 30,000 against Bartlett's lower estimate of perhaps 10,000 for the whole island. Wexford's rebel and Crown numbers are approximate, and figures for the Crown side at Vinegar Hill vary: one account gives a force of 13,000 under General Lake, another says 20,000 government troops arrived with artillery and defeated the rebels there; neither names its source. The French surrender is dated both 8 September, the day of the Battle of Ballinamuck, and 9 September. Accounts of Catholic desertion at Ballynahinch are disputed.""",
        legend=[{"swatch": "#15803d", "label": "United Irishmen and rebels", "style": "dot"},
                {"swatch": "#b91c1c", "label": "Crown forces", "style": "dot"},
                {"swatch": "#1d4ed8", "label": "French expeditions", "style": "dot"},
                {"swatch": "#15803d", "label": "Rebel-held area (approximate)", "style": "fill"},
                {"swatch": "#475569", "label": "March or voyage (reconstructed)", "style": "line"}],
        sources=[{"title": "Irish Rebellion of 1798 — Wikipedia", "url": "https://en.wikipedia.org/wiki/Irish_Rebellion_of_1798", "kind": "web"},
                 {"title": "John Murphy (priest) — Wikipedia", "url": "https://en.wikipedia.org/wiki/John_Murphy_(priest)", "kind": "web"},
                 {"title": "Bagenal Harvey — Wikipedia", "url": "https://en.wikipedia.org/wiki/Bagenal_Harvey", "kind": "web"},
                 {"title": "Wolfe Tone — Wikipedia", "url": "https://en.wikipedia.org/wiki/Wolfe_Tone", "kind": "web"}],
        sides=[{"id": "r", "name": "United Irishmen", "color": "#15803d", "polity": {"name": SOC[0], "wikidata": SOC[1]}},
               {"id": "c", "name": "Crown forces", "color": "#b91c1c", "polity": {"name": KOI[0], "wikidata": KOI[1]}},
               {"id": "f", "name": "French Republic", "color": "#1d4ed8", "polity": {"name": FR[0], "wikidata": FR[1]}}],
        units=[{"id": "crowndublin", "side": "c", "kind": "army", "label": "Dublin garrison"},
               {"id": "rebelsdublin", "side": "r", "kind": "group", "label": "Dublin United Irishmen"},
               {"id": "kildare", "side": "r", "kind": "army", "label": "Kildare rebels"},
               {"id": "harvey", "side": "r", "kind": "army", "label": "Wexford rebel army"},
               {"id": "murphy", "side": "r", "kind": "army", "label": "Murphy's division"},
               {"id": "antrimreb", "side": "r", "kind": "army", "label": "McCracken's Antrim army"},
               {"id": "downreb", "side": "r", "kind": "army", "label": "Munro's Down army"},
               {"id": "nugent", "side": "c", "kind": "army", "label": "Nugent's force"},
               {"id": "camp", "side": "r", "kind": "camp", "label": "Rebel camp, Vinegar Hill"},
               {"id": "lake", "side": "c", "kind": "army", "label": "Lake's army"},
               {"id": "humbert", "side": "f", "kind": "army", "label": "Humbert's French"},
               {"id": "crownwest", "side": "c", "kind": "army", "label": "Crown forces in Connacht"},
               {"id": "tonefleet", "side": "f", "kind": "fleet", "label": "French squadron with Tone"}],
        features=features,
    )
