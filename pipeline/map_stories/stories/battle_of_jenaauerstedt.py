"""Battle of Jena-Auerstedt, 14 October 1806 - map story builder.

Anchors: Jena field from Cospeda (11.55811, 50.95055) with Closewitz, Luetzeroda, Vierzehnheiligen and Isserstedt
at their `places` points; Auerstedt field from Hassenhausen (11.65778, 51.12751) with Poppel, Gernstedt, Auerstedt.
Orientation: at Jena the French stood on the plateau above the town and faced north-west; Hohenlohe's Prussians stood
west and north-west of them around Luetzeroda and Vierzehnheiligen and faced south-east. At Auerstedt Davout held
Hassenhausen facing west; the Prussians came from the west through Poppel and faced east, Blucher on their left (north).
The Lisbach is hand-drawn (conjectural). Unit positions are reconstructed from the Wikipedia account.

SUPPORT:
jena-dispositions: Battle of Jena-Auerstedt > Background; > Overview; > Battle of Jena > Plan
jena-flanks: Battle of Jena-Auerstedt > Battle of Jena > Battle
jena-ney: Battle of Jena-Auerstedt > Battle of Jena > Battle
jena-guard: Battle of Jena-Auerstedt > Battle of Jena > Battle
jena-decisive: Battle of Jena-Auerstedt > Battle of Jena > Battle; > Overview
jena-rout: Battle of Jena-Auerstedt > Overview; > Battle of Jena > Battle
aue-contact: Battle of Jena-Auerstedt > Battle of Auerstedt
aue-hassenhausen: Battle of Jena-Auerstedt > Battle of Auerstedt
aue-reinforce: Battle of Jena-Auerstedt > Battle of Auerstedt
aue-assault: Battle of Jena-Auerstedt > Battle of Auerstedt
aue-reserves: Battle of Jena-Auerstedt > Battle of Auerstedt
aue-counter: Battle of Jena-Auerstedt > Battle of Auerstedt
aftermath: Battle of Jena-Auerstedt > Aftermath; > Overview
"""
from pipeline.map_stories.geo import ellipse, local
from pipeline.map_stories.layout import Story, ent, local_frame, when

COSPEDA = (11.55811, 50.95055)
HASS = (11.65778, 51.12751)
P = local_frame(COSPEDA)
Q = local_frame(HASS)


def jp(lon, lat):
    e, n = local((lon, lat), COSPEDA)
    return P(e, n)


def ap(lon, lat):
    e, n = local((lon, lat), HASS)
    return Q(e, n)


JENA_UNITS = ["fr-soult", "fr-lannes", "fr-augereau", "fr-ney", "fr-guard", "fr-murat", "fr-napoleon",
              "pr-tauentzien", "pr-grawert", "pr-ruchel"]
LISBACH = [Q(-3000, 2600), Q(-3150, 1000), Q(-3050, -600), Q(-3300, -2600)]
KOSEN_ROAD = [ap(11.72213, 51.13358), Q(2500, 300), Q(500, 0), Q(-1500, -150), ap(11.62826, 51.12674),
              ap(11.61279, 51.11667)]


def build() -> dict:
    st = Story()
    D = when(1806, 10, 14)

    # ---- Jena ----
    st.step("jena-dispositions", "Napoleon and Hohenlohe face each other at Jena", "Morning, 14 October",
            """Napoleon had advanced north-east through the Franconian Forest and now stood with part of his Grande
            Armee on the hilly ground around Jena, taking the force in front of him for the main Prussian army.
            Prince Hohenlohe's corps stood to the north-west, toward Vierzehnheiligen, with Tauentzien leading its
            vanguard and Grawert commanding a division. Ruchel's 15,000 men were still at Weimar. The French entered
            the battle gradually from the march, and Napoleon made use of the fog and the rugged ground; the Prussian
            command, slow and divided, did not grasp how much was gathering against it.""", date=D)
    st.put("fr-lannes", at=P(150, 150), facing=300, width=700, depth=40, conjectural=True)
    st.put("fr-soult", at=P(900, 450), facing=330, width=600, depth=40, conjectural=True)
    st.put("fr-augereau", at=P(-700, -250), facing=300, width=600, depth=40, conjectural=True)
    st.put("fr-guard", at=P(500, -600), facing=300, width=300, depth=40, conjectural=True)
    st.put("fr-murat", at=P(-300, -1000), facing=300, width=500, depth=40, conjectural=True)
    st.put("fr-napoleon", at=P(500, -750), facing=300)
    st.pin("fr-napoleon", "fr-guard")
    st.put("pr-tauentzien", at=P(-100, 1000), facing=120, width=800, depth=40, conjectural=True)
    st.put("pr-grawert", at=P(-1300, 2400), facing=120, width=1200, depth=40, conjectural=True)

    st.step("jena-flanks", "The French strike both ends of the Prussian line", "Morning",
            """The first French moves were attacks on either flank of the Prussian position, which bought time for the
            supporting corps to come up into the centre. These skirmishes were not decisive, but General
            Saint-Hilaire, whose division served in Soult's IV Corps, broke through and isolated the Prussian left
            flank.""", date=D)
    st.put("fr-soult", at=P(550, 1200), facing=330, move="attack", state="engaged")
    st.put("pr-tauentzien", at=P(-900, 1500), facing=120, width=600, move="retreat", state="wavering")
    st.put("fr-augereau", at=P(-900, 400), facing=300, move="advance")
    st.note(P(500, 1450), "Saint-Hilaire isolates the Prussian left", "clash")

    st.step("jena-ney", "Ney attacks without orders and is surrounded", "Late morning",
            """Marshal Ney had reached the position Napoleon assigned him, but attacked the Prussian line on his own
            initiative. His first assault went well; then he found himself over-extended and under heavy fire from
            the Prussian guns. The Prussian general saw the exposed salient, ordered a counter-attack and enveloped
            Ney's troops, who formed a square to cover every side. Napoleon saw the danger and ordered Lannes to
            move across from the centre to help.""", date=D)
    st.put("fr-ney", at=P(-100, -700), facing=300, width=500, depth=40, conjectural=True)
    st.put("fr-ney", at=P(-800, 1650), facing=300, width=250, depth=250, shape="square", move="advance", state="engaged")
    st.put("pr-grawert", at=P(-1450, 2250), facing=120, move="attack", state="engaged")
    st.note(P(-800, 1950), "Ney in square, outflanked", "clash")

    st.step("jena-guard", "Lannes goes to Ney; the Guard holds the centre", "Around midday",
            """Lannes shifted from the centre toward Ney's embattled corps, and that left the French centre thin. Napoleon
            met the problem by committing the Imperial Guard, which he kept under his own hand, to hold the middle
            until Ney could be extricated. The rescue worked and Ney's units were able to withdraw. The Prussian
            commanders did not exploit the moment; their infantry stood inactive and so suffered under French
            artillery and light infantry fire.""", date=D)
    st.put("fr-lannes", at=P(-300, 1250), facing=300, move="advance", state="engaged")
    st.put("fr-guard", at=P(250, 200), facing=300, move="advance")
    st.put("fr-ney", at=P(-300, 1000), facing=300, width=400, depth=60, shape="block", move="retreat", state="wavering")
    st.put("pr-grawert", state="ready")
    st.note(P(150, 450), "Guard fills the centre", "label")

    st.step("jena-decisive", "The general advance", "Around 13:00",
            """At about one o'clock Napoleon made the decisive move. He ordered the flanks to press hard and break the
            Prussian flanks, so as to encircle the main body, while the centre attacked at the same time. The flank
            attacks succeeded. With both ends of the line broken, the Prussian army had to give way. Hohenlohe's
            force was beaten before Ruchel's 15,000 men from Weimar could arrive.""", date=when(1806, 10, 14))
    st.put("fr-soult", at=P(-300, 2300), facing=300, move="attack")
    st.put("fr-lannes", at=P(-900, 2000), facing=300, move="attack")
    st.put("fr-augereau", at=P(-1500, 1100), facing=300, move="attack", state="engaged")
    st.put("fr-ney", state="ready", facing=300)
    st.put("pr-grawert", at=P(-2300, 3300), facing=120, width=1000, state="wavering", move="retreat")
    st.put("pr-tauentzien", at=P(-1900, 2300), state="routed", move="rout")
    st.put("pr-ruchel", at=jp(11.46806, 50.975), facing=110, width=700, depth=40, conjectural=True)
    st.put("fr-murat", at=P(-1200, 600), facing=300, move="advance")

    st.step("jena-rout", "Ruchel is ridden over and the Prussians flee", "Afternoon",
            """Ruchel did bring his troops onto the field, but too late to change the result. Soon after they went into
            action, with Hohenlohe riding up to take personal command, Murat sent the French reserve cavalry against
            them, and they were ridden over and sent fleeing in irretrievable rout, Ruchel himself wounded. The
            Prussians lost about 10,000 killed or wounded, 15,000 prisoners and 150 guns at Jena. The French lost
            about 5,000 killed, wounded or captured, and Napoleon wrongly believed that he had faced the main
            Prussian army.""", date=D)
    st.put("pr-ruchel", at=P(-7300, 3500), facing=110, state="routed", move="rout")
    st.put("fr-murat", at=P(-5500, 2800), facing=300, move="charge", state="engaged")
    st.put("pr-grawert", at=P(-4800, 4200), state="routed", move="rout")
    st.put("pr-tauentzien", at=P(-3600, 3400), state="routed", move="rout")
    st.put("fr-soult", at=P(-1800, 2800), state="ready")
    st.put("fr-lannes", at=P(-1600, 2400), state="ready")
    st.put("fr-augereau", at=P(-1900, 1500), state="ready")

    # ---- Auerstedt ----
    for u in JENA_UNITS:
        st.hide(u)
    st.step("aue-contact", "Gudin runs into the Prussian main army", "By 07:00",
            """Further north, Davout's III Corps had orders to come to Napoleon's aid and was moving from Naumburg by
            way of Eckartsberga. Gudin's division was on the move before 6:30, and by 7:00 the 1st Chasseurs were
            halted outside Poppel by Prussian cavalry and artillery; a heavy fog had lifted just as they approached
            the village. Once Davout became aware of the Prussian force, he ordered Gudin to deploy at Hassenhausen.
            Schmettau's Prussian division was under orders to march down this very road and block Davout's advance at
            the Kosen pass.""", date=D)
    st.put("fr-gudin", at=Q(1800, -300), facing=285, width=200, depth=500, shape="column", conjectural=True)
    st.put("fr-davout", at=Q(2300, -300), facing=285)
    st.pin("fr-davout", "fr-gudin")
    st.put("pr-schmettau", at=ap(11.62826, 51.12674), facing=90, width=700, depth=40, conjectural=True)
    st.put("fr-gudin", at=Q(-300, 0), facing=280, width=700, depth=40, shape="line", move="advance", conjectural=True)

    st.step("aue-hassenhausen", "Gudin holds Hassenhausen against Schmettau and Blucher", "After 07:00, to 08:30",
            """Schmettau's troops deployed to attack Hassenhausen, and Blucher arrived with his cavalry and formed on
            Schmettau's left. Together they drove Gudin's men back into the village. Wartensleben came up at 8:30 with
            the Duke of Brunswick, who sent his infantry to the left flank and his cavalry to the right.""", date=D)
    st.put("fr-gudin", at=Q(-150, 0), facing=280, state="engaged", move="retreat")
    st.put("pr-schmettau", at=Q(-1200, 150), facing=90, width=800, state="engaged", move="attack")
    st.put("pr-blucher", at=Q(-1100, 1000), facing=90, width=600, depth=60, conjectural=True)
    st.put("pr-wartensleben", at=Q(-1600, -700), facing=90, width=600, depth=40, conjectural=True)
    st.put("pr-blucher", state="engaged")
    st.note(Q(-150, 350), "Hassenhausen", "label")

    st.step("aue-reinforce", "Davout's cavalry and Friant arrive", "09:00-09:30",
            """The rest of the French cavalry reached the field at 9:00 and took post on Gudin's left. At 9:30 Friant's
            division and the 12-pound artillery arrived and moved up in squares on Gudin's right. The advancing
            squares forced Blucher's cavalry back, and Blucher, seeing no other option, ordered his cavalry to attack;
            at that very moment two of Wartensleben's regiments attacked Hassenhausen. The French squares were raked
            with grapeshot, and when Davout and Gudin encouraged the battalions, the only words heard among the
            soldiers were 'serrez vos rangs', 'close ranks'. Davout hid his chasseurs a cheval behind a hill and
            unleashed them at the critical moment, putting to flight Blucher's cavalry, already battered by infantry
            and artillery.""", date=D)
    st.put("fr-cavalry", at=Q(-100, -750), facing=270, width=500, depth=40, conjectural=True)
    st.put("fr-friant", at=Q(-250, 750), facing=280, width=500, depth=60, state="engaged", conjectural=True)
    st.put("pr-blucher", at=Q(-1000, 1050), state="wavering", move="charge")
    st.put("pr-wartensleben", at=Q(-1000, -600), move="attack", state="engaged")
    st.note(Q(-500, 1050), "Squares repel Blucher's horse", "clash")

    st.step("aue-assault", "Brunswick's full assault; both commanders fall", "Shortly before 10:00",
            """Three Prussian cavalry regiments were routed and the infantry fell back. At this critical point the Duke of
            Brunswick took drastic action, and shortly before ten ordered a full assault on Hassenhausen. By ten o'clock
            Brunswick had been carried off the field mortally wounded, and Schmettau too was badly wounded; he died at
            Weimar shortly afterwards. With both commanders gone the Prussian command broke down, and the army was in
            danger of collapse.""", date=D)
    st.put("pr-schmettau", at=Q(-700, 150), move="attack", state="engaged")
    st.put("pr-wartensleben", at=Q(-800, -700), move="attack")
    st.put("pr-blucher", at=Q(-1600, 1100), state="routed", move="rout")
    st.put("fr-gudin", state="engaged")
    st.note(Q(-1000, 350), "Brunswick and Schmettau wounded", "death")

    st.step("aue-reserves", "Prussian reserves arrive; Morand supports Gudin", "c. 10:30",
            """About 10:30 Oswald's infantry and the Prince of Orange arrived, and the King made his only decision of the
            day: he split Orange's command in two, half to each flank. On the French side, Morand's division came up and
            was sent to secure Gudin's left. Davout could see by now that the Prussians were wavering.""", date=D)
    st.put("pr-reserve", at=Q(-3200, 150), facing=90, width=900, depth=40, conjectural=True)
    st.put("pr-reserve", at=Q(-2300, 150), move="advance")
    st.put("fr-morand", at=Q(2000, -1400), facing=280, width=500, depth=40, conjectural=True)
    st.put("fr-morand", at=Q(-200, -1300), move="advance", conjectural=True)

    st.step("aue-counter", "Davout counter-attacks; the Prussians withdraw", "11:00 to noon",
            """At 11:00 Davout ordered his infantry to counter-attack. By noon Schmettau's centre had been broken and
            forced back over the Lissbach stream, Blucher's cavalry was spent, and Wartensleben was struggling to
            re-form his troops. The Prussians realised that all was lost and the King ordered a withdrawal.
            Davout's corps had lost 7,052 killed or wounded; Prussian casualties at Auerstedt were 13,000.""", date=D)
    st.put("fr-gudin", at=Q(-1400, 0), move="attack")
    st.put("fr-friant", at=Q(-1500, 800), move="attack")
    st.put("fr-morand", at=Q(-1300, -1000), move="attack", state="engaged")
    st.put("fr-cavalry", at=Q(-1300, -450), move="attack")
    st.put("pr-schmettau", at=Q(-3800, 500), state="routed", move="retreat")
    st.put("pr-wartensleben", at=Q(-3700, -700), state="wavering", move="retreat")
    st.put("pr-blucher", at=Q(-3800, 1300), move="retreat")
    st.put("pr-reserve", at=Q(-3400, -150), state="wavering", move="retreat")

    st.step("aftermath", "Bernadotte goes to Apolda; the campaign opens to Berlin", "Evening and after",
            """Bernadotte's I Corps, which had been ordered to Dornburg, took no part in the fight at Auerstedt,
            although within earshot of it. He kept to the last orders he had received and, doubting that the Prussian
            main force faced Davout, marched by way of Dornburg to the heights of Apolda in the Prussian rear instead
            of going to his aid; the Prussians at Jena withdrew once they saw French troops on their line of retreat.
            Davout and Bernadotte later became bitter enemies. Napoleon did not at first believe that Davout's single
            corps had beaten the Prussian main body; Davout was given the honour of entering Berlin first, on 25
            October, and was later made Duke of Auerstedt. The French lost about 12,600 in the two battles, the
            Prussians and Saxons about 41,000, and the Grande Armee occupied Prussia.""", date=D)
    st.put("fr-bernadotte", at=ap(11.66477, 51.00647), facing=270, width=500, depth=40, frame=False)
    st.put("fr-bernadotte", at=ap(11.51389, 51.02472), facing=270, move="advance", frame=False, conjectural=True)
    st.put("fr-gudin", at=Q(-2400, 0), state="ready", move="advance")
    st.put("fr-friant", at=Q(-2500, 800), state="ready", move="advance")
    st.put("fr-morand", at=Q(-2300, -1000), state="ready", move="advance")
    st.put("fr-cavalry", at=Q(-2400, -450), state="ready", move="advance")

    return st.doc(
        slug="battle-of-jenaauerstedt", kind="battle",
        entity={"name": "Battle of Jena–Auerstedt", "wikidata": "Q154426"},
        title="Battle of Jena–Auerstedt", date_label="14 October 1806", year=1806,
        intro="""On 14 October 1806 two battles were fought on the same day, at Jena and further north at Auerstedt. At Jena
        Napoleon, with part of the Grande Armee, beat the army of Prince Hohenlohe. At Auerstedt the single corps of
        Marshal Davout met the Prussian main army, led by the Duke of Brunswick and King Frederick William III, and
        defeated it although the Prussians were far more numerous. Prussian doctrine had changed little for decades,
        and the Prussian command was divided among several officers. Napoleon, by contrast, had a flexible corps
        system and brought force to bear on the battlefield quickly. The steps follow Jena first, then Auerstedt.""",
        outcome="French victory: both Prussian armies were beaten and the Grande Armee occupied Prussia.",
        uncertainty="""Apart from the decisive advance at about 1 p.m., times at Jena are approximate; at Auerstedt
        clock times are recorded. The positions of the corps at Jena and of the divisions at Auerstedt are
        reconstructed from the order of events, not surveyed, and the course of the Lissbach stream is approximate.
        Auerstedt strengths are given as 26,000 French against 64,000 Prussians, and also as Davout's 28,000 against
        more than 63,000. Casualties are given as ranges: at Jena 5,000 to 6,000 French and 26,000 to 27,000
        Prussians and Saxons, including 7,200 Saxons; at Auerstedt 7,052 to 7,100 French and 13,000 to 15,000
        Prussians. Whether Napoleon meant Bernadotte to march with Davout is disputed: no such order was found among
        the orders and dispatches of imperial headquarters, which do confirm Berthier's order sending him to
        Dornburg, and Colonel Ernst Marsh Lloyd suggested that Napoleon was shifting the blame for Davout having to
        fight alone. The defile at Dornburg and its narrow bridge over the Saale slowed I Corps so much that one of
        its divisions was still crossing after nightfall, making it unlikely that Bernadotte could have intervened at
        Auerstedt in any event.""",
        sources=[{"title": "Battle of Jena–Auerstedt — Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Battle_of_Jena%E2%80%93Auerstedt", "kind": "web"}],
        sides=[
            {"id": "fr", "name": "French Empire", "color": "#1d4ed8",
             "polity": {"name": "First French Empire", "wikidata": "Q71084"},
             "commanders": [{"name": "Napoleon", "wikidata": "Q517", "role": "at Jena"},
                            {"name": "Louis-Nicolas Davout", "wikidata": "Q158778", "role": "at Auerstedt"},
                            {"name": "Michel Ney", "wikidata": "Q40756", "role": "VI Corps at Jena"},
                            {"name": "Jean Lannes", "wikidata": "Q273032", "role": "V Corps at Jena"}],
             "strength": "40,000 engaged at Jena (of 96,000 available); 26,000 at Auerstedt",
             "losses": "12,600 killed, wounded, missing or captured in total"},
            {"id": "pr", "name": "Prussia and Saxony", "color": "#374151",
             "polity": {"name": "Kingdom of Prussia", "wikidata": "Q27306"},
             "commanders": [{"name": "Prince of Hohenlohe", "wikidata": "Q696782", "role": "at Jena"},
                            {"name": "Duke of Brunswick", "wikidata": "Q58773", "role": "at Auerstedt"},
                            {"name": "Frederick William III", "wikidata": "Q37134", "role": "King, at Auerstedt"},
                            {"name": "Gebhard von Blucher", "wikidata": "Q153522", "role": "cavalry at Auerstedt"}],
             "strength": "46,000 at Jena; 64,000 at Auerstedt",
             "losses": "41,000 killed, wounded, missing or captured in total"},
        ],
        units=[
            {"id": "fr-napoleon", "side": "fr", "kind": "commander", "label": "Napoleon"},
            {"id": "fr-lannes", "side": "fr", "kind": "infantry", "label": "Lannes (V Corps)"},
            {"id": "fr-soult", "side": "fr", "kind": "infantry", "label": "Soult (IV Corps)"},
            {"id": "fr-augereau", "side": "fr", "kind": "infantry", "label": "Augereau (VII Corps)"},
            {"id": "fr-ney", "side": "fr", "kind": "infantry", "label": "Ney (VI Corps)"},
            {"id": "fr-guard", "side": "fr", "kind": "heavy_infantry", "label": "Imperial Guard"},
            {"id": "fr-murat", "side": "fr", "kind": "cavalry", "label": "Murat's cavalry"},
            {"id": "fr-gudin", "side": "fr", "kind": "infantry", "label": "Gudin's division"},
            {"id": "fr-davout", "side": "fr", "kind": "commander", "label": "Davout"},
            {"id": "fr-friant", "side": "fr", "kind": "infantry", "label": "Friant's division"},
            {"id": "fr-morand", "side": "fr", "kind": "infantry", "label": "Morand's division"},
            {"id": "fr-cavalry", "side": "fr", "kind": "cavalry", "label": "III Corps cavalry"},
            {"id": "fr-bernadotte", "side": "fr", "kind": "infantry", "label": "Bernadotte (I Corps)"},
            {"id": "pr-tauentzien", "side": "pr", "kind": "infantry", "label": "Tauentzien's vanguard"},
            {"id": "pr-grawert", "side": "pr", "kind": "infantry", "label": "Grawert's troops"},
            {"id": "pr-ruchel", "side": "pr", "kind": "infantry", "label": "Ruchel's corps"},
            {"id": "pr-schmettau", "side": "pr", "kind": "infantry", "label": "Schmettau's division"},
            {"id": "pr-blucher", "side": "pr", "kind": "cavalry", "label": "Blucher's cavalry"},
            {"id": "pr-wartensleben", "side": "pr", "kind": "infantry", "label": "Wartensleben's troops"},
            {"id": "pr-reserve", "side": "pr", "kind": "infantry", "label": "Oswald and Orange"},
        ],
        terrain=[
            {"id": "t-cospeda", "kind": "village", "label": "Cospeda", "at": jp(11.55811, 50.95055)},
            {"id": "t-closewitz", "kind": "village", "label": "Closewitz", "at": jp(11.57261, 50.95995)},
            {"id": "t-lutzeroda", "kind": "village", "label": "Lutzeroda", "at": jp(11.55384, 50.95935)},
            {"id": "t-14h", "kind": "village", "label": "Vierzehnheiligen", "at": jp(11.53581, 50.97335)},
            {"id": "t-isserstedt", "kind": "village", "label": "Isserstedt", "at": jp(11.52222, 50.95643)},
            {"id": "t-plateau", "kind": "hill", "label": "High ground above Jena", "conjectural": True,
             "area": ellipse(jp(11.572, 50.940), 900, 600, rotate=0)},
            {"id": "t-hass", "kind": "village", "label": "Hassenhausen", "at": ap(11.65778, 51.12751)},
            {"id": "t-poppel", "kind": "village", "label": "Poppel", "at": ap(11.62826, 51.12674)},
            {"id": "t-gernstedt", "kind": "village", "label": "Gernstedt", "at": ap(11.61279, 51.11667)},
            {"id": "t-lisbach", "kind": "stream", "label": "Lissbach", "line": LISBACH, "conjectural": True},
            {"id": "t-road", "kind": "road", "label": "Kosen-Auerstedt road", "line": KOSEN_ROAD, "conjectural": True},
            {"id": "t-kosen", "kind": "village", "label": "Bad Kosen", "at": ap(11.72213, 51.13358)},
        ],
    )
