"""What the atlas already knows about one entity, gathered for a profile author.

Reads the local DB (entity row, aliases, relationships) and the campaign
artifacts under output/: each campaign run's own one-line note on the entity
(candidates.json `summaries`), and the transcript fact behind each of the
entity's campaign relationships (candidate relation -> parsed event -> fact).
"""
from __future__ import annotations

import json
import re
from collections import Counter
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

import psycopg
from psycopg.rows import dict_row

from pipeline.local_db import dsn

REPO = Path(__file__).resolve().parents[2]
EXTRACTIONS = REPO / "output" / "campaign" / "extractions"
TRANSCRIPTS = REPO / "output" / "transcripts" / "campaign"
SCOPES = REPO / "output" / "campaign" / "scopes"
PROFILES = REPO / "api" / "resources" / "entity-profiles"
DESCRIPTIONS = REPO / "api" / "resources" / "entity-descriptions"
WORK = REPO / "output" / "profiles"

CAMPAIGN_PREFIX = "pipeline:campaign_"


@dataclass
class Rel:
    id: str
    type: str
    outgoing: bool
    start_year: int | None
    end_year: int | None
    other_id: str
    other_name: str
    other_qid: str | None
    other_type: str
    other_impact: int | None
    description: str | None
    created_by: str | None
    fact: str | None = None
    run_label: str | None = None


@dataclass
class EntityFacts:
    id: str
    name: str
    qid: str | None
    type: str
    impact: int | None
    start_year: int | None
    end_year: int | None
    summary: str | None
    significance: str | None
    description: str | None
    aliases: list[str]
    created_by: str | None
    rels: list[Rel] = field(default_factory=list)
    run_notes: list[tuple[str, str, str]] = field(default_factory=list)  # (run, label, note)


def connect() -> psycopg.Connection:
    return psycopg.connect(dsn(), row_factory=dict_row)


def find_entity(conn: psycopg.Connection, qid: str | None, name: str | None) -> dict | None:
    """The entity a profile names: by Q-id (most prominent row), else a unique exact name."""
    base = """
        SELECT e.entity_id::text AS id, e.name, e.wikidata_id AS qid, e.entity_type::text AS type,
               e.impact_score AS impact, e.summary, e.significance, e.description, e.created_by,
               tr.start_year, tr.end_year
        FROM entities e
        LEFT JOIN entity_temporal_ranges tr ON tr.entity_id = e.entity_id AND tr.is_primary
    """
    if qid and re.fullmatch(r"Q[1-9]\d*", qid):
        row = conn.execute(base + " WHERE e.wikidata_id = %s ORDER BY e.impact_score DESC NULLS LAST, e.entity_id LIMIT 1", (qid,)).fetchone()
        if row:
            return row
    if name:
        rows = conn.execute(base + " WHERE e.name = %s LIMIT 2", (name,)).fetchall()
        if len(rows) == 1:
            return rows[0]
    return None


def load_rels(conn: psycopg.Connection, entity_id: str) -> list[Rel]:
    rows = conn.execute(
        """
        SELECT r.relationship_id::text AS id, r.relationship_type::text AS type,
               r.source_entity_id = %(id)s::uuid AS outgoing, r.start_year, r.end_year,
               o.entity_id::text AS other_id, o.name AS other_name, o.wikidata_id AS other_qid,
               o.entity_type::text AS other_type, o.impact_score AS other_impact,
               r.description, r.created_by
        FROM relationships r
        JOIN entities o ON o.entity_id = CASE WHEN r.source_entity_id = %(id)s::uuid
                                              THEN r.target_entity_id ELSE r.source_entity_id END
        WHERE r.source_entity_id = %(id)s::uuid OR r.target_entity_id = %(id)s::uuid
        """,
        {"id": entity_id},
    ).fetchall()
    return [Rel(**r) for r in rows]


@lru_cache(maxsize=512)
def _candidates(run: str) -> dict | None:
    path = EXTRACTIONS / f"campaign_{run}" / "candidates.json"
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text())
    except json.JSONDecodeError:
        return None


@lru_cache(maxsize=512)
def transcript_facts(run: str) -> dict[int, str]:
    path = TRANSCRIPTS / f"{run}.txt"
    facts: dict[int, str] = {}
    if path.exists():
        for line in path.read_text().splitlines():
            m = re.match(r"^(\d+)\.\s+(.*)$", line.strip())
            if m:
                facts[int(m.group(1))] = m.group(2)
    return facts


@lru_cache(maxsize=512)
def run_scope(run: str) -> str:
    """The run's era and topic, e.g. 'e10 (1750–2000 CE) · Europe track · Russian empire to 1917, …'."""
    path = SCOPES / f"{run}.txt"
    text = path.read_text() if path.exists() else ""
    if not text:
        return ""
    parts = text.splitlines()[0].split(" | ")
    parts[0] = re.sub(r";[^)]*\)", ")", parts[0])
    return " · ".join(p.strip() for p in parts)


def attach_campaign_context(facts: EntityFacts) -> None:
    """Fill each campaign relationship's transcript fact and collect the runs' notes."""
    self_labels_by_run: dict[str, Counter[str]] = {}
    for rel in facts.rels:
        if not (rel.created_by or "").startswith(CAMPAIGN_PREFIX) or not rel.description:
            continue
        run = rel.created_by[len(CAMPAIGN_PREFIX):]
        cand = _candidates(run)
        if not cand:
            continue
        for cr in cand.get("candidate_relations", []):
            if cr.get("description") != rel.description:
                continue
            # This entity's label in the run: the end that is not the other entity.
            if cr.get("source_label") == rel.other_name:
                self_label = cr.get("target_label")
            elif cr.get("target_label") == rel.other_name:
                self_label = cr.get("source_label")
            else:
                self_label = cr.get("source_label") if rel.outgoing else cr.get("target_label")
            rel.run_label = self_label
            self_labels_by_run.setdefault(run, Counter())[self_label] += 1
            event = cr.get("source_event")
            for ev in cand.get("parsed_events", []):
                if ev.get("label") == event and isinstance(ev.get("fact"), int):
                    rel.fact = transcript_facts(run).get(ev["fact"])
                    break
            break

    names = {facts.name, *facts.aliases}
    for run, counts in sorted(self_labels_by_run.items()):
        summaries = (_candidates(run) or {}).get("summaries", {})
        # The entity's own label is the one most of the run's rows share; a
        # stray one (a name spelt differently from the DB's) is dropped.
        top = max(counts.values())
        labels = {label for label, n in counts.items() if n == top} | (names & set(summaries))
        for label in sorted(labels):
            note = (summaries.get(label) or {}).get("summary")
            if note:
                facts.run_notes.append((run, label, note))


def gather(qid: str | None, name: str | None) -> EntityFacts | None:
    with connect() as conn:
        row = find_entity(conn, qid, name)
        if row is None:
            return None
        aliases = [r["name"] for r in conn.execute(
            "SELECT DISTINCT name FROM entity_aliases WHERE entity_id = %s::uuid ORDER BY name", (row["id"],)
        ).fetchall()]
        facts = EntityFacts(aliases=aliases, **row)
        facts.rels = load_rels(conn, row["id"])
    attach_campaign_context(facts)
    return facts
