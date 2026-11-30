"""Glorious Revolution, 1688-1689: William of Orange's landing at Torbay and march to London (schema 3, campaign).
Sources: the Wikipedia article "Glorious Revolution" (sections Dutch preparations, Decision to invade, Invasion,
The collapse of James's rule, The revolutionary settlement), read through `brief` and `research`.
Anchors: towns from OSM/Wikidata points via `places`. Reconstructed: the Dutch fleet's sea track, the marching lines
inland, and the areas held by William's party (hulls around named towns). Dates in the narrative follow the article
(New Style for the Dutch departure, English dates for the landing and after)."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain

HELLEVOET = (4.144, 51.834)
TORBAY = (-3.515, 50.395)
BRIXHAM = (-3.515, 50.395)
EXETER = (-3.527, 50.726)
PLYMOUTH = (-4.142, 50.371)
WINCANTON = (-2.411, 51.056)
SALISBURY = (-1.795, 51.069)
HUNGERFORD = (-1.515, 51.415)
READING = (-0.970, 51.456)
LONDON = (-0.128, 51.507)
FAVERSHAM = (0.891, 51.316)
ROCHESTER = (0.505, 51.388)
YORK = (-1.074, 53.966)
HULL = (-0.340, 53.744)
FR_COAST = (1.70, 50.88)
THAMES_EST = (1.0, 51.56)

SEA1 = [HELLEVOET, (3.3, 51.9), (2.3, 51.45), (1.55, 51.0)]
SEA2 = [(1.55, 51.0), (0.5, 50.6), (-1.5, 50.4), (-2.4, 50.2), (-3.2, 50.3), (-3.45, 50.42)]
LAND1 = [(-3.45, 50.42), EXETER]
LAND2 = [EXETER, WINCANTON, HUNGERFORD]
LAND3 = [HUNGERFORD, READING, LONDON]
JAMES1 = [LONDON, SALISBURY]
JAMES2 = [SALISBURY, READING, LONDON]
JAMES3 = [LONDON, (0.37, 51.44), FAVERSHAM]
JAMES4 = [FAVERSHAM, LONDON]
JAMES5 = [ROCHESTER, (0.80, 51.47), (1.20, 51.47), (1.55, 51.42), (1.55, 51.25), (1.55, 51.05)]

ENG = ("Kingdom of England", "Q179876")
FRA = ("Kingdom of France", "Q70972")
WIL = ("William III of Orange", "Q129987")
JAM = ("James II of England", "Q126188")


def build() -> dict:
    st = Story()
    # 1
    st.step("invitation", "The invitation and the Dutch build-up", "June to September 1688",
            """The birth of a Catholic heir to James II on 10 June 1688 pushed his English opponents to appeal to his nephew and son-in-law, William of Orange. William had his own reasons: he wanted England out of any French alliance before the coming war. He assembled about 260 transports and some 15,000 men, while German mercenaries took over border forts. Louis XIV's threats and the French seizure of over 100 Dutch ships pushed Amsterdam to back him, and in a secret session on 29 September the Dutch States accepted his case for a pre-emptive strike.""",
            date=when(1688, 6, end=(1688, 9)),
            camera={"center": [1.0, 52.0], "zoom": 5.2},
            entities=[ent(*WIL, role="Stadtholder, leader of the expedition"), ent(*JAM, role="king under pressure"),
                      ent("Invitation to William", "Q1954419", role="appeal from English opponents"),
                      ent(*ENG, role="realm to be invaded", show=True), ent(*FRA, role="Louis XIV's kingdom, threatening the Dutch")])
    st.state("hellevoetsluis", active=True)
    st.state("london", active=True)
    st.put("wfleet", start=list(HELLEVOET), at=list(HELLEVOET), move="advance")

    # 2
    st.step("embark", "Embarkation and the Declaration of The Hague", "September to October 1688",
            """Embarkation began on 22 September (New Style) and was complete by 8 October. William's Declaration of The Hague, written by Fagel and translated into English by Gilbert Burnet, promised a free Parliament and an inquiry into the legitimacy of the Prince of Wales; a second declaration on 14 October denied any intention to become king or conquer England, a claim still disputed. For three weeks south-westerly gales kept the fleet in Hellevoetsluis. On 24 October the wind turned east, the famous Protestant Wind. Meanwhile James, warned of the invasion, tried to win back the bishops with concessions.""",
            date=when(1688, 9, end=(1688, 10)),
            camera={"center": [3.0, 52.0], "zoom": 6.2},
            entities=[ent(*WIL, role="issued the Declaration"), ent("Gilbert Burnet", "Q2250014", role="translated the Declaration"),
                      ent(*ENG, show=True)])
    st.put("wfleet", at=list(HELLEVOET), move="advance")

    # 3
    st.step("gale", "The first sailing and the gale", "29 to 31 October 1688 (New Style)",
            """The fleet of over 400 ships carrying 40,000 men, the largest yet assembled in European waters, left on 29 October and was scattered by a gale. William's ship, the Den Briel, put back into Hellevoetsluis on 31 October. He refused to go ashore, the fleet regrouped having lost only one ship but nearly a thousand horses, and press reports deliberately exaggerated the damage. Admiral Dartmouth considered a blockade but decided against it, partly because of the weather and partly because he could not rely on his crews.""",
            date=when(1688, 10, end=(1688, 10)),
            camera={"center": [3.0, 52.0], "zoom": 6.2},
            entities=[ent(*WIL, role="aboard the Den Briel"), ent(*ENG, show=True)])
    st.put("wfleet", at=list(HELLEVOET), move="sail", via=[(3.4, 51.95)])
    conj(st)
    st.put("dartmouth", start=list(THAMES_EST), at=list(THAMES_EST), move="advance")

    # 4
    st.step("crossing", "Through the Strait of Dover to Torbay", "1 to 5 November 1688 (Old Style)",
            """The fleet sailed on 1 November (Old Style) when the wind changed, first heading north toward Harwich, which may have been a feint. When the wind shifted again it ran south through the Strait of Dover, twice passing the English fleet, which adverse winds and tides kept from intercepting. The Dutch ships formed up some 25 deep, the troops paraded on deck with bands and flags, and the same wind trapped the English fleet in the Thames estuary. William came to Torbay on 5 November. Dartmouth had to anchor at Portsmouth for two days, so the landing was unopposed.""",
            date=when(1688, 11, end=(1688, 11)),
            camera={"center": [-0.5, 51.0], "zoom": 5.2},
            entities=[ent(*WIL, role="landed at Torbay"), ent(*ENG, show=True)])
    st.state("sea", active=True, line=chain(SEA1, SEA2))
    st.put("wfleet", at=[-3.45, 50.42], move="sail", via=SEA1[1:] + SEA2[:-1])
    conj(st)
    st.state("torbay", active=True, state="captured", by="w")
    st.put("warmy", start=[-3.50, 50.40], at=[-3.50, 50.40], move="landing")

    # 5
    st.step("exeter", "Exeter and the secure west", "9 to 18 November 1688",
            """Most estimates put William's force at about 15,000 regulars plus up to 5,000 volunteers, mostly British exiles and French Huguenots. He entered Exeter on 9 November and proclaimed that he sought only his wife's rights and a free Parliament. Torbay lay far enough from London to give the regime time to collapse on its own, and his troops were paid three months in advance so as not to alienate the locals. Few showed enthusiasm for either side. He secured his rear by taking Plymouth on 18 November, while in the north Danby had the Declaration read at York on 12 November.""",
            date=when(1688, 11, end=(1688, 11)),
            camera={"center": [-3.0, 51.0], "zoom": 6.4},
            entities=[ent(*WIL, role="proclaimed his aims at Exeter"), ent("Thomas Osborne, 1st Duke of Leeds", "Q333662", role="Danby, Williamite organiser in the north"),
                      ent(*ENG, show=True)])
    st.state("exeter", active=True)
    st.state("plymouth", active=True, state="captured", by="w")
    st.state("york", active=True)
    st.state("west", active=True, area=hull(TORBAY, EXETER, PLYMOUTH, km=12))
    st.state("lroute", active=True, line=chain(LAND1))
    st.put("warmy", at=list(EXETER), move="march")
    conj(st)

    # 6
    st.step("salisbury", "James at Salisbury, defections and a first skirmish", "10 to 20 November 1688",
            """James left London and joined his main force of about 19,000 at Salisbury on 19 November. Morale was low, supplies of food and ammunition were short, and officers deserted to William between 10 and 20 November. On 20 November royal dragoons skirmished with Williamite scouts at Wincanton. Together with a small clash at Reading on 9 December, it was the only substantial fighting of the whole campaign. The regime was losing the country without a battle.""",
            date=when(1688, 11, end=(1688, 11)),
            camera={"center": [-1.8, 51.9], "zoom": 5.8},
            entities=[ent(*JAM, role="joined his army at Salisbury"), ent("Louis de Duras, 2nd Earl of Feversham", "Q2915948", role="royal commander"),
                      ent(*ENG, show=True)])
    st.hide("wfleet")
    st.state("salisbury", active=True)
    st.state("wincanton", active=True)
    st.put("jarmy", at=list(SALISBURY))
    st.put("james", start=list(LONDON), at=list(SALISBURY), move="march")
    st.state("jroute", active=True, line=chain(JAMES1))

    # 7
    st.step("retreat", "James retreats, Anne deserts", "21 to 27 November 1688",
            """William began to advance on 21 November. Feversham and other officers urged James to withdraw, and on 23 November, short of sleep and troubled by nosebleeds, he agreed. The retreat amounted to an admission of defeat. On 24 November John Churchill, the Duke of Grafton and Prince George of Denmark deserted to William, and Princess Anne followed on 26 November. The next day James met the peers still in London, who urged free elections and talks with William. In the north, Danby and Belasyse captured York and Hull several days after William set out. The royal army's line of retreat toward Reading and William's route by way of Wincanton are reconstructed.""",
            date=when(1688, 11, end=(1688, 11)),
            camera={"center": [-1.8, 51.9], "zoom": 5.8},
            entities=[ent(*JAM, role="withdrew his army"), ent("Anne of Great Britain", "Q119702", role="deserted her father"),
                      ent(*WIL, role="advanced from Exeter"), ent(*ENG, show=True)])
    st.state("west", area=hull(TORBAY, EXETER, PLYMOUTH, WINCANTON, km=20))
    st.state("hull", active=True, state="captured", by="w")
    st.state("york", state="captured", by="w")
    st.state("north", active=True, area=hull(YORK, HULL, km=22))
    st.state("reading", active=True)
    st.put("jarmy", at=list(READING), move="march")
    st.put("james", at=list(LONDON), move="march", via=[READING])
    st.state("jroute", line=chain(JAMES1, JAMES2))
    st.put("warmy", at=list(WINCANTON), move="march")
    conj(st)

    # 8
    st.step("hungerford", "Talks at Hungerford; the royal family flees", "8 to 10 December 1688",
            """On 8 December Halifax, Nottingham and Godolphin met William at Hungerford. His terms included dismissing Catholics from public office and paying his army, which many thought a fair basis for a settlement. James nonetheless resolved to flee, though historians generally reject his claim that his life was in danger. His queen and the infant Prince of Wales left for France on 9 December, and James followed on 10 December with two companions, throwing the Great Seal into the Thames. His flight set off anti-Catholic riots in London.""",
            date=when(1688, 12, end=(1688, 12)),
            camera={"center": [-0.7, 51.4], "zoom": 7.0},
            entities=[ent(*WIL, role="received the peers at Hungerford"), ent(*JAM, role="fled London"),
                      ent("Mary of Modena", "Q232475", role="queen, left for France"),
                      ent("James Francis Edward Stuart, Prince of Wales", "Q211681", role="infant heir"), ent(*ENG, show=True)])
    st.state("hungerford", active=True)
    st.put("warmy", at=list(HUNGERFORD), move="march")
    conj(st)
    st.state("london", state="contested")
    st.put("james", at=[0.37, 51.44], move="march")

    # 9
    st.step("faversham", "James seized at Faversham", "11 December 1688",
            """Seeking a passage to France, James made his way into Kent and reached Faversham, where local fishermen caught him on 11 December. In London the Earl of Rochester had set up a temporary government of privy councillors and City of London authorities to fill the power vacuum, and it took them two days to restore order after the riots. When news of the capture arrived, Lord Ailesbury, one of the king's personal attendants, was sent to escort him back to London.""",
            date=when(1688, 12, end=(1688, 12)),
            camera={"center": [-0.3, 51.4], "zoom": 6.8},
            entities=[ent(*JAM, role="seized by fishermen"), ent(*ENG, show=True)])
    st.state("faversham", active=True)
    st.state("jroute", line=chain(JAMES1, JAMES2, JAMES3))
    st.put("james", at=list(FAVERSHAM), move="march")

    # 10
    st.step("london", "James returns; William enters London", "16 to 18 December 1688",
            """James came back into London on 16 December to cheering crowds. He heard Mass and presided over the Privy Council, and let the French ambassador understand that he still meant to leave. William recommended Ham, an easy place to escape from. James asked for Rochester instead, and on 18 December he left the capital with a Dutch escort as William entered, cheered by the same crowds who had greeted James two days before. William now controlled the government, army, navy and finances. The Williamite army's final approach is reconstructed.""",
            date=when(1688, 12, end=(1688, 12)),
            camera={"center": [-0.4, 51.5], "zoom": 7.6},
            entities=[ent(*WIL, role="entered London on 18 December"), ent(*JAM, role="left for Rochester"), ent(*ENG, show=True)])
    st.state("london", state="captured", by="w")
    st.state("rochester", active=True)
    st.put("james", start=list(FAVERSHAM), at=list(LONDON), move="march")
    st.put("warmy", at=list(LONDON), move="march", via=[READING])
    st.hide("jarmy")
    st.hide("dartmouth")
    st.state("lroute", line=chain(LAND1, LAND2, LAND3))
    conj(st)

    # 11
    st.step("exile", "James leaves for France", "22 to 23 December 1688",
            """At Rochester James's guards were told not to hinder him, and on 22 December the Duke of Berwick brought blank passports. Ailesbury and others begged him to stay, but on 23 December James left for France, where Louis XIV received him. William, who had no wish to make his uncle a martyr, let him go. On 28 December William took control of the provisional government, and elections for a Convention Parliament followed in early January.""",
            date=when(1688, 12, end=(1688, 12)),
            camera={"center": [1.0, 51.3], "zoom": 7.4},
            entities=[ent(*JAM, role="went into exile"), ent(*FRA, role="gave James refuge", show=True), ent(*ENG, show=True)])
    st.put("james", at=list(FR_COAST), move="sail", via=JAMES5)
    conj(st)

    # 12
    st.step("settlement", "The Convention makes William and Mary monarchs", "January to April 1689",
            """Elections in early January produced a Convention Parliament that met on 22 January 1689. After two weeks of debate over whether Mary should be regent or sole queen, William said on 3 February that he would go home unless made joint monarch, and Mary said she would rule only with him. On 6 February Parliament declared that James, by choosing exile, had abdicated and vacated the Crown, which it offered to both. The Declaration of Right, later the Bill of Rights of December 1689, set limits on the Crown, including a ban on a peacetime standing army without Parliament's consent.""",
            date=when(1689, 1, end=(1689, 4)),
            camera={"center": [-1.5, 52.3], "zoom": 5.4},
            entities=[ent(*WIL, role="joint monarch"), ent("Mary II of England", "Q130812", role="joint monarch"),
                      ent("Kingdom of Scotland", "Q230791", role="crown settled in 1689", show=True),
                      ent("Kingdom of Ireland", "Q215530", role="where James would later land", show=True), ent(*ENG, show=True)])
    st.state("west", active=False)
    st.state("north", active=False)
    st.hide("warmy")

    features = [
        city("hellevoetsluis", HELLEVOET, "Hellevoetsluis", name="Hellevoetsluis", kind="port"),
        city("torbay", TORBAY, "Torbay", name="Torbay", kind="port"),
        city("exeter", EXETER, "Exeter", name="Exeter", kind="city"),
        city("plymouth", PLYMOUTH, "Plymouth", name="Plymouth", kind="port"),
        city("wincanton", WINCANTON, "Wincanton", name="Wincanton", kind="town"),
        city("salisbury", SALISBURY, "Salisbury", name="Salisbury", kind="city"),
        city("hungerford", HUNGERFORD, "Hungerford", name="Hungerford", kind="town"),
        city("reading", READING, "Reading", name="Reading", kind="town"),
        city("london", LONDON, "London", name="London", kind="city"),
        city("faversham", FAVERSHAM, "Faversham", name="Faversham", kind="town"),
        city("rochester", ROCHESTER, "Rochester", name="Rochester", kind="town"),
        city("york", YORK, "York", name="York", kind="city"),
        city("hull", HULL, "Hull", name="Kingston upon Hull", kind="port"),
        march("sea", "Dutch fleet's crossing, November 1688", sea_chain(SEA1, SEA2), route_kind="voyage"),
        march("lroute", "William's march, Torbay to London", chain(LAND1), route_kind="campaign"),
        march("jroute", "James's movements", chain(JAMES1), route_kind="campaign"),
        region("west", "extent", "Held by William's party", hull(TORBAY, EXETER, km=12), side="w"),
        region("north", "extent", "Northern risings (York, Hull)", hull(YORK, HULL, km=22), side="w"),
    ]
    return st.doc(
        schema=3, slug="glorious-revolution", kind="campaign",
        entity={"name": "Glorious Revolution", "wikidata": "Q189508"},
        title="Glorious Revolution: William of Orange from Torbay to London, 1688-1689",
        date_label="1688-1689", year=1688,
        period={"start": {"year": 1688, "month": 6}, "end": {"year": 1689, "month": 4}},
        camera={"center": [-1.5, 51.5], "zoom": 5.6},
        intro="""In 1688 James II, a Catholic king with a newborn Catholic heir, lost his throne almost without fighting. Opponents wrote to his Dutch nephew and son-in-law, William of Orange, who had his own aim of keeping England out of Louis XIV's camp. With the backing of the States General and a fleet of over 400 ships, William crossed in November, landed at Torbay on 5 November 1688 and advanced east while James's army melted away through desertion. The king twice tried to flee, and left for France on 23 December. In early 1689 a Convention Parliament offered the Crown jointly to William and Mary. This story replays the campaign on the map, from the Dutch preparations to the settlement.""",
        outcome="James II went into exile in December 1688 and, in 1689, Parliament made William III and Mary II joint monarchs.",
        uncertainty="The Dutch fleet's sea track, the inland marching lines and the areas held by William's party are reconstructions from named towns, not documented paths; James's crossing to France is indicative only. Dates mix Old and New Style: the embarkation and the first sailing are given in New Style, the second departure on 1 November and the landing on 5 November in Old Style. Troop numbers vary: most estimates give about 15,000 regulars plus up to 5,000 volunteers, while a figure of 40,000 men aboard the fleet comes with no breakdown and no named source. Accounts differ on James's first flight: one has him leave on 10 December and be captured at Faversham on 11 December, another has him try to flee on 11 December. Whether William meant to become king from the start remains disputed.",
        legend=[{"swatch": "#1d4ed8", "label": "William's party and routes (reconstructed)", "style": "line"},
                {"swatch": "#b91c1c", "label": "James II's movements", "style": "line"},
                {"swatch": "#1d4ed8", "label": "Areas held by William's party", "style": "fill"}],
        sources=[{"title": "Glorious Revolution - Wikipedia", "url": "https://en.wikipedia.org/wiki/Glorious_Revolution", "kind": "web"},
                 {"title": "James II of England - Wikipedia", "url": "https://en.wikipedia.org/wiki/James_II_of_England", "kind": "web"}],
        sides=[{"id": "w", "name": "William of Orange and his English supporters", "color": "#1d4ed8"},
               {"id": "j", "name": "James II", "color": "#b91c1c"}],
        units=[{"id": "wfleet", "side": "w", "kind": "fleet", "label": "Dutch invasion fleet"},
               {"id": "warmy", "side": "w", "kind": "army", "label": "William's army"},
               {"id": "dartmouth", "side": "j", "kind": "fleet", "label": "Dartmouth's English fleet"},
               {"id": "jarmy", "side": "j", "kind": "army", "label": "Royal army"},
               {"id": "james", "side": "j", "kind": "commander", "label": "James II"}],
        features=features,
    )
