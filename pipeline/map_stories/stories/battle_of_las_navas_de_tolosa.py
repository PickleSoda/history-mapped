"""Battle of Las Navas de Tolosa, 16 July 1212 -- map story builder.

Anchors: Las Navas de Tolosa plain (-3.549, 38.343, places); Despenaperros pass 6.6 km NE (places);
Santa Elena 0.9 km E; Miranda del Rey 2.9 km NW; La Carolina 9.6 km SW. The Christian host came down from the
north through the Sierra Morena and faced SOUTH; the Almohad army, camped on the plateau, faced NORTH.
Christian left (east) Aragon, right (west) Navarre, Castile in the centre (mainstream reconstruction).
Battle-line placements, the Christian camp area and the hand-drawn ridge are conjectural: the sources give
no coordinates. Source: Wikipedia, Battle of Las Navas de Tolosa (Background, Previous movements, Battle).
"""
from pipeline.map_stories.geo import ellipse, offset
from pipeline.map_stories.layout import Story, deploy_line, local_frame

ANCHOR = (-3.549, 38.343)
P = local_frame(ANCHOR)
PASS = (-3.50861, 38.39336)
SANTA_ELENA = (-3.53958, 38.34024)
MIRANDA = (-3.57683, 38.35797)
CAROLINA = (-3.61527, 38.27425)

SIERRA = [list(P(x, y)) for x, y in [(-6500, 4200), (-4000, 3800), (-1500, 4200), (1500, 4500), (4000, 5200), (6500, 6200)]]
VAN = ("c-portuguese", "c-orders", "c-vanguard")
CJ = dict(conjectural=True)


def build() -> dict:
    st = Story()

    st.step("march-south", "The crusade marches on the Almohads", "May to July 1212",
            """After gathering at Toledo in May 1212, the Castilian host, with the Aragonese and Navarrese kings,
            the military orders, Portuguese militia and foreign crusaders, moved south in mid-June. On the way they
            took Malagon, Calatrava, Alarcos, Caracuel, Benavente and Piedrabuena. Foreign knights quarrelled with
            Alfonso VIII over his mild treatment of the Muslims and Jews defeated at Malagon and Calatrava. Beyond
            the mountain range of the Sierra Morena lay the camp of the Almohad caliph Muhammad al-Nasir.""")
    st.put("c-army", at=P(8500, 9500), facing=215, width=300, depth=120, state="ready", frame=True, **CJ)
    st.put("a-camp", at=P(0, -1900), facing=0, width=500, depth=250, state="ready", **CJ)
    st.put("a-main", at=P(0, -1000), facing=0, width=1500, depth=50, state="ready", **CJ)
    st.put("a-front", at=P(0, -250), facing=0, width=1400, depth=40, state="ready", **CJ)
    st.put("a-guard", at=P(0, -1750), facing=0, width=260, depth=60, shape="circle", state="ready", **CJ)
    st.put("a-caliph", at=P(0, -1900), facing=0, state="ready", **CJ)
    st.pin("a-caliph", "a-camp")

    st.step("pass", "Over the Sierra Morena", "July 1212, before the battle",
            """The mountain range shielded the Almohad camp. Alfonso VIII slipped across it through the
            Despenaperros pass, led by a local shepherd, Martin Alhaja, who knew the area. Alhaja was granted the
            hereditary title Cabeza de Vaca for his help. Coming down from the mountains, the coalition caught the
            encamped Almohad army by surprise.""")
    st.put("c-army", at=P(2800, 4000), move="march", facing=225, **CJ)
    st.note(PASS, "Despenaperros pass: a shepherd guides the host", "event", conjectural=True)

    st.step("deploy", "The armies form up", "16 July 1212",
            """The Christians drew up in several divisions. Alfonso VIII's own host fought in three armies, one of
            them entrusted to Diego Lopez de Haro. Peter II led the Aragonese and Catalans and Sancho VII the
            Navarrese, and the military orders and the Portuguese contingent under the Templar master Gomes Ramires
            fought with them. Facing them stood the Almohad lines, and behind them the caliph's tent, ringed by his
            bodyguard of black slave-warriors. How the divisions were ordered is not recorded: Haro's army leading
            with the orders and the Portuguese, Aragon on the left, Navarre on the right and Alfonso behind is a
            reconstruction.""")
    st.hide("c-army")
    st.place(deploy_line(P(-750, 1300), P(750, 1300), [("c-portuguese", 3), ("c-orders", 4), ("c-vanguard", 5)], depth=40),
             state="ready", conjectural=True)
    st.put("c-navarre", at=P(-850, 1900), facing=180, width=700, depth=40, state="ready", **CJ)
    st.put("c-aragon", at=P(850, 1900), facing=180, width=700, depth=40, state="ready", **CJ)
    st.put("c-castile", at=P(0, 2300), facing=180, width=1000, depth=40, state="ready", **CJ)
    st.note(P(-2300, 1900), "Christian camp area (conjectural)", "label", conjectural=True)

    st.step("vanguard-attack", "The armies close", "16 July 1212",
            """The battle was fought at such close range that neither the Almohads nor the Christians could use
            archers. The Latin Chronicle of the Kings of Castile says the men fought hand to hand with lances,
            swords and battle-axes, with no room for archers, and that the Christians pressed on. In that
            close-quarter fighting the Spanish knights were superior to the Almohads. The Portuguese, above all the
            town militia, distinguished themselves: Rodrigo de Toledo praised their foot-soldiers of wonderful
            agility, and Lucas of Tuy wrote that they rushed into combat as if to a feast.""")
    for uid in VAN:
        pl = st.pl(uid)
        st.put(uid, at=offset(pl["at"], 0, -1506), move="advance", state="engaged", **CJ)
    st.put("a-front", state="engaged")
    st.note(P(0, -120), "Close combat: no room for archers", "clash")

    st.step("wings", "Aragon and Navarre join the line", "16 July 1212",
            """The allied kings fought in person: Peter II at the head of the Aragonese and Catalans, Sancho VII at
            the head of the Navarrese. Where their divisions stood in the line, and when they joined the fight, is
            not recorded; bringing them in on either side of Haro's army is a reconstruction.""")
    st.put("c-aragon", at=P(1004, -250), move="advance", state="engaged", **CJ)
    st.put("c-navarre", at=P(-1004, -250), move="advance", state="engaged", **CJ)

    st.step("castile-up", "Castile in the struggle", "16 July 1212",
            """Alfonso VIII's Castilian armies fought alongside their allies; when and where his own division came
            into the line is not recorded. Christian losses were particularly heavy among the military orders:
            Pedro Gomez de Acevedo, bannerman of Calatrava, Alvaro Fernandez de Valladares, a commander of Santiago,
            and Gomes Ramires, master of the Templars, were among the dead, and Pedro Arias, master of Santiago,
            died of his wounds on 3 August.""")
    st.put("c-castile", at=P(0, -162), move="advance", state="engaged", **CJ)
    st.put("a-front", state="wavering")

    st.step("break", "Santiago breaks the line", "16 July 1212",
            """In the end knights of the Order of Santiago broke the Almohad line of defence decisively, inflicting
            heavy casualties, and gaps opened in the enemy lines. The breakthrough gave the Christians a possible
            spearhead toward the caliph's tent.""")
    st.put("a-front", at=P(0, -800), move="rout", state="routed", facing=0)
    st.put("c-orders", at=P(0, -951), move="attack", state="engaged", width=500)
    st.put("a-main", state="engaged")

    st.step("tent", "Sancho charges the caliph's guard", "16 July 1212",
            """Through the gaps King Sancho VII of Navarre led his mounted knights and charged at the caliph's tent.
            Muhammad al-Nasir had surrounded it with a bodyguard of black slave-warriors. It was once claimed that
            they were chained together to prevent flight, but this more likely comes from a mistranslation of the
            word "serried", meaning a densely packed formation. The Navarrese broke through the bodyguard.""")
    st.put("c-navarre", at=P(-170, -1750), move="charge", facing=90, width=400, state="engaged", **CJ)
    st.put("a-guard", state="engaged")
    st.note(P(-300, -1950), "Sancho VII breaks the guard", "clash", conjectural=True)

    st.step("rout", "The Almohad army collapses", "16 July 1212",
            """The caliph escaped, but the Almohad army was routed, leaving heavy casualties on the battlefield.
            Christian losses were far fewer, only about 2,000 men, though not so few as legend had it.""")
    st.put("a-caliph", at=P(1800, -5200), move="retreat", frame=False, **CJ)
    st.put("a-main", at=P(0, -2600), move="rout", state="routed", facing=0)
    st.put("a-guard", at=P(400, -2900), move="rout", state="routed", facing=0)
    st.put("c-navarre", state="ready")
    st.put("c-aragon", at=P(900, -1600), move="pursuit", state="ready", facing=200, **CJ)
    st.put("c-castile", at=P(-200, -1500), move="pursuit", state="ready", **CJ)
    for uid in ("c-orders", "c-portuguese", "c-vanguard"):
        st.put(uid, state="ready")

    st.step("aftermath", "The field and the spoils", "After the battle, 1212-1213",
            """The Christians seized several prizes of war. The caliph's tent and standard were sent to Pope Innocent
            III. Muhammad al-Nasir went back to Marrakesh and shut himself in his palace, and he died a year later.
            The victory opened Almohad Andalusia to Castile: shortly after the battle the Castilians took Baeza and
            then Ubeda, and the Almohad hold on Iberia, already weakened, did not recover.""")
    st.put("a-camp", state="captured", by="c")
    st.note(P(0, -1900), "Tent and standard taken; sent to the Pope", "capture")

    return st.doc(
        slug="battle-of-las-navas-de-tolosa", kind="battle",
        entity={"name": "Battle of Las Navas de Tolosa", "wikidata": "Q219697"},
        title="Battle of Las Navas de Tolosa", date_label="16 July 1212", year=1212,
        intro="""On 16 July 1212 a coalition of Christian kingdoms met the army of the Almohad caliph Muhammad al-Nasir
        at Las Navas de Tolosa, in the eastern Sierra Morena. Alfonso VIII of Castile, Peter II of Aragon and
        Sancho VII of Navarre had gathered at Toledo with the military orders, Portuguese militia and foreign
        crusaders, answering a call by Pope Innocent III after the Almohad capture of Salvatierra. The host
        crossed the mountains by the Despenaperros pass, caught the Almohad camp by surprise, and fought a close
        melee in which the Spanish knights were superior. The caliph escaped but his army was routed, and Almohad
        power in Iberia never recovered.""",
        outcome="Decisive Christian victory; the Almohad army broke and Ubeda and Baeza fell soon after.",
        uncertainty="""Where the divisions stood is not recorded. The formations, the Christian camp area, the line of
        the Sierra Morena ridge and the route of the approach are reconstructions, as are the order of the
        Christian divisions, the shape of the Almohad lines and the sequence of the phases. The troop numbers are
        estimates whose author is not named: 12,000 to 14,000 Christians against 22,000 to 30,000 Almohads, beside
        a claim of "many hundreds of thousands" for the Almohad army. Almohad losses are given as very high, about
        20,000, also without a named source. Accounts of the caliph's fate differ: one has him slain when Sancho VII
        broke through the guard at his tent, while others have him escape and die in Marrakesh a year later.""",
        sources=[{"title": "Battle of Las Navas de Tolosa - Wikipedia",
                  "url": "https://en.wikipedia.org/wiki/Battle_of_Las_Navas_de_Tolosa", "kind": "web"}],
        sides=[
            {"id": "c", "name": "Christian coalition", "color": "#b91c1c",
             "polity": {"name": "Kingdom of Castile", "wikidata": "Q179293"},
             "commanders": [{"name": "Alfonso VIII of Castile", "wikidata": "Q295268", "role": "King of Castile"},
                            {"name": "Peter II of Aragon", "wikidata": "Q315058", "role": "King of Aragon"},
                            {"name": "Sancho VII of Navarre", "wikidata": "Q318272", "role": "King of Navarre"}],
             "strength": "12,000-14,000", "losses": "about 2,000"},
            {"id": "a", "name": "Almohad Caliphate", "color": "#15803d",
             "polity": {"name": "Almohad Caliphate", "wikidata": "Q199688"},
             "commanders": [{"name": "Muhammad al-Nasir", "wikidata": "Q715749", "role": "Caliph"}],
             "strength": "22,000-30,000", "losses": "very high; about 20,000"},
        ],
        units=[
            {"id": "c-army", "side": "c", "kind": "army", "label": "Christian host"},
            {"id": "c-portuguese", "side": "c", "kind": "infantry", "label": "Portuguese town levies"},
            {"id": "c-orders", "side": "c", "kind": "heavy_cavalry", "label": "Santiago, Calatrava, Templars"},
            {"id": "c-vanguard", "side": "c", "kind": "heavy_cavalry", "label": "Haro's army"},
            {"id": "c-navarre", "side": "c", "kind": "heavy_cavalry", "label": "Navarre (Sancho VII)"},
            {"id": "c-aragon", "side": "c", "kind": "heavy_cavalry", "label": "Aragon (Peter II)"},
            {"id": "c-castile", "side": "c", "kind": "heavy_cavalry", "label": "Castile (Alfonso VIII)"},
            {"id": "a-front", "side": "a", "kind": "light_cavalry", "label": "Almohad forward line"},
            {"id": "a-main", "side": "a", "kind": "infantry", "label": "Almohad main line"},
            {"id": "a-guard", "side": "a", "kind": "heavy_infantry", "label": "Caliph's black guard"},
            {"id": "a-camp", "side": "a", "kind": "camp", "label": "Caliph's camp and tent"},
            {"id": "a-caliph", "side": "a", "kind": "commander", "label": "Muhammad al-Nasir"},
        ],
        terrain=[
            {"id": "sierra", "kind": "ridge", "label": "Sierra Morena", "line": SIERRA, "conjectural": True},
            {"id": "pass", "kind": "pass", "label": "Despenaperros pass", "at": list(PASS)},
            {"id": "santa-elena", "kind": "village", "label": "Santa Elena", "at": list(SANTA_ELENA)},
            {"id": "miranda", "kind": "village", "label": "Miranda del Rey", "at": list(MIRANDA)},
            {"id": "carolina", "kind": "town", "label": "La Carolina", "at": list(CAROLINA)},
            {"id": "plateau", "kind": "field", "label": "Plateau of Las Navas", "area": [list(p) for p in ellipse(ANCHOR, 2600, 2800)],
             "conjectural": True},
        ],
    )
