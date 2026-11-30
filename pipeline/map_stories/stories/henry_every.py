"""Henry Every's voyage, 1693-1696 — map story builder (schema 3, exploration).
Sources: Wikipedia, 'Henry Every' and 'Capture of the Grand Mughal Fleet', read through brief and research.
Anchors: islands, capes, straits and towns from OSM/Wikidata points (places tool).
Reconstructed: every sea route (the sources name stops, not tracks), the battle site, the return crossing,
the Bahamas leg (one author's hypothesis), the pilgrim-lane region. The 1696 Bahamas leg is contested."""
from pipeline.map_stories.geo import merge_rings
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, sea_chain, site

THAMES = (0.9, 51.48)           # the ships sailed down the Thames
CORUNNA = (-8.396, 43.371)
MAIO = (-23.156, 15.227)
BIOKO = (8.45, 3.45)            # off the west coast of Bioko, where Fancy was careened
PRINCIPE = (7.399, 1.610)
CAPE = (18.2, -34.6)            # off the Cape of Good Hope
MADAGASCAR = (43.6, -23.6)      # St Augustine's Bay area, conjectural ("likely")
JOHANNA = (44.411, -12.227)
PERIM = (43.428, 12.652)
BAB = (43.313, 12.574)
MOCHA = (43.25, 13.32)
SURAT = (72.832, 21.209)
BATTLE = (62.0, 15.5)           # conjectural: between the Socotra and Indian-coast camps
BOURBON = (55.45, -20.8)        # off Isle Bourbon (Réunion), reached November 1695
ASCENSION = (-14.45, -7.93)
ROYAL = (-76.84, 25.51)
NASSAU = (-77.338, 25.078)

LEG1 = [(1.4, 51.4), (1.5, 50.9), (0.0, 50.1), (-3.0, 49.7), (-5.3, 48.6), (-7.0, 45.0), CORUNNA]
LEG2 = [CORUNNA, (-9.0, 43.6), (-10.0, 42.6), (-9.9, 40.0), (-16.0, 28.0), MAIO]
LEG3 = [MAIO, (-18.0, 12.0), (-15.0, 7.5), (-10.0, 4.5), (-6.0, 3.8), (-2.0, 4.2), (1.5, 5.3), (5.5, 3.6), BIOKO, PRINCIPE]
AGULHAS_E = [(20.0, -35.2), (26.0, -34.4), (32.0, -31.5)]   # round Cape Agulhas, offshore
LEG4 = [PRINCIPE, (5.0, -12.0), (12.0, -28.0), CAPE] + AGULHAS_E + [MADAGASCAR]
LEG5 = [MADAGASCAR, (42.8, -21.5), (43.0, -17.5), JOHANNA]
LEG6 = [JOHANNA, (47.0, -2.0), (50.5, 4.0), (52.0, 10.5), (51.6, 12.3), (46.0, 12.25), (44.0, 12.45), PERIM]
LEG7 = [PERIM, (44.0, 12.45), (46.0, 12.3), (50.0, 13.5), (58.0, 15.0), BATTLE]
LEG8 = [BATTLE, (59.0, -3.0), BOURBON]
LEG9 = [BOURBON, (46.0, -27.5)] + AGULHAS_E[::-1] + [(16.0, -33.0), ASCENSION, (-62.0, 22.0), (-72.0, 25.0), (-76.4, 25.9), (-76.85, 25.75), ROYAL]

ENG = ("Kingdom of England", "Q179876")
SPAIN = ("Spanish Empire", "Q80702")
MUGHAL = ("Mughal Empire", "Q33296")


def build() -> dict:
    st = Story()
    st.step("expedition", "A contract at Corunna", "August 1693 to April 1694", """London investors fitted out four ships, among them the frigate Charles II, to trade, salvage wrecks and raid French shipping in the Spanish West Indies under a Spanish licence. Henry Every sailed as first mate. What should have been a two-week passage to Corunna took five months, and the Spanish papers never came. Wages went unpaid, the men could not leave, and many came to fear they had been sold into servitude. Their petition to the captain was denied, as was one their wives sent to Houblon, the lead investor.""",
            date=when(1693, 8, end=(1694, 4)), camera={"center": [-5.0, 47.0], "zoom": 4.6},
            entities=[ent(*ENG, role="home of the investors and crews", show=True), ent(*SPAIN, role="issued the licence", show=True),
                      ent("A Coruña", "Q8757", role="port where the ships lay idle")])
    st.state("route", active=True, line=chain(LEG1))
    st.state("corunna", active=True)
    st.put("fancy", start=list(THAMES), at=list(CORUNNA), move="sail", via=LEG1)
    conj(st)

    st.step("mutiny", "Mutiny", "7 May 1694", """On the night of 7 May 1694, with the admiral asleep ashore, Every and about twenty-five men took Charles II in a bloodless coup. The captain was bedridden. A Spanish watch was alerted when a consort fired on the ship, but the mutineers slipped to sea. Off the coast, those unwilling to join were put ashore, the surgeon excepted, and the crew elected Every captain. Shares were set at one for each man and two for the captain. The ship was renamed Fancy and sent toward the Cape of Good Hope.""",
            date=when(1694, 5, end=(1694, 5)), camera={"center": [-9.0, 43.0], "zoom": 5.4},
            entities=[ent("Henry Every", "Q456882", role="elected captain"), ent("A Coruña", "Q8757", role="scene of the mutiny")])
    st.state("route", line=chain(LEG1, LEG2[:3]))
    st.put("fancy", at=list(LEG2[2]), move="sail", via=LEG2[1:2])
    conj(st)

    st.step("atlantic", "Down the African coast", "May to October 1694", """Fancy stopped at Maio in the Cape Verde Islands, where Every committed his first act of piracy by robbing three English merchantmen from Barbados and taking nine recruits. On the Guinea coast the pirates tricked a local chieftain aboard and plundered him and his men, who were left in slavery. At Bioko the ship was careened and cut down to be faster. In October, near Principe, Fancy took two Danish privateers and about seventeen Danes joined her.""",
            date=when(1694, 6, end=(1694, 10)), camera={"center": [-5.0, 8.0], "zoom": 3.6},
            entities=[ent("Henry Every", "Q456882", role="captain of the Fancy")])
    st.state("route", line=chain(LEG1, LEG2, LEG3))
    st.state("maio", active=True)
    st.put("fancy", at=list(PRINCIPE), move="sail", via=LEG2[3:] + LEG3[1:-1])
    conj(st)

    st.step("cape", "Round the Cape", "Early 1695", """In early 1695 Fancy rounded the Cape of Good Hope and made for Madagascar, where the crew restocked, probably in the area of St Augustine's Bay. Every was now on the Pirate Round, the route some pirates, mainly English, followed round southern Africa by way of Madagascar to targets off Yemen and India; as their main route it began with Thomas Tew in 1693. In the Indian Ocean the only threat Fancy faced was the large and powerful ships of the East India Company.""",
            date=when(1695, 1, end=(1695, 3)), camera={"center": [28.0, -22.0], "zoom": 3.4},
            entities=[ent("Henry Every", "Q456882", role="captain"), ent("East India Company", "Q83164", role="the feared patrol power")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4))
    st.put("fancy", at=list(MADAGASCAR), move="sail", via=LEG4[1:-1])
    conj(st)

    st.step("johanna", "Johanna and a letter", "1695", """At Johanna in the Comoros the crew rested and took on supplies. They then captured a passing French pirate ship, looted her and recruited some forty of her men, bringing the company to about 150. Every wrote a letter to English captains in the Indian Ocean, claiming that he had not attacked any English ships and giving a signal by which they could identify themselves, with a warning that he might not be able to hold his crew back otherwise. Whether it was true is unclear; it may have been a ploy to avoid the attention of the East India Company, and either way it did not stop the English pursuing him.""",
            date=when(1695, 4, end=(1695, 6)), camera={"center": [44.0, -14.0], "zoom": 5.0},
            entities=[ent("Henry Every", "Q456882", role="author of the letter"), ent("East India Company", "Q83164", role="whose attention the letter may have aimed to avoid")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5))
    st.state("johanna", active=True)
    st.put("fancy", at=list(JOHANNA), move="sail", via=LEG5[1:-1])
    conj(st)

    st.step("perim", "Waiting at the Strait", "August 1695", """Every went to the volcanic island of Perim to wait for the annual pilgrim fleet from Mocha. At the Strait of Bab-el-Mandeb he joined five other pirate captains, among them Thomas Tew in the Amity, and was chosen admiral of a six-ship flotilla of over 440 men. A convoy of twenty-five Mughal ships slipped past in the night. The pirates gave chase and found two stragglers, the Ganj-i-Sawai and her escort Fateh Muhammed, heading for Surat.""",
            date=when(1695, 8, end=(1695, 8)), camera={"center": [48.0, 13.0], "zoom": 5.0},
            entities=[ent(*MUGHAL, role="owner of the pilgrim fleet", show=True), ent("Henry Every", "Q456882", role="elected admiral")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5, LEG6))
    st.state("perim", active=True)
    st.state("lane", active=True)
    st.put("fancy", at=list(PERIM), move="sail", via=LEG6[1:-1])
    st.put("convoy", start=list(MOCHA), at=[48.0, 13.6], move="sail", via=[BAB, (44.0, 12.45), (46.0, 12.3)])
    conj(st)

    st.step("battle", "The Ganj-i-Sawai", "About 7 September 1695", """Around 7 September 1695 the pirates caught the Mughal stragglers. The larger Fateh Muhammed, with ninety-four guns, put up little resistance. Every then overtook the Ganj-i-Sawai, which was carrying pilgrims home from Mecca. His opening broadside brought down her mainmast, and once the pirates had boarded, a hand-to-hand fight of two to three hours ended in her surrender. The Mughal authorities valued her cargo at 600,000 pounds; the East India Company put the loss at about 325,000. Khafi Khan, a historian in Surat at the time, Sir John Gayer, the Company's president at Bombay, and pirates who later testified describe torture, killings and the rape of women aboard. The attack on pilgrims, like the rape of the Muslim women, was considered an unforgivable violation of the Hajj.""",
            date=when(1695, 9, end=(1695, 9)), camera={"center": [58.0, 15.0], "zoom": 4.4},
            entities=[ent("Capture of the Grand Mughal Fleet", "Q126454261", role="the action"), ent(*MUGHAL, role="victim", show=True),
                      ent("Henry Every", "Q456882", role="commander of the pirates")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5, LEG6, LEG7))
    st.state("battle", active=True)
    st.put("fancy", at=list(BATTLE), move="sail", via=LEG7[1:-1])
    st.put("convoy", at=list(BATTLE), move="sail", via=[(55.0, 14.8)])
    conj(st)

    st.step("spoils", "Dividing the plunder", "Autumn 1695", """The flotilla broke up. The popular tale that Every cheated the other captains by sailing off with everything comes from the unreliable General History of the Pyrates. More reliable accounts say the crews of Pearl and Fancy exchanged clipped coins, Every's men took Pearl's treasure, and Mayes was given 2,000 pieces of eight for supplies before the ships parted. Portsmouth Adventure watched the fight without joining it and received no share. Each man's share came to 1,000 pounds. Fancy reached the French colony of Isle Bourbon in November 1695; her French and Danish crewmen stayed there, and the rest set course for Nassau in the Bahamas.""",
            date=when(1695, 10, end=(1695, 12)), camera={"center": [56.0, -3.0], "zoom": 3.0},
            entities=[ent("Henry Every", "Q456882", role="captain of the Fancy")])
    st.hide("convoy")
    st.put("fancy", at=list(BOURBON), move="sail", via=LEG8[1:-1])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5, LEG6, LEG7, LEG8))
    conj(st)

    st.step("surat", "Reprisal in India", "Late 1695 to 1696", """The damaged Ganj-i-Sawai limped back to Surat, and news of the attack on pilgrims spread. The governor of Gujarat arrested the English in the city for their own safety as well as in punishment. Aurangzeb closed four East India Company factories, imprisoned its officers and nearly ordered an attack on Bombay. The Company's profits were still recovering from the disastrous Anglo-Mughal War, and to appease Aurangzeb it promised to pay all reparations.""",
            date=when(1695, 12, end=(1696, 6)), camera={"center": [70.0, 19.0], "zoom": 5.0},
            entities=[ent(*MUGHAL, role="Aurangzeb's empire", show=True), ent("East India Company", "Q83164", role="promised reparations")])
    st.hide("fancy")
    st.state("surat", active=True, state="disrupted")
    st.state("lane", active=True)

    st.step("bahamas", "A Bahamas refuge", "March 1696", """On the way to Nassau Fancy stopped at uninhabited Ascension Island in the mid-Atlantic, where the crew caught turtles and about seventeen men refused to go further and were left behind. Douglas Burgess argues that in March 1696 Fancy anchored at Royal Island off Eleuthera, and that the crew of 113, presenting themselves as unlicensed English traders, offered Governor Nicholas Trott 860 pounds, with the ship as a gift, in return for shelter. Nassau was thinly manned, with a French raid feared, and the council let them in.""",
            date=when(1696, 3, end=(1696, 3)), camera={"center": [-30.0, 5.0], "zoom": 2.6},
            entities=[ent(*ENG, role="Trott's colony", show=True), ent("Henry Every", "Q456882", role="the supposed 'Henry Bridgeman'")])
    st.state("route", line=chain(LEG1, LEG2, LEG3, LEG4, LEG5, LEG6, LEG7, LEG8, LEG9))
    st.state("nassau", active=True)
    st.put("fancy", start=list(BOURBON), at=list(ROYAL), move="sail", via=LEG9[1:-1])
    conj(st)

    st.step("manhunt", "The first global manhunt", "Mid-1696 and after", """Parliament declared the pirates enemies of humanity, and in mid-1696 the English government offered 500 pounds for Every, a sum the East India Company later doubled to 1,000 pounds. He was excluded from all later pardons. Burgess argues that when the proclamation reached Nassau, Trott alerted the authorities but first tipped off the crew, who scattered. Twenty-four of Every's men were soon rounded up, and on 25 November 1696 five were hanged at Execution Dock. No reliable trace of Every survives after June 1696. Stories that he died in Devon, poor or in quiet retirement, rest on late and doubtful accounts, and his fate is unknown.""",
            date=when(1696, 6, end=(1696, 12)), camera={"center": [-60.0, 35.0], "zoom": 3.0},
            entities=[ent(*ENG, role="posted the bounty", show=True), ent("Devon", "Q23156", role="claimed death place, unreliable")])
    st.hide("fancy")
    st.state("nassau", active=True)

    features = [
        city("corunna", CORUNNA, "Corunna", name="A Coruña", qid="Q8757", kind="port"),
        city("maio", MAIO, "Maio", name="Maio", kind="port"),
        city("johanna", JOHANNA, "Johanna", name="Anjouan", kind="port"),
        city("perim", PERIM, "Perim", name="Perim", kind="port"),
        city("surat", SURAT, "Surat", name="Surat", kind="port"),
        city("nassau", NASSAU, "Nassau", name="Nassau", kind="port"),
        site("battle", BATTLE, "Capture of the Ganj-i-Sawai, 1695", "Capture of the Grand Mughal Fleet", "Q126454261"),
        march("route", "Fancy's voyage, 1693-1696", sea_chain(LEG1), route_kind="voyage"),
        region("lane", "influence", "Pilgrim lane, Mocha to Surat",
               merge_rings(hull(MOCHA, BAB, km=30), hull(BAB, (44.2, 12.35), (46.5, 12.2), km=30),
                           hull((46.5, 12.2), (52.0, 13.4), km=45), hull((52.0, 13.4), (58.0, 15.0), (62.0, 16.5), km=60),
                           hull((62.0, 16.5), SURAT, km=60)), side="m"),
    ]
    return st.doc(
        schema=3, slug="henry-every", kind="exploration",
        entity={"name": "Henry Every", "wikidata": "Q456882"},
        title="Henry Every's voyage and the Ganj-i-Sawai, 1694-1696", date_label="1693-1696", year=1693,
        period={"start": {"year": 1693, "month": 8}, "end": {"year": 1696, "month": 12}},
        camera={"center": [20.0, 15.0], "zoom": 2.2},
        intro="""Henry Every was first mate of an English ship hired in 1693 to raid French shipping for Spain. Stuck at Corunna with no pay and no papers, the crew mutinied in May 1694 and elected him captain. He sailed south around Africa into the Indian Ocean, joined other pirate captains at the Strait of Bab-el-Mandeb, and in September 1695 took the Mughal ships Ganj-i-Sawai and Fateh Muhammed carrying pilgrims. The loot was enormous and the diplomatic damage serious. The English government and the East India Company launched a manhunt, yet Every was never caught, and neither his fate nor his treasure was ever found.""",
        outcome="Every took one of history's richest pirate prizes, brought the East India Company close to expulsion from India, and vanished for good.",
        uncertainty="The courses between named stops are reconstructed, as is the crossing from Bourbon to the Bahamas by way of Ascension; the St Augustine's Bay stop is probable. Where the Mughal ships were taken is disputed: Sarkar puts Fateh Muhammed's capture off Socotra, and one researcher, from Philip Middleton's testimony, has both taken near Socotra; Khafi Khan places the attack 8 or 9 days from Surat, and Joel Baer off Cape St Johns, south of Surat. The battle site is a conjectural point between them. The stragglers were met the day after the convoy slipped past, or Fateh Muhammed four or five days later and the Ganj-i-Sawai a few days after that. The Mughal authorities valued the Ganj-i-Sawai's cargo at 600,000 pounds, the East India Company at about 325,000; her plunder is given as 200,000 to 600,000 pounds in one account and 325,000 to 600,000 in another. Where the loot was shared out is disputed: off Socotra, at Rajapur (Baer) or at Bourbon (Zuidhoek). Aurangzeb is said to have closed four Company factories, or to have sent troops to close five ports for English trade. The Bahamas stay, from Royal Island to Trott's tip-off, follows Douglas Burgess's 2009 book and is presented as his hypothesis, though the course from Bourbon to Nassau is also told plainly. Counts of the crew caught differ: twenty-four, five of them executed, or 40 to 50 between 1696 and 1705, of whom six were executed. Every's later fate is unknown.",
        legend=[{"swatch": "#b91c1c", "label": "Route of the Fancy (reconstructed)", "style": "line"},
                {"swatch": "#15803d", "label": "Mughal pilgrim lane (schematic)", "style": "fill"}],
        sources=[{"title": "Henry Every — Wikipedia", "url": "https://en.wikipedia.org/wiki/Henry_Every", "kind": "web"},
                 {"title": "Capture of the Grand Mughal Fleet — Wikipedia", "url": "https://en.wikipedia.org/wiki/Capture_of_the_Grand_Mughal_Fleet", "kind": "web"},
                 {"title": "Ganj-i-Sawai — Wikipedia", "url": "https://en.wikipedia.org/wiki/Ganj-i-Sawai", "kind": "web"},
                 {"title": "Pirate Round — Wikipedia", "url": "https://en.wikipedia.org/wiki/Pirate_Round", "kind": "web"}],
        sides=[{"id": "p", "name": "Pirates", "color": "#b91c1c"},
               {"id": "m", "name": "Mughal Empire", "color": "#15803d", "polity": {"name": MUGHAL[0], "wikidata": MUGHAL[1]}}],
        units=[{"id": "fancy", "side": "p", "kind": "ship", "label": "Charles II / Fancy"},
               {"id": "convoy", "side": "m", "kind": "fleet", "label": "Mughal pilgrim ships"}],
        features=features,
    )
