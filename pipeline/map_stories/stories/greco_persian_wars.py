"""The Greco-Persian Wars, 499-449 BC - map story builder (schema 3, war).

Anchors: battle and town points from each Wikidata P625 read through `research`
(Marathon, Thermopylae, Salamis and Plataea agree with their own battle maps;
Mycale, Artemisium, Lade, Eretria, the Xerxes Canal, Sardis, Eion, Doriscus,
Therma, Sestos, Byzantium, Kition, Salamis in Cyprus, Memphis, Susa). Facts from
the Wikipedia articles "Greco-Persian Wars", "Second Persian invasion of Greece",
"Battle of Plataea", "Battle of Mycale", "Xerxes Canal" and "Xerxes's pontoon
bridges", read through `research`. Every route, fleet track and shaded region is a
reconstruction (`conjectural`); the regions are hulls drawn around named places.
"""

from pipeline.map_stories.geo import hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
SARDIS = (28.04028, 38.48833)
EPHESUS = (27.33939, 37.94058)
MILETUS = (27.27556, 37.53111)
LADE = (27.1, 37.55)
PEDASA = (27.41279, 37.0546)
SAMOS = (26.8333, 37.75)
MYCALE = (27.1574, 37.6909)
NAXOS = (25.46667, 37.08333)
RHODES = (27.92, 36.17)
LINDOS = (28.0855, 36.0913)
CILICIA_SEA = (34.9, 36.5)
SUSA = (48.25611, 32.18944)
ABYDOS = (26.40, 40.19)                # Hellespont crossing, by Sestos (conjectural)
SESTOS = (26.38333, 40.21667)
DORISKOS = (26.11806, 40.86694)
EION = (23.89061, 40.78875)
THERMA = (23.01661, 40.55)
ATHOS_CANAL = (23.9245, 40.3732)
MOUNT_ATHOS = (24.32722, 40.15833)
TEMPE = (22.6, 39.85)                  # Vale of Tempe (approximate)
LARISSA = (22.42, 39.64)               # Thessalian plain (approximate)
LAMIA = (22.43, 38.9)
THEBES = (23.31778, 38.32083)
ATHENS = (23.72806, 37.98417)
PIRAEUS = (23.64, 37.94)
ERETRIA = (23.8022, 38.40097)
MARATHON = (23.97833, 38.11806)
ARTEMISIUM = (23.3178, 39.0527)
THERMOPYLAE = (22.53694, 38.79583)
SALAMIS = (23.56667, 37.95139)
TROEZEN = (23.36311, 37.49723)
ISTHMUS = (22.99, 37.93)
SPARTA = (22.42361, 37.08194)
PLATAEA = (23.318, 38.24)
BYZANTIUM = (28.98364, 41.01342)
THASOS = (24.66111, 40.69417)
EURYMEDON = (31.17306, 36.83)
EURYMEDON_SEA = (31.05, 36.62)         # conjectural: the river mouth, off the Pamphylian coast
PHASELIS = (30.55222, 36.52361)
MEMPHIS = (31.25092, 29.84467)
KITION = (33.63054, 34.9233)
SALAMIS_CY = (33.9, 35.18333)
THASOS_SEA = (24.6, 40.5)               # off southern Thasos
AEGINA = (23.40, 37.75)                 # anchorage off Aegina town
CYPRUS_SEA = (32.9, 34.45)              # off southern Cyprus (conjectural)
SOUNION_E = [(23.68, 37.82), (23.95, 37.6), (24.4, 37.5)]   # round Cape Sounion, eastbound


def _line(*segments: list) -> list:
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts)


def _sea(*segments: list) -> list:
    pts = list(segments[0])
    for seg in segments[1:]:
        pts.extend(seg[1:])
    return route(*pts, sea=True)


def _hull(*pts, km: float = 30) -> list:
    return hull_region(list(pts), km, max_points=32)


# ── routes in marching or sailing order ─────────────────────────────────────
IONIAN_SARDIS = [EPHESUS, (27.7, 38.1), (27.9, 38.3), SARDIS]
MARDONIUS_492 = [ABYDOS, (26.0, 40.7), DORISKOS, (25.0, 40.95), EION, (23.4, 40.65), THERMA]
MARDONIUS_FLEET = [(26.2, 40.05), (25.5, 40.4), (24.9, 40.35), (24.5, 40.1)]
DATIS = [CILICIA_SEA, (33.9, 36.0), (32.8, 35.88), (30.5, 36.1), LINDOS, (28.2, 36.2), (28.35, 36.5), (26.8, 36.5), NAXOS]
DATIS_2 = [NAXOS, (25.3, 37.3), (25.08, 37.45), (24.88, 37.62), (24.6, 37.85), (24.25, 37.95), (24.08, 38.08), (24.05, 38.22), ERETRIA]
XERXES_1 = [SARDIS, (27.2, 39.2), (26.6, 40.0), ABYDOS, (26.0, 40.7), DORISKOS, (25.0, 40.95), EION, THERMA]
XERXES_2 = [THERMA, TEMPE, LARISSA, LAMIA, THERMOPYLAE]
XERXES_3 = [THERMOPYLAE, (22.9, 38.55), THEBES, (23.55, 38.15), ATHENS]
XERXES_FLEET_1 = [DORISKOS, (25.6, 40.55), THASOS_SEA, (24.15, 40.42), (23.97, 40.40), ATHOS_CANAL, (23.97, 40.28)]
XERXES_FLEET_2 = [(23.97, 40.28), (24.1, 40.1), (24.0, 39.85), (23.75, 39.82), (23.3, 39.7), (23.5, 39.3), ARTEMISIUM]
ALLIED_FLEET_1 = [(23.05, 39.0), (23.15, 38.78), (23.4, 38.6), (23.59, 38.465), (23.66, 38.38), (23.85, 38.345), (24.05, 38.2),
                  (24.08, 38.05), (24.22, 37.75), (24.15, 37.55), (23.95, 37.6), (23.68, 37.82), SALAMIS]   # Euripus, then round Sounion
LEONIDAS = [SPARTA, (22.3, 37.6), ISTHMUS, (23.1, 38.2), THEBES, (22.9, 38.55), THERMOPYLAE]
RETREAT_480 = [ATHENS, THEBES, LAMIA, LARISSA, TEMPE, THERMA, EION, DORISKOS, ABYDOS]
MARDONIUS_479 = [LARISSA, (22.9, 38.8), THEBES, (23.55, 38.15), ATHENS]
PAUSANIAS = [SPARTA, (22.3, 37.6), ISTHMUS, (23.4, 38.05), PLATAEA]
GREEK_FLEET_479 = [AEGINA, (23.45, 37.64), (23.95, 37.6), (24.4, 37.5), (24.9, 37.3), (25.25, 37.36), (25.6, 37.3), (26.4, 37.45),
                   (26.75, 37.6), (26.95, 37.65)]   # Aegina, Delos, Samos
EGYPT = [CYPRUS_SEA, (32.2, 32.4), (31.8, 31.6), (31.2, 30.6), MEMPHIS]   # the League fleet diverted from Cyprus
CIMON_EURY = [PIRAEUS, *SOUNION_E, (24.8, 37.3), (26.55, 36.3), (27.6, 35.78), (28.5, 35.85), (29.6, 36.0), (30.45, 36.12), (30.65, 36.45),
              PHASELIS, EURYMEDON_SEA]
CIMON_CYPRUS = [PIRAEUS, *SOUNION_E, (24.8, 37.3), (26.55, 36.3), (27.6, 35.78), (28.5, 35.6), (31.0, 34.5), (32.6, 34.5), (33.0, 34.48),
                (33.45, 34.68), (33.68, 34.85), KITION]
CIMON_THRACE = [PIRAEUS, (23.68, 37.82), (23.95, 37.6), (24.15, 37.55), (24.22, 37.75), (24.45, 37.9), (24.75, 38.1), (24.8, 39.6),
                THASOS_SEA, (24.1, 40.55), EION]
FLEET_478 = [SALAMIS, *SOUNION_E, (24.8, 37.3), (26.55, 36.3), (27.6, 35.78), (28.5, 35.65), (31.0, 34.6), CYPRUS_SEA]
FLEET_478_2 = [CYPRUS_SEA, (31.0, 34.75), (28.5, 35.72), (27.6, 35.8), (26.0, 37.0), (25.4, 39.0), (25.75, 39.75), (26.15, 40.0),
               (26.21, 40.03), (26.39, 40.15), (26.39, 40.2), (26.62, 40.37), (26.85, 40.45), (27.5, 40.8), BYZANTIUM]   # via the Dardanelles

# ── regions (schematic hulls around towns the sources name) ─────────────────
IONIA_REVOLT = _hull(MILETUS, EPHESUS, PEDASA, (27.6, 38.2), km=28)
PERSIAN_THRACE_492 = _hull(ABYDOS, DORISKOS, EION, THERMA, km=30)
PERSIAN_NORTH_480 = _hull(THERMA, TEMPE, LARISSA, LAMIA, km=28)
PERSIAN_CENTRAL_480 = merge_rings(PERSIAN_NORTH_480, _hull(LAMIA, THERMOPYLAE, THEBES, ATHENS, km=22))
FREE_PELOPONNESE = _hull(SPARTA, ISTHMUS, TROEZEN, (21.9, 37.7), km=28)
PERSIAN_479 = _hull(LARISSA, LAMIA, THEBES, ATHENS, PLATAEA, km=25)
LEAGUE_REACH = _hull(ATHENS, THASOS, BYZANTIUM, (26.4, 39.1), MILETUS, RHODES, NAXOS, km=30)
LEAGUE_EAST = merge_rings(LEAGUE_REACH, _hull(RHODES, PHASELIS, EURYMEDON, km=25))
EGYPTIAN_REVOLT = _hull(MEMPHIS, (31.0, 31.1), (31.6, 30.8), km=40)

ACHAEMENID = ("Achaemenid Empire", "Q389688")
ATHENS_POLITY = ("Classical Athens", "Q844930")
SPARTA_POLITY = ("Sparta", "Q5690")
DELIAN = ("Delian League", "Q193235")


def polities(persia: str | None = None, athens: str | None = None, sparta: bool = False, delian: bool = False) -> list[dict]:
    out = [ent(*ACHAEMENID, role=persia, show=True), ent(*ATHENS_POLITY, role=athens, show=True)]
    if sparta:
        out.append(ent(*SPARTA_POLITY, show=True))
    if delian:
        out.append(ent(*DELIAN, role="Athens-led alliance from 478", show=True))
    return out


CHRONICLE = "achaemenid-persian-empire-c-700330-bce"
CHRONICLE_ENTRIES = {
    "ionian-revolt": 10, "lade-miletus": 13, "mardonius": 15, "marathon": 41, "preparations": 47,
    "hellespont": 50, "thermopylae": 51, "salamis": 53, "plataea-mycale": 54,
    "delian-league": 57, "egypt": 59, "callias": 61,
}


def build() -> dict:
    st = Story()

    def conj() -> None:
        st.s["moves"][-1]["conjectural"] = True

    # 1 ── 499-498
    st.step("ionian-revolt", "The Ionian Revolt and the burning of Sardis", "499-498 BC", """
        In 499 BC Aristagoras, tyrant of Miletus, joined the Persian satrap Artaphernes in an expedition to
        take Naxos. It was a debacle, and Aristagoras, fearing for his place, chose to raise all Ionia against
        King Darius. The cities threw out their Persian-appointed tyrants. In 498, with troops from Athens and
        Eretria, the rebels marched inland from Ephesus and took the lower city of Sardis, the satrapal capital,
        which burnt while Artaphernes held the citadel. On the
        way back to the coast the Persians caught them and beat them at Ephesus. It was the rebels' only
        offensive; Darius is said to have vowed to punish Athens and Eretria.""",
        date=when(-499, end=(-498,)), camera={"center": [26.8, 38.3], "zoom": 7.3},
        entities=polities("Darius I's empire; Ionia in revolt", "sent ships to Ionia")
        + [ent("Ionian Revolt", "Q208261", role="499-493 BC"), ent("Aristagoras", "Q318627", role="tyrant of Miletus; raised the revolt"),
           ent("Artaphernes", "Q312893", role="satrap at Sardis"), ent("Battle of Ephesus", "Q2478443", role="Persian victory, c. 498"),
           ent("Sardis", "Q232615", role="lower city burnt, 498")])
    for fid in ("miletus", "ephesus", "sardis", "naxos", "ionian-sardis", "ionia-revolt"):
        st.state(fid, active=True)
    st.state("sardis", state="burning")
    st.state("ionian-sardis", line=_line(IONIAN_SARDIS))
    st.put("persian-sardis", at=offset(SARDIS, east=6_000, north=-4_000))
    st.put("ionians", start=SARDIS, move="retreat", via=IONIAN_SARDIS[2:0:-1], at=offset(EPHESUS, east=4_000, north=-3_000), state="routed",
           mlabel="back to Ephesus")
    st.put("persian-sardis", move="pursuit", via=[(27.9, 38.3)], at=offset(EPHESUS, east=12_000, north=3_000), state="engaged")
    conj()
    st.note(offset(NAXOS, east=-30_000, north=40_000), "499: the Naxos expedition fails", "event")

    # 2 ── 497-493
    st.step("lade-miletus", "Caria, Lade and the fall of Miletus", "497-493 BC", """
        In 497 the Persians struck back in three columns, but the revolt had spread to Caria and the largest
        army went there instead. It was destroyed in an ambush at Pedasus, and the war stalled through 496 and
        495. In 494 the regrouped Persian army and fleet made straight for Miletus. The Ionian fleet came out
        to defend it at Lade, but the Samians defected and the Persians won decisively. Miletus was besieged
        and taken; most of its men were killed and its women and children enslaved. In 493 the Persians
        reduced the remaining coastal cities and imposed a peace settlement on Ionia that was considered just and fair.""",
        date=when(-497, end=(-493,)), camera={"center": [27.2, 37.7], "zoom": 7.6},
        entities=polities("reconquering Ionia", None)
        + [ent("Battle of Lade", "Q427565", role="Ionian fleet beaten, 494"), ent("Miletus", "Q169460", role="besieged and taken"),
           ent("Ionian Revolt", "Q208261", role="ended 493 BC")])
    st.state("lade", active=True, state="contested")
    st.state("pedasa", active=True)
    st.state("miletus", state="captured", by="persia", label="Miletus (taken by Persia, c. 494)")
    st.state("ionian-sardis", active=False)
    st.hide("ionians")
    st.hide("persian-sardis")
    st.put("persian-caria", at=offset(PEDASA, east=-5_000, north=7_000), state="destroyed")
    st.put("persian-fleet", at=offset(LADE, east=-14_000, north=-10_000), state="engaged")
    st.put("ionian-fleet", at=offset(LADE, east=-6_000, north=4_000), state="wavering")
    st.note(offset(PEDASA, east=15_000, north=-25_000), "Pedasus: a Persian army ambushed and wiped out", "clash")
    st.note(offset(LADE, east=-30_000, north=18_000), "Lade: the Samians defect", "event")

    # 3 ── 492-491
    st.step("mardonius", "Mardonius in Thrace and Macedon", "492-491 BC", """
        The next blow came by land and sea. In 492 Darius's son-in-law Mardonius re-subjugated Thrace, nominally
        Persian since 513, and forced Macedon to become a fully subordinate client kingdom. His fleet was
        wrecked in a storm off Mount Athos, and a Thracian raid wounded Mardonius himself, so the expedition
        went home to Asia. In 491, having given clear warning, Darius sent envoys to the cities of Greece
        demanding submission. Almost all complied; Athens and Sparta executed the ambassadors, and Darius
        ordered a new campaign for the following year.""",
        date=when(-492, end=(-491,)), camera={"center": [25.0, 40.2], "zoom": 6.3},
        entities=polities("Mardonius re-subjugates Thrace and Macedon", None, sparta=True)
        + [ent("Mardonius", "Q155063", role="Darius's son-in-law"), ent("Darius I", "Q44387", role="King of Persia")])
    st.state("ionia-revolt", active=False)
    st.state("lade", state=None)
    st.state("pedasa", active=False)
    for fid in ("sestos", "doriskos", "therma", "mardonius-492", "athens", "sparta", "persian-thrace"):
        st.state(fid, active=True)
    st.state("mardonius-492", line=_line(MARDONIUS_492))
    st.state("persian-thrace", area=PERSIAN_THRACE_492)
    for uid in ("persian-caria", "persian-fleet", "ionian-fleet"):
        st.hide(uid)
    st.put("mardonius-army", at=offset(ABYDOS, east=-6_000, north=6_000))
    st.put("mardonius-army", move="march", via=MARDONIUS_492[1:-1], at=offset(THERMA, east=-8_000, north=8_000), mlabel="Thrace and Macedon")
    conj()
    st.put("mardonius-fleet", at=(26.2, 40.05))
    st.put("mardonius-fleet", move="sail", via=MARDONIUS_FLEET[1:-1], at=offset(MOUNT_ATHOS, east=4_000, north=-12_000), state="sunk", mlabel="storm off Athos")
    conj()
    st.note(offset(MOUNT_ATHOS, east=45_000, north=-35_000), "492: the fleet wrecked off Mount Athos", "event")

    # 4 ── 490: Eretria
    st.step("eretria", "Datis and Artaphernes: Naxos and Eretria", "490 BC", """
        In 490 Datis and Artaphernes, the satrap's son, took an amphibious force from Cilicia. At Rhodes Datis
        besieged Lindos without success; at Naxos the Persians burnt the city and temples and enslaved those
        they caught. They then island-hopped across the Aegean, taking hostages and troops from each island,
        and landed on Euboea. The Eretrians did not oppose the landing and were besieged; for six days the
        walls held, but on the seventh two respected citizens opened the gates. The city was razed, its shrines
        burnt and the survivors enslaved, as Darius had ordered.""",
        date=when(-490), camera={"center": [28.0, 37.2], "zoom": 5.5},
        entities=polities("amphibious force under Datis and Artaphernes", "next on the list")
        + [ent("Datis", "Q41328", role="Persian admiral"), ent("Artaphernes (son of the satrap)", None, role="co-commander"),
           ent("Siege of Eretria", "Q2525990", role="betrayed on the seventh day"), ent("Eretria", "Q320367", role="razed")])
    for fid in ("naxos", "eretria", "datis-route"):
        st.state(fid, active=True)
    st.state("eretria", state="destroyed")
    st.state("datis-route", line=_sea(DATIS, DATIS_2))
    st.state("mardonius-492", active=False)
    st.state("persian-thrace", active=False)
    st.hide("mardonius-army")
    st.hide("mardonius-fleet")
    st.put("datis-fleet", at=CILICIA_SEA)
    st.put("datis-fleet", move="sail", via=(DATIS + DATIS_2[1:-1])[1:], at=offset(ERETRIA, east=-5_000, north=-6_000), mlabel="Rhodes, Naxos, the islands")
    conj()
    st.note(offset(LINDOS, east=-10_000, north=-30_000), "Lindos besieged, unsuccessfully", "clash")

    # 5 ── 12 September 490
    st.step("marathon", "Marathon", "September 490 BC", """
        The fleet next sailed down the Attic coast and landed at the bay of Marathon, about 40 kilometres from
        Athens. Under Miltiades, the general with most experience of Persian fighting, the Athenians marched
        out to block both exits from the plain. After five days of stalemate the Persians began to re-embark,
        cavalry first, and the roughly 10,000 Athenians came down from the hills, crushed the weaker Persian
        foot soldiers by routing the wings, and then turned on the centre. Herodotus counts 6,400 Persian dead against 192 Athenians. The
        Athenians raced back to Athens in time to stop Artaphernes landing, and the fleet went home.""",
        date=when(-490, 9, 12), camera={"center": [24.1, 38.1], "zoom": 8.4},
        entities=polities("fleet turned back after Marathon", "victory at Marathon")
        + [ent("Battle of Marathon", "Q31900", role="Athenian victory, 12 September 490"), ent("Miltiades", "Q210350", role="Athenian commander")])
    st.state("marathon", active=True, state="contested")
    st.state("eretria", state="destroyed")
    st.put("datis-fleet", move="sail", via=[(23.95, 38.3)], at=offset(MARATHON, east=6_000, north=-1_000), state="engaged")
    conj()
    st.put("athenians-490", at=offset(ATHENS, east=-2_000, north=0))
    st.put("athenians-490", move="march", at=offset(MARATHON, east=-1_500, north=0), state="engaged", mlabel="the 10,000 hoplites")
    conj()
    st.note(offset(MARATHON, east=-14_000, north=-14_000), "Herodotus: 6,400 Persian dead, 192 Athenian", "death")

    # 6 ── 490-481
    st.step("preparations", "Ten years of preparation", "490-481 BC", """
        Darius began raising a still larger army, but Egypt revolted in 486 and he died while preparing to
        march against it. His son Xerxes crushed the rising and resumed the plan, which required two
        engineering feats: a bridge of boats across the Hellespont and a canal through the base of the Athos
        peninsula, where a Persian fleet had been lost in 492. In Athens Themistocles rose after Miltiades's
        death, and in 483 the silver of the Laurium mines paid for a new fleet. In 481 a congress at Corinth
        formed a confederation of Greek states, led by Sparta and Athens, to resist.""",
        date=when(-490, 10, end=(-481,)), camera={"center": [26.0, 39.6], "zoom": 5.4},
        entities=polities("Xerxes I prepares the invasion", "Themistocles builds the fleet", sparta=True)
        + [ent("Xerxes I", "Q129165", role="king from 486"), ent("Themistocles", "Q179552", role="Athenian statesman"),
           ent("Xerxes Canal", "Q974205", role="cut through the Athos isthmus"), ent("Xerxes' Pontoon Bridges", "Q1315391", role="across the Hellespont, 480")])
    for fid in ("athos-canal", "hellespont-bridges", "susa", "sardis"):
        st.state(fid, active=True)
    st.state("sardis", state=None)
    st.state("datis-route", active=False)
    st.state("naxos", active=False)
    st.state("marathon", state=None)
    st.state("eretria", active=False)
    st.hide("datis-fleet")
    st.hide("athenians-490")
    st.put("xerxes-army", at=offset(SARDIS, east=0, north=6_000))
    st.note(offset(SARDIS, east=20_000, north=-35_000), "Winter 481-480: the eastern armies gather at Sardis", "event")

    # 7 ── April-July 480
    st.step("hellespont", "Xerxes crosses into Europe", "April-July 480 BC", """
        The eastern armies had wintered at Sardis and in early spring joined the western satrapies at Abydos.
        In April 480 the host crossed the Hellespont and took three months to march unopposed to Therme,
        pausing at Doriskos, where the fleet joined it and Xerxes reorganised his troops into tactical units.
        The allies first planned to hold the Vale of Tempe, but Alexander I of Macedon warned them that it could
        be bypassed and that the army was overwhelming, and they withdrew. Themistocles then proposed the
        narrow pass of Thermopylae on land and the straits of Artemisium at sea; Athenian women and children
        were sent to Troezen.""",
        date=when(-480, 4, end=(-480, 7)), camera={"center": [25.0, 40.0], "zoom": 5.9},
        entities=polities("Xerxes in Europe", "evacuating to Troezen", sparta=True)
        + [ent("Xerxes I", "Q129165", role="led the host in person"), ent("Second Persian invasion of Greece", "Q1122337", role="480-479 BC"),
           ent("Xerxes' Pontoon Bridges", "Q1315391", role="Hellespont crossing"), ent("Xerxes Canal", "Q974205", role="Athos")])
    for fid in ("xerxes-march", "doriskos", "therma", "sestos", "persian-north"):
        st.state(fid, active=True)
    st.state("xerxes-march", line=_line(XERXES_1))
    st.state("persian-north", area=PERSIAN_NORTH_480)
    st.put("xerxes-army", move="march", via=XERXES_1[1:-1], at=offset(THERMA, east=-10_000, north=-10_000), mlabel="three months from the Hellespont")
    conj()
    st.put("xerxes-fleet", at=offset(DORISKOS, east=-4_000, north=-10_000))
    st.put("xerxes-fleet", move="sail", via=XERXES_FLEET_1[1:-1], at=list(XERXES_FLEET_1[-1]), mlabel="through the Athos canal")
    conj()
    st.note(offset(TEMPE, east=-45_000, north=10_000), "Tempe abandoned after Alexander's warning", "event")

    # 8 ── August 480
    st.step("thermopylae", "Thermopylae and Artemisium", "August 480 BC", """
        Leonidas came north with 300 picked Spartans and allied contingents, rebuilt the wall at the narrowest
        point of the pass and waited. The allies beat off two days of Persian assaults, including the Immortals,
        until a local man, Ephialtes in Herodotus's story, showed Xerxes a path round their rear. Leonidas sent
        most of the army away and stayed with perhaps 2,000 men; they were killed or captured. Meanwhile 271
        allied triremes held the straits of Artemisium for three days, then withdrew to Salamis when news of
        the pass reached them. All Boeotia fell to Xerxes.""",
        date=when(-480, 8), camera={"center": [23.3, 38.8], "zoom": 7.6},
        entities=polities("Boeotia and Thessaly taken", None, sparta=True)
        + [ent("Battle of Thermopylae", "Q131969", role="Leonidas and the allies killed"), ent("Battle of Artemisium", "Q747679", role="fleet action, then withdrawal"),
           ent("Leonidas I", "Q44228", role="Spartan king, killed"), ent("Eurybiades", "Q499025", role="Spartan admiral of the allied fleet")])
    for fid in ("thermopylae", "artemisium", "thebes"):
        st.state(fid, active=True)
    st.state("thermopylae", state="contested")
    st.state("artemisium", state="contested")
    st.state("xerxes-march", line=_line(XERXES_1, XERXES_2))
    st.state("persian-north", area=PERSIAN_CENTRAL_480)
    st.put("xerxes-army", move="march", via=XERXES_2[1:-1], at=offset(THERMOPYLAE, east=10_000, north=8_000), state="engaged")
    conj()
    st.put("xerxes-fleet", move="sail", via=XERXES_FLEET_2[1:-1], at=offset(ARTEMISIUM, east=-10_000, north=12_000), state="engaged")
    conj()
    st.put("leonidas-army", at=offset(SPARTA, east=0, north=12_000))
    st.put("leonidas-army", move="march", via=LEONIDAS[1:-1], at=offset(THERMOPYLAE, east=-3_000, north=-3_000), state="destroyed", mlabel="Leonidas with the allies")
    conj()
    st.put("allied-fleet", at=offset(ARTEMISIUM, east=4_000, north=5_000), state="engaged")

    # 9 ── September 480
    st.step("salamis", "Athens burnt and Salamis", "September 480 BC", """
        Attica lay open. The rest of Athens's population was evacuated to Salamis with the help of the fleet,
        the Peloponnesians began a wall across the Isthmus of Corinth, and Xerxes took Athens, stormed the
        Acropolis and ordered the city destroyed. Partly through Themistocles' deception, the fleets met in the
        cramped straits of Salamis, where the Persian numbers became a hindrance. The allied fleet sank or captured at
        least 200 ships and the Peloponnese was safe. Xerxes is said to have tried a causeway to Salamis, then
        abandoned it; fearing for the Hellespont bridges, he withdrew with most of the army.""",
        date=when(-480, 9), camera={"center": [23.5, 38.1], "zoom": 8.2},
        entities=polities("Athens taken and burnt", "Athens evacuated to Salamis", sparta=True)
        + [ent("Battle of Salamis", "Q178850", role="allied naval victory, September 480"), ent("Themistocles", "Q179552", role="architect of the victory"),
           ent("Artemisia I of Caria", "Q232128", role="commanded ships for Xerxes"), ent("Xerxes I", "Q129165", role="withdrew to Asia")])
    for fid in ("salamis", "athens-480", "free-peloponnese"):
        st.state(fid, active=True)
    st.state("athens", state="burning")
    st.state("salamis", state="contested")
    st.state("free-peloponnese", area=FREE_PELOPONNESE)
    st.state("persian-north", area=PERSIAN_CENTRAL_480)
    st.state("xerxes-march", line=_line(XERXES_1, XERXES_2, XERXES_3))
    st.state("thermopylae", state=None)
    st.state("artemisium", state=None)
    st.hide("leonidas-army")
    st.put("xerxes-army", move="march", via=XERXES_3[1:-1], at=offset(ATHENS, east=-6_000, north=8_000), state="ready")
    conj()
    st.put("xerxes-fleet", start=offset(ARTEMISIUM, east=-10_000, north=12_000), move="sail", via=[(23.6, 39.08), (24.55, 38.45), (24.75, 38.1), (24.45, 37.9), (24.15, 37.55), (23.95, 37.6), (23.7, 37.8)],
           at=offset(SALAMIS, east=8_000, north=-8_000), state="routed", mlabel="beaten in the straits")
    conj()
    st.put("allied-fleet", start=offset(ARTEMISIUM, east=4_000, north=5_000), move="sail", via=ALLIED_FLEET_1[:-1], at=offset(SALAMIS, east=-4_000, north=2_000), state="ready",
           mlabel="withdrew to Salamis")
    conj()
    st.note(offset(ISTHMUS, east=-8_000, north=-14_000), "Isthmus wall: the Peloponnese held", "event")

    # 10 ── autumn 480 - spring 479
    st.step("mardonius-479", "Mardonius stays on", "Autumn 480 - summer 479 BC", """
        With the Persian fleet beaten, Xerxes feared the Greeks might sail to the Hellespont and break the
        bridges, so he went home with the bulk of the army while Mardonius volunteered to finish the conquest
        with picked troops. Mardonius wintered in Boeotia and Thessaly, and the Athenians returned to their
        burnt city. In spring Athens, aggrieved at being unprotected by the Isthmus, refused to join the fleet.
        Mardonius offered it peace through Alexander of Macedon, was refused in front of a Spartan embassy,
        and marched south to retake Athens. Athens, Megara and Plataea then pressed Sparta, which summoned
        the Peloponnesian levies.""",
        date=when(-480, 10, end=(-479, 7)), camera={"center": [24.0, 39.0], "zoom": 6.4},
        entities=polities("Mardonius holds Boeotia and Thessaly", "retaken by Mardonius, 479", sparta=True)
        + [ent("Mardonius", "Q155063", role="remained in Greece"), ent("Xerxes I", "Q129165", role="returned to Asia")])
    for fid in ("persian-479", "retreat-480"):
        st.state(fid, active=True)
    st.state("persian-479", area=PERSIAN_479)
    st.state("retreat-480", line=_line(RETREAT_480))
    st.state("persian-north", active=False)
    st.state("salamis", state=None)
    st.state("athens", state="captured", by="persia", label="Athens (retaken by Mardonius, 479)")
    st.state("free-peloponnese", area=FREE_PELOPONNESE)
    st.hide("xerxes-fleet")
    st.put("xerxes-army", move="retreat", via=RETREAT_480[1:-1], at=offset(ABYDOS, east=-6_000, north=-4_000), mlabel="Xerxes withdraws")
    conj()
    st.put("mardonius-479", at=offset(LARISSA, east=0, north=8_000))
    st.put("mardonius-479", move="march", via=MARDONIUS_479[1:-1], at=offset(ATHENS, east=-4_000, north=10_000), mlabel="retakes Athens")
    conj()
    st.hide("allied-fleet")

    # 11 ── August 479
    st.step("plataea-mycale", "Plataea and Mycale", "August 479 BC", """
        Mardonius fell back into Boeotia and fortified a camp near Plataea, hoping to draw the allies onto
        ground fit for his cavalry. The Spartan regent Pausanias kept the army on the high ground and the
        armies faced each other for eleven days. When the allied line fragmented during a withdrawal, Mardonius
        pursued, but the Spartans, Tegeans and Athenians turned and routed his light infantry and killed him;
        the camp was stormed. Leotychides' fleet meanwhile found the Persian ships beached at Mycale, landed
        its marines, and burned the fleet after the Ionian contingents changed sides. The tradition says both
        victories fell on one day.""",
        date=when(-479, 8), camera={"center": [25.0, 38.2], "zoom": 6.6},
        entities=polities("invasion destroyed", "Athens a leading ally", sparta=True)
        + [ent("Battle of Plataea", "Q204636", role="allied land victory, August 479"), ent("Battle of Mycale", "Q503982", role="Persian fleet and camp destroyed"),
           ent("Pausanias", "Q314518", role="Spartan regent, allied commander"), ent("Leotychidas II", "Q360151", role="Spartan king, fleet commander"),
           ent("Mardonius", "Q155063", role="killed at Plataea")])
    for fid in ("plataea", "mycale", "greek-fleet-479", "pausanias-route"):
        st.state(fid, active=True)
    st.state("plataea", state="contested")
    st.state("mycale", state="contested")
    st.state("athens", state=None, label="Athens")
    st.state("persian-479", active=False)
    st.state("retreat-480", active=False)
    st.state("greek-fleet-479", line=_sea(GREEK_FLEET_479))
    st.state("pausanias-route", line=_line(PAUSANIAS))
    st.hide("xerxes-army")
    st.put("mardonius-479", start=offset(ATHENS, east=-4_000, north=10_000), move="retreat", via=[(23.4, 38.2)], at=offset(PLATAEA, east=8_000, north=6_000), state="destroyed",
           mlabel="back into Boeotia")
    conj()
    st.put("allied-army", at=offset(SPARTA, east=0, north=12_000))
    st.put("allied-army", move="march", via=PAUSANIAS[1:-1], at=offset(PLATAEA, east=-6_000, north=-6_000), state="engaged", mlabel="Pausanias on the high ground")
    conj()
    st.put("greek-fleet", at=AEGINA)
    st.put("greek-fleet", move="sail", via=GREEK_FLEET_479[1:], at=offset(MYCALE, east=-8_000, north=-4_000), state="engaged", mlabel="Leotychides by Delos to Samos and Mycale")
    conj()
    st.put("persian-fleet-479", at=offset(MYCALE, east=-3_000, north=4_000), state="burning")

    # 12 ── autumn 479 - 478
    st.step("sestos-byzantium", "Sestos, Cyprus and Byzantium", "Autumn 479 - 478 BC", """
        The allied fleet sailed to the Hellespont to break the bridges and found it already done. The
        Peloponnesians went home, but the Athenians besieged Sestos for several months until the garrison,
        short of food, slipped out at night; its governor Artayctes was caught and put to death, and the
        bridge cables were taken home as trophies. In 478 a fleet of 20 Peloponnesian and 30 Athenian ships
        and some allies, under Pausanias, sailed to Cyprus and, in Thucydides' words, "subdued most of the
        island" (Sealey reads it as a raid on the Persian garrisons), and then took Byzantium, giving the allies command of the straits and the Black Sea trade.""",
        date=when(-479, 9, end=(-478,)), camera={"center": [28.0, 38.5], "zoom": 5.2},
        entities=polities("expelled from Sestos and Byzantium", "Athenians besiege Sestos", sparta=True)
        + [ent("Sestos", "Q593737", role="besieged and taken, 479"), ent("Byzantium", "Q23725", role="taken by Pausanias, 478"),
           ent("Pausanias", "Q314518", role="commanded the 478 fleet")])
    for fid in ("byzantium", "fleet-478"):
        st.state(fid, active=True)
    st.state("sestos", state="captured", by="greeks", label="Sestos (taken by Athens)")
    st.state("byzantium", state="captured", by="greeks", label="Byzantium (taken, 478)")
    st.state("plataea", state=None)
    st.state("mycale", state=None)
    st.state("miletus", state=None, label="Miletus")
    for fid in ("athens-480", "free-peloponnese", "hellespont-bridges"):
        st.state(fid, active=False)
    st.state("fleet-478", line=_sea(FLEET_478, FLEET_478_2))
    st.state("greek-fleet-479", active=False)
    st.state("pausanias-route", active=False)
    st.hide("mardonius-479")
    st.hide("allied-army")
    st.hide("persian-fleet-479")
    st.hide("greek-fleet")
    st.put("sestos-fleet", at=offset(SESTOS, east=-4_000, north=-3_000), state="ready")
    st.put("fleet-pausanias", at=offset(SALAMIS, east=-3_000, north=-3_000))
    st.put("fleet-pausanias", move="sail", via=(FLEET_478 + FLEET_478_2[1:-1])[1:], at=offset(BYZANTIUM, east=-14_000, north=-8_000), mlabel="Cyprus, then Byzantium")
    conj()

    # 13 ── 477-466
    st.step("delian-league", "The Delian League and the Eurymedon", "477-466 BC", """
        After Byzantium the Spartans withdrew, Pausanias's arbitrary conduct had alienated the allies, and the
        Ionians asked Athens to lead. A congress on Delos founded the Delian League, whose members chose to
        supply ships or pay a tax; most paid. Through the 470s the League, mostly under the Athenian Cimon,
        campaigned to remove the remaining Persian garrisons from Thrace and the Aegean, opening with Eion at
        the mouth of the Strymon; Doriscus was never taken. At the Eurymedon in Pamphylia, in 469 or 466, the
        Athenians and their
        allies destroyed a Persian fleet and then landed their marines to rout the army.""",
        date=when(-477, end=(-466,)), camera={"center": [28.0, 38.3], "zoom": 5.1},
        entities=polities("garrisons driven from Thrace and the Aegean, save Doriscus", None, delian=True)
        + [ent("Cimon", "Q218102", role="Athenian commander"), ent("Battle of Eurymedon", "Q607987", role="double victory, 469 or 466"),
           ent("Eion", "Q1268859", role="Persian-held town on the Strymon"), ent("Wars of the Delian League", "Q3562309", role="477-449 BC")])
    for fid in ("league-reach", "eion", "eurymedon", "cimon-eurymedon", "cimon-thrace"):
        st.state(fid, active=True)
    st.state("league-reach", area=LEAGUE_EAST)
    st.state("cimon-thrace", line=_sea(CIMON_THRACE))
    st.state("cimon-eurymedon", line=_sea(CIMON_EURY))
    st.state("eurymedon", state="contested")
    st.state("fleet-478", active=False)
    st.state("sestos", state=None)
    st.state("byzantium", state=None)
    st.state("salamis-cyprus", active=False)
    st.hide("sestos-fleet")
    st.hide("fleet-pausanias")
    st.put("cimon-fleet", at=offset(PIRAEUS, east=-4_000, north=-4_000))
    st.put("cimon-fleet", move="sail", via=CIMON_THRACE[1:-1], at=offset(EION, east=-8_000, north=-8_000), mlabel="470s: Thrace and the Aegean")
    conj()
    st.put("persian-fleet-eury", at=offset(EURYMEDON_SEA, east=-8_000, north=-6_000), state="burning")
    st.put("cimon-eurymedon-fleet", at=offset(PHASELIS, east=2_000, north=-6_000))
    st.put("cimon-eurymedon-fleet", move="sail", via=[(30.9, 36.45)], at=offset(EURYMEDON_SEA, east=-6_000, north=-3_000),
           state="engaged", mlabel="the Eurymedon")
    conj()
    st.note(offset(PHASELIS, east=-30_000, north=-40_000), "Eurymedon: fleet destroyed, then army routed ashore", "clash")

    # 14 ── c. 460-454
    st.step("egypt", "The Egyptian expedition", "Towards the end of the 460s - c. 454 BC", """
        Towards the end of the 460s the Athenians took the ambitious decision to back a revolt in the Egyptian
        satrapy, and a League fleet already campaigning in Cyprus was diverted to Egypt. The task force won
        early successes but could not take the Persian garrison in Memphis, despite a siege of several years.
        The Persians then counterattacked and drove the Athenians from Memphis to the island of Prosopitis in
        the Nile delta, where they were besieged for eighteen months before being wiped out. The disaster,
        together with warfare at home in Greece, put the Athenians off renewing the fight with Persia.""",
        date=when(-460, end=(-454,)), camera={"center": [31.0, 33.0], "zoom": 5.4},
        entities=polities("Egypt in revolt; Memphis held", "backed the Egyptian rebels", delian=True)
        + [ent("Memphis", "Q5715", role="Persian garrison besieged"), ent("Ancient Egypt", "Q11768", role="rebel satrapy")])
    for fid in ("memphis", "egypt-route", "egyptian-revolt"):
        st.state(fid, active=True)
    st.state("egypt-route", line=_sea(EGYPT))
    st.state("egyptian-revolt", area=EGYPTIAN_REVOLT)
    st.state("league-reach", area=LEAGUE_REACH)
    for fid in ("eurymedon", "cimon-eurymedon", "cimon-thrace", "eion"):
        st.state(fid, active=False)
    st.hide("cimon-fleet")
    st.hide("cimon-eurymedon-fleet")
    st.hide("persian-fleet-eury")
    st.put("egypt-fleet", at=CYPRUS_SEA)
    st.put("egypt-fleet", move="sail", via=EGYPT[1:-1], at=offset(MEMPHIS, east=-4_000, north=5_000), state="engaged", mlabel="diverted from Cyprus")
    conj()
    st.note(offset(MEMPHIS, east=-30_000, north=-35_000), "Memphis besieged; the force later destroyed on Prosopitis", "death")

    # 15 ── 451-449
    st.step("callias", "Cyprus and the Peace of Callias", "451-449 BC", """
        In 451 a truce in Greece freed Cimon to lead an expedition to Cyprus. While besieging Kition he died,
        and the Athenians withdrew, winning a double victory at Salamis-in-Cyprus to extricate themselves; it
        was the last fighting of the wars. Diodorus reports a formal Peace of Callias, and the ancient accounts
        broadly agree on its terms: Greek cities of Asia to be autonomous, Persian armies kept back from the Aegean, Persian warships west of Phaselis and the
        Cyanaean rocks barred, Athens to stay out of the king's lands. Thucydides is silent, ancient writers
        disagreed and modern historians remain split on whether any treaty was made.""",
        date=when(-451, end=(-449,)), camera={"center": [30.0, 36.0], "zoom": 5.3},
        entities=polities("Artaxerxes I; passive after the Eurymedon", "withdrew from Cyprus, 449", delian=True)
        + [ent("Peace of Callias", "Q370709", role="disputed treaty, c. 449"), ent("Kition", "Q1743884", role="besieged; Cimon died"),
           ent("Cimon", "Q218102", role="died at Kition"), ent("Salamis (Cyprus)", "Q767089", role="last battle")])
    for fid in ("kition", "salamis-cyprus", "cimon-cyprus", "phaselis"):
        st.state(fid, active=True)
    st.state("salamis-cyprus", state="contested")
    st.state("cimon-cyprus", line=_sea(CIMON_CYPRUS))
    st.state("egypt-route", active=False)
    st.state("egyptian-revolt", active=False)
    st.state("memphis", active=False)
    st.hide("egypt-fleet")
    st.put("cyprus-fleet", at=offset(PIRAEUS, east=-4_000, north=-4_000))
    st.put("cyprus-fleet", move="sail", via=CIMON_CYPRUS[1:-1], at=offset(KITION, east=4_000, north=-6_000), state="engaged", mlabel="Cimon's last expedition")
    conj()
    st.note(offset(PHASELIS, east=-20_000, north=22_000), "Phaselis: the limit set for Persian warships", "label")

    # ── features ────────────────────────────────────────────────────────────
    def city(fid: str, at, label: str, side: str, name: str | None = None, qid: str | None = None, **extra) -> dict:  # noqa: ANN001
        f = {"id": fid, "kind": "city", "label": label, "at": list(at), "side": side, "active": False, **extra}
        if name:
            f["entity"] = ent(name, qid)
        return f

    def site(fid: str, at, label: str, name: str, qid: str, **extra) -> dict:  # noqa: ANN001
        return {"id": fid, "kind": "site", "label": label, "at": list(at), "entity": ent(name, qid), "active": False, **extra}

    def region(fid: str, kind: str, label: str, side: str, area: list, **extra) -> dict:
        return {"id": fid, "kind": "region", "region_kind": kind, "label": label, "side": side, "area": area,
                "active": False, "conjectural": True, **extra}

    def march(fid: str, label: str, side: str, line: list, kind: str = "campaign", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        city("miletus", MILETUS, "Miletus", "greeks", "Miletus", "Q169460"),
        city("ephesus", EPHESUS, "Ephesus", "greeks", "Ephesus", "Q47611"),
        city("sardis", SARDIS, "Sardis", "persia", "Sardis", "Q232615"),
        city("naxos", NAXOS, "Naxos", "greeks"),
        city("susa", SUSA, "Susa", "persia", "Susa", "Q180773"),
        city("sestos", SESTOS, "Sestos", "persia", "Sestos", "Q593737"),
        city("doriskos", DORISKOS, "Doriskos", "persia"),
        city("therma", THERMA, "Therme", "persia"),
        city("athens", ATHENS, "Athens", "greeks", "Athens", "Q1524"),
        city("sparta", SPARTA, "Sparta", "greeks", "Sparta", "Q5690"),
        city("eretria", ERETRIA, "Eretria", "greeks", "Eretria", "Q320367"),
        city("thebes", THEBES, "Thebes", "persia"),
        city("byzantium", BYZANTIUM, "Byzantium", "persia", "Byzantium", "Q23725"),
        city("eion", EION, "Eion", "persia", "Eion", "Q1268859"),
        city("memphis", MEMPHIS, "Memphis", "persia", "Memphis", "Q5715"),
        city("kition", KITION, "Kition", "persia", "Kition", "Q1743884"),
        city("salamis-cyprus", SALAMIS_CY, "Salamis in Cyprus", "persia", "Salamis (Cyprus)", "Q767089"),
        city("pedasa", PEDASA, "Pedasus (ambush)", "greeks"),
        city("phaselis", PHASELIS, "Phaselis", "persia"),
        city("athens-480", SALAMIS, "Salamis island (refuge)", "greeks"),
        site("lade", LADE, "Lade, 494", "Battle of Lade", "Q427565"),
        site("marathon", MARATHON, "Marathon, 490", "Battle of Marathon", "Q31900"),
        site("thermopylae", THERMOPYLAE, "Thermopylae, 480", "Battle of Thermopylae", "Q131969"),
        site("artemisium", ARTEMISIUM, "Artemisium, 480", "Battle of Artemisium", "Q747679"),
        site("salamis", SALAMIS, "Salamis, 480", "Battle of Salamis", "Q178850"),
        site("plataea", PLATAEA, "Plataea, 479", "Battle of Plataea", "Q204636"),
        site("mycale", MYCALE, "Mycale, 479", "Battle of Mycale", "Q503982"),
        site("eurymedon", EURYMEDON, "Eurymedon, 469 or 466", "Battle of Eurymedon", "Q607987", conjectural=True),
        site("athos-canal", ATHOS_CANAL, "Xerxes' canal", "Xerxes Canal", "Q974205"),
        site("hellespont-bridges", ABYDOS, "Hellespont bridges, 480", "Xerxes' Pontoon Bridges", "Q1315391", conjectural=True),
        region("ionia-revolt", "front", "Ionia in revolt", "greeks", IONIA_REVOLT),
        region("persian-thrace", "extent", "Thrace and Macedon under Persia, 492", "persia", PERSIAN_THRACE_492),
        region("persian-north", "extent", "Land held by Xerxes, 480", "persia", PERSIAN_NORTH_480),
        region("free-peloponnese", "front", "The Peloponnese, behind the Isthmus", "greeks", FREE_PELOPONNESE),
        region("persian-479", "extent", "Mardonius's ground, 479", "persia", PERSIAN_479),
        region("league-reach", "influence", "Delian League (schematic reach)", "greeks", LEAGUE_REACH),
        region("egyptian-revolt", "front", "Egyptian rebels, c. 460", "greeks", EGYPTIAN_REVOLT),
        march("ionian-sardis", "Ionian march on Sardis, 498", "greeks", _line(IONIAN_SARDIS)),
        march("mardonius-492", "Mardonius, 492", "persia", _line(MARDONIUS_492)),
        march("datis-route", "Datis and Artaphernes, 490", "persia", _sea(DATIS, DATIS_2), kind="voyage"),
        march("xerxes-march", "Xerxes's march, 480", "persia", _line(XERXES_1)),
        march("retreat-480", "Xerxes's withdrawal, 480", "persia", _line(RETREAT_480)),
        march("pausanias-route", "Pausanias to Plataea, 479", "greeks", _line(PAUSANIAS)),
        march("greek-fleet-479", "Allied fleet to Samos, 479", "greeks", _sea(GREEK_FLEET_479), kind="voyage"),
        march("fleet-478", "Fleet to Cyprus and Byzantium, 478", "greeks", _sea(FLEET_478, FLEET_478_2), kind="voyage"),
        march("cimon-thrace", "Cimon in Thrace, 470s", "greeks", _sea(CIMON_THRACE), kind="voyage"),
        march("cimon-eurymedon", "Cimon to the Eurymedon", "greeks", _sea(CIMON_EURY), kind="voyage"),
        march("egypt-route", "Athenian expedition to Egypt", "greeks", _sea(EGYPT), kind="voyage"),
        march("cimon-cyprus", "Cimon to Cyprus, 451", "greeks", _sea(CIMON_CYPRUS), kind="voyage"),
    ]

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        schema=3,
        slug="greco-persian-wars",
        kind="war",
        entity={"name": "Greco-Persian Wars", "wikidata": "Q76026"},
        chronicle={"slug": CHRONICLE},
        title="The Greco-Persian Wars, 499–449 BC",
        date_label="499-449 BC",
        year=-499,
        period={"start": {"year": -499}, "end": {"year": -449}},
        camera={"center": [27.0, 38.8], "zoom": 5.0},
        intro=(
            "The Greco-Persian Wars were fifty years of fighting between the Achaemenid Empire and the Greek city-states, from "
            "the Ionian Revolt of 499 BC to the Athenian withdrawal from Cyprus in 449. They began when the Greek cities of "
            "Asia Minor rose against their Persian-appointed tyrants and burnt Sardis with help from Athens and Eretria. Darius "
            "crushed the revolt and then set out to punish Athens and Eretria: Mardonius's expedition of 492 was halted when "
            "its fleet was wrecked in a storm off Mount Athos, and the force of Datis and Artaphernes was beaten at Marathon in 490. Xerxes invaded in person in 480 with an army "
            "and fleet he had spent years preparing, bridging the Hellespont and cutting a canal through the Athos peninsula, and "
            "his invasion was broken at Salamis, Plataea and Mycale. The Greeks then took the offensive under the "
            "Delian League, won at the Eurymedon, lost a task force in Egypt and ended with a peace whose very existence is "
            "debated."
        ),
        outcome="Greek victory: Persian forces withdrew from the Greek lands of Europe and Ionia, the Ionian cities regained their independence, and the Athens-led Delian League became an Athenian empire.",
        uncertainty=(
            "Almost every route is reconstructed: the marches of Mardonius and Xerxes run through towns named in the accounts and "
            "are otherwise schematic, as are all sea tracks, including the passages round Cape Sounion and through the Euripus. "
            "The shaded areas are hulls around named places, not borders. The bridge site by Abydos and Sestos, the Eurymedon mouth, Tempe, Larissa "
            "and Lamia are approximate; Prosopitis is not placed. Dates vary: Thermopylae is dated 21-23 July, 20 August or 8-10 "
            "September 480, and Artemisium, fought at the same time, 21-23 July or August or September; Plataea and Mycale are "
            "dated to August 479 (27 or 28 August in Paul Rahe's estimate) but also to June 479; the Eurymedon is 469 "
            "or 466. The stand-off before Plataea is given as eleven days, while a day-by-day account has the armies facing each "
            "other eight days and the retreat and battle on the thirteenth day after the Greeks arrived. The Egyptian expedition "
            "is placed towards the end of the 460s and generally thought to have begun in 460; the siege of Memphis is given as "
            "three years, or as probably at least four (459-455); the Egyptian rebels fought on until 454. "
            "Whether the Peace of Callias existed is unresolved; its date is usually placed after the Eurymedon or after "
            "Salamis-in-Cyprus. Doriscus was never taken; its garrison was probably recalled around 465."
        ),
        legend=[
            {"swatch": "#6d28d9", "label": "Persian route or ground (reconstructed)", "style": "line"},
            {"swatch": "#b91c1c", "label": "Greek route or ground (reconstructed)", "style": "line"},
        ],
        sources=[
            {"title": "Greco-Persian Wars - Wikipedia", "url": "https://en.wikipedia.org/wiki/Greco-Persian_Wars", "kind": "web"},
            {"title": "Second Persian invasion of Greece - Wikipedia", "url": "https://en.wikipedia.org/wiki/Second_Persian_invasion_of_Greece", "kind": "web"},
            {"title": "Battle of Plataea - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Plataea", "kind": "web"},
            {"title": "Battle of Mycale - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Mycale", "kind": "web"},
            {"title": "Xerxes Canal - Wikipedia", "url": "https://en.wikipedia.org/wiki/Xerxes_Canal", "kind": "web"},
            {"title": "Peace of Callias - Wikipedia", "url": "https://en.wikipedia.org/wiki/Peace_of_Callias", "kind": "web"},
            {"title": "Wars of the Delian League - Wikipedia", "url": "https://en.wikipedia.org/wiki/Wars_of_the_Delian_League", "kind": "web"},
            {"title": "Ionian Revolt - Wikipedia", "url": "https://en.wikipedia.org/wiki/Ionian_Revolt", "kind": "web"},
            {"title": "Battle of Thermopylae - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Thermopylae", "kind": "web"},
            {"title": "Battle of Artemisium - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_Artemisium", "kind": "web"},
            {"title": "Battle of the Eurymedon - Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Eurymedon", "kind": "web"},
        ],
        sides=[
            {"id": "persia", "name": "Achaemenid Empire and its allies", "color": "#6d28d9", "polity": {"name": "Achaemenid Empire", "wikidata": "Q389688"},
             "commanders": [{"name": "Darius I", "wikidata": "Q44387", "role": "king to 486"},
                            {"name": "Xerxes I", "wikidata": "Q129165", "role": "king, invader of 480"},
                            {"name": "Mardonius", "wikidata": "Q155063", "role": "commander in 492 and 479"},
                            {"name": "Datis", "wikidata": "Q41328", "role": "admiral, 490"},
                            {"name": "Artaphernes", "wikidata": "Q312893", "role": "satrap at Sardis"}]},
            {"id": "greeks", "name": "Greek city-states and the Delian League", "color": "#b91c1c", "polity": {"name": "Classical Athens", "wikidata": "Q844930"},
             "commanders": [{"name": "Miltiades", "wikidata": "Q210350", "role": "Marathon"},
                            {"name": "Themistocles", "wikidata": "Q179552", "role": "Salamis"},
                            {"name": "Leonidas I", "wikidata": "Q44228", "role": "Thermopylae"},
                            {"name": "Pausanias", "wikidata": "Q314518", "role": "Plataea"},
                            {"name": "Cimon", "wikidata": "Q218102", "role": "Delian League"}]},
        ],
        units=[
            {"id": "ionians", "side": "greeks", "kind": "army", "label": "Ionians, Athenians and Eretrians"},
            {"id": "persian-sardis", "side": "persia", "kind": "army", "label": "Persian relief force"},
            {"id": "persian-caria", "side": "persia", "kind": "army", "label": "Persian army in Caria"},
            {"id": "persian-fleet", "side": "persia", "kind": "fleet", "label": "Persian fleet at Lade"},
            {"id": "ionian-fleet", "side": "greeks", "kind": "fleet", "label": "Ionian fleet"},
            {"id": "mardonius-army", "side": "persia", "kind": "army", "label": "Mardonius's army"},
            {"id": "mardonius-fleet", "side": "persia", "kind": "fleet", "label": "Mardonius's fleet"},
            {"id": "datis-fleet", "side": "persia", "kind": "fleet", "label": "Datis and Artaphernes"},
            {"id": "athenians-490", "side": "greeks", "kind": "army", "label": "Athenian hoplites"},
            {"id": "xerxes-army", "side": "persia", "kind": "army", "label": "Xerxes's army"},
            {"id": "xerxes-fleet", "side": "persia", "kind": "fleet", "label": "Persian fleet"},
            {"id": "leonidas-army", "side": "greeks", "kind": "army", "label": "Leonidas and the allies"},
            {"id": "allied-fleet", "side": "greeks", "kind": "fleet", "label": "Allied fleet"},
            {"id": "mardonius-479", "side": "persia", "kind": "army", "label": "Mardonius's army, 479"},
            {"id": "allied-army", "side": "greeks", "kind": "army", "label": "Allied army under Pausanias"},
            {"id": "greek-fleet", "side": "greeks", "kind": "fleet", "label": "Allied fleet under Leotychides"},
            {"id": "persian-fleet-479", "side": "persia", "kind": "fleet", "label": "Persian fleet beached at Mycale"},
            {"id": "fleet-pausanias", "side": "greeks", "kind": "fleet", "label": "Pausanias's fleet, 478"},
            {"id": "sestos-fleet", "side": "greeks", "kind": "fleet", "label": "Athenian fleet at Sestos"},
            {"id": "cimon-eurymedon-fleet", "side": "greeks", "kind": "fleet", "label": "Cimon's fleet at the Eurymedon"},
            {"id": "cimon-fleet", "side": "greeks", "kind": "fleet", "label": "Cimon's fleet"},
            {"id": "persian-fleet-eury", "side": "persia", "kind": "fleet", "label": "Persian fleet at the Eurymedon"},
            {"id": "egypt-fleet", "side": "greeks", "kind": "fleet", "label": "Athenian force for Egypt"},
            {"id": "cyprus-fleet", "side": "greeks", "kind": "fleet", "label": "Cimon's fleet at Kition"},
        ],
        features=features,
    )
