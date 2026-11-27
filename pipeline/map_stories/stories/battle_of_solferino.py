"""Battle of Solferino, 24 June 1859 - map story builder.

Anchors: Solferino (OSM, 10.56668,45.36858); other villages from `places` (San Martino, Pozzolengo, Cavriana,
Medole, Guidizzolo, Castiglione, Madonna della Scoperta, Monte Fontana). Sources: Wikipedia "Battle of Solferino".
Orientation: French (I, II corps, Guard) west of Solferino facing east; IV Corps at Medole facing east/south-east;
Sardinians north-west of San Martino facing north-east; Austrians on the Solferino-Cavriana heights and around
Guidizzolo facing west; VIII Corps at San Martino/Pozzolengo facing south-west. Unit depths and exact corps
positions are reconstructed (conjectural); the Mincio runs off-frame east at about 9-10 km.
"""
from pipeline.map_stories.geo import ellipse, local
from pipeline.map_stories.layout import Story, local_frame

ANCHOR = (10.56668, 45.36858)
P = local_frame(ANCHOR)


def V(lon, lat):
    e, n = local((lon, lat), ANCHOR)
    return P(e, n)


SOLF = V(10.56668, 45.36858)
SANM = V(10.59795, 45.43866)
POZZ = V(10.63137, 45.40597)
CAVR = V(10.60079, 45.35133)
MEDO = V(10.51441, 45.32425)
GUID = V(10.58048, 45.32068)
CAST = V(10.48887, 45.38968)
MADO = V(10.58074, 45.39071)
FONT = V(10.63523, 45.37883)


def build() -> dict:
    st = Story()
    st.step("approach", "Two armies blunder into each other", "23 June 1859", """
        On 22 June the allied army, about 96,000 French and 37,000 Piedmontese, crossed from the Chiese towards the Mincio.
        The French I and II Corps held the centre, the III and IV Corps the right, the Piedmontese divisions the left, and the
        Imperial Guard followed in reserve. Next day Franz Joseph brought his 1st and 2nd Armies back west over the Mincio to
        meet them. Neither side knew the other was so close, so the fight would start in a place nobody had chosen.""")
    st.put("fr-1", at=P(-5000, -300), facing=90, width=1400, depth=120, state="ready", frame=True)
    st.put("fr-2", at=P(-5200, -2200), facing=90, width=1400, depth=120)
    st.put("fr-3", at=P(-6000, -4500), facing=90, width=1400, depth=120, conjectural=True)
    st.put("fr-4", at=P(-5500, -5000), facing=90, width=1800, depth=100)
    st.put("fr-guard", at=P(-5500, -1300), facing=90, width=1000, depth=100, conjectural=True)
    st.put("sard", at=P(-2800, 5800), facing=40, width=2400, depth=100, conjectural=True)
    st.put("au-5", at=P(300, 250), facing=270, width=1500, depth=120, conjectural=True)
    st.put("au-7", at=P(1300, -700), facing=270, width=1400, depth=120, conjectural=True)
    st.put("au-1", at=P(2500, -1400), facing=270, width=1400, depth=120, conjectural=True)
    st.put("au-3-11", at=P(1500, -4300), facing=250, width=2200, depth=120, conjectural=True)
    st.put("au-9", at=P(3000, -3500), facing=250, width=1500, depth=120, conjectural=True)
    st.put("au-8", at=P(2700, 7200), facing=235, width=3000, depth=150, conjectural=True)
    st.pin("napoleon", "fr-guard")
    st.pin("victor-emmanuel", "sard")
    st.pin("franz-joseph", "au-7")
    st.note(P(-3000, -2200), "Allies on the march east", "label")
    st.note(P(4200, -600), "Austrian armies turn west", "label")

    st.step("medole", "Niel meets the Austrians at Medole", "c. 4:00", """
        The first shots came in the south. Marching towards Guidizzolo, Niel's IV Corps ran into an Austrian infantry regiment
        of the 1st Army and chose to fight at once, deploying east of Medole. His three infantry divisions and a cavalry brigade
        had to cover a thin front of about five kilometres, but the stand pinned the Austrian III, IX and XI Corps and kept them
        from reinforcing the Austrian 2nd Army around Solferino.""")
    st.put("fr-4", at=P(-3200, -4700), move="advance", state="engaged", width=4800, facing=80)
    st.put("au-3-11", at=P(-2300, -4600), facing=260, move="attack", state="engaged", width=3400, conjectural=True)
    st.note(P(-2800, -3200), "Niel holds a 5 km front", "clash")

    st.step("solferino-open", "I Corps and Mac-Mahon open the centre", "c. 4:30-5:00", """
        Around half past four the lead divisions of Baraguey d'Hilliers's I Corps, with Desvaux's cavalry, met Stadion's
        Austrian V Corps near Castiglione delle Stiviere. At about five Mac-Mahon's II Corps found Hungarian troops near Ca'
        Morino. The Austrians held Solferino, Cavriana and Volta Mantovana, three corps strong, and for hours threw back every
        French attack on those heights.""")
    st.put("fr-1", at=P(-2000, 300), move="advance", state="engaged", facing=85)
    st.put("au-5", at=P(-300, 250), state="engaged", facing=270)
    st.put("fr-2", at=P(-2500, -1800), move="advance", state="engaged", facing=80)
    st.put("au-7", at=P(900, -800), state="engaged", facing=265, conjectural=True)
    st.put("fr-guard", at=P(-4500, -300), move="advance", conjectural=True)
    st.note(P(-1200, 350), "Fight for Solferino heights", "clash")

    st.step("san-martino-1", "The Piedmontese attack San Martino", "7:00-midday", """
        In the north the four Sardinian divisions met the Austrian VIII Corps under Benedek about seven o'clock. Benedek had
        39,000 men and 80 guns against some 22,000 Piedmontese with 48 guns, and he held the hills around San Martino, Madonna
        della Scoperta and Pozzolengo. Between seven in the morning and five in the afternoon the Piedmontese took San Martino
        three times, and each time the Austrians threw them out again at heavy cost.""")
    st.put("sard", at=P(1000, 6000), move="attack", state="engaged", facing=50, width=2600, strength_n=22000)
    st.put("au-8", at=P(2300, 7300), state="engaged", facing=235, strength_n=39000, conjectural=True)
    st.note(SANM, "San Martino changes hands", "clash")

    st.step("midday", "Fed into the fire: the Guard goes in", "c. 11:00-14:00", """
        Napoleon III, with no fixed plan, fed the divisions of the Imperial Guard into the struggle for Solferino rather than
        holding them back. Stadion also received help from Clam-Gallas's I Corps, but the French pressed in from several sides.
        By about two o'clock the cemetery and the town were encircled. In the south Niel's line was still bending, not
        breaking, and by early afternoon the Austrian attacks there had failed.""")
    st.put("fr-guard", at=P(-900, -300), move="attack", state="engaged", facing=90, conjectural=True)
    st.put("au-5", at=P(0, 200), state="wavering", facing=270, width=1000)
    st.put("au-1", at=P(1800, -1300), move="march", facing=270, conjectural=True)
    st.put("fr-4", at=P(-2300, -4800), move="advance", state="engaged", facing=75)
    st.note(P(100, 100), "Cemetery and town surrounded", "event")

    st.step("guidizzolo", "Niel strikes at Guidizzolo", "c. 15:00-17:00", """
        Around three Renault's division of Canrobert's III Corps reached Robecco, and the reinforced Niel pushed on
        towards Guidizzolo. The Austrian III and XI Corps, however, arrived in strength and halted the French assault. After
        two hours of fighting Niel drew back. The 1st Army's counterattacks, which were meant to turn the French right, never
        got through to the centre.""")
    st.put("fr-4", at=P(-600, -4800), move="attack", facing=80, state="engaged")
    st.put("au-3-11", at=P(700, -4700), move="advance", state="engaged", facing=255, conjectural=True)
    st.put("fr-3", at=P(-3200, -3800), move="march", facing=75, state="ready", conjectural=True)
    st.note(GUID, "Guidizzolo attack stopped", "clash")

    st.step("cavriana", "Canrobert and the Guard break the centre", "15:00-18:00", """
        From about three o'clock the French reserves, Canrobert's III Corps and the Guard under Regnaud, attacked Cavriana,
        which Clam-Gallas's I Corps defended. The town fell about six o'clock. With Cavriana gone the Austrian centre was
        broken, and Franz Joseph ordered a general retreat of both armies. Solferino's heights were already in French hands.""")
    st.put("fr-3", at=P(1200, -1900), move="attack", state="engaged", facing=95, conjectural=True)
    st.put("fr-guard", at=P(1400, -600), move="attack", state="engaged", facing=105, conjectural=True)
    st.put("au-1", at=P(3000, -1500), state="routed", facing=100, move="retreat", conjectural=True)
    st.put("au-5", at=P(1500, 200), state="routed", facing=100, move="retreat", conjectural=True)
    st.put("au-7", at=P(2300, -800), state="routed", facing=100, move="retreat", conjectural=True)
    st.put("fr-1", at=P(300, 300), state="ready", facing=90, move="advance")
    st.put("fr-2", at=P(100, -1500), state="ready", facing=90, move="advance")
    st.note(CAVR, "Cavriana taken, 6 pm", "capture")

    st.step("san-martino-2", "Benedek holds on at San Martino", "17:00-20:00", """
        Benedek was ordered to retreat with the rest of the army but ignored the order and kept fighting. At eight in the
        evening a fourth Sardinian assault finally won San Martino and the neighbouring hills. A last Austrian counterattack
        failed, and VIII Corps then withdrew. The Piedmontese had paid dearly for a village that the main battle had by then
        made irrelevant to the outcome.""")
    st.put("sard", at=P(2000, 7000), move="attack", facing=50, state="engaged")
    st.put("au-8", at=P(3500, 7700), move="retreat", state="wavering", facing=235, conjectural=True)
    st.note(SANM, "Fourth assault wins San Martino, 8 pm", "capture")

    st.step("retreat", "The Austrians fall back on the Quadrilateral", "evening, 24 June", """
        After more than nine hours, the Austrians gave up their positions and retired east across the Mincio towards the
        Quadrilateral fortresses. The Austrians lost about 22,300 killed, wounded and missing, and the allies about
        17,000. Wounded men lay across the fields. Henry Dunant, staying at Castiglione, helped carry them to the cathedral
        and later wrote the book that led to the Red Cross.""")
    st.put("au-1", at=P(6500, -1500), move="retreat", state="routed", conjectural=True)
    st.put("au-5", at=P(5500, 0), move="retreat", state="routed", conjectural=True)
    st.put("au-7", at=P(6000, -900), move="retreat", state="routed", conjectural=True)
    st.put("au-3-11", at=P(4500, -4000), move="retreat", state="routed", conjectural=True)
    st.put("au-9", at=P(5500, -3000), move="retreat", state="routed", conjectural=True)
    st.put("au-8", at=P(5500, 6500), move="retreat", state="routed", conjectural=True)
    st.note(CAST, "Wounded carried to Castiglione", "event")

    return st.doc(
        slug="battle-of-solferino", kind="battle", entity={"name": "Battle of Solferino", "wikidata": "Q324916"},
        title="Battle of Solferino", date_label="24 June 1859", year=1859,
        intro=("On 24 June 1859, south of Lake Garda, the French army of Napoleon III and the Piedmontese of Victor Emmanuel II "
               "fought the Austrian army of Emperor Franz Joseph in the climax of the Second Italian War of Independence. About "
               "130,000 Austrians faced some 133,000 allies, though not all took part. Both armies had set out expecting no "
               "battle that day, and the fighting broke up into three separate engagements: Medole in the south, Solferino in "
               "the centre and San Martino in the north. It was the last major battle fought with all the armies under their "
               "monarchs, and the human cost of it inspired Henry Dunant."),
        outcome="Franco-Sardinian victory; Austria withdrew behind the Mincio, and the Armistice of Villafranca followed on 11 July.",
        uncertainty=("Corps positions, depths and the exact lines of advance are reconstructed from village locations and the "
                     "times in the sources; all such placements are marked conjectural. Exact hours differ between accounts, "
                     "and casualty totals differ slightly between the infobox and the results text. The Mincio and the lake are not hand drawn."),
        sources=[{"title": "Battle of Solferino - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Solferino", "kind": "web"}],
        sides=[
            {"id": "fr", "name": "France and Sardinia", "color": "#1d4ed8",
             "polity": {"name": "Second French Empire", "wikidata": "Q71092"},
             "commanders": [{"name": "Napoleon III", "wikidata": "Q7721", "role": "Emperor, commander"},
                            {"name": "Victor Emmanuel II", "wikidata": "Q168691", "role": "King of Sardinia"}],
             "strength": "c. 130,000-133,000, 320 guns", "losses": "c. 16,700 killed, wounded and missing"},
            {"id": "au", "name": "Austria", "color": "#ca8a04",
             "polity": {"name": "Austrian Empire", "wikidata": "Q131964"},
             "commanders": [{"name": "Franz Joseph I", "wikidata": "Q51056", "role": "Emperor, commander"}],
             "strength": "c. 129,000, 429 guns", "losses": "c. 22,300 killed, wounded and missing"},
        ],
        units=[
            {"id": "fr-1", "side": "fr", "kind": "infantry", "label": "I Corps (Baraguey d'Hilliers)"},
            {"id": "fr-2", "side": "fr", "kind": "infantry", "label": "II Corps (Mac-Mahon)"},
            {"id": "fr-3", "side": "fr", "kind": "infantry", "label": "III Corps (Canrobert)"},
            {"id": "fr-4", "side": "fr", "kind": "infantry", "label": "IV Corps (Niel)"},
            {"id": "fr-guard", "side": "fr", "kind": "heavy_infantry", "label": "Imperial Guard"},
            {"id": "sard", "side": "fr", "kind": "infantry", "label": "Piedmontese, four divisions", "strength": "c. 22,000 and 48 guns"},
            {"id": "au-5", "side": "au", "kind": "infantry", "label": "V Corps (Stadion)"},
            {"id": "au-7", "side": "au", "kind": "infantry", "label": "VII Corps"},
            {"id": "au-1", "side": "au", "kind": "infantry", "label": "I Corps (Clam-Gallas)"},
            {"id": "au-3-11", "side": "au", "kind": "infantry", "label": "III and XI Corps"},
            {"id": "au-9", "side": "au", "kind": "infantry", "label": "IX Corps"},
            {"id": "au-8", "side": "au", "kind": "infantry", "label": "VIII Corps (Benedek)", "strength": "c. 39,000 and 80 guns"},
            {"id": "napoleon", "side": "fr", "kind": "commander", "label": "Napoleon III"},
            {"id": "victor-emmanuel", "side": "fr", "kind": "commander", "label": "Victor Emmanuel II"},
            {"id": "franz-joseph", "side": "au", "kind": "commander", "label": "Franz Joseph I"},
        ],
        terrain=[
            {"id": "solferino", "kind": "village", "label": "Solferino", "at": SOLF},
            {"id": "cavriana", "kind": "village", "label": "Cavriana", "at": CAVR},
            {"id": "medole", "kind": "village", "label": "Medole", "at": MEDO},
            {"id": "guidizzolo", "kind": "village", "label": "Guidizzolo", "at": GUID},
            {"id": "san-martino", "kind": "village", "label": "San Martino", "at": SANM},
            {"id": "pozzolengo", "kind": "village", "label": "Pozzolengo", "at": POZZ},
            {"id": "castiglione", "kind": "town", "label": "Castiglione delle Stiviere", "at": CAST},
            {"id": "scoperta", "kind": "village", "label": "Madonna della Scoperta", "at": MADO},
            {"id": "fontana", "kind": "hill", "label": "Monte Fontana", "area": ellipse(FONT, 600, 450), "conjectural": True},
            {"id": "heights", "kind": "ridge", "label": "Solferino-Cavriana heights", "line": [list(SOLF), list(P(1300, -700)), list(CAVR)], "conjectural": True},
        ],
    )
