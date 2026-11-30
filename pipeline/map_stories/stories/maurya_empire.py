"""Maurya Empire, 322-185 BCE — map story builder (schema 3, expansion).
Sources: Wikipedia 'Maurya Empire' (sections on Chandragupta, the Punjab, the Nanda conquest, the Seleucid treaty,
Bindusara, Ashoka, Subhagasena, Decline) and 'Kalinga War', read through `brief` and `research`.
Anchors: Pataliputra, Taxila, Ujjain, Dhauli, Kandahar, Tosali, Surguja from P625 / places lookups.
Reconstructed: every march and envoy route, and every territorial extent (hulls around named places); the sources give
no borders, so the extents are conjectural. Suvarnagiri, Susa and the Indus crossing are approximate; the Kalinga
march follows Chakrabarti's suggested route via Sarguja (Kalinga War article), the rest of that line is a guess."""
from pipeline.map_stories.layout import Story, ent, when
from pipeline.map_stories.wide import chain, city, conj, hull, march, region, site

PATALI = (85.144, 25.611)
TAXILA = (72.7875, 33.746)
UJJAIN = (75.772, 23.189)
DHAULI = (85.844, 20.189)
KANDAHAR = (65.716, 31.62)
KAUSAMBI = (81.393, 25.339)
SUSA = (48.256, 32.189)
SELEUCID_HEART = (44.522, 33.094)
KABUL = (69.17, 34.53)
BACTRA = (66.9, 36.75)
INDUS = (72.23, 33.89)       # on the river at Attock; the crossing point is approximate
SARGUJA = (83.03, 23.2)      # Surguja (Q2368545) P625; Chakrabarti's suggested route to Kalinga
SUVARNAGIRI = (76.5, 15.5)   # approximate: the edicts name it, the site is debated
TOSALI = (85.853, 20.227)
LAHORE = (74.3, 31.55)
DELHI = (77.2, 28.6)
AURANGABAD = (75.3, 19.9)
BELGAUM = (74.5, 15.9)
NELLORE = (79.9, 14.4)

MAURYA = ("Maurya Empire", "Q62943")
NANDA = ("Nanda Empire", "Q949268")
SELEUCID = ("Seleucid Empire", "Q93180")
KALINGA = ("Kalinga", "Q1150706")

LEG_NANDA = [TAXILA, LAHORE, DELHI, (79.0, 27.0), KAUSAMBI, PATALI]
LEG_SELEUCUS = [SUSA, (56.0, 31.5), KANDAHAR, (68.5, 33.0), INDUS]
LEG_KALINGA = [PATALI, (84.0, 24.6), SARGUJA, (84.0, 21.5), DHAULI]
LEG_ENVOY = [PATALI, DELHI, LAHORE, TAXILA, KANDAHAR, (56.0, 31.5), SUSA, SELEUCID_HEART]
LEG_ANTIOCHUS = [BACTRA, (67.8, 35.6), KABUL]


def core():
    return hull(PATALI, KAUSAMBI, (84.5, 24.0), (87.0, 25.0), km=25)


def build() -> dict:
    st = Story()

    st.step("after-alexander", "A power vacuum in the north-west", "c. 322 BCE",
            """Alexander's army had mutinied at the Beas and turned back, and he died at Babylon in 323 BCE, leaving
            governors in India and most of his troops west of the Indus. In the Ganges plain the Nanda kings held
            Magadha, a rich and militarised realm ruled from Pataliputra. The Roman writer Justin says the Indians
            killed Alexander's prefects after his death and that a man he calls Sandracottos, Chandragupta, led the
            rising. Later legend adds the adviser Chanakya, a teacher at Taxila. Little of this is firm: the Greek, Roman
            and Indian accounts were all written centuries later, and the usual dating of his victory over the Nanda
            would put this war in the Punjab after it, not before.""",
            date=when(-322, end=(-321,)), camera={"center": [77.0, 29.5], "zoom": 4.0},
            entities=[ent(*NANDA, role="ruled Magadha", show=True),
                      ent("Chandragupta Maurya", "Q188541", role="rebel leader in the north-west"),
                      ent("Chanakya", "Q9045", role="traditional adviser")])
    st.state("taxila", active=True)
    st.state("pataliputra", active=True)
    st.state("nanda-core", active=True, area=hull(PATALI, KAUSAMBI, (84.0, 24.5), (87.5, 25.5), km=40))
    st.put("nanda-army", start=list(PATALI), at=list(PATALI))
    st.put("chandra-army", start=list(TAXILA), at=list(TAXILA))
    st.note(TAXILA, "Army raised in the Punjab, per Rhys Davids", "event")

    st.step("conquest", "From the Punjab to Pataliputra", "c. 321 BCE",
            """Buddhist and Jain texts describe Chandragupta and Chanakya striking at the frontier of the Nanda realm,
            taking territories one by one, leaving garrisons behind and only then besieging the capital. Hindu and
            Jain versions stress a hard-fought war against a strong, well-trained army; Buddhist ones a quick win.
            Pataliputra fell and Dhana Nanda was exiled or killed, depending on the account. No itinerary is
            recorded; the reconstructed march follows a plausible line along the Ganges plain.""",
            date=when(-321), camera={"center": [79.5, 28.5], "zoom": 4.3},
            entities=[ent(*NANDA, role="defeated", show=True),
                      ent(*MAURYA, role="founded by the conquest", show=True),
                      ent("Magadha", "Q234009", role="the kingdom taken over")])
    st.state("campaign-route", active=True, line=chain(LEG_NANDA))
    st.put("chandra-army", at=list(PATALI), move="march", via=LEG_NANDA[1:-1])
    conj(st)
    st.state("pataliputra", state="captured", by="maurya")
    st.state("nanda-core", active=False)
    st.state("extent", active=True, area=hull(TAXILA, LAHORE, PATALI, KAUSAMBI, (87.0, 25.0), km=30))
    st.hide("nanda-army")

    st.step("founding", "The first Mauryan state", "c. 320–316 BCE",
            """With Magadha in hand, Chandragupta took over the Nanda lands of the Ganges basin; one chronology
            dates his conquest of the north-west to 317–316 BCE. Pataliputra, on the site of modern Patna,
            became the capital; Megasthenes later described its wooden wall with 64 gates and 570 towers, and a
            council of thirty commissioners running the city. Only Magadha and some neighbouring old states were under
            the emperor's direct rule; beyond that core his rule reached thinly into society, and the empire
            remained loose-knit. No borders are recorded; the reconstructed extent covers only the Ganges plain and
            the Punjab, from the Indus to the lower Ganges.""",
            date=when(-320, end=(-316,)), camera={"center": [79.0, 28.0], "zoom": 4.0},
            entities=[ent(*MAURYA, role="the new empire", show=True),
                      ent("Pataliputra", "Q389755", role="capital")])
    st.state("extent", area=hull(TAXILA, LAHORE, DELHI, PATALI, (87.5, 25.0), km=40))
    st.put("chandra-army", at=list(PATALI))

    st.step("seleucus-crosses", "Seleucus on the Indus", "c. 305–303 BCE",
            """Seleucus Nicator had made himself master of Alexander's eastern lands as far as Bactria and the Indus. Appian
            says he crossed the river and waged war with Sandrocottus until the two came to an understanding. Few
            details are known: the two may have settled without a real battle, while one
            chronology speaks of Chandragupta defeating the Seleucids and another account has Seleucus beaten and
            retreating into the mountains of Afghanistan. The Seleucid route from Susa through Arachosia to the Indus
            is not recorded and is a guess, and the crossing point is only approximate.""",
            date=when(-305, end=(-303,)), camera={"center": [62.0, 32.5], "zoom": 4.0},
            entities=[ent(*SELEUCID, role="invaded from the west", show=True),
                      ent("Seleucus I Nicator", "Q184176", role="king"),
                      ent(*MAURYA, role="defended the Indus", show=True)])
    st.state("campaign-route", active=False)
    st.state("seleucus-route", active=True, line=chain(LEG_SELEUCUS))
    st.state("indus-crossing", active=True)
    st.put("seleucus-army", start=list(SUSA), at=list(INDUS), move="march", via=LEG_SELEUCUS[1:-1])
    conj(st)
    st.put("chandra-army", at=list(TAXILA), start=list(PATALI), move="march", via=[DELHI, LAHORE])
    conj(st)

    st.step("treaty", "A treaty and five hundred elephants", "c. 303–302 BCE",
            """The two kings settled by agreement and a marriage alliance. According to the modern scholar Kosmin, Seleucus
            handed over the eastern satrapies, certainly Gandhara, Parapamisadae and eastern Gedrosia and possibly
            Arachosia and Aria as far as Herat; in return he received 500 war elephants, which served him at Ipsus in
            301 BCE. He also sent Megasthenes to Pataliputra, and his Indika became a main source for the empire. The
            exact limits of the ceded land are disputed, so its extent is a reconstruction.""",
            date=when(-303, end=(-302,)), camera={"center": [67.0, 32.5], "zoom": 4.3},
            entities=[ent(*SELEUCID, role="ceded the east", show=True),
                      ent(*MAURYA, role="gained the north-west", show=True),
                      ent("Megasthenes", "Q312548", role="envoy to Pataliputra"),
                      ent("Gandhara", "Q213651", role="ceded region")])
    st.state("ceded", active=True, area=hull(TAXILA, KABUL, KANDAHAR, (63.0, 29.5), (68.0, 28.0), km=30))
    st.state("extent", area=hull(TAXILA, KANDAHAR, (68.0, 28.0), DELHI, PATALI, (87.5, 25.0), km=40))
    st.put("seleucus-army", at=list(SUSA), move="march", via=[(68.5, 33.0), KANDAHAR, (56.0, 31.5)])
    conj(st)
    st.note(KANDAHAR, "Arachosia: possibly ceded (Kosmin)", "event")

    st.step("chandragupta-end", "The empire at its founder's death", "c. 297 BCE",
            """By his death Chandragupta's rule reached from Afghanistan below the Hindu Kush across northern, central and
            eastern India and south as far as the northern Deccan, with Pataliputra, Taxila and Ujjain among its hubs.
            A 12th-century Jain text says he gave up the throne to end his life as a Jain ascetic. The date is an
            estimate: the historian Upinder Singh puts the accession of his son Bindusara at about 297 BCE, and
            Bindusara was just 22 when he inherited. The Deccan limit is only approximate.""",
            date=when(-297), camera={"center": [78.0, 26.5], "zoom": 4.0},
            entities=[ent(*MAURYA, role="empire", show=True),
                      ent("Chandragupta Maurya", "Q188541", role="died"),
                      ent("Bindusara", "Q315526", role="heir")])
    st.hide("seleucus-army")
    st.state("indus-crossing", active=False)
    st.state("ceded", active=False)
    st.state("seleucus-route", active=False)
    st.state("ujjain", active=True)
    st.hide("chandra-army")
    st.state("extent", area=hull(TAXILA, KANDAHAR, (68.0, 28.0), UJJAIN, AURANGABAD, PATALI, (88.0, 25.0), km=40))

    st.step("bindusara", "Bindusara pushes south", "c. 297–273 BCE",
            """Bindusara is said to have conquered the land between the two seas, the peninsula between the Bay of Bengal
            and the Arabian Sea, as far as what is now Karnataka; the medieval Tibetan scholar Taranatha says Chanakya
            helped him destroy the nobles and kings of sixteen kingdoms. He left the friendly Tamil kingdoms of the Cholas,
            Pandyas and Cheras alone, and Kalinga on the east coast stayed outside his empire. His son Ashoka served
            as viceroy of Avantirastra, and Seleucid diplomacy went on through the envoy Deimachus. The southern
            conquests are reported late and without dates, so their extent is reconstructed from the later edict
            find spots.""",
            date=when(-297, end=(-273,)), camera={"center": [78.0, 20.0], "zoom": 4.0},
            entities=[ent(*MAURYA, role="expanding south", show=True),
                      ent("Bindusara", "Q315526", role="emperor"),
                      ent("Deccan", "Q169966", role="region conquered")])
    st.state("extent", area=hull(TAXILA, KANDAHAR, (68.0, 28.0), UJJAIN, AURANGABAD, BELGAUM, (75.8, 13.5), NELLORE,
                                  (81.8, 17.0), (83.0, 21.0), (86.5, 24.0), (88.0, 25.0), km=40))
    st.put("ashoka-army", start=list(UJJAIN), at=list(UJJAIN))
    st.state("suvarnagiri", active=True)

    st.step("ashoka-rises", "Ashoka comes to the throne", "c. 272 BCE",
            """Bindusara died in the 270s BCE, about 273 by Upinder Singh's estimate. Ashoka's reign is dated from about
            272 BCE, though Sailendra Nath Sen has a four-year struggle of succession first and a coronation
            in 269–268 BCE. As a prince Ashoka had crushed revolts at Ujjain and Taxila. His later edicts name four
            provincial capitals under princes, Tosali in the east, Ujjain in the west, Suvarnagiri in the south and
            Taxila in the north-west, but Tosali lay in Kalinga, still independent. Apart from the Tamil kingdoms of
            the far south, Kalinga was the one kingdom outside the empire, and some scholars argue it could cut the
            links between Pataliputra and the central peninsula.""",
            date=when(-272), camera={"center": [79.0, 24.0], "zoom": 3.9},
            entities=[ent("Ashoka", "Q8589", role="emperor"),
                      ent(*MAURYA, role="empire", show=True),
                      ent(*KALINGA, role="independent neighbour", show=True)])
    st.state("kalinga-area", active=True, area=hull((84.6, 19.5), (85.8, 20.2), (86.0, 21.2), (84.2, 20.5), km=25))
    st.put("kalinga-army", start=list(DHAULI), at=list(DHAULI))
    st.put("ashoka-army", at=list(PATALI), start=list(UJJAIN), move="march", via=[(80.5, 24.0), (83.0, 24.8)])
    conj(st)

    st.step("kalinga", "The Kalinga war", "c. 262–261 BCE",
            """Eight years after his coronation, by his own edicts, Ashoka conquered Kalinga, an independent kingdom on the
            east coast. The archaeologist Dilip K. Chakrabarti suggests the army marched by way of Sarguja; the rest
            of the route is a guess. His army overwhelmed royal troops and citizen militias, in a battle presumed to
            have been fought on the Dhauli hills by the Daya river. Ashoka's edict counts 100,000 killed and 150,000
            deported, with many more dead; one estimate counts some 100,000 soldiers and civilians dead, over 10,000
            of them Mauryan soldiers, and another puts the cost at nearly 250,000 lives; neither names its source. Kalinga was annexed, and this
            was the only major war of his reign.""",
            date=when(-262, end=(-261,)), camera={"center": [84.5, 22.7], "zoom": 5.2},
            entities=[ent("Kalinga War", "Q714557", role="the war"),
                      ent(*MAURYA, role="attacker", show=True),
                      ent(*KALINGA, role="defender", show=True),
                      ent("Ashoka", "Q8589", role="commander")])
    st.state("kalinga-route", active=True, line=chain(LEG_KALINGA))
    st.put("ashoka-army", at=list(DHAULI), move="march", via=LEG_KALINGA[1:-1])
    conj(st)
    st.state("dhauli", active=True)
    st.state("kalinga-area", state="captured", by="maurya")
    st.put("kalinga-army", state="destroyed")

    st.step("remorse", "Dhamma and envoys to the Greeks", "c. 260–250 BCE",
            """Ashoka, by his own edicts, felt deep remorse for the conquest; he embraced the teachings of Buddhism and
            renounced war, though he kept a large army. His edicts in stone, from Afghanistan to Nellore District in
            the south, are mostly in Prakrit, with two in Greek and one in Greek and Aramaic. They name Antiochus II,
            Ptolemy II and other Hellenistic kings as recipients of his missions. In the east, Tosali became the seat
            of a province under a prince. The envoys' route from Pataliputra to the Seleucid heartland is a
            reconstruction; the edicts record the kings, not the road.""",
            date=when(-260, end=(-250,)), camera={"center": [66.0, 30.0], "zoom": 3.4},
            entities=[ent("Ashoka", "Q8589", role="emperor"),
                      ent(*MAURYA, role="empire at its peak", show=True),
                      ent(*SELEUCID, role="recipient of envoys", show=True),
                      ent("Antiochus II Theos", "Q222930", role="named in the edicts"),
                      ent("Ptolemy II Philadelphus", "Q39576", role="named in the edicts")])
    st.state("extent", area=hull(TAXILA, KANDAHAR, (68.0, 28.0), UJJAIN, AURANGABAD, BELGAUM, (75.8, 13.5), NELLORE,
                                  DHAULI, (87.0, 21.5), (88.5, 25.0), km=40))
    st.state("envoy-route", active=True, line=chain(LEG_ENVOY))
    st.hide("ashoka-army")
    st.hide("kalinga-army")
    st.state("tosali", active=True)
    st.put("envoys", start=list(PATALI), at=list(SELEUCID_HEART), move="march", via=LEG_ENVOY[1:-1])
    conj(st)
    st.state("kalinga-route", active=False)

    st.step("peak-and-decline", "Weaker emperors and Sophagasenus in the north-west", "c. 232–206 BCE",
            """After Ashoka's death around 232 BCE a string of weaker rulers followed, beginning with his grandson
            Dasharatha; the empire lost many territories under him, which Samprati, Kunala's son, later reconquered.
            In 206 BCE the Seleucid king Antiochus III, after making peace with Euthydemus in Bactria, crossed the
            Hindu Kush and renewed his friendship with Sophagasenus, a Mauryan ruler south of the mountains, possibly
            in Gandhara, and received more elephants from him. Writers cite the growing independence of such areas
            among reasons for the decline. Antiochus's route and Sophagasenus's lands are approximate.""",
            date=when(-232, end=(-206,)), camera={"center": [70.0, 34.0], "zoom": 5.0},
            entities=[ent(*MAURYA, role="fragmenting", show=True),
                      ent(*SELEUCID, role="Antiochus III's kingdom", show=True),
                      ent("Samprati", "Q12455672", role="reconquered land"),
                      ent("Greco-Bactrian Kingdom", "Q488880", role="Bactrian neighbour")])
    st.hide("envoys")
    st.state("envoy-route", active=False)
    st.state("breakaway", active=True, area=hull(KABUL, TAXILA, (68.5, 33.0), (70.5, 32.0), km=30))
    st.state("antiochus-route", active=True, line=chain(LEG_ANTIOCHUS))
    st.put("antiochus-army", start=list(BACTRA), at=list(KABUL), move="march", via=LEG_ANTIOCHUS[1:-1])
    conj(st)
    st.note(KABUL, "Antiochus III renews friendship with Sophagasenus", "event")

    st.step("fall", "The last Maurya and the Shunga", "c. 185–180 BCE",
            """Pushyamitra Shunga, a Mauryan general, killed the last Mauryan king, Brihadratha, who had no heir, during a
            military parade, and founded the Shunga dynasty. The killing is dated to 180 BCE in one account and
            184 BCE in another, while the empire's end is also given as 185 BCE. Reasons offered for the collapse include weak successors, the partition of the empire, its
            unwieldy size and invasion by the Greco-Bactrians, whose king Demetrius took parts of the north-west
            around 180 BCE. Pataliputra stayed the capital of the new line.""",
            date=when(-185), camera={"center": [80.0, 26.0], "zoom": 4.2},
            entities=[ent("Shunga Empire", "Q651377", role="successor", show=True),
                      ent("Pushyamitra Shunga", "Q119973", role="general and usurper"),
                      ent(*MAURYA, role="ended", show=True)])
    st.hide("antiochus-army")
    st.state("antiochus-route", active=False)
    st.state("breakaway", active=False)
    st.state("extent", area=hull(PATALI, KAUSAMBI, UJJAIN, (87.0, 24.5), km=50))
    st.state("pataliputra", state="captured", by="shunga")
    st.put("shunga-army", start=list(PATALI), at=list(PATALI))

    features = [
        city("pataliputra", PATALI, "Pataliputra", name="Pataliputra", qid="Q389755", kind="city"),
        city("taxila", TAXILA, "Taxila", name="Taxila", qid="Q156093", kind="city"),
        city("ujjain", UJJAIN, "Ujjain", name="Ujjain", qid="Q200119", kind="city"),
        city("tosali", TOSALI, "Tosali (site debated)", name="Tosali", qid="Q7827550", kind="city"),
        city("suvarnagiri", SUVARNAGIRI, "Suvarnagiri (approx.)", kind="town"),
        site("dhauli", DHAULI, "Dhauli hills", "Kalinga War", "Q714557"),
        site("indus-crossing", INDUS, "Indus crossing (approx.)", "Indus crossing", None),
        march("campaign-route", "Chandragupta's march on Pataliputra", chain(LEG_NANDA), route_kind="campaign"),
        march("seleucus-route", "Seleucus to the Indus", chain(LEG_SELEUCUS), route_kind="campaign"),
        march("kalinga-route", "Ashoka's march to Kalinga", chain(LEG_KALINGA), route_kind="campaign"),
        march("envoy-route", "Mauryan envoys to the Seleucid court", chain(LEG_ENVOY), route_kind="pilgrimage"),
        march("antiochus-route", "Antiochus III over the Hindu Kush", chain(LEG_ANTIOCHUS), route_kind="campaign"),
        region("nanda-core", "extent", "Nanda heartland", core(), side="nanda"),
        region("extent", "extent", "Mauryan extent (reconstructed)", hull(TAXILA, LAHORE, PATALI, km=30), side="maurya"),
        region("ceded", "influence", "Satrapies ceded by Seleucus (debated)", hull(TAXILA, KABUL, KANDAHAR, km=30), side="maurya"),
        region("kalinga-area", "extent", "Kalinga", hull((84.6, 19.5), (85.8, 20.2), (86.0, 21.2), km=25), side="kalinga"),
        region("breakaway", "influence", "Land of Sophagasenus (approx.)", hull(KABUL, TAXILA, km=30), side="maurya"),
    ]
    return st.doc(
        schema=3, slug="maurya-empire", kind="expansion",
        entity={"name": "Maurya Empire", "wikidata": "Q62943"},
        title="The Maurya Empire, 322–185 BCE", date_label="322–185 BCE", year=-322,
        period={"start": {"year": -322}, "end": {"year": -185}},
        camera={"center": [77.0, 27.0], "zoom": 3.8},
        intro="""In the years after Alexander's death a young leader named Chandragupta rose from the north-west and took
        Magadha from the Nanda kings, founding an empire that at its height held the major cities and roads of the
        subcontinent except the deep south. His grandson Ashoka carried it to its widest reach through the Kalinga
        war, then turned to Buddhism and a policy of moral
        persuasion. This replay follows the empire from the conquest of Pataliputra, through the treaty with
        Seleucus, the southward growth under Bindusara and Ashoka's war on the Bay of Bengal coast, to the
        fragmentation that ended with Pushyamitra Shunga's coup. The surviving records are thin and late, so the
        routes and borders are reconstructions.""",
        outcome="By about 185 BCE the Mauryan line had ended; the Shunga dynasty took the throne of Magadha, and around 180 BCE the Greco-Bactrian king Demetrius took parts of the north-west.",
        uncertainty="""Every march, the envoy route and every territorial extent are reconstructions: the surviving records
        give no borders, and the only route offered is Chakrabarti's suggestion that Ashoka's army went to Kalinga via
        Sarguja. Chandragupta's conquest of the Nanda is known mainly from legend written centuries later; it is
        usually dated c. 322–319 BCE, but c. 311–305 is also possible, and whether his war in the Punjab came before
        or after it is unsettled (one chronology puts the conquest of the north-west at 317–316 BCE). Seleucus's
        crossing of the Indus is dated to 303–302 BCE in one account and 305–303 BCE in another. Kosmin counts
        Gandhara, Parapamisadae and eastern Gedrosia as surely ceded, Arachosia and Aria only possibly. Ashoka's
        reign begins c. 272 BCE in one account and c. 268 in another. The Kalinga dead are 100,000 in Ashoka's edict;
        a figure of nearly 250,000 lives is given without a named source. The empire's end is given as 185 BCE,
        and the killing of Brihadratha as 184 BCE in one account and 180 BCE in another. The Indus crossing, Suvarnagiri, Tosali and the lands of Sophagasenus are
        approximate.""",
        legend=[{"swatch": "#c2410c", "label": "Mauryan territory (reconstructed)", "style": "fill"},
                {"swatch": "#1d4ed8", "label": "Seleucid movements", "style": "line"},
                {"swatch": "#6b7280", "label": "Nanda heartland", "style": "fill"},
                {"swatch": "#15803d", "label": "Kalinga", "style": "fill"}],
        sources=[{"title": "Maurya Empire — Wikipedia", "url": "https://en.wikipedia.org/wiki/Maurya_Empire", "kind": "web"},
                 {"title": "Kalinga War — Wikipedia", "url": "https://en.wikipedia.org/wiki/Kalinga_War", "kind": "web"},
                 {"title": "Shunga Empire — Wikipedia", "url": "https://en.wikipedia.org/wiki/Shunga_Empire", "kind": "web"}],
        sides=[{"id": "maurya", "name": "Maurya Empire", "color": "#c2410c", "polity": {"name": MAURYA[0], "wikidata": MAURYA[1]}},
               {"id": "nanda", "name": "Nanda Empire", "color": "#6b7280", "polity": {"name": NANDA[0], "wikidata": NANDA[1]}},
               {"id": "seleucid", "name": "Seleucid Empire", "color": "#1d4ed8", "polity": {"name": SELEUCID[0], "wikidata": SELEUCID[1]}},
               {"id": "kalinga", "name": "Kalinga", "color": "#15803d", "polity": {"name": KALINGA[0], "wikidata": KALINGA[1]}},
               {"id": "shunga", "name": "Shunga Empire", "color": "#7c3aed", "polity": {"name": "Shunga Empire", "wikidata": "Q651377"}}],
        units=[{"id": "chandra-army", "side": "maurya", "kind": "army", "label": "Chandragupta's army"},
               {"id": "nanda-army", "side": "nanda", "kind": "army", "label": "Nanda army"},
               {"id": "seleucus-army", "side": "seleucid", "kind": "army", "label": "Seleucus's army"},
               {"id": "ashoka-army", "side": "maurya", "kind": "army", "label": "Ashoka's army"},
               {"id": "kalinga-army", "side": "kalinga", "kind": "army", "label": "Kalingan forces"},
               {"id": "envoys", "side": "maurya", "kind": "expedition", "label": "Mauryan envoys"},
               {"id": "antiochus-army", "side": "seleucid", "kind": "army", "label": "Antiochus III's army"},
               {"id": "shunga-army", "side": "shunga", "kind": "army", "label": "Pushyamitra's troops"}],
        features=features,
    )
