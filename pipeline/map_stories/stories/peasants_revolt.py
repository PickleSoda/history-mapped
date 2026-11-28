"""Peasants' Revolt, 1381 — map story builder (schema 3, event).
Sources: Wikipedia 'Peasants' Revolt' (sections read through `research`), Battle of North Walsham via the brief.
Anchors: Tower of London, Smithfield, Savoy Palace, Blackheath, North Walsham from their P625; towns from OSM place points.
Reconstructed: all marching lines (conjectural), the revolt regions (hulls round named towns), London Bridge point, Mile End meeting."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

BRENTWOOD = (0.302, 51.620)
FOBBING = (0.477, 51.529)
BOCKING = (0.550, 51.884)
CHELMSFORD = (0.473, 51.735)
GRAVESEND = (0.369, 51.442)
DARTFORD = (0.218, 51.444)
MAIDSTONE = (0.523, 51.275)
ROCHESTER = (0.505, 51.388)
CANTERBURY = (1.080, 51.280)
BLACKHEATH = (0.009, 51.470)
GREENWICH = (-0.005, 51.482)
LONDON_BRIDGE = (-0.088, 51.508)
ALDGATE = (-0.076, 51.514)
TOWER = (-0.0762, 51.5082)
SAVOY = (-0.1203, 51.5106)
SMITHFIELD = (-0.1034, 51.5187)
MILE_END = (-0.033, 51.525)
WINDSOR = (-0.604, 51.484)
BURY = (0.713, 52.246)
IPSWICH = (1.153, 52.058)
STALBANS = (-0.338, 51.753)
CAMBRIDGE = (0.119, 52.206)
ELY = (0.262, 52.399)
NORWICH = (1.292, 52.629)
NWALSHAM = (1.3725, 52.804)
PETERBOROUGH = (-0.243, 52.573)
HUNTINGDON = (-0.182, 52.331)
STAMFORD = (-0.480, 52.652)
COVENTRY = (-1.510, 52.408)
LONDON = (-0.09, 51.512)

ESSEX_WAY = [BOCKING, CHELMSFORD, BRENTWOOD]
ESSEX_LON = [BRENTWOOD, (-0.01, 51.55), ALDGATE]
KENT1 = [DARTFORD, MAIDSTONE, ROCHESTER]
KENT2 = [ROCHESTER, MAIDSTONE, CANTERBURY]
KENT3 = [CANTERBURY, (0.75, 51.32), (0.35, 51.37), BLACKHEATH]
WRAWE1 = [BOCKING, (0.62, 52.06), BURY]
WRAWE2 = [BURY, (0.40, 52.22), CAMBRIDGE, ELY]
DESP1 = [STAMFORD, PETERBOROUGH, HUNTINGDON, ELY, CAMBRIDGE]
DESP2 = [CAMBRIDGE, (0.72, 52.40), (1.00, 52.55), NORWICH, NWALSHAM]

ENG = ("Kingdom of England", "Q179876")
RICH = ("Richard II of England", "Q81000")
TYLER = ("Wat Tyler", "Q311820")
BALL = ("John Ball", "Q505824")


def build() -> dict:
    st = Story()

    st.step("essex", "A tax collector in Brentwood", "30 May – 4 June 1381",
            """On 30 May 1381 the royal commissioner John Bampton came to Brentwood in Essex to chase villages that had not paid the latest poll tax. When he summoned Fobbing, Corringham and Stanford-le-Hope on 1 June, Thomas Baker of Fobbing refused to pay and Bampton tried to have him seized. Armed villagers drove the commissioner back to London and killed three of his clerks. By the next day a local bailiff, John Geoffrey, was riding between Brentwood and Chelmsford to rally support, and on 4 June the rebels met at Bocking to decide what to do next. Some turned towards London, others north into Suffolk.""",
            date=when(1381, 5, end=(1381, 6)), camera={"center": [0.5, 51.75], "zoom": 8.2},
            entities=[ent(*ENG, role="the realm", show=True),
                      ent("Thomas Baker", "Q7787322", role="spokesman of Fobbing"),
                      ent("Essex", "Q23240", role="where it began", show=True)])
    st.state("essex-area", active=True, area=hull(BRENTWOOD, FOBBING, BOCKING, CHELMSFORD, km=9))
    st.state("route-essex", active=True, line=chain(ESSEX_WAY))
    for f in ("brentwood", "fobbing", "bocking"):
        st.state(f, active=True)
    st.put("essex", start=list(FOBBING), at=list(BOCKING), move="march", via=[BRENTWOOD, CHELMSFORD])
    conj(st)

    st.step("kent", "Kent rises at Maidstone and Rochester", "5–7 June 1381",
            """In Kent the spark was the seizure of Robert Belling, claimed as an escaped serf by Sir Simon de Burley and carried off from Gravesend to Rochester Castle. A crowd gathered at Dartford, possibly on 5 June, stormed the prison at Maidstone and on 6 June reached Rochester, where the constable gave up the castle without a fight and Belling was freed. On 7 June a large meeting at Maidstone chose Wat Tyler as leader, according to the Anonimalle Chronicle. A Jack Straw is also named among the Kentish leaders, though chroniclers leave unclear whether he was a real man or another name for Tyler or Wrawe.""",
            date=when(1381, 6, end=(1381, 6)), camera={"center": [0.4, 51.45], "zoom": 8.6},
            entities=[ent(*TYLER, role="elected leader at Maidstone"), ent("Kent", "Q23298", role="second centre of revolt", show=True),
                      ent("Jack Straw", "Q3157324", role="named Kentish leader")])
    st.state("kent-area", active=True, area=hull(GRAVESEND, DARTFORD, MAIDSTONE, ROCHESTER, km=9))
    st.state("route-kent", active=True, line=chain(KENT1))
    for f in ("dartford", "maidstone", "rochester"):
        st.state(f, active=True)
    st.hide("essex")
    st.put("kent", start=list(DARTFORD), at=list(MAIDSTONE), move="march", via=[MAIDSTONE, ROCHESTER])
    conj(st)

    st.step("canterbury", "Tyler takes Canterbury", "10 June 1381",
            """Tyler led the Kentish crowds on to Canterbury, entering the walled city and its castle without resistance on 10 June. The rebels declared the absent Archbishop Simon Sudbury deposed, made the cathedral monks swear loyalty to their cause, and attacked properties tied to the hated royal council. Suspected enemies were dragged out and executed, and the city prison was emptied. Tyler then persuaded a few thousand of them to leave and march on London the next morning, apparently in step with the movement of the Essex, Suffolk and Norfolk bands.""",
            date=when(1381, 6, end=(1381, 6)), camera={"center": [0.7, 51.38], "zoom": 8.6},
            entities=[ent(*TYLER, role="led the Kentish host"), ent("Simon Sudbury", "Q924163", role="Archbishop and Chancellor, deposed in absence")])
    st.state("route-kent", line=chain(KENT1, KENT2))
    st.state("canterbury", active=True, state="captured", by="r")
    st.state("kent-area", area=hull(GRAVESEND, DARTFORD, MAIDSTONE, ROCHESTER, CANTERBURY, km=9))
    st.put("kent", at=list(CANTERBURY), move="march")
    conj(st)

    st.step("blackheath", "Blackheath and the failed talks", "12–13 June 1381",
            """The Kentish host reached Blackheath on 12 June. Richard II, warned at Windsor on the night of 10 June, had gone to the Tower with few troops, since many veteran captains were abroad and the nearest large force watched the Scottish border. At Blackheath John Ball preached to the crowds, asking "When Adam delved and Eve span, who was then a gentleman?", and the rebels rejected the Bishop of Rochester's plea that they go home. On the morning of 13 June the King, guarded by four barges of soldiers, sailed to Greenwich, but the rebels would not talk until he landed and he refused, so he went back to the Tower.""",
            date=when(1381, 6, end=(1381, 6)), camera={"center": [0.0, 51.5], "zoom": 9.8},
            entities=[ent(*RICH, role="fourteen-year-old king"), ent(*BALL, role="radical priest", ), ent(*ENG, role="the crown", show=True)])
    st.state("route-kent", line=chain(KENT1, KENT2, KENT3))
    st.state("blackheath", active=True)
    st.state("greenwich", active=True)
    st.state("tower", active=True)
    st.put("kent", at=list(BLACKHEATH), move="march", via=[(0.75, 51.32), (0.35, 51.37)])
    conj(st)
    st.put("royal", start=list(WINDSOR), at=list(TOWER), move="march", via=[(-0.35, 51.50)])
    st.note(offset_pt(BLACKHEATH, 0.02, -0.025), "Talks fail, 12-13 June", "event")

    st.step("suffolk", "Wrawe carries the revolt into Suffolk", "12–15 June 1381",
            """While London was under threat, John Wrawe, a former chaplain, led Essex rebels north. On 12 June he attacked Sir Richard Lyons' property at Overhall, then went on the next day to Cavendish and Bury St Edmunds. Allied with townspeople who disliked Prior John Cambridge, he stormed the abbey, and the Prior, who had escaped, was found two days later and beheaded. Sir John Cavendish, Chief Justice of the King's Bench, was caught at Lakenheath and killed. Near Ipswich, John Battisford and Thomas Sampson took the town unopposed on 14 June and looted the property of the archdeacon and the tax officials, and court records were burned across the area. Local forces barely resisted.""",
            date=when(1381, 6, end=(1381, 6)), camera={"center": [0.9, 52.15], "zoom": 8.4},
            entities=[ent("John Wrawe", "Q16850631", role="rebel leader in Suffolk"), ent("John Cavendish", "Q3809147", role="Chief Justice, killed"),
                      ent("Richard Lyons", "Q7327521", role="royal adviser whose property was attacked")])
    st.state("route-wrawe", active=True, line=chain(WRAWE1))
    st.state("bury", active=True, state="captured", by="r")
    st.state("ipswich", active=True, state="captured", by="r")
    st.state("east-area", active=True, area=hull(BURY, IPSWICH, BOCKING, CAMBRIDGE, km=12))
    st.hide("kent"); st.hide("royal")
    st.put("wrawe", start=list(BOCKING), at=list(BURY), move="march", via=[(0.62, 52.06)])
    conj(st)

    st.step("london-bridge", "London opens its gates", "13 June 1381",
            """On the afternoon of 13 June the Kentish rebels crossed from Southwark onto London Bridge, whose defences were opened from within, and the Essex host entered at Aldgate. Crowds of Londoners joined them. They tore apart the Marshalsea, attacked the Fleet and Newgate prisons, destroyed Clerkenwell Priory, headquarters of the Hospitallers under Robert Hales, and demolished the Temple. They then wrecked the Savoy Palace, John of Gaunt's great townhouse, burning furnishings and records and throwing plate into the Thames, and declared they were zealots for justice, not thieves. That evening the King watched the fires from the Tower.""",
            date=when(1381, 6, end=(1381, 6)), camera={"center": [-0.09, 51.512], "zoom": 11.6},
            entities=[ent(*TYLER, role="led the Kentish host"), ent("Robert Hales", "Q328065", role="Treasurer, prior of the Hospitallers"),
                      ent("Savoy Palace", "Q1886295", role="burned"), ent(*ENG, role="the realm", show=True)])
    st.state("route-essex", line=chain(ESSEX_WAY, ESSEX_LON))
    st.state("savoy", active=True, state="burning")
    st.state("london", active=True)
    st.hide("wrawe")
    st.put("royal", at=list(TOWER))
    st.put("kent", start=list(BLACKHEATH), at=list(LONDON_BRIDGE), move="march", via=[(0.0, 51.46), (-0.05, 51.48)])
    st.put("essex", at=list(ALDGATE), move="march", via=ESSEX_LON[1:2] if False else [(0.30, 51.62), (0.0, 51.56)], start=list(BOCKING))
    conj(st)
    st.note(offset_pt(SAVOY, -0.004, -0.006), "Savoy Palace burned", "event")

    st.step("tower", "Mile End and the fall of the Tower", "14 June 1381",
            """On 14 June Richard rode out to meet rebels at Mile End with a small guard, leaving Archbishop Sudbury and Treasurer Hales in the Tower. He issued charters ending serfdom but would not give up his officials. While he was away, about 400 rebels walked into the Tower and found Sudbury and Hales in the White Tower chapel. They were beheaded with two others on Tower Hill and their heads set on London Bridge. The future Henry IV was spared through a guard's plea. Flemings were hunted through the streets, and Richard Lyons died among them. Many Essex rebels went home satisfied.""",
            date=when(1381, 6, end=(1381, 6)), camera={"center": [-0.07, 51.515], "zoom": 12.0},
            entities=[ent(*RICH, role="granted charters at Mile End"), ent("Simon Sudbury", "Q924163", role="beheaded on Tower Hill"),
                      ent("Robert Hales", "Q328065", role="beheaded on Tower Hill"), ent("Tower of London", "Q62378", role="seized by rebels")])
    st.state("tower", state="captured", by="r")
    st.put("royal", at=list(MILE_END), move="march")
    conj(st)
    st.note(offset_pt(TOWER, -0.002, 0.002), "Sudbury and Hales beheaded", "death")

    st.step("smithfield", "Wat Tyler dies at Smithfield", "15 June 1381",
            """Unsatisfied with the charters, the remaining rebels met the King at Smithfield on the afternoon of 15 June. Richard's party of at least 200 stood by St Bartholomew's Priory while thousands of rebels massed at the western end. Accounts differ in detail, but after a quarrel the Lord Mayor, William Walworth, struck Tyler, and a squire, Ralph Standish, stabbed him fatally. As rebel archers readied a volley, Richard rode forward and led the crowd to Clerkenwell Fields. Walworth then brought in reinforcements from the city militia, Tyler's head was displayed on a pole, and the rebel movement in London collapsed. Walworth was knighted.""",
            date=when(1381, 6, end=(1381, 6)), camera={"center": [-0.10, 51.518], "zoom": 12.6},
            entities=[ent(*TYLER, role="killed at the meeting"), ent("William Walworth", "Q2339274", role="Lord Mayor of London"),
                      ent("Smithfield", "Q3182018", role="site of the meeting"), ent(*RICH, role="calmed the crowd")])
    st.state("smithfield", active=True, state="contested")
    st.put("royal", at=list(SMITHFIELD), move="march", via=[(-0.07, 51.51)])
    st.put("kent", at=[SMITHFIELD[0] - 0.012, SMITHFIELD[1] + 0.001], move="march", via=[(-0.09, 51.514)])
    conj(st)
    st.note(offset_pt(SMITHFIELD, -0.002, 0.002), "Tyler stabbed", "death")

    st.step("risings", "St Albans, Cambridge and Norwich", "14–17 June 1381",
            """News from London lit risings across eastern England. At St Albans townsmen led by William Grindecobbe, authorised by Tyler, broke into the abbey, burned its records and forced the abbot to surrender his rights on 16 June. In Cambridge on 15 June townsfolk and Wrawe's men ransacked Corpus Christi College, burned the university's archives and forced a new charter on 16 June. Unrest reached Ely, where the prison was opened. In Norfolk the weaver Geoffrey Litster summoned rebels, who entered Norwich on 17 June after killing Sir Robert Salle, and the gentry were made to serve Litster as a mock household.""",
            date=when(1381, 6, end=(1381, 6)), camera={"center": [0.5, 52.15], "zoom": 7.6},
            entities=[ent("William Grindecobbe", "Q28957381", role="St Albans leader")])
    st.state("route-wrawe", line=chain(WRAWE1, WRAWE2))
    st.state("stalbans", active=True, state="captured", by="r")
    st.state("cambridge", active=True, state="captured", by="r")
    st.state("norwich", active=True, state="captured", by="r")
    st.state("east-area", area=hull(STALBANS, BURY, IPSWICH, NORWICH, CAMBRIDGE, ELY, km=14))
    st.put("wrawe", start=list(BURY), at=list(ELY), move="march", via=[(0.40, 52.22), CAMBRIDGE])
    st.put("litster", at=list(NORWICH))
    conj(st)
    st.hide("kent"); st.hide("royal"); st.hide("essex")

    st.step("despenser", "The bishop's ride", "June 1381",
            """Bishop Henry Despenser of Norwich was at Stamford when the revolt broke out. With eight men-at-arms and a few archers he marched south, gathering men, routed the rebels at Peterborough and executed those he caught, some taken from the abbey. He went on by Huntingdon and Ely to Cambridge on 19 June, retook Norwich on 24 June, and then went after Litster. They met at North Walsham on 25 or 26 June, the bishop won, and Litster was captured and executed. Despenser acted on his own and the executions were illegal, but his speed ended the revolt in East Anglia.""",
            date=when(1381, 6, end=(1381, 6)), camera={"center": [0.7, 52.55], "zoom": 7.6},
            entities=[ent("Henry Despenser", "Q3132414", role="Bishop of Norwich"), ent("Battle of North Walsham", "Q4871910", role="Despenser defeated Litster")])
    st.state("route-despenser", active=True, line=chain(DESP1, DESP2))
    st.state("northwalsham", active=True, state="contested")
    st.state("norwich", state="held")
    st.state("cambridge", state="held")
    st.put("despenser", start=list(STAMFORD), at=list(NWALSHAM), move="march", via=[PETERBOROUGH, HUNTINGDON, ELY, CAMBRIDGE, (0.72, 52.40), (1.00, 52.55), NORWICH])
    conj(st)
    st.put("litster", at=list(NWALSHAM), move="march")
    st.hide("wrawe")

    st.step("courts", "Judges and gallows", "Late June – July 1381",
            """The Crown now sent courts after the armies. Thomas Holland and Sir Thomas Trivet held sessions at Maidstone and Rochester, the Earl of Suffolk held court at Mildenhall and Norwich, and Thomas of Woodstock and Chief Justice Robert Tresilian, given special commissions on 20 June, tried rebels in Essex, with 31 executions at Chelmsford. Richard rejected an Essex delegation seeking confirmation of the Mile End grants, reportedly telling them they would remain in bondage. John Ball was caught at Coventry, tried at St Albans and executed on 15 July; Grindecobbe was also tried and executed there. A rebel leader called Jack Straw was captured in London and executed. On 30 June serfs were ordered back to service and on 2 July the charters were revoked.""",
            date=when(1381, 6, end=(1381, 7)), camera={"center": [0.2, 51.9], "zoom": 6.8},
            entities=[ent(*BALL, role="executed at St Albans, 15 July"), ent(*RICH, role="revoked the charters"), ent(*ENG, role="restored order", show=True)])
    st.state("coventry", active=True)
    st.state("chelmsford", active=True)
    st.state("east-area", active=False); st.state("kent-area", active=False); st.state("essex-area", active=False)
    st.state("route-despenser", active=False)
    for f in ("tower", "smithfield", "canterbury", "bury", "ipswich", "stalbans"):
        st.state(f, state="held")
    st.hide("despenser"); st.hide("litster")
    st.put("royal", start=list(LONDON), at=list(CHELMSFORD), move="march")
    conj(st)
    st.note(offset_pt(COVENTRY, 0.0, 0.14), "John Ball caught at Coventry", "capture")

    st.step("aftermath", "Pardons, and no more poll taxes", "November 1381 – 1382",
            """By November at least 1,500 people had been executed or killed in the fighting. Parliament met that month and blamed royal officials for greed. The Commons backed the labour laws but asked for changes to the council, and Richard granted general pardons with exceptions for the men of Bury St Edmunds and for those who had killed the King's advisers. John Wrawe, tried in London, was sentenced on 6 May 1382 to be hanged, drawn and quartered. No later Parliament tried a poll tax, so the government had to cut back its war effort in France and look towards peace. Low-level unrest lasted several years, and peasants bargaining over rents reminded their landlords of 1381 and the threat of violence.""",
            date=when(1381, 11, end=(1382, 5)), camera={"center": [0.0, 51.9], "zoom": 6.4},
            entities=[ent(*ENG, role="the realm", show=True), ent("Hundred Years' War", "Q12551", role="financing was curtailed")])
    st.state("london", state="held")
    st.hide("royal")

    features = [
        city("london", LONDON, "London", name="London", kind="city"),
        city("tower", TOWER, "Tower of London", name="Tower of London", qid="Q62378", kind="site"),
        city("savoy", SAVOY, "Savoy Palace", name="Savoy Palace", qid="Q1886295", kind="site"),
        city("smithfield", SMITHFIELD, "Smithfield", name="Smithfield", qid="Q3182018", kind="site"),
        city("blackheath", BLACKHEATH, "Blackheath", name="Blackheath", qid="Q880861", kind="site"),
        city("greenwich", GREENWICH, "Greenwich", name="Greenwich", kind="town"),
        city("brentwood", BRENTWOOD, "Brentwood", name="Brentwood", kind="town"),
        city("fobbing", FOBBING, "Fobbing", name="Fobbing", kind="village"),
        city("bocking", BOCKING, "Bocking", name="Bocking", kind="village"),
        city("chelmsford", CHELMSFORD, "Chelmsford", name="Chelmsford", kind="town"),
        city("dartford", DARTFORD, "Dartford", name="Dartford", kind="town"),
        city("maidstone", MAIDSTONE, "Maidstone", name="Maidstone", kind="town"),
        city("rochester", ROCHESTER, "Rochester", name="Rochester", kind="town"),
        city("canterbury", CANTERBURY, "Canterbury", name="Canterbury", kind="city"),
        city("bury", BURY, "Bury St Edmunds", name="Bury St Edmunds", kind="town"),
        city("ipswich", IPSWICH, "Ipswich", name="Ipswich", kind="town"),
        city("stalbans", STALBANS, "St Albans", name="St Albans", kind="town"),
        city("cambridge", CAMBRIDGE, "Cambridge", name="Cambridge", kind="town"),
        city("norwich", NORWICH, "Norwich", name="Norwich", kind="city"),
        city("coventry", COVENTRY, "Coventry", name="Coventry", kind="city"),
        site("northwalsham", NWALSHAM, "Battle of North Walsham, 25/26 June", "Battle of North Walsham", "Q4871910"),
        region("essex-area", "extent", "Essex rising", hull(BRENTWOOD, FOBBING, BOCKING, km=9), side="r"),
        region("kent-area", "extent", "Kent rising", hull(GRAVESEND, DARTFORD, MAIDSTONE, km=9), side="r"),
        region("east-area", "spread", "Eastern England rising", hull(BURY, IPSWICH, CAMBRIDGE, km=12), side="r"),
        march("route-essex", "Essex march on London", chain(ESSEX_WAY, ESSEX_LON), route_kind="campaign"),
        march("route-kent", "Kentish march on London", chain(KENT1, KENT2, KENT3), route_kind="campaign"),
        march("route-wrawe", "Wrawe's march through Suffolk and Cambridgeshire", chain(WRAWE1, WRAWE2), route_kind="campaign"),
        march("route-despenser", "Despenser's ride to North Walsham", chain(DESP1, DESP2), route_kind="campaign"),
    ]
    return st.doc(
        schema=3, slug="peasants-revolt", kind="event",
        entity={"name": "Peasants' Revolt", "wikidata": "Q498871"},
        title="The Peasants' Revolt, 1381", date_label="May 1381 – May 1382", year=1381,
        period={"start": {"year": 1381, "month": 5}, "end": {"year": 1382, "month": 5}},
        camera={"center": [0.4, 51.9], "zoom": 7.2},
        intro="""In the early summer of 1381 England, still reeling from the Black Death and strained by the taxes of the Hundred Years' War, rose in revolt. The spark was a poll tax collector at Brentwood in Essex on 30 May. Within two weeks the rising had spread through Kent, where Wat Tyler emerged as leader, and across East Anglia. On 13 June rebels from Kent and Essex entered London and burned the Savoy Palace; the next day they took the Tower and beheaded Archbishop Sudbury and the Treasurer. A meeting with the fourteen-year-old Richard II at Smithfield ended in Tyler's death and the collapse of the rising in London. Royal justice and local lords then crushed the risings in the provinces.""",
        outcome="""The revolt was put down by royal forces and courts and, in East Anglia, by Bishop Despenser; by November at least 1,500 people had been executed or killed in battle, the charters ending serfdom had been revoked, and Parliament tried no further poll taxes.""",
        uncertainty="""Every marching line, and the Essex, Kent and eastern England regions, is reconstructed from the chroniclers' place names rather than traced by sources. Dates inside June are approximate where the sources say 'possibly', as for Dartford on 5 June, and the North Walsham battle is dated 25 or 26 June. The Smithfield accounts differ in detail, and Jack Straw may be a real man or a name for Tyler or Wrawe. The Mile End meeting place is a plain point, and the London Bridge and Aldgate points are approximate. The source does not say which rebel band took the Tower, so no unit is placed there. The North Walsham article starts the bishop from Burley in Rutland and puts him near Felmingham by 22 June; the main account starts him at Stamford and has him retake Norwich on 24 June. Overhall is left off the map.""",
        legend=[{"swatch": "#b91c1c", "label": "Rebel marches (reconstructed)", "style": "line"},
                {"swatch": "#f87171", "label": "Areas of revolt (approximate)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Crown forces", "style": "dot"}],
        sources=[{"title": "Peasants' Revolt — Wikipedia", "url": "https://en.wikipedia.org/wiki/Peasants'_Revolt", "kind": "web"},
                 {"title": "Battle of North Walsham — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_North_Walsham", "kind": "web"}],
        sides=[{"id": "r", "name": "Rebels", "color": "#b91c1c"},
               {"id": "c", "name": "Crown", "color": "#1d4ed8", "polity": {"name": ENG[0], "wikidata": ENG[1]}}],
        units=[{"id": "essex", "side": "r", "kind": "army", "label": "Essex rebels"},
               {"id": "kent", "side": "r", "kind": "army", "label": "Kentish rebels under Tyler"},
               {"id": "wrawe", "side": "r", "kind": "army", "label": "Wrawe's Suffolk rebels"},
               {"id": "litster", "side": "r", "kind": "army", "label": "Litster's Norfolk rebels"},
               {"id": "royal", "side": "c", "kind": "army", "label": "Richard II and court"},
               {"id": "despenser", "side": "c", "kind": "army", "label": "Bishop Despenser's force"}],
        features=features,
    )


def offset_pt(p, dlon, dlat):
    return [p[0] + dlon, p[1] + dlat]
