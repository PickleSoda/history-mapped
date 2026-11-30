"""Wars of Alexander the Great, 336-323 BC - map story builder (schema 3, campaign).

Whole-campaign scale: one growing march line from Pella to Babylon, one growing
shaded region for the land Alexander held, point armies and fleets, and the two
main polities linked with `show=True` so the player draws their own
OpenHistoricalMap outlines for each step's year.

Anchors: battle and siege sites from each article's Wikidata P625 (Granicus,
Issus, Gaugamela, Hydaspes, Persian Gate, Tyre, Gaza, Halicarnassus); cities
from the ancient-name article's P625 via `research` (Gordion, Memphis, Susa,
Persepolis, Babylon, Opis, Ecbatana, Hecatompylos, Balkh, Samarkand, Taxila,
Siwa, Alexandria, Pasargadae); towns without a P625 from `places` (OSM:
Thebes, Shipka Pass, Miletus, Bodrum, Tarsus, Pelusium, Kandahar, Herat,
Khujand, Multan, Kabul). Facts from the Wikipedia articles "Wars of Alexander
the Great", "Alexander the Great", "Indian campaign of Alexander the Great",
"Nearchus" and the battle and siege articles, read through `research`. Routes
and regions are reconstructions (`conjectural`). Four Wikidata points are not
used for a site: the Uxian Defile (it is Susa's), Cyropolis (it is Balkh's),
Aornos (it lies on the Punjab plain) and the Sogdian Rock (it sits by Khujand
while the article says near Samarkand).
"""

from pipeline.map_stories.geo import hull_region, merge_rings, offset
from pipeline.map_stories.layout import Story, ent, route, when

# ── places (lon, lat) ────────────────────────────────────────────────────────
# Layer of the story chronicle that tells this same campaign (13 of 16 steps keyed;
# the survey chronicle it used to hang on matched 9).
CHRONICLE = "alexander-to-the-ends-of-the-earth"
CHRONICLE_ENTRIES = {
    "balkans-thebes": 1, "granicus": 2, "issus": 4, "tyre-gaza": 5, "egypt": 6, "gaugamela": 7,
    "persepolis": 8, "darius-death": 9, "sogdiana": 10, "cophen-aornos": 12, "hydaspes-hyphasis": 13,
    "gedrosia-nearchus": 14, "babylon-death": 17,
}

PELLA = (22.51917, 40.76)
THEBES = (23.31756, 38.32007)
SHIPKA = (25.31958, 42.75311)
DANUBE = (25.6, 43.7)                  # conjectural: where the Danube was reached
PELIUM = (20.8, 40.7)                  # conjectural: Illyrian fortress, site uncertain
SESTOS = (26.21, 40.21)                # conjectural crossing point
ABYDOS = (26.40, 40.15)                # conjectural crossing point
GRANICUS = (27.24222, 40.22806)
SARDIS = (28.04028, 38.48833)
EPHESUS = (27.34, 37.94)               # vertex
MILETUS = (27.27982, 37.53183)
HALICARNASSUS = (27.42417, 37.03778)
XANTHOS = (29.32, 36.36)               # vertex
PHASELIS = (30.55, 36.52)              # vertex
ASPENDOS = (31.17, 36.94)              # vertex
TERMESSOS = (30.47, 37.07)             # vertex
CELAENAE = (30.3, 38.1)                # vertex
GORDIUM = (31.97848, 39.65048)
ANCYRA = (32.86, 39.93)                # vertex
CILICIAN_GATES = (34.77, 37.28)        # vertex
TARSUS = (34.89515, 36.91648)
ISSUS = (36.21111, 36.83789)
MARATHUS = (35.9, 34.85)               # vertex
BYBLOS = (35.65, 34.12)                # vertex
SIDON = (35.37532, 33.56423)
TYRE = (35.19611, 33.27083)
GAZA = (34.45, 31.51667)
PELUSIUM = (32.54029, 31.0428)
MEMPHIS = (31.25092, 29.84467)
ALEXANDRIA = (29.8925, 31.1975)
PARAETONIUM = (27.23, 31.35)           # vertex
SIWA = (25.51944, 29.20528)
THAPSACUS = (38.2, 35.85)              # conjectural Euphrates crossing
GAUGAMELA = (43.25, 36.36)
ARBELA = (44.0, 36.19)                 # vertex
BABYLON = (44.42111, 32.5425)
SUSA = (48.25611, 32.18944)
PERSIAN_GATE = (51.59861, 30.70833)
PERSEPOLIS = (52.89, 29.935)
PASARGADAE = (53.17866, 30.20165)
ECBATANA = (48.51625, 34.8065)
HECATOMPYLOS = (54.10367, 35.95305)
HERAT = (62.21633, 34.34914)
PHRADA = (62.1, 32.4)                  # conjectural: Drangiana, site uncertain
KANDAHAR = (65.71576, 31.62057)
KABUL = (69.18506, 34.52695)
KHAWAK = (69.5, 35.8)                  # conjectural Hindu Kush crossing
BACTRA = (66.89889, 36.75806)
OXUS = (66.0, 37.3)                    # conjectural crossing
SAMARKAND = (66.97583, 39.65472)
CYROPOLIS = (68.64, 39.91)             # conjectural (Wikidata point is Balkh's)
KHUJAND = (69.61912, 40.28422)
SOGDIAN_ROCK = (67.3, 39.45)           # conjectural: near Samarkand (Wikidata point by Khujand not used)
KUNAR = (71.0, 34.9)                   # conjectural, Cophen campaign
SWAT = (72.4, 34.8)                    # conjectural, Massaga and Ora
AORNOS = (72.8, 34.6)                  # conjectural: Pir-Sar (Wikidata point is on the plain)
HUND = (72.3, 34.07)                   # vertex, Indus bridge
TAXILA = (72.7875, 33.74583)
HYDASPES = (73.63889, 32.82778)
HYPHASIS = (75.2, 31.5)                # conjectural: on the Beas
MALLI = (72.3, 30.7)                   # Mallian campaign P625
MULTAN = (71.47197, 30.19784)
PATTALA = (68.9, 25.9)                 # conjectural: Pattala, Bahmanabad in Sindh (article)
LAS_BELA = (66.3, 26.2)                # vertex
BAMPUR = (60.46, 27.19)                # vertex
KERMAN = (57.07, 30.28)                # vertex (Carmania)
OPIS = (44.6991, 33.1815)

# ── march lines: waypoints in marching order, each segment starting where the last ended ──
S_BALKAN = [PELLA, (23.6, 41.2), (24.9, 41.9), SHIPKA, DANUBE, (23.3, 42.0), (22.0, 41.4), PELIUM, (21.9, 40.2),
            (22.4, 39.4), THEBES]
S_HELLESPONT = [THEBES, (22.7, 39.6), PELLA, (24.4, 40.95), (25.87, 40.85), (26.6, 40.55), SESTOS, ABYDOS, GRANICUS]
S_COAST = [GRANICUS, (27.6, 39.4), SARDIS, EPHESUS, MILETUS, HALICARNASSUS, XANTHOS, PHASELIS, ASPENDOS]
S_GORDIUM = [ASPENDOS, TERMESSOS, CELAENAE, GORDIUM, ANCYRA, (34.0, 38.7), CILICIAN_GATES, TARSUS, (35.55, 36.83), ISSUS]
S_LEVANT = [ISSUS, MARATHUS, BYBLOS, SIDON, TYRE, (34.9, 32.6), GAZA]
S_EGYPT = [GAZA, PELUSIUM, MEMPHIS, ALEXANDRIA, (28.5, 31.1), PARAETONIUM, SIWA, (28.0, 29.6), (30.0, 29.7), MEMPHIS]
S_MESO = [MEMPHIS, PELUSIUM, GAZA, (35.0, 32.6), TYRE, (36.0, 34.5), (36.8, 35.3), THAPSACUS, (40.0, 36.5), (42.0, 36.7), GAUGAMELA]
S_PERSIA = [GAUGAMELA, ARBELA, (44.3, 34.5), BABYLON, (46.5, 32.7), SUSA, (49.7, 31.6), PERSIAN_GATE, PERSEPOLIS]
S_PURSUIT = [PERSEPOLIS, PASARGADAE, (51.4, 32.0), (50.2, 33.6), ECBATANA, (50.0, 35.3), (52.2, 35.7), HECATOMPYLOS]
S_EAST = [HECATOMPYLOS, (56.5, 36.7), (59.0, 36.3), HERAT, PHRADA, (63.8, 31.7), KANDAHAR, (67.0, 32.7), (68.6, 33.8), KABUL,
          (69.2, 35.1), KHAWAK, (68.2, 36.5), BACTRA]
S_SOGDIA = [BACTRA, OXUS, (66.5, 38.5), SAMARKAND, (68.2, 39.7), CYROPOLIS, KHUJAND, (68.4, 39.55), SOGDIAN_ROCK]
S_COPHEN = [SOGDIAN_ROCK, (68.2, 38.2), (68.6, 36.8), KHAWAK, (69.3, 35.0), KUNAR, SWAT, AORNOS, HUND, TAXILA]
S_HYDASPES = [TAXILA, HYDASPES, (74.4, 32.1), HYPHASIS]
S_INDUS = [HYPHASIS, (74.2, 32.2), HYDASPES, (73.0, 31.6), MALLI, MULTAN, (70.5, 28.95), (69.6, 27.4), PATTALA]
S_GEDROSIA = [PATTALA, (67.5, 25.8), LAS_BELA, (64.4, 26.2), (62.4, 26.2), BAMPUR, (58.5, 28.2), KERMAN]
S_RETURN = [KERMAN, PASARGADAE, (50.5, 31.4), SUSA, (46.5, 33.0), OPIS, (46.4, 34.2), ECBATANA, (46.0, 33.8), (44.8, 32.9), BABYLON]

CRATERUS = [(68.9, 26.8), (67.0, 30.2), KANDAHAR, (62.2, 31.5), (60.0, 30.2), KERMAN]   # conjectural
NEARCHUS = [(68.0, 24.2), (66.6, 24.5), (64.0, 24.9), (62.2, 24.9), (60.0, 25.0), (58.0, 25.45), (57.1, 25.6),
            (56.85, 26.3), (56.6, 26.6), (55.6, 26.45), (54.5, 26.4), (52.0, 27.2), (50.4, 28.4), (49.4, 29.3), (48.8, 29.8)]         # conjectural
FLEET_TYRE = [(34.05, 35.1), (34.5, 34.2), (34.9, 33.3)]   # conjectural: the Cypriot ships, the largest contingent


def _line(*segments: list) -> list:
    """Join waypoint segments (each starting where the last ended) into one route line."""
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


def _p(base, east=0.0, north=0.0):  # noqa: ANN001
    return offset(base, east=east, north=north)


# ── the growing region: hulls around the places the sources name, merged step by step ──
H_MACEDON = _hull(PELLA, THEBES, SHIPKA, (24.5, 41.4), km=35)
H_TROAD = _hull(ABYDOS, GRANICUS, (27.0, 39.6), km=30)
H_AEGEAN = merge_rings(_hull(GRANICUS, SARDIS, km=30), _hull(SARDIS, EPHESUS, MILETUS, HALICARNASSUS, km=25),
                       _hull(HALICARNASSUS, XANTHOS, PHASELIS, ASPENDOS, SARDIS, km=22))
H_ANATOLIA = _hull(ASPENDOS, SARDIS, GORDIUM, ANCYRA, CILICIAN_GATES, TARSUS, ISSUS, km=22)
H_LEVANT = _hull((36.3, 36.5), (36.2, 35.0), (35.9, 33.8), (35.7, 33.2), (34.9, 31.6), km=18)
H_EGYPT = _hull((32.4, 30.9), MEMPHIS, (29.9, 30.9), (27.3, 30.9), SIWA, km=20)
H_MESO = _hull((36.4, 36.0), THAPSACUS, GAUGAMELA, ARBELA, BABYLON, (40.0, 34.0), (37.0, 34.0), km=30)
H_PERSIA = _hull(BABYLON, SUSA, PERSEPOLIS, (51.0, 32.2), km=30)
H_MEDIA = _hull(PERSEPOLIS, ECBATANA, HECATOMPYLOS, km=30)
H_ARIA = _hull(HECATOMPYLOS, HERAT, KANDAHAR, KABUL, BACTRA, km=35)
H_SOGDIA = _hull(BACTRA, SAMARKAND, KHUJAND, km=35)
H_GANDHARA = _hull(KABUL, KUNAR, SWAT, TAXILA, HUND, km=30)
H_PUNJAB = _hull(TAXILA, HYDASPES, HYPHASIS, km=30)
H_INDUS = _hull(HYDASPES, MALLI, MULTAN, PATTALA, km=30)
H_MAKRAN = _hull(PATTALA, LAS_BELA, BAMPUR, KERMAN, km=30)

R1 = H_MACEDON
R2 = merge_rings(R1, H_TROAD)
R3 = merge_rings(R2, H_AEGEAN)
R4 = merge_rings(R3, H_ANATOLIA)
R5 = merge_rings(R4, H_LEVANT)
R6 = merge_rings(R5, H_EGYPT)
R7 = merge_rings(R6, H_MESO)
R8 = merge_rings(R7, H_PERSIA)
R9 = merge_rings(R8, H_MEDIA)
R10 = merge_rings(R9, H_ARIA)
R11 = merge_rings(R10, H_SOGDIA)
R12 = merge_rings(R11, H_GANDHARA)
R13 = merge_rings(R12, H_PUNJAB)
R14 = merge_rings(R13, H_INDUS)
R15 = merge_rings(R14, H_MAKRAN)
GEDROSIA_DESERT = _hull(LAS_BELA, (62.4, 26.2), BAMPUR, km=40)

MACEDONIAN_EMPIRE = ("Macedonian Empire", "Q13405524")
MACEDON = ("Macedon", "Q83958")
ACHAEMENID = ("Achaemenid Empire", "Q389688")


def polities(macedon_role: str | None = None, persia_role: str | None = None, persia: bool = True) -> list[dict]:
    """The two polities; `persia=False` after the Achaemenid Empire's fall (330) and Bessus's end."""
    out = [ent(*MACEDONIAN_EMPIRE, role=macedon_role, show=True)]
    if persia:
        out.append(ent(*ACHAEMENID, role=persia_role, show=True))
    return out


def build() -> dict:
    st = Story()

    def conj() -> None:
        """Mark the arrow just drawn as reconstructed."""
        st.s["moves"][-1]["conjectural"] = True

    def march(uid: str, seg: list, at, mlabel: str | None = None, **kw) -> None:  # noqa: ANN001
        st.put(uid, move="march", via=seg[1:-1], at=at, mlabel=mlabel, **kw)
        conj()

    # 1 ── 336-335
    st.step("balkans-thebes", "Accession, the Balkans and Thebes", "336–335 BC", """
        Philip II was murdered in 336 BC and his son Alexander was proclaimed king and succeeded him as head of
        the League of Corinth. Thebes, Athens, Thessaly and the Thracian tribes stirred, and Alexander overawed
        the Greeks quickly. In spring 335 he marched into Thrace, beat the Thracians on the heights of Mount
        Haemus, crushed the Triballi and reached the Danube, where the Getae gave way. Hearing that the Illyrian
        chiefs Cleitus and Glaukias had risen, he beat each in turn. Thebes meanwhile revolted again, and
        Alexander came south, razed the city amid great bloodshed and divided its land among the other Boeotian
        towns. Athens submitted and Greece lay quiet behind him.""",
        date=when(-336, end=(-335,)), camera={"center": [23.8, 40.6], "zoom": 5.6},
        entities=[ent(*MACEDONIAN_EMPIRE, show=True), ent(*MACEDON, role="Philip II's kingdom, inherited by Alexander", show=True),
                  ent(*ACHAEMENID, role="the empire Alexander meant to invade", show=True),
                  ent("Alexander the Great", "Q8409", role="king of Macedon from 336"),
                  ent("Pella", "Q213679", role="Macedonian capital"), ent("League of Corinth", "Q332337", role="Greek league he now led"),
                  ent("Alexander's Balkan campaign", "Q260684", role="Thrace, the Danube and Illyria, 335"),
                  ent("Siege of Pelium", "Q6200334", role="Illyrian revolt, 335")])
    for fid in ("pella", "thebes"):
        st.state(fid, active=True)
    st.state("thebes", state="destroyed")
    st.state("pelium", active=True)
    st.state("empire", active=True, area=R1)
    st.state("alexander-march", active=True, line=_line(S_BALKAN))
    st.put("alexander", at=_p(PELLA, east=6_000, north=-6_000))
    march("alexander", S_BALKAN, _p(THEBES, east=10_000, north=10_000), "335: Thrace, Danube, Illyria, then Thebes")
    st.note(_p(THEBES, east=-30_000, north=25_000), "Thebes razed, its land divided", "capture")

    # 2 ── spring 334
    st.step("granicus", "Across the Hellespont: the Granicus", "Spring 334 BC", """
        In 334 BC Alexander took his army across the Hellespont, a crossing that needed more than a hundred
        triremes, and threw a spear into Asian soil to claim the continent. The Persian satraps of western Asia Minor gathered at Zelea and
        offered battle on the east bank of the Granicus, against the advice of the Greek mercenary Memnon of
        Rhodes, who wanted the land burned in front of the invader. Alexander attacked at once, led his
        cavalry across, was stunned by an axe-blow and saved by Cleitus the Black, then broke the Persian centre.
        The Greek mercenaries held in reserve were encircled and slaughtered. He sent about 2,000 survivors to
        labour in Macedon and 300 suits of armour to Athens.""",
        date=when(-334, 3, end=(-334, 5)), camera={"center": [27.4, 40.4], "zoom": 6.6},
        entities=polities("invasion begins, spring 334", "satraps of Asia Minor defend")
        + [ent("Battle of the Granicus", "Q192938", role="Macedonian victory, May 334"),
           ent("Memnon of Rhodes", "Q319378", role="Greek mercenary in Persian service"),
           ent("Parmenion", "Q296233", role="second-in-command")])
    st.state("granicus", active=True, state="contested")
    st.state("empire", area=R2)
    st.state("alexander-march", line=_line(S_BALKAN, S_HELLESPONT))
    st.put("alexander-fleet", at=_p(ABYDOS, east=-8_000, north=-6_000))
    st.put("satraps", at=_p(GRANICUS, east=9_000, north=3_000))
    march("alexander", S_HELLESPONT, _p(GRANICUS, east=-8_000, north=-3_000), "across the Hellespont")
    st.note(_p(GRANICUS, east=-40_000, north=30_000), "Greek mercenaries cut down; 2,000 spared", "death")

    # 3 ── summer-winter 334
    st.step("ionia-caria", "The coast of Asia Minor", "Summer–winter 334 BC", """
        Alexander accepted the surrender of Sardis and its satrap, then followed the Ionian coast, freeing the
        Greek cities from tribute if they joined the League of Corinth. Miletus, held for Persia with a fleet
        nearby, needed a careful siege. At Halicarnassus in Caria, Memnon and the satrap Orontobates had dug in;
        Alexander broke the walls after hard fighting, Memnon fired the city and withdrew, and the old queen Ada
        was given Caria and adopted Alexander as her son. He then took the coastal cities of Lycia and
        Pamphylia, denying the Persian fleet its harbours, and turned inland when the coast ran out of ports.""",
        date=when(-334, 6, end=(-334, 12)), camera={"center": [28.8, 38.0], "zoom": 6.3},
        entities=polities("freeing the Greek cities", "fleet and Memnon on the coast")
        + [ent("Siege of Halicarnassus", "Q28933", role="Caria taken, 334"), ent("Sardis", "Q232615", role="satrap surrendered"),
           ent("Memnon of Rhodes", "Q319378", role="burned Halicarnassus and withdrew")])
    for fid in ("sardis", "halicarnassus"):
        st.state(fid, active=True)
    st.state("sardis", state="captured", held_by="macedon", label="Sardis (surrendered, 334)")
    st.state("halicarnassus", state="captured", held_by="macedon", label="Halicarnassus (taken, 334)")
    st.state("granicus", state=None)
    st.state("empire", area=R3)
    st.state("alexander-march", line=_line(S_BALKAN, S_HELLESPONT, S_COAST))
    st.hide("satraps")
    st.hide("alexander-fleet")
    march("alexander", S_COAST, _p(ASPENDOS, east=-10_000, north=8_000), "Ionia, Caria, Lycia, Pamphylia")
    st.note(_p(HALICARNASSUS, east=-45_000, north=-25_000), "Ada adopts Alexander and rules Caria", "event")

    # 4 ── 333
    st.step("issus", "Gordium, the Taurus and Issus", "333 BC", """
        Leaving Pamphylia, Alexander went inland to Gordium, the old Phrygian capital, where he cut the knot that
        legend said only the future master of Asia could undo. He marched through Cappadocia and passed the
        narrow Taurus defile, left almost unguarded, then fell ill after plunging into an ice-cold stream that
        flowed from the mountain. Memnon had died, and Darius III took personal command and marched behind
        Alexander's advance to cut his line of supply. Alexander countermarched and in November 333 beat him
        near the mouth of the Pinarus. Darius abandoned his chariot and fled, leaving his mother, wife and children and a vast
        treasure behind.""",
        date=when(-333, 1, end=(-333, 11, 5)), camera={"center": [33.4, 38.0], "zoom": 5.8},
        entities=polities("pushing through Cilicia", "Darius takes the field")
        + [ent("Battle of Issus", "Q201526", role="Macedonian victory, 5 November 333"),
           ent("Darius III", "Q102865", role="fled, leaving his family"), ent("Gordion", "Q542854", role="the Gordian Knot")])
    for fid in ("gordium", "issus"):
        st.state(fid, active=True)
    st.state("issus", state="contested")
    st.state("empire", area=R4)
    st.state("alexander-march", line=_line(S_BALKAN, S_HELLESPONT, S_COAST, S_GORDIUM))
    st.put("darius", at=_p(ISSUS, east=40_000, north=45_000))
    st.put("darius", start=_p(ISSUS, east=40_000, north=45_000), move="advance", via=[(37.2, 37.5)], at=_p(ISSUS, east=12_000, north=6_000))
    conj()
    march("alexander", S_GORDIUM, _p(ISSUS, east=-4_000, north=-5_000), "Gordium, the Taurus, Cilicia", state="engaged")
    st.note(_p(GORDIUM, east=-20_000, north=40_000), "The Gordian Knot cut", "event")

    # 5 ── 332
    st.step("tyre-gaza", "Tyre and Gaza", "January–October 332 BC", """
        Darius offered a ransom for his family and a share of his lands; Alexander answered that as king of
        Asia he alone decided territorial divisions. He took the Phoenician coast, but Tyre, on its island,
        closed its gates. Alexander built a causeway about a kilometre long, lost his towers to a fireship, and
        then gathered a fleet, 80 Phoenician ships that changed sides, 120 from Cyprus and 23 from Ionia. In
        July the wall was breached, and his troops stormed the city while his ships bombarded it from all
        sides. Thousands were sold into slavery. In October Gaza, a hilltop fortress held by the
        eunuch Batis, fell after three failed assaults and a shoulder wound to Alexander, and its people were
        killed or enslaved.""",
        date=when(-332, 1, end=(-332, 10)), camera={"center": [35.2, 33.0], "zoom": 5.8},
        entities=polities("coast of Phoenicia taken", "Persian fleet loses its ports")
        + [ent("Siege of Tyre (332 BCE)", "Q815233", role="taken after seven months"),
           ent("Siege of Gaza", "Q815143", role="October 332, Batis killed")])
    st.state("issus", state=None)
    for fid in ("tyre", "gaza"):
        st.state(fid, active=True)
    st.state("tyre", state="captured", held_by="macedon", label="Tyre (stormed, July 332)")
    st.state("gaza", state="captured", held_by="macedon", label="Gaza (stormed, October 332)")
    st.state("empire", area=R5)
    st.state("alexander-march", line=_line(S_BALKAN, S_HELLESPONT, S_COAST, S_GORDIUM, S_LEVANT))
    st.hide("darius")
    st.put("alexander", state="ready")
    march("alexander", S_LEVANT, _p(GAZA, east=8_000, north=8_000), "down the Phoenician coast")
    st.put("alexander-fleet", start=FLEET_TYRE[0], move="sail", via=FLEET_TYRE[1:-1],
           at=_p(TYRE, east=-9_000, north=0), mlabel="ships from Cyprus, Phoenicia and Ionia join him")
    conj()
    st.note(_p(TYRE, east=40_000, north=-30_000), "Causeway built; Tyre stormed through a breach", "capture")

    # 6 ── winter 332-331
    st.step("egypt", "Egypt, Alexandria and Siwa", "Winter 332–331 BC", """
        Egypt received Alexander as a liberator. At Memphis he sacrificed to the gods; he left Macedonians in
        most high offices and set Cleomenes of Naucratis over the taxes. On the coast he planned a new city,
        Alexandria, destined to be the capital of the Ptolemies. He made the journey into the Libyan desert to
        the oracle of Amun at the Siwa Oasis, where he was hailed as the god's son, a claim he used often
        afterwards; after the trip to Siwa he was crowned in the temple of Ptah at Memphis. In early 331 BC he
        left Egypt, with the Persian navy denied the whole eastern Mediterranean coast.""",
        date=when(-332, 11, end=(-331, 3)), camera={"center": [30.0, 30.6], "zoom": 5.8},
        entities=polities("welcomed as pharaoh", "Egypt lost")
        + [ent("Alexandria", "Q87", role="founded 331"), ent("Memphis", "Q5715", role="crowned at the temple of Ptah"),
           ent("Siwa Oasis", "Q2008735", role="oracle of Amun")])
    for fid in ("memphis", "alexandria", "siwa"):
        st.state(fid, active=True)
    st.state("alexandria", state="founded")
    st.state("tyre", active=False)
    st.state("empire", area=R6)
    st.state("alexander-march", line=_line(S_BALKAN, S_HELLESPONT, S_COAST, S_GORDIUM, S_LEVANT, S_EGYPT))
    st.hide("alexander-fleet")
    march("alexander", S_EGYPT, _p(MEMPHIS, east=-8_000, north=8_000), "Memphis, Alexandria, Siwa")
    st.note(_p(SIWA, east=0, north=-60_000), "Pronounced the son of Amun", "event")

    # 7 ── spring-1 October 331
    st.step("gaugamela", "To the Tigris: Gaugamela", "Spring – 1 October 331 BC", """
        Leaving Egypt, Alexander went back up the coast and east across Syria, and crossed the Euphrates and
        the Tigris without opposition. Darius had built up a massive army drawn from the far reaches of his
        empire, including the finest cavalry of the eastern satrapies and war elephants, and waited on ground
        cleared for his chariots in what is now Iraqi Kurdistan. On 1 October 331 the Macedonians advanced against his centre, the
        chariots were intercepted and rendered useless, and a wedge led by Alexander struck the weakened
        Persian line. Darius fled with a small core. The Persian baggage and 4,000 talents fell into Macedonian
        hands.""",
        date=when(-331, 4, end=(-331, 10, 1)), camera={"center": [40.0, 35.2], "zoom": 5.8},
        entities=polities("crossing Syria and the Tigris", "Darius gathers the empire's army")
        + [ent("Battle of Gaugamela", "Q179670", role="decisive victory, 1 October 331"),
           ent("Darius III", "Q102865", role="fled the field"), ent("Parmenion", "Q296233", role="held the Macedonian left")])
    for fid in ("gaugamela",):
        st.state(fid, active=True, state="contested")
    st.state("empire", area=R7)
    st.state("alexander-march", line=_line(S_BALKAN, S_HELLESPONT, S_COAST, S_GORDIUM, S_LEVANT, S_EGYPT, S_MESO))
    st.put("darius", at=_p(GAUGAMELA, east=12_000, north=10_000), state="routed")
    march("alexander", S_MESO, _p(GAUGAMELA, east=-8_000, north=-4_000), "through Syria, over the Euphrates and Tigris", state="engaged")

    # 8 ── October 331 - January 330
    st.step("persepolis", "Babylon, Susa and the Persian Gate", "October 331 – winter 330 BC", """
        After Gaugamela Alexander followed the king to Arbela, then entered Babylon and took
        Susa, where he found some 50,000 talents of treasure. At Susa he divided the army: Parmenion took half
        along the Royal Road, while Alexander took the direct route into Persis. After beating the Uxians he
        walked without scouts into an ambush at the Persian Gate, where the satrap Ariobarzanes rained boulders
        on the column from the northern slopes. The pass held for about a month before Alexander encircled the
        defenders and broke through, then hurried on to Persepolis before the garrison could loot the treasury.""",
        date=when(-331, 10, end=(-330, 1)), camera={"center": [48.5, 31.8], "zoom": 5.9},
        entities=polities("Babylon, Susa and Persis taken", "heartland lost")
        + [ent("Battle of the Persian Gates", "Q112016", role="Ariobarzanes' stand, winter 330"),
           ent("Babylon", "Q5684", role="entered by Alexander, 331"), ent("Susa", "Q180773", role="treasure of about 50,000 talents"),
           ent("Persepolis", "Q129072", role="ceremonial capital"), ent("Battle of the Uxian Defile", "Q15197556", role="Uxians beaten, 331"),
           ent("Ariobarzanes of Persis", "Q1401199", role="held the pass for a month"),
           ent("Parmenion", "Q296233", role="took half the army by the Royal Road")])
    st.state("gaugamela", state=None)
    for fid in ("babylon", "susa", "persepolis", "persian-gate"):
        st.state(fid, active=True)
    st.state("babylon", state="captured", held_by="macedon", label="Babylon (entered, 331)")
    st.state("susa", state="captured", held_by="macedon", label="Susa (treasury taken)")
    st.state("persepolis", state="captured", held_by="macedon", label="Persepolis (taken, 330)")
    st.state("persian-gate", state="contested")
    st.state("empire", area=R8)
    st.state("alexander-march", line=_line(S_BALKAN, S_HELLESPONT, S_COAST, S_GORDIUM, S_LEVANT, S_EGYPT, S_MESO, S_PERSIA))
    st.hide("darius")
    st.put("parmenion", at=_p(SUSA, east=8_000, north=-6_000))
    st.put("parmenion", start=_p(SUSA, east=8_000, north=-6_000), move="march", via=[(50.4, 31.3)], at=_p(PERSEPOLIS, east=-14_000, north=-6_000), mlabel="by the Royal Road")
    conj()
    st.put("ariobarzanes", at=_p(PERSIAN_GATE, east=-4_000, north=5_000))
    march("alexander", S_PERSIA, _p(PERSEPOLIS, east=6_000, north=10_000), "Arbela, Babylon, Susa, the Persian Gate")
    st.note(_p(PERSIAN_GATE, east=-35_000, north=-30_000), "A month's stand ends when the pass is turned", "clash")

    # 9 ── 330
    st.step("darius-death", "Persepolis burns; Darius is killed", "330 BC", """
        Alexander stayed about five months in Persepolis and let his troops plunder it; a fire then broke out in
        the palace of Xerxes and spread through the city, whether by drunken accident or as revenge for the
        burning of the Acropolis in 480 remains unclear. Darius had meanwhile fled to Ecbatana and on towards
        Bactria. Alexander followed through Media and into Parthia, where he stopped at Hecatompylos in the
        summer. Bessus, Darius's Bactrian satrap, had seized the king, and as Alexander approached Bessus and
        his men fatally wounded him. Darius died before Alexander reached him, and was buried with a royal funeral beside his
        predecessors. The Achaemenid Empire is usually held to have fallen with him.""",
        date=when(-330, 2, end=(-330,)), camera={"center": [51.5, 33.2], "zoom": 5.8},
        entities=polities("King of Asia", "last Great King killed, 330")
        + [ent("Darius III", "Q102865", role="killed by Bessus and his men"), ent("Bessus", "Q296434", role="seized the throne in the east"),
           ent("Ecbatana", "Q696193", role="Median capital"), ent("Hecatompylos", "Q1518300", role="in Parthia")])
    st.state("persian-gate", state=None)
    st.state("persepolis", state="burning", label="Persepolis (burned, 330)")
    st.state("ecbatana", active=True)
    st.state("hecatompylos", active=True)
    st.state("empire", area=R9)
    st.state("alexander-march", line=_line(S_BALKAN, S_HELLESPONT, S_COAST, S_GORDIUM, S_LEVANT, S_EGYPT, S_MESO, S_PERSIA, S_PURSUIT))
    st.hide("parmenion")
    st.hide("ariobarzanes")
    st.put("darius", at=_p(ECBATANA, east=10_000, north=-8_000), state="ready")
    st.put("darius", start=_p(ECBATANA, east=10_000, north=-8_000), move="retreat", via=[(51.2, 35.6)], at=_p(HECATOMPYLOS, east=44_000, north=-4_000), state="destroyed")
    conj()
    march("alexander", S_PURSUIT, _p(HECATOMPYLOS, east=-6_000, north=-6_000), "in pursuit of Darius")
    st.note(_p(HECATOMPYLOS, east=60_000, north=34_000), "Darius killed by Bessus and his men; site not known", "death")

    # 10 ── 330-329
    st.step("east-bactria", "The east: Aria, Arachosia and Bactria", "Mid-330 – 329 BC", """
        Alexander now saw himself as Darius's heir and Bessus as a usurper. Most of the satraps submitted and kept
        their posts. His soldiers thought the war over, and he had to persuade them in a speech that conquest
        was still unsecured. The pursuit became a grand tour of the east: Aria, Drangiana and Arachosia, where he
        founded a city at modern Kandahar, then over the Hindu Kush into Bactria and across the Oxus. He founded
        a series of cities called Alexandria. In 329 Bessus was betrayed by the Sogdian Spitamenes and handed to
        Ptolemy and later executed.""",
        date=when(-330, 7, end=(-329,)), camera={"center": [63.0, 34.6], "zoom": 5.0},
        entities=polities("Persian dress and court adopted", "no king; Bessus claims the throne")
        + [ent("Bessus", "Q296434", role="executed 329"), ent("Spitamenes", "Q529850", role="betrayed Bessus"),
           ent("Balkh", "Q182159", role="Bactra"), ent("Ptolemy I Soter", "Q168261", role="received Bessus")])
    for fid in ("herat", "kandahar", "kabul", "bactra"):
        st.state(fid, active=True)
    st.state("ecbatana", active=False)
    st.state("hecatompylos", active=False)
    st.state("empire", area=R10)
    st.state("alexander-march", line=_line(S_BALKAN, S_HELLESPONT, S_COAST, S_GORDIUM, S_LEVANT, S_EGYPT, S_MESO, S_PERSIA, S_PURSUIT, S_EAST))
    st.hide("darius")
    st.put("bessus", at=_p(BACTRA, east=-14_000, north=-10_000))
    march("alexander", S_EAST, _p(BACTRA, east=8_000, north=-8_000), "Aria, Arachosia, the Hindu Kush")
    st.note(_p(KANDAHAR, east=10_000, north=-30_000), "Alexandria in Arachosia founded", "event")

    # 11 ── 329-327
    st.step("sogdiana", "Sogdiana and the Rock", "329–327 BC", """
        Beyond the Oxus Alexander met a guerrilla war. In 329 he took Cyropolis and beat the Sakas on the
        Jaxartes, founding Alexandria Eschate, the Furthest, near modern Khujand. Spitamenes raised Sogdiana in
        revolt; Alexander beat him at Gabai in 328 and his own men killed him. In 327 the Sogdian Rock, a
        fortress thought impregnable, fell when about 300 volunteer climbers scaled its cliffs at night and
        showed linen signals. Among the families sheltering there was Roxana, daughter of the chief Oxyartes,
        whom Alexander married.""",
        date=when(-329, end=(-327,)), camera={"center": [67.5, 38.8], "zoom": 6.0},
        entities=polities("conquering Sogdiana", "Bactria and Sogdiana resist")
        + [ent("Siege of Cyropolis", "Q7509958", role="329"), ent("Siege of the Sogdian Rock", "Q1887690", role="327"),
           ent("Spitamenes", "Q529850", role="killed by his own men, 328"), ent("Samarkand", "Q5753", role="Maracanda")])
    st.state("herat", active=False)
    st.state("kandahar", active=False)
    for fid in ("samarkand", "khujand", "cyropolis", "sogdian-rock"):
        st.state(fid, active=True)
    st.state("empire", area=R11)
    st.state("alexander-march", line=_line(S_BALKAN, S_HELLESPONT, S_COAST, S_GORDIUM, S_LEVANT, S_EGYPT, S_MESO, S_PERSIA, S_PURSUIT, S_EAST, S_SOGDIA))
    st.hide("bessus")
    st.put("spitamenes", at=_p(SAMARKAND, east=-14_000, north=-6_000))
    march("alexander", S_SOGDIA, _p(SOGDIAN_ROCK, east=-10_000, north=-6_000), "Oxus, Samarkand, Jaxartes, the Rock")
    st.note(_p(SOGDIAN_ROCK, east=-30_000, north=26_000), "300 climbers take the Rock by night", "event")

    # 12 ── winter 327/326 - April 326
    st.step("cophen-aornos", "The Cophen valley and Aornos", "Winter 327–326 BC", """
        Alexander invited the chiefs of Gandhara to submit. Omphis of Taxila did, but hill clans, the Aspasioi,
        the Guraeans and the Assakenoi, refused. In the winter of 327–326 Alexander took the field against
        them: he was wounded in the shoulder by a dart, then in the ankle at Massaga, where Curtius says the
        whole population was killed and the buildings razed; Ora fell likewise. Many Assakenians fled to the
        hill-fort of Aornos, which Alexander took after four days of fighting in April 326, his last siege. He
        crossed the Indus on a bridge built by Hephaestion and Perdiccas and was received at Taxila.""",
        date=when(-327, 11, end=(-326, 4)), camera={"center": [71.8, 34.4], "zoom": 6.3},
        entities=polities("entering India", persia=False)
        + [ent("Aornos", "Q938635", role="last siege, April 326"), ent("Taxila", "Q156093", role="Omphis' capital"),
           ent("Indian campaign of Alexander the Great", "Q4200795", role="327–325"),
           ent("Hephaestion", "Q310739", role="bridged the Indus")])
    for fid in ("samarkand", "khujand", "cyropolis", "sogdian-rock", "bactra"):
        st.state(fid, active=False)
    for fid in ("taxila", "aornos"):
        st.state(fid, active=True)
    st.state("aornos", state="contested")
    st.state("empire", area=R12)
    st.state("alexander-march", line=_line(S_BALKAN, S_HELLESPONT, S_COAST, S_GORDIUM, S_LEVANT, S_EGYPT, S_MESO, S_PERSIA, S_PURSUIT, S_EAST, S_SOGDIA, S_COPHEN))
    st.hide("spitamenes")
    march("alexander", S_COPHEN, _p(TAXILA, east=-10_000, north=8_000), "Kunar, Swat, Aornos, the Indus")
    st.note(_p(SWAT, east=-30_000, north=40_000), "Massaga and Ora destroyed", "capture")

    # 13 ── May-October 326
    st.step("hydaspes-hyphasis", "The Hydaspes and the Hyphasis", "From May 326 BC", """
        In May 326 Alexander fought the Paurava king Porus on the Hydaspes, possibly the costliest battle
        the Macedonians fought; so impressed was he by Porus's bearing that he left him ruling as satrap, and
        founded two cities on the river, Bucephala and Nicaea. East of the Hydaspes the road led on to the
        Hyphasis, the modern Beas. There the army, worn down by years of campaigning and told of huge armies
        and elephants beyond, mutinied. Coenus spoke for the men and Alexander gave way. The Hyphasis marks the
        easternmost point of his conquests.""",
        date=when(-326, 5, end=(-326, 10)), camera={"center": [73.8, 32.4], "zoom": 6.4},
        entities=polities("easternmost advance", persia=False)
        + [ent("Battle of the Hydaspes", "Q213074", role="victory over Porus, May 326"), ent("Poros", "Q28935", role="beaten, then made satrap"),
           ent("Pauravas", "Q3110559", role="Porus's kingdom"), ent("Coenus", "Q561955", role="spoke for the army")])
    st.state("aornos", state=None)
    st.state("hydaspes", active=True, state="contested")
    st.state("hyphasis", active=True)
    st.state("empire", area=R13)
    st.state("alexander-march", line=_line(S_BALKAN, S_HELLESPONT, S_COAST, S_GORDIUM, S_LEVANT, S_EGYPT, S_MESO, S_PERSIA, S_PURSUIT, S_EAST, S_SOGDIA, S_COPHEN, S_HYDASPES))
    st.put("porus", at=_p(HYDASPES, east=8_000, north=6_000))
    march("alexander", S_HYDASPES, _p(HYPHASIS, east=-8_000, north=-6_000), "Taxila, the Hydaspes, the Hyphasis", state="ready")
    st.note(_p(HYPHASIS, east=20_000, north=30_000), "The army refuses to go further east", "event")

    # 14 ── November 326 - 325
    st.step("indus", "Down the Indus", "November 326 – 325 BC", """
        Alexander turned back and went down the rivers with a fleet built on the Hydaspes and an army marching
        beside it. His men conquered the Malli, near modern Multan; in the assault on one citadel he jumped into
        the town with two bodyguards and took an arrow in the lung, and his troops massacred the defenders when
        they thought him dead. He founded a city at the meeting of the Acesines and the Indus, appointed
        Peithon satrap of the Indus country, left Eudemus with the army beside Porus and Taxiles in the Punjab,
        and brought the fleet to Pattala, from which the sea and Nearchus's voyage lay ahead.""",
        date=when(-326, 11, end=(-325,)), camera={"center": [71.2, 29.0], "zoom": 5.6},
        entities=polities("fleet on the Indus", persia=False)
        + [ent("Mallian Campaign", "Q6744162", role="Alexander badly wounded"),
           ent("Nearchus", "Q320132", role="admiral of the fleet")])
    st.state("hydaspes", state=None)
    st.state("hyphasis", active=False)
    st.state("taxila", active=False)
    for fid in ("mallian", "pattala"):
        st.state(fid, active=True)
    st.state("mallian", state="captured", held_by="macedon", label="Mallian citadel (stormed, 326–325)")
    st.state("empire", area=R14)
    st.state("alexander-march", line=_line(S_BALKAN, S_HELLESPONT, S_COAST, S_GORDIUM, S_LEVANT, S_EGYPT, S_MESO, S_PERSIA, S_PURSUIT, S_EAST, S_SOGDIA, S_COPHEN, S_HYDASPES, S_INDUS))
    st.hide("porus")
    st.put("nearchus", at=_p(PATTALA, east=-12_000, north=-10_000))
    march("alexander", S_INDUS, _p(PATTALA, east=8_000, north=8_000), "by river to Pattala")
    st.note(_p(MALLI, east=-30_000, north=-22_000), "Alexander wounded in the lung", "clash")

    # 15 ── 325-324
    st.step("gedrosia-nearchus", "The Gedrosian desert and Nearchus", "325–324 BC", """
        Alexander sent much of the army to Carmania with Craterus. From Pattala the fleet under his admiral
        Nearchus set out to explore the shore of the Persian Gulf, while he himself led the rest back by the
        southern road through the Gedrosian desert and the Makran. Plutarch says three-quarters of the army
        was lost in the sixty-day march; the army suffered enormous losses to hunger and thirst, though it
        fought no enemy, and Alexander refused as much water as he could to share his men's hardship. The
        fleet, delayed by monsoon weather, coasted past the Fish-Eaters and through the Strait of Hormuz;
        Nearchus met Alexander in Carmania, and the ships went on up the Gulf to the mouth of the Tigris.""",
        date=when(-325, end=(-324,)), camera={"center": [58.0, 28.0], "zoom": 4.5},
        entities=polities("the march through Makran", persia=False)
        + [ent("Nearchus", "Q320132", role="took the fleet from the Indus to the Gulf"), ent("Craterus", "Q297390", role="led much of the army to Carmania"),
           ent("Gedrosia", "Q1348342", role="the desert region")])
    st.state("mallian", active=False)
    st.state("empire", area=R15)
    st.state("gedrosian-desert", active=True)
    st.state("nearchus-voyage", active=True, line=_sea(NEARCHUS))
    st.state("craterus-route", active=True, line=_line(CRATERUS))
    st.state("alexander-march", line=_line(S_BALKAN, S_HELLESPONT, S_COAST, S_GORDIUM, S_LEVANT, S_EGYPT, S_MESO, S_PERSIA, S_PURSUIT, S_EAST, S_SOGDIA, S_COPHEN, S_HYDASPES, S_INDUS, S_GEDROSIA))
    st.put("craterus", at=_p(PATTALA, east=6_000, north=18_000))
    st.put("craterus", start=_p(PATTALA, east=6_000, north=18_000), move="march", via=CRATERUS[:-1], at=_p(KERMAN, east=-8_000, north=-4_000), mlabel="to Carmania")
    conj()
    st.put("nearchus", start=_p(PATTALA, east=-12_000, north=-10_000), move="sail", via=NEARCHUS[:-1], at=_p(NEARCHUS[-1], east=-6_000, north=4_000), mlabel="Indus mouth to the Gulf")
    conj()
    march("alexander", S_GEDROSIA, _p(KERMAN, east=6_000, north=8_000), "through the Gedrosian desert")
    st.note(_p(BAMPUR, east=-20_000, north=-60_000), "About three-quarters of the army lost, by Plutarch", "death")

    # 16 ── 324 - 10 June 323
    st.step("babylon-death", "Susa, Opis and the death at Babylon", "324 – June 323 BC", """
        Alexander reached Susa in 324 BC, executing several satraps and governors who had misbehaved in his
        absence. At Opis the Macedonian veterans mutinied when he announced that the old and disabled were to
        go home with Craterus, and they were won back only after he gave Persians command posts and the army
        was reconciled at a great banquet. At Ecbatana his closest friend Hephaestion died. Back in Babylon
        he planned a campaign against Arabia. On 10 or 11 June 323 he died in the palace of Nebuchadnezzar II,
        aged 32; whether illness or poison killed him is still debated. His generals then divided the empire
        in the wars of the Diadochi.""",
        date=when(-324, end=(-323, 6, 10)), camera={"center": [48.5, 32.6], "zoom": 5.4},
        entities=polities("death of Alexander, June 323", persia=False)
        + [ent("Babylon", "Q5684", role="where he died"), ent("Opis", "Q1287526", role="mutiny of the veterans"),
           ent("Hephaestion", "Q310739", role="died at Ecbatana"), ent("Antipater", "Q204760", role="regent in Macedon, to be replaced by Craterus"),
           ent("Craterus", "Q297390", role="to lead the veterans home")])
    st.state("gedrosian-desert", active=False)
    st.state("craterus-route", active=False)
    st.state("nearchus-voyage", active=False)
    for fid in ("opis", "ecbatana"):
        st.state(fid, active=True)
    st.state("persepolis", state="captured", held_by="macedon", label="Persepolis")
    st.state("alexander-march", line=_line(S_BALKAN, S_HELLESPONT, S_COAST, S_GORDIUM, S_LEVANT, S_EGYPT, S_MESO, S_PERSIA, S_PURSUIT, S_EAST, S_SOGDIA, S_COPHEN, S_HYDASPES, S_INDUS, S_GEDROSIA, S_RETURN))
    st.hide("craterus")
    st.hide("nearchus")
    march("alexander", S_RETURN, _p(BABYLON, east=6_000, north=10_000), "Susa, Opis, Ecbatana, Babylon", state="killed")
    st.note(_p(BABYLON, east=-30_000, north=-30_000), "Alexander dies, 10 or 11 June 323", "death")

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

    def marchf(fid: str, label: str, side: str, line: list, kind: str = "campaign", **extra) -> dict:
        return {"id": fid, "kind": "route", "route_kind": kind, "label": label, "side": side, "line": line,
                "active": False, "conjectural": True, **extra}

    features = [
        city("pella", PELLA, "Pella", "macedon", "Pella", "Q213679"),
        city("thebes", THEBES, "Thebes (razed 335)", "macedon"),
        city("sardis", SARDIS, "Sardis", "persia", "Sardis", "Q232615"),
        city("gordium", GORDIUM, "Gordium", "persia", "Gordion", "Q542854"),
        city("tyre", TYRE, "Tyre", "persia"),
        city("gaza", GAZA, "Gaza", "persia"),
        city("memphis", MEMPHIS, "Memphis", "persia", "Memphis", "Q5715"),
        city("alexandria", ALEXANDRIA, "Alexandria (founded 331)", "macedon", "Alexandria", "Q87"),
        city("siwa", SIWA, "Siwa Oasis", "macedon", "Siwa Oasis", "Q2008735"),
        city("babylon", BABYLON, "Babylon", "persia", "Babylon", "Q5684"),
        city("susa", SUSA, "Susa", "persia", "Susa", "Q180773"),
        city("persepolis", PERSEPOLIS, "Persepolis", "persia", "Persepolis", "Q129072"),
        city("ecbatana", ECBATANA, "Ecbatana", "persia", "Ecbatana", "Q696193"),
        city("hecatompylos", HECATOMPYLOS, "Hecatompylos", "persia", "Hecatompylos", "Q1518300"),
        city("herat", HERAT, "Herat (Aria)", "persia"),
        city("kandahar", KANDAHAR, "Kandahar (Arachosia)", "macedon"),
        city("kabul", KABUL, "Kabul", "macedon"),
        city("bactra", BACTRA, "Bactra", "persia", "Balkh", "Q182159"),
        city("samarkand", SAMARKAND, "Maracanda (Samarkand)", "persia", "Samarkand", "Q5753"),
        city("khujand", KHUJAND, "Alexandria Eschate (Khujand)", "macedon"),
        city("taxila", TAXILA, "Taxila", "macedon", "Taxila", "Q156093"),
        city("opis", OPIS, "Opis", "macedon", "Opis", "Q1287526"),
        city("pattala", PATTALA, "Pattala (site approximate)", "macedon", conjectural=True),
        site("pelium", PELIUM, "Pelium, 335 (site uncertain)", "Siege of Pelium", "Q6200334", conjectural=True),
        site("granicus", GRANICUS, "Granicus, 334", "Battle of the Granicus", "Q192938"),
        site("halicarnassus", HALICARNASSUS, "Halicarnassus, 334", "Siege of Halicarnassus", "Q28933"),
        site("issus", ISSUS, "Issus, 333", "Battle of Issus", "Q201526"),
        site("gaugamela", GAUGAMELA, "Gaugamela, 331 (site disputed)", "Battle of Gaugamela", "Q179670", conjectural=True),
        site("persian-gate", PERSIAN_GATE, "Persian Gate, 330", "Battle of the Persian Gates", "Q112016"),
        site("cyropolis", CYROPOLIS, "Cyropolis, 329 (site uncertain)", "Siege of Cyropolis", "Q7509958", conjectural=True),
        site("sogdian-rock", SOGDIAN_ROCK, "Sogdian Rock, 327 (site uncertain)", "Siege of the Sogdian Rock", "Q1887690", conjectural=True),
        site("aornos", AORNOS, "Aornos, April 326 (Pir-Sar?)", "Aornos", "Q938635", conjectural=True),
        site("hydaspes", HYDASPES, "Hydaspes, 326", "Battle of the Hydaspes", "Q213074"),
        site("hyphasis", HYPHASIS, "Hyphasis: the army turns back, 326", "Indian campaign of Alexander the Great", "Q4200795", conjectural=True),
        site("mallian", MALLI, "Malli, 326–325", "Mallian Campaign", "Q6744162"),
        region("empire", "extent", "Land held by Alexander (schematic)", "macedon", R1),
        region("gedrosian-desert", "affected", "Gedrosian desert crossing, 325", "macedon", GEDROSIA_DESERT),
        marchf("alexander-march", "Alexander's march, 335–323", "macedon", _line(S_BALKAN)),
        marchf("nearchus-voyage", "Nearchus's voyage, 325–324", "macedon", _sea(NEARCHUS), kind="voyage"),
        marchf("craterus-route", "Craterus to Carmania, 325", "macedon", _line(CRATERUS)),
    ]
    # the Tyre city feature carries the siege's entity so its chip shows
    for f in features:
        if f["id"] == "tyre":
            f["entity"] = ent("Siege of Tyre (332 BCE)", "Q815233")
        if f["id"] == "gaza":
            f["entity"] = ent("Siege of Gaza", "Q815143")

    for step in st.steps:
        if step["id"] in CHRONICLE_ENTRIES:
            step["entry"] = CHRONICLE_ENTRIES[step["id"]]

    return st.doc(
        schema=3,
        slug="wars-of-alexander-the-great",
        kind="campaign",
        entity={"name": "Wars of Alexander the Great", "wikidata": "Q551888"},
        chronicle={"slug": CHRONICLE},
        title="The Wars of Alexander the Great, 336–323 BC",
        date_label="336–323 BC",
        year=-336,
        period={"start": {"year": -336}, "end": {"year": -323}},
        camera={"center": [45.0, 36.0], "zoom": 3.4},
        intro=(
            "In thirteen years Alexander III of Macedon, who came to the throne at twenty in 336 BC, carried an army "
            "from the Danube to the Beas and from Egypt to Sogdiana, and brought down the Persian empire that had ruled "
            "the east for two centuries. After securing his northern frontier and razing Thebes, he crossed the Hellespont "
            "in 334, beat the satraps at the Granicus and Darius himself at Issus and Gaugamela, took Tyre and Gaza, was "
            "crowned in Egypt, and occupied Babylon, Susa and Persepolis. After Darius was killed he pursued the usurper "
            "Bessus into Bactria and Sogdiana, then went on into India, where his men refused to march past the Hyphasis. "
            "He led them home through the Gedrosian desert and died at Babylon in 323. His march is traced in sixteen "
            "steps, with the land he held shown as a growing shaded region."
        ),
        outcome="Alexander's conquests ended the Achaemenid Empire and spanned the Balkans, Egypt and Central Asia, but he left no stable successor: the empire fell apart in the wars of the Diadochi.",
        uncertainty=(
            "The march line, the Hellespont crossing, Craterus's road, Nearchus's voyage and the Cypriot ships' track to Tyre "
            "are reconstructions through named places; the shaded region is a hull around them, not a border. Sites placed "
            "approximately: Pelium, Cyropolis, the Sogdian Rock (near Samarkand), Aornos (Pir Sar, as Aurel Stein suggested), "
            "Pattala (Bahmanabad in Sindh), the Hyphasis turning point and Gaugamela, possibly near Dohuk in one account, while "
            "the proposed sites lie on the Nineveh Plains east of Mosul, Karamlesh the most widely accepted. Darius's peace "
            "offers are told differently: half his empire and a large ransom, or the lands he had lost and 10,000 talents; the "
            "ancient accounts fall into three attempts, offering land west of the Halys, then west of the Euphrates, with a "
            "ransom of 10,000 talents (Plutarch, Arrian) or 30,000 (Diodorus, Curtius, Justin), and Nawotka calls any "
            "reconstruction hypothetical. Bessus stabbed Darius, or had his men do it; Curtius has Bessus, Satibarzanes and "
            "Barsaentes wound him with javelins. Parmenion's Royal Road column is given as half the army and as its bulk. The "
            "army that crossed the Hellespont is put at about 48,100 soldiers and 6,100 cavalry, with 120 ships, without a named "
            "ancient authority. Plutarch has three-quarters of the army lost in Gedrosia; other figures are one third, or at "
            "least 12,000 soldiers, the larger share possibly resting on inflated army numbers."
        ),
        legend=[
            {"swatch": "#b91c1c", "label": "Alexander's march (reconstructed)", "style": "line"},
            {"swatch": "#b91c1c", "label": "Land held by Alexander (schematic)", "style": "fill"},
        ],
        sources=[
            {"title": "Wars of Alexander the Great — Wikipedia", "url": "https://en.wikipedia.org/wiki/Wars_of_Alexander_the_Great", "kind": "web"},
            {"title": "Alexander the Great — Wikipedia", "url": "https://en.wikipedia.org/wiki/Alexander_the_Great", "kind": "web"},
            {"title": "Indian campaign of Alexander the Great — Wikipedia", "url": "https://en.wikipedia.org/wiki/Indian_campaign_of_Alexander_the_Great", "kind": "web"},
            {"title": "Nearchus — Wikipedia", "url": "https://en.wikipedia.org/wiki/Nearchus", "kind": "web"},
            {"title": "Battle of the Hydaspes — Wikipedia", "url": "https://en.wikipedia.org/wiki/Battle_of_the_Hydaspes", "kind": "web"},
        ],
        sides=[
            {"id": "macedon", "name": "Alexander and the League of Corinth", "color": "#b91c1c",
             "polity": {"name": "Macedonian Empire", "wikidata": "Q13405524"},
             "commanders": [{"name": "Alexander the Great", "wikidata": "Q8409", "role": "king and commander"},
                            {"name": "Parmenion", "wikidata": "Q296233", "role": "second-in-command"},
                            {"name": "Craterus", "wikidata": "Q297390", "role": "general"},
                            {"name": "Nearchus", "wikidata": "Q320132", "role": "admiral"},
                            {"name": "Antipater", "wikidata": "Q204760", "role": "regent in Macedon"}]},
            {"id": "persia", "name": "The Achaemenid Empire", "color": "#6d28d9",
             "polity": {"name": "Achaemenid Empire", "wikidata": "Q389688"},
             "commanders": [{"name": "Darius III", "wikidata": "Q102865", "role": "Great King"},
                            {"name": "Memnon of Rhodes", "wikidata": "Q319378", "role": "mercenary commander"},
                            {"name": "Bessus", "wikidata": "Q296434", "role": "satrap of Bactria"},
                            {"name": "Ariobarzanes of Persis", "wikidata": "Q1401199", "role": "held the Persian Gate"}]},
            {"id": "east", "name": "Eastern and Indian opponents", "color": "#0f766e",
             "commanders": [{"name": "Spitamenes", "wikidata": "Q529850", "role": "Sogdian rebel"},
                            {"name": "Poros", "wikidata": "Q28935", "role": "Paurava king"}]},
        ],
        units=[
            {"id": "alexander", "side": "macedon", "kind": "army", "label": "Alexander's army"},
            {"id": "parmenion", "side": "macedon", "kind": "army", "label": "Parmenion's column"},
            {"id": "alexander-fleet", "side": "macedon", "kind": "fleet", "label": "Allied fleet"},
            {"id": "craterus", "side": "macedon", "kind": "army", "label": "Craterus's column"},
            {"id": "nearchus", "side": "macedon", "kind": "fleet", "label": "Nearchus's fleet"},
            {"id": "satraps", "side": "persia", "kind": "army", "label": "Satraps' army"},
            {"id": "darius", "side": "persia", "kind": "army", "label": "Darius's army"},
            {"id": "ariobarzanes", "side": "persia", "kind": "group", "label": "Ariobarzanes at the Gate"},
            {"id": "bessus", "side": "persia", "kind": "group", "label": "Bessus"},
            {"id": "spitamenes", "side": "east", "kind": "group", "label": "Spitamenes' rebels"},
            {"id": "porus", "side": "east", "kind": "army", "label": "Porus's army"},
        ],
        features=features,
    )
