"""Third Battle of Ypres (Passchendaele), 31 July - 10 November 1917 - map story builder.

Anchor: Passendale village (places, osm admin boundary). Other anchors from `places`: Ypres, Zonnebeke,
Langemark, Poelkapelle, Sint-Juliaan, Frezenberg, Broodseinde, Gheluvelt, Polygoonbos, Houthulstbos, Roeselare.
Orientation: the Allies stand west of the Germans and face east; the Germans face west. The front runs
roughly north-south in the Gheluvelt/Menin Road sector and bends north-west towards the Steenbeek and the
French sector. The Passchendaele-Gheluvelt ridge runs south-west to north-east, ending at Passendale.
Corps frontages, block sizes and every line position are schematic reconstructions (conjectural); sources
give distances (e.g. 2,500-3,000 yd on 31 July, c. 1,500 yd on 20 September), dates and corps names only.
Source: Wikipedia, Third Battle of Ypres (sections Prelude, Battles, Aftermath).
"""
from pipeline.map_stories.geo import local
from pipeline.map_stories.layout import Story, ent, local_frame, when

ANCHOR = (3.02039, 50.90030)  # Passendale
P = local_frame(ANCHOR)


def L(lon, lat):
    e, n = local((lon, lat), ANCHOR)
    return P(e, n)


HANEBEEK = [[2.97439, 50.86837], [2.97303, 50.86886], [2.968, 50.86942], [2.96614, 50.87016], [2.96708, 50.86775], [2.9664, 50.86603], [2.96667, 50.86481], [2.96626, 50.86315], [2.96664, 50.86206], [2.96716, 50.86154], [2.96842, 50.86121], [2.96881, 50.86068], [2.96981, 50.86025], [2.97008, 50.85914], [2.97116, 50.85826], [2.9713, 50.85761], [2.97083, 50.85724], [2.97177, 50.85684], [2.972, 50.85634], [2.97126, 50.85581], [2.97164, 50.85557], [2.97108, 50.85477], [2.97077, 50.85316], [2.96974, 50.85161], [2.97009, 50.85148], [2.97058, 50.85039], [2.97061, 50.8493]]
STEENBEEK = [[2.89043, 50.91922], [2.88928, 50.91985], [2.88824, 50.92111], [2.88835, 50.92173], [2.88897, 50.92222], [2.88878, 50.92277], [2.88802, 50.92341], [2.88765, 50.92436], [2.88793, 50.92466], [2.88709, 50.92493], [2.88656, 50.9259], [2.88599, 50.9261], [2.88599, 50.92672], [2.88662, 50.92759], [2.88628, 50.92828], [2.88766, 50.92896], [2.88746, 50.9295], [2.88812, 50.92994]]
HOUTHULST = [[2.94067, 50.94612], [2.96865, 50.9505], [2.97432, 50.96049], [2.97124, 50.97092], [2.96325, 50.97467], [2.95899, 50.97476], [2.95769, 50.9759], [2.95351, 50.97807], [2.95148, 50.9741], [2.94658, 50.974], [2.94725, 50.97181], [2.94769, 50.96977], [2.94587, 50.95974], [2.94646, 50.95693], [2.94431, 50.95199], [2.94067, 50.94612]]
# hand-drawn from place points (conjectural)
RIDGE = [[2.9944, 50.8346], [2.9838, 50.8532], [2.9926, 50.8656], [3.0022, 50.8756], [3.0204, 50.9003]]
MENIN_ROAD = [[2.8846, 50.8522], [2.9424, 50.8448], [2.9944, 50.8346]]
POLYGON = [[2.9770, 50.8470], [2.9905, 50.8470], [2.9905, 50.8595], [2.9770, 50.8595], [2.9770, 50.8470]]


def build() -> dict:
    st = Story()

    def B(uid, e, n, f, w, state="ready", move=None, d=220, **kw):
        st.put(uid, at=P(e, n), facing=f, width=w, depth=d, state=state, move=move, conjectural=True, **kw)

    # ---- 1. Before the attack
    st.step("salient", "The Ypres salient before the offensive", "Night of 30-31 July 1917",
        """Haig wanted the ridges east of Ypres, then Roulers and the coast. Hubert Gough's Fifth Army had taken
        over the salient north of Messines Ridge on 10 June, with the French First Army on its left. Ahead lay the
        German 4th Army: ground-holding divisions in the forward zone and Eingreif counter-attack divisions stationed
        behind the Menin and Passchendaele ridges. The Gheluvelt plateau on the southern flank was the key ground,
        and Haig and his army commanders saw its capture as essential to any advance further north. Unit positions
        throughout are a schematic reconstruction.""",
        date=when(1917, 7, 30),
        entities=[ent("Douglas Haig", "Q312564", "British commander-in-chief"),
                  ent("Hubert Gough", "Q1364768", "Fifth Army")])
    B("fr-first", -11000, 3400, 65, 1600)
    B("br-xiv", -10300, 1400, 70, 1500)
    B("br-xviii", -9000, -900, 80, 1500)
    B("br-xix", -7600, -2700, 85, 1500)
    B("br-ii", -6000, -4800, 90, 2800)
    B("de-north", -9300, 2500, 245, 3600)
    B("de-centre1", -8000, -800, 255, 1600)
    B("de-centre2", -6600, -2800, 265, 1600)
    B("de-south", -5100, -4800, 270, 2600)
    B("de-eingreif", -2600, -1800, 270, 7000, d=300)
    st.put("br-gough", at=P(-12500, 0), conjectural=True)
    st.pin("br-gough", "br-xviii")
    st.put("de-armin", at=P(-1000, 0), conjectural=True)
    st.pin("de-armin", "de-eingreif")

    # ---- 2. 31 July
    st.step("pilckem", "Pilckem Ridge: the first day", "31 July 1917",
        """The infantry went forward at 3:50 a.m., still in darkness under low cloud. On the northern flank XIV
        Corps and the French First Army gained about 2,500-3,000 yd and reached the line of the Steenbeek. In the
        centre XVIII and XIX Corps pushed forward to the Steenbeek, the black line, and on the XIX Corps front fresh
        troops went on to the red line, about 4,000 yd from the start. The main attack, by II Corps across the
        Gheluvelt plateau, met the main German concentration of guns, ground-holding and Eingreif divisions; part
        of its second objective there was still in German hands on 10 August.""",
        date=when(1917, 7, 31))
    B("fr-first", -9100, 3700, 65, 1600, "engaged", "advance")
    B("br-xiv", -8400, 1900, 75, 1500, "engaged", "advance")
    B("br-xviii", -6200, -900, 85, 1500, "engaged", "advance")
    B("br-xix", -4500, -2900, 90, 1500, "engaged", "advance")
    B("br-ii", -5700, -4800, 90, 2800, "engaged", "advance")
    B("de-north", -8000, 3300, 245, 3600, "engaged", "retreat")
    B("de-centre1", -5700, -700, 260, 1600, "engaged", "retreat")
    B("de-centre2", -4000, -2900, 270, 1600, "engaged", "retreat")
    B("de-south", -5100, -4800, 270, 2600, "engaged")
    st.note(L(2.9373, 50.8902), "Steenbeek: the black line", "event")

    # ---- 3. noon counter-attack
    st.step("counter", "The noon counter-attack", "Around midday, 31 July",
        """Group Ypres threw its Eingreif divisions at the flanks of the British break-in, backed by every gun and
        aircraft in range. Three British brigades were driven back to the black line with about 70 per cent
        casualties. Mud, artillery and machine-gun fire stopped the German advance there. II Corps' attacks on the
        Gheluvelt plateau on 10 and 16 August would end the same way, isolated and driven back by counter-attacks.""",
        date=when(1917, 7, 31))
    B("de-eingreif", -5000, -1500, 270, 2800, "engaged", "attack", d=200)
    B("br-xviii", -6700, -900, 85, 1500, "wavering", "retreat")
    B("br-xix", -5500, -2700, 90, 1500, "wavering", "retreat")

    # ---- 4. August rain and Langemarck
    st.step("langemarck", "August rain and the attack at Langemarck", "16-18 August 1917",
        """August 1917 was overcast and windless, and heavy rain fell soon after the first attack. When II Corps
        attacked on 10 August, only the gains on Westhoek Ridge were held, and on 16 August the Fifth Army tried again to reach the green line beyond the
        Wilhelmstellung. On the Gheluvelt plateau II Corps was again thrown back by counter-attacks except near
        Westhoek. In the north XVIII Corps held the north end of St Julien and XIV Corps took Langemarck, while the
        French reached the Kortebeek.""",
        date=when(1917, 8, 16, end=(1917, 8, 18)))
    B("br-xiv", -7000, 1800, 80, 1500, "engaged", "advance")
    B("fr-first", -7300, 4000, 70, 1600, "engaged", "advance")
    B("de-north", -6200, 3600, 245, 3200, "engaged", "retreat")
    B("br-xviii", -6050, -900, 85, 1500, "engaged", "advance")
    B("br-xix", -5500, -2700, 90, 1500)
    B("de-eingreif", -3500, -1500, 270, 2800, "ready", "retreat")
    st.note(L(2.9184, 50.9135), "Langemarck taken, 16 Aug", "event")

    # ---- 5. pause and new method
    st.step("bite", "A pause, and bite-and-hold", "Late August to mid-September 1917",
        """On 25 August Haig moved the main effort to Herbert Plumer's Second Army. After a pause of about three
        weeks, Plumer meant to take the Gheluvelt plateau in four limited steps, six days apart, to bring up guns
        and supplies, with the infantry consolidating each gain ready to beat off counter-attacks. Far more guns
        were concentrated: 575 heavy and medium and 720 field pieces for the next attack, more than twice the number
        at Pilckem Ridge. In dry early September the British supply problems eased. Second Army corps now held the
        southern end of the line.""",
        date=when(1917, 9, 1))
    st.hide("br-ii")
    st.hide("de-centre2")
    B("br-x", -5500, -6000, 90, 2200)
    B("br-anz", -5300, -4000, 90, 2400)
    B("de-south", -4300, -5000, 270, 4800)
    B("de-eingreif", -1800, -3000, 270, 6000, move="march", d=300)
    st.put("br-plumer", at=P(-7500, -5800), conjectural=True)
    st.pin("br-plumer", "br-x")

    # ---- 6. Menin Road
    st.step("menin", "Menin Road Ridge", "20 September 1917",
        """The plan put more weight on heavy and medium artillery to destroy German concrete pillboxes and machine-gun
        nests, and on aircraft to watch German troop movements. On a 14,500 yd front the Allies attacked in good
        weather and by mid-morning held most objectives to a depth of about 1,500 yd. The Germans made hasty
        counter-attacks from about 3:00 p.m. into the evening, and all of them
        either failed or gained only a temporary foothold. A well-prepared attack in dry weather had worked.""",
        date=when(1917, 9, 20))
    B("br-x", -3900, -6000, 90, 2200, "engaged", "advance")
    B("br-anz", -3600, -4000, 90, 2400, "engaged", "advance")
    B("de-south", -3100, -5000, 270, 4800, "engaged", "retreat")
    B("de-eingreif", -2200, -4500, 270, 3400, "engaged", "attack", d=200)
    st.note(L(2.9944, 50.8346), "Gheluvelt plateau", "label")

    # ---- 7. Polygon Wood
    st.step("polygon", "Polygon Wood", "26 September 1917",
        """The Second Army shifted corps boundaries so each attacking division had about 1,000 yd of front, and
        extended roads and light railways to the new line to bring guns and ammunition forward. It attacked at 5:50 a.m. behind a five-layer barrage of guns and machine-guns, advancing by compass in the
        morning mist. Each of the three German ground-holding divisions now had an Eingreif division behind it,
        double the ratio of 20 September, yet no ground taken was lost, and the German counter-attacks only reached
        the ground to which survivors of the front divisions had fallen back.""",
        date=when(1917, 9, 26))
    B("br-x", -3000, -5800, 90, 2200, "engaged", "advance")
    B("br-anz", -2800, -4300, 90, 2400, "engaged", "advance")
    B("de-south", -1800, -5400, 270, 3600, "engaged", "retreat")
    B("de-eingreif", -1200, -3500, 270, 3400, "ready", "retreat", d=200)

    # ---- 8. Broodseinde
    st.step("broodseinde", "Broodseinde Ridge", "4 October 1917",
        """Rain returned on the morning of 4 October. The Germans were themselves about to counter-attack around
        Zonnebeke, and I Anzac Corps found men rising from shell-holes in no man's land and more hidden in craters.
        Most of the German 45th Reserve Division was overrun or fell back through the barrage, the Australians took Zonnebeke and cleared pillboxes
        one by one, and Broodseinde Ridge was won. Plumer declined to exploit at once because eight fresh German
        divisions stood behind the field, and a repulse at 19 Metre Hill cancelled the Fifth Army's push.""",
        date=when(1917, 10, 4))
    B("br-anz", -1700, -3200, 70, 2400, "engaged", "advance")
    B("br-x", -2300, -5800, 90, 2200, "engaged", "advance")
    B("br-xix", -4500, -2500, 90, 1500, "engaged", "advance")
    B("br-iianz", -2900, -1700, 60, 1600)
    B("de-south", -700, -4400, 250, 4000, "engaged", "retreat")
    B("de-eingreif", -800, -1500, 270, 3000, "engaged", "retreat", d=200)
    st.note(L(3.0022, 50.8756), "Broodseinde", "label")

    # ---- 9. Poelcappelle
    st.step("poelcappelle", "Poelcappelle", "9 October 1917",
        """The French First Army and the British Second and Fifth Armies attacked on 9 October along 13,500 yd, from
        south of Broodseinde to the St Jansbeek, meaning to advance half the distance from Broodseinde ridge to
        Passchendaele. Gains in the north were kept, but German counter-attacks regained most ground before
        Passchendaele and on the Becelaere and Gheluvelt spurs. William Birdwood later wrote that the return of heavy
        rain and mud sloughs was the main cause of the failure to hold captured ground.""",
        date=when(1917, 10, 9))
    B("fr-first", -5800, 4400, 70, 1600, "engaged", "advance")
    B("br-xiv", -5000, 2200, 80, 1500, "engaged", "advance")
    B("br-xviii", -4800, -300, 85, 1500, "engaged", "advance")
    B("br-iianz", -1300, -2000, 50, 1800, "engaged", "advance")
    B("de-north", -4500, 3800, 245, 3200, "engaged", "retreat")
    B("de-centre1", -3800, -300, 260, 1600, "engaged", "retreat")
    B("de-south", -100, -1400, 270, 3200, "engaged", "retreat")
    B("de-eingreif", 400, -800, 270, 3000, "ready", "retreat", d=200)
    st.note(L(2.9572, 50.9180), "Poelkapelle", "label")

    # ---- 10. 12 October
    st.step("october12", "First Battle of Passchendaele", "12 October 1917",
        """Another attempt to reach Passchendaele came in heavy rain and deep mud, with little artillery able to move
        closer and tired troops. A modest advance was largely undone by counter-attacks, though the Guards took the
        west end of the Vijwegen spur, overlooking the south end of Houthulst Forest. There were 13,000 Allied
        casualties, including 2,735 New Zealanders, 845 of them dead or stranded in the mud of no man's land. On 13 October Haig and his army commanders agreed to
        pause until weather and roads improved.""",
        date=when(1917, 10, 12))
    B("br-iianz", -1000, -1700, 50, 1800, "wavering", "advance")
    B("de-south", -100, -1400, 270, 3200, "engaged")
    st.note(L(3.0204, 50.9003), "Passchendaele still German", "event")

    # ---- 11. Canadians arrive
    st.step("canadians", "The Canadian Corps takes over", "18-22 October 1917",
        """The four divisions of the Canadian Corps were brought up from Lens and relieved II Anzac Corps on
        18 October, finding the line close to the one the 1st Canadian Division had held in April 1915. While the
        Fifth Army kept up pressure with minor actions on 20-22 October, supporting the French attack at La
        Malmaison, the Canadians planned three limited attacks for 26 October, 30 October and 6 November. On the
        German side Ludendorff wanted to hold the ridge, while Kuhl argued for a retreat.""",
        date=when(1917, 10, 18, end=(1917, 10, 22)))
    B("br-iianz", -3300, -1500, 50, 1800, "ready", "retreat", frame=False)
    B("br-anz", -1700, -3200, 70, 2400)
    B("br-can", -1200, -2300, 40, 2200, "ready")
    B("de-south", -100, -1400, 270, 3200, "ready")

    # ---- 12. 26 October
    st.step("oct26", "First Canadian attack", "26 October 1917",
        """The 3rd Canadian Division took its objective at Wolf Copse and swung back its northern flank to join the
        neighbouring Fifth Army division. The 4th Canadian Division reached its objectives but was slowly forced
        out of Decline Copse by counter-attacks and by poor communication between the Canadians and the
        Australians to the south. The 26 October attack opened the Second Battle of Passchendaele.""",
        date=when(1917, 10, 26))
    st.hide("br-iianz")
    B("br-can", -700, -2000, 45, 2200, "engaged", "advance")
    B("de-south", -100, -1400, 270, 3200, "engaged")

    # ---- 13. 30 October
    st.step("oct30", "Crest Farm", "30 October 1917",
        """The second stage began on 30 October. On the southern flank the Canadians quickly captured Crest Farm and
        sent patrols past the final objective into Passchendaele. The northern flank again met stiff resistance:
        the 3rd Canadian Division took Vapour Farm, Furst Farm and the Meetcheele crossroads but stopped short of
        its goal. A week's pause followed, with the Second Army taking over more of the front, and three dry days
        from 3 to 5 November eased preparations.""",
        date=when(1917, 10, 30))
    B("br-can", -600, -1500, 45, 2200, "engaged", "advance")
    st.note(L(3.0095, 50.8960), "Crest Farm area", "label", conjectural=True)

    # ---- 14. 6 November
    st.step("village", "Passchendaele is taken", "6 November 1917",
        """On the morning of 6 November the 1st and 2nd Canadian Divisions attacked. In less than three hours many
        units had reached their final objectives and Passchendaele was captured. The village stands at about 50 m on
        the last ridge east of Ypres, 5 miles from Roulers; beyond it the ground falls away to a plain further
        north.""",
        date=when(1917, 11, 6))
    B("br-can", 100, -200, 45, 2200, "engaged", "advance")
    B("de-south", 1300, 300, 270, 3200, "engaged", "retreat")
    B("de-eingreif", 2500, 100, 270, 3000, "ready", "retreat", d=200)

    # ---- 15. 10 Nov
    st.step("end", "The last attack and the end of the campaign", "10 November 1917",
        """On 10 November the Canadian Corps attacked again to gain the remaining high ground north of the
        village, near Hill 52. It was the last substantial British attack: after Caporetto, British and French
        troops were sent to Italy, and the loss of resources forced Haig to end the offensive short of Westrozebeke.
        The German submarine bases on the coast had not been taken, and local attacks went on in December and early
        in the new year. Whether the gains were worth the cost has been argued ever since.""",
        date=when(1917, 11, 10))
    B("br-can", 300, 600, 45, 2200, "engaged", "advance")
    B("de-south", 1300, 300, 270, 3200, "engaged")

    return st.doc(
        slug="battle-of-passchendaele", kind="battle",
        entity={"name": "Battle of Passchendaele", "wikidata": "Q426227"},
        title="Battle of Passchendaele (Third Battle of Ypres)",
        date_label="31 July - 10 November 1917", year=1917,
        intro="""The Third Battle of Ypres, usually called Passchendaele, was the British-led Allied offensive of the
        summer and autumn of 1917 to win the ridges south and east of Ypres in West Flanders. Douglas Haig aimed to
        take Passchendaele ridge, then advance on Roulers and clear the Belgian coast. The campaign opened on 31 July
        with Gough's Fifth Army and the French First Army; on 25 August the main effort passed to Plumer's Second
        Army, whose short, heavily supported advances in September and early October won Menin Road Ridge, Polygon
        Wood and Broodseinde. Wet weather and German counter-attack
        divisions slowed the advance, and the Canadian Corps finally took Passchendaele village on 6 November. Troop
        positions in this reconstruction are schematic.""",
        outcome="""The Allies took Passchendaele ridge by 10 November but not Roulers or the coast; losses and the worth of
        the gain remain disputed.""",
        uncertainty="""Corps names, dates, distances and ground gained are recorded, but not exact unit positions, so
        every unit's position, frontage and line of advance is a schematic reconstruction. Unit sizes are not
        given; frontages indicate relative front, not numbers of men. Only the lower course of the Steenbeek, near
        Steenstraat, is reconstructed. The ridge line, the Menin Road and the outline of Polygon Wood are
        reconstructed from named places. The 31 July advances are summarised by distance only, and
        Passchendaele's exact limit on 10 November is approximate.""",
        sources=[{"title": "Third Battle of Ypres - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Passchendaele", "kind": "web"}],
        sides=[
            {"id": "a", "name": "Allies (British Empire, French, Belgian)", "color": "#b91c1c",
             "commanders": [{"name": "Douglas Haig", "wikidata": "Q312564", "role": "BEF commander"},
                            {"name": "Hubert Gough", "wikidata": "Q1364768", "role": "Fifth Army"},
                            {"name": "Herbert Plumer", "wikidata": "Q336040", "role": "Second Army"}],
             "strength": "50 divisions; 6 divisions", "losses": "240,000-448,614 (disputed)"},
            {"id": "b", "name": "German Empire", "color": "#374151",
             "polity": {"name": "German Empire", "wikidata": "Q43287"},
             "commanders": [{"name": "Erich Ludendorff", "wikidata": "Q58579", "role": "OHL"},
                            {"name": "Rupprecht of Bavaria", "wikidata": "Q44893", "role": "Army group"},
                            {"name": "Friedrich Sixt von Armin", "wikidata": "Q73384", "role": "4th Army"}],
             "strength": "77-83 divisions", "losses": "217,000-400,000 incl. 24,065 prisoners (disputed)"},
        ],
        units=[
            {"id": "fr-first", "side": "a", "kind": "infantry", "label": "French First Army"},
            {"id": "br-xiv", "side": "a", "kind": "infantry", "label": "XIV Corps"},
            {"id": "br-xviii", "side": "a", "kind": "infantry", "label": "XVIII Corps"},
            {"id": "br-xix", "side": "a", "kind": "infantry", "label": "XIX Corps"},
            {"id": "br-ii", "side": "a", "kind": "infantry", "label": "II Corps"},
            {"id": "br-x", "side": "a", "kind": "infantry", "label": "X Corps"},
            {"id": "br-anz", "side": "a", "kind": "infantry", "label": "I Anzac Corps"},
            {"id": "br-iianz", "side": "a", "kind": "infantry", "label": "II Anzac Corps"},
            {"id": "br-can", "side": "a", "kind": "infantry", "label": "Canadian Corps"},
            {"id": "br-gough", "side": "a", "kind": "commander", "label": "Gough (Fifth Army)"},
            {"id": "br-plumer", "side": "a", "kind": "commander", "label": "Plumer (Second Army)"},
            {"id": "de-north", "side": "b", "kind": "infantry", "label": "Northern ground-holding divisions"},
            {"id": "de-centre1", "side": "b", "kind": "infantry", "label": "Centre ground-holding division"},
            {"id": "de-centre2", "side": "b", "kind": "infantry", "label": "Frezenberg-sector division"},
            {"id": "de-south", "side": "b", "kind": "infantry", "label": "Gheluvelt-Ridge divisions"},
            {"id": "de-eingreif", "side": "b", "kind": "infantry", "label": "Eingreif counter-attack divisions"},
            {"id": "de-armin", "side": "b", "kind": "commander", "label": "Sixt von Armin (4th Army)"},
        ],
        terrain=[
            {"id": "ridge", "kind": "ridge", "label": "Gheluvelt-Passchendaele ridge", "line": RIDGE, "conjectural": True},
            {"id": "menin-road", "kind": "road", "label": "Menin Road", "line": MENIN_ROAD, "conjectural": True},
            {"id": "hanebeek", "kind": "stream", "label": "Hanebeek", "line": HANEBEEK},
            {"id": "steenbeek", "kind": "stream", "label": "Steenbeek (lower course)", "line": STEENBEEK},
            {"id": "houthulst", "kind": "woods", "label": "Houthulst Forest", "area": HOUTHULST},
            {"id": "polygon-wood", "kind": "woods", "label": "Polygon Wood", "area": POLYGON, "conjectural": True},
            {"id": "ypres", "kind": "city", "label": "Ypres", "at": [2.8846, 50.8522]},
            {"id": "passendale", "kind": "village", "label": "Passchendaele", "at": [3.0204, 50.9003]},
            {"id": "zonnebeke", "kind": "village", "label": "Zonnebeke", "at": [2.9875, 50.8732]},
            {"id": "langemark", "kind": "village", "label": "Langemarck", "at": [2.9184, 50.9135]},
            {"id": "poelkapelle", "kind": "village", "label": "Poelcappelle", "at": [2.9572, 50.918]},
            {"id": "stjulien", "kind": "village", "label": "St Julien", "at": [2.9373, 50.8902]},
            {"id": "roeselare", "kind": "town", "label": "Roulers", "at": [3.1244, 50.945]},
        ],
    )
