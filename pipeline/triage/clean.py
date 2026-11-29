"""Deterministic cleanup of a Wikipedia-lead summary (the triage's `clean`
queue): drop the clutter Wikipedia puts in brackets after the name (native
scripts, pronunciation, language labels, full birth/death dates) and keep the
life span as plain years.

    "Qian Zhuangfei (Chinese: 钱壮飞; September 25, 1895 – April 1935) was a…"
 -> "Qian Zhuangfei (1895 – 1935) was a…"
"""
from __future__ import annotations

import re
import unicodedata

MONTHS = ("January|February|March|April|May|June|July|August|September|October|November|December|"
          "Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec")
_DAY = r"\d{1,2}(?:st|nd|rd|th)?(?:\s*[/–-]\s*\d{1,2}(?:st|nd|rd|th)?)?"
_DAY_MONTH = re.compile(rf"\b(?:{_DAY}\s+(?:{MONTHS})\.?|(?:{MONTHS})\.?\s+{_DAY},?)\s+", re.I)
_MONTH_ONLY = re.compile(rf"\b(?:{MONTHS})\.?\s+(?=\d{{3,4}}\b)", re.I)
_YEAR = re.compile(r"\b\d{1,4}\b")
_IPA = re.compile(r"[ˈˌːəɛɔʃʒθðŋɑæɪʊʌɒɜɐɾɽʔχʁɣβɲʎ]")
_LABEL = re.compile(r"^\s*(?:[A-Z][a-zA-Z-]+(?:\s[A-Z][a-zA-Z-]+)?\s*)?(?:pronunciation|pronounced|listen|romanized|lit\.|transl\.|IPA)\b|^\s*[A-Z][a-zA-Z-]+(?:\s[A-Z][a-zA-Z-]+){0,2}\s*:", re.I)
_LIFE = re.compile(r"\b(?:born|died|d\.|b\.|c\.|ca\.|circa|fl\.)|\d.*[–—-]|[–—-].*\d", re.I)


def non_latin(text: str) -> bool:
    """Letters from outside the Latin script (Greek, Cyrillic, Han, …)."""
    for ch in text:
        if ch.isalpha() and not unicodedata.name(ch, "").startswith("LATIN"):
            return True
    return False


def first_paren(text: str, start: int) -> tuple[int, int] | None:
    """Span of the balanced (...) group opening at or after `start`."""
    i = text.find("(", start)
    if i < 0:
        return None
    depth = 0
    for j in range(i, len(text)):
        if text[j] == "(":
            depth += 1
        elif text[j] == ")":
            depth -= 1
            if depth == 0:
                return i, j + 1
    return None


def life_span(inner: str) -> str:
    """The life-span part of a lead's bracket, as years: '1895 – 1935',
    'born 1944', 'c. 960 – c. 1000', '460 – 370 BC'."""
    for part in inner.split(";"):
        part = part.strip()
        # a leading native-script or labelled chunk ("Hanja: 柳子光, 1439 – …")
        while (m := re.match(r"^\s*([^,]*),\s*", part)) and (non_latin(m.group(1)) or _LABEL.match(m.group(1))):
            part = part[m.end():]
        if not _YEAR.search(part) or not _LIFE.search(part) or _IPA.search(part) or non_latin(part):
            continue
        if _LABEL.match(part) and not re.match(r"\s*(?:born|died)\b", part, re.I):
            continue
        p = re.sub(r"\[[^\]]*\]", "", part)  # [O.S. 14 September]
        p = re.sub(r"\babout\b", "c.", p)
        p = _DAY_MONTH.sub("", p)
        p = _MONTH_ONLY.sub("", p)
        # places after the dates ("1890, Poti – 1986, Tbilisi", "1947 in Copenhagen")
        p = re.sub(r"(\d)\s*(?:,|\s+in)\s+[A-Z][^–—;]*?(?=\s*[–—-]|$)", r"\1", p)
        p = re.sub(r"\s*[–—-]\s*", " – ", p)
        p = re.sub(r"\s+", " ", p).strip(" ,;")
        if re.fullmatch(r"(?:(?:born|died|b\.|d\.|fl\.)\s+)?(?:(?:c\.|ca\.|circa)\s*)?(?:AD\s*)?\d{1,4}(?:/\d{2,4})?(?:\s*(?:BC|BCE|AD|CE))?"
                        r"(?: – (?:(?:c\.|ca\.|circa)\s*)?(?:AD\s*)?\d{1,4}(?:/\d{2,4})?(?:\s*(?:BC|BCE|AD|CE))?)?", p, re.I):
            return p
    return ""


def clutter(inner: str) -> bool:
    """A bracket of the kind a reader's summary does not need."""
    return bool(_IPA.search(inner) or non_latin(inner) or _LABEL.match(inner)
                or re.search(r"\b(?:listen|pronunciation|pronounced|romanized)\b", inner, re.I)
                or (_LIFE.search(inner) and re.search(MONTHS, inner)))


def clean_summary(name: str, summary: str) -> str | None:
    """The cleaned summary, or None when nothing safe applies. Only a raw lead
    (the text opens with the entity's name) is touched, and only brackets
    within its first sentence."""
    s = (summary or "").strip()
    head = re.match(r"\s*([^\s(,]+)", name or "")
    if not s or not head or not s.lower().startswith(head.group(1).lower()):
        return None
    end_first = re.search(r"\)\s+(?:is|was|are|were|has|had)\b|\.\s", s)
    limit = end_first.end() if end_first else min(len(s), 400)
    out, pos, changed = [], 0, False
    while True:
        span = first_paren(s, pos)
        if span is None or span[0] > limit:
            break
        a, b = span
        inner = s[a + 1:b - 1]
        if clutter(inner):
            years = life_span(inner)
            out.append(s[pos:a].rstrip() + (f" ({years})" if years else ""))
            changed = True
        else:
            out.append(s[pos:b])
        pos = b
    if not changed:
        return None
    out.append(s[pos:])
    t = "".join(out)
    t = re.sub(r"\s+([,.;:])", r"\1", t)
    t = re.sub(r"\s{2,}", " ", t).strip()
    t = re.sub(r",\s*,", ",", t)
    if len(t) < 25 or t == s:
        return None
    return t
