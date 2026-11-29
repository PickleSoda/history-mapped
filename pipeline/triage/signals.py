"""Per-entity text signals. Pure functions over one row, so they can be tested
and recalibrated against a labelled sample without touching the DB."""
from __future__ import annotations

import re

from pipeline.audit.dates import text_years

# Rows of these groups are moments by nature: a summary about the moment is right.
MOMENT_GROUPS = {"EVENT"}

_IPA = re.compile(r"[ˈˌːəɛɔʃʒθðŋɑæɪʊʌɒɜɐɨʉøœɲʎʁχħʕβɣ]")
_PRON = re.compile(r"\(\s*(?:listen|pronounced|pronunciation)\b|\[[^\]]{1,40}\]|/[^/\s]{2,30}/", re.I)
_NATIVE = re.compile(r"\((?:[A-Z][a-z]+(?: [A-Z][a-z]+)?|lit\.|also|born|née|Old|Middle|Ancient|Latin|Greek)\s*:", re.I)
_LEAD = re.compile(r"\b(?:is|was|are|were)\s+(?:an?|the|one)\b")
_IRREGULAR = set("""became began bore brought built bought broke came caught chose drew drove fell fled fought found
    gave grew held hid kept knew laid led left lost made met paid ran rose sank saw sent set shot slew sold spent
    spread stood stole struck swore taught threw took tore underwent upheld wore won wrote""".split())
_NOT_VERBS = set("united red seed need breed creed hundred kindred sacred naked wicked rugged learned aged "
                 "armed bed shed feed reed speed tweed alfred mohammed ahmed muhammed mahmud".split())


def first_word(text: str) -> str:
    m = re.match(r"\s*([A-Za-z][A-Za-z'-]*)", text or "")
    return m.group(1) if m else ""


def verb_start(summary: str) -> bool:
    """The summary opens with a past-tense verb and no subject ('Sold Alaska…',
    'Captured by…'): it reports an act, not what the entity is."""
    w = first_word(summary).lower()
    if not w or w in _NOT_VERBS:
        return False
    return w in _IRREGULAR or (len(w) > 3 and w.endswith("ed"))


def lead_artifacts(summary: str) -> bool:
    """Leftovers of a raw Wikipedia lead: IPA, pronunciation, native-name brackets."""
    s = summary or ""
    return bool(_IPA.search(s) or _PRON.search(s) or _NATIVE.search(s[:300]))


def raw_lead(summary: str, name: str) -> bool:
    """Wikipedia's own first sentence ('X (…) was a …'): the entity's name, then is/was."""
    s = (summary or "").strip()
    head = first_word(name)
    return bool(head) and s.lower().startswith(head.lower()) and bool(_LEAD.search(s[:260]))


_BARE = re.compile(r"(?<![\d.,$£€])(1\d{3}|20[0-2]\d)(?![\d,])")


def years_in(text: str) -> list[int]:
    """Years a text names: pipeline.audit's parser, plus bare 1000–2029 years it
    skips (the second year of '1370–1381')."""
    return sorted(set(text_years(text or "")) | {int(m) for m in _BARE.findall(text or "")})


def near(y: int, ref: int | None, slack: int = 3) -> bool:
    return ref is not None and abs(y - ref) <= slack


def mid_life_years(summary: str, start: int | None, end: int | None) -> list[int]:
    """Years the summary names that are neither the entity's start nor its end."""
    return sorted({y for y in years_in(summary) if not near(y, start) and not near(y, end)})


def states_life(summary: str, start: int | None, end: int | None) -> bool:
    years = years_in(summary)
    return start is not None and end is not None and any(near(y, start) for y in years) and any(near(y, end) for y in years)


def one_angle(group: str, summary: str, start: int | None, end: int | None) -> bool:
    """A non-event whose summary is pinned to a moment of its life: it names a
    mid-life year, or opens with a bare past-tense verb, and does not state
    the whole life span."""
    if group in MOMENT_GROUPS or not (summary or "").strip():
        return False
    if states_life(summary, start, end):
        return False
    return bool(mid_life_years(summary, start, end)) or verb_start(summary)


def decades(years: list[int]) -> int:
    return len({y // 10 for y in years})
