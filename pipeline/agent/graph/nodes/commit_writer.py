from __future__ import annotations
import fcntl
import json
from pathlib import Path
from typing import Any
from datetime import datetime, timezone
from pipeline.agent.config import AgentConfig
from pipeline.agent.date_utils import normalize_historical_date
from pipeline.agent.tools.disambiguation import era_year, span_of_dates
from pipeline.agent.graph.state import AgentRunState
from pipeline.agent.schemas.relations import CommittedChange
from pipeline.agent.schemas.validation import AuditEvent, PipelineError
from pipeline.agent.log_config import get_logger
from pipeline.agent.tools.app_api import build_artisan_command, run_artisan_command

logger = get_logger(__name__)

# Maps entity_type → entity_group for Laravel EntityGroup enum
ENTITY_TYPE_TO_GROUP: dict[str, str] = {
    # POLITY
    "political_entity": "POLITY",
    "dynasty": "POLITY",
    "person": "POLITY",
    "military_unit": "POLITY",
    "diplomatic_relationship": "POLITY",
    "social_class": "POLITY",
    # PLACE
    "city": "PLACE",
    "infrastructure_monument": "PLACE",
    "extraction_infra": "PLACE",
    "educational_institution": "PLACE",
    # EVENT
    "event_war": "EVENT",
    "event_battle": "EVENT",
    "event_treaty": "EVENT",
    "event_rebellion": "EVENT",
    "event_natural_disaster": "EVENT",
    "event_tech_adoption": "EVENT",
    "event_legal_reform": "EVENT",
    "event_economic_crisis": "EVENT",
    "migration": "EVENT",
    "epidemic_disease": "EVENT",
    # ECONOMY
    "trade_route": "ECONOMY",
    "natural_resource": "ECONOMY",
    "currency_monetary_system": "ECONOMY",
    # CULTURE
    "cultural_work": "CULTURE",
    "intellectual_movement": "CULTURE",
    "archaeological_culture": "CULTURE",
    "language": "CULTURE",
    "religious_text": "CULTURE",
    "legal_code": "CULTURE",
    "religious_movement": "CULTURE",
    "technology": "CULTURE",
}


def _entity_type_to_group(entity_type: str) -> str:
    return ENTITY_TYPE_TO_GROUP.get(entity_type, "POLITY")


# Relations whose convention is "<combatant/participant> <rel> <event>". When the
# LLM emits them inverted (the event as source, a person/army as target) the
# import trips the event-range check and the chronicle links the wrong way. We
# flip them deterministically here — the extraction prompt already forbids this,
# yet the model still does it, so guidance alone is not enough.
_EVENT_ANCHORED_RELATIONS = {
    "victorious_at",
    "defeated_at",
    "fought_at",
    "participated_in",
    "stationed_at",
}


def _is_event_type(entity_type: str | None) -> bool:
    et = entity_type or ""
    return et.startswith("event") or et in {"migration", "epidemic_disease"}


def _entity_type_index(create_entities) -> dict[str, str]:
    """Map every known entity label/alias (lowercased) to its entity_type.

    Includes aliases because resolve_ohm may have renamed a polity to its OHM
    canonical form, leaving the transcript name (which relations still use) as an
    alias.
    """
    index: dict[str, str] = {}
    for enriched in create_entities:
        etype = enriched.candidate.entity_type
        index[enriched.candidate.label.lower()] = etype
        for alias in (enriched.candidate.aliases or []):
            index.setdefault(alias.lower(), etype)
    return index


def _normalize_relation_directions(relations, type_index: dict[str, str]) -> int:
    """Flip event-anchored relations emitted as event→combatant. Returns count flipped."""
    flipped = 0
    for rel in relations:
        if rel.relationship_type not in _EVENT_ANCHORED_RELATIONS:
            continue
        src_type = type_index.get(rel.source_label.lower())
        tgt_type = type_index.get(rel.target_label.lower())
        if _is_event_type(src_type) and tgt_type is not None and not _is_event_type(tgt_type):
            rel.source_label, rel.target_label = rel.target_label, rel.source_label
            flipped += 1
    return flipped


def _extract_geojson(geometry: Any) -> dict[str, Any] | None:
    """Return a bare GeoJSON geometry suitable for PostGIS ST_GeomFromGeoJSON.

    resolve_ohm stores the point resolver's wrapper object
    ({"status": ..., "geometry_source": ..., "point": {GeoJSON}}) on
    ``enriched.geometry``. Laravel feeds the ``geojson`` field straight into a
    PostGIS geometry column, which rejects the wrapper ("unknown GeoJSON type").
    Unwrap to the inner geometry; tolerate an already-bare geometry too.
    """
    if not isinstance(geometry, dict):
        return None
    point = geometry.get("point")
    if isinstance(point, dict) and point.get("type") and "coordinates" in point:
        return point
    if geometry.get("type") and "coordinates" in geometry:
        return geometry
    return None


def _consistent_dates(start: Any, end: Any) -> tuple[Any, Any]:
    """Normalize a (start, end) date pair and drop the end if it precedes the
    start. The DB enforces start_year <= end_year and rejects the whole entity
    otherwise — a real risk because the LLM sometimes mis-signs a year (e.g. a
    CE date emitted negative). Dropping the bad end keeps the record importable.
    """
    start = normalize_historical_date(start)
    end = normalize_historical_date(end)
    start_year, end_year = era_year(start), era_year(end)
    if start_year is not None and end_year is not None and start_year > end_year:
        end = None
    return start, end


# Relation types that denote an open-ended state/span rather than a single
# moment. For these a lone start date means "since then" (end unknown), so the
# end stays null. Every other relation is point-in-time: a lone bound is mirrored
# onto both (the import previously recorded only the start), so it stores a full
# [start, end] and renders at its moment instead of as "ongoing to the present".
_SPAN_RELATIONS = {
    "rules", "governed_by", "part_of", "contains", "capital_of", "vassal_of",
    "suzerain_of", "member_of_dynasty", "adheres_to", "official_religion_of",
    "allied_with", "at_war_with", "resided_in", "controlled_by",
}


def _collapse_relation_dates(rtype: str, start: Any, end: Any) -> tuple[Any, Any]:
    """Fill a point-in-time relation's missing bound from the one it has."""
    if rtype in _SPAN_RELATIONS:
        return start, end
    if start and not end:
        return start, start
    if end and not start:
        return end, end
    return start, end


def _year_label(date: Any) -> str | None:
    """'-430' -> '430 BCE', '165' -> '165 CE' for human-readable descriptions."""
    year = era_year(date)
    if year is None:
        return None
    return f"{-year} BCE" if year < 0 else f"{year} CE"


def _fallback_relation_description(relation, start: Any, end: Any) -> str:
    """Templated description, used only when content generation produced none, so
    no relation is ever stored without a description."""
    verb = (relation.relationship_type or "related to").replace("_", " ")
    s, e = _year_label(start), _year_label(end)
    if s and e and s == e:
        span = f" ({s})"
    elif s and e:
        span = f" ({s}–{e})"
    elif s:
        span = f" (from {s})"
    else:
        span = ""
    return f"{relation.source_label} {verb} {relation.target_label}{span}."


def _wikidata_url(qid: str | None) -> str | None:
    return f"https://www.wikidata.org/wiki/{qid}" if qid else None


def _entity_source_citations(enriched, run_id: str) -> dict[str, Any]:
    """Provenance actually gathered for this entity — the Wikidata item, Wikipedia
    page, OHM feature, and the source transcript run — instead of a bare stub."""
    wd = enriched.wikidata_match or {}
    qid = wd.get("qid")
    ohm = getattr(enriched, "ohm_match", None) or {}
    citations: dict[str, Any] = {
        "created_by": "historical-agent-pipeline",
        "confidence": enriched.final_confidence,
        "transcript_run": run_id,
    }
    if qid:
        citations["wikidata_id"] = qid
        citations["wikidata_url"] = _wikidata_url(qid)
    if getattr(enriched, "wikipedia_url", None):
        citations["wikipedia_url"] = enriched.wikipedia_url
    if ohm.get("object_id"):
        citations["ohm_feature"] = f"{ohm.get('object_type')}/{ohm.get('object_id')}"
    return citations


def _relation_source_citations(relation, run_id: str) -> dict[str, Any]:
    """Provenance for a relation: its source event and the transcript run, plus
    either endpoint's Wikidata id when the extractor supplied one."""
    citations: dict[str, Any] = {
        "created_by": "historical-agent-pipeline",
        "transcript_run": run_id,
    }
    if relation.source_event:
        citations["source_event"] = relation.source_event
    if relation.source_wikidata_id:
        citations["source_wikidata_id"] = relation.source_wikidata_id
    if relation.target_wikidata_id:
        citations["target_wikidata_id"] = relation.target_wikidata_id
    if getattr(relation, "commit_confidence", None):
        # Committed on the campaign review, below the predicate's auto-commit
        # threshold (approval_gate); the auto-committed ones carry no marker.
        citations["approval"] = "campaign_review"
    return citations


def _entity_to_jsonl_record(enriched, run_id: str) -> dict[str, Any]:
    temporal_start, temporal_end = _consistent_dates(
        enriched.candidate.start_date, enriched.candidate.end_date
    )
    group = _entity_type_to_group(enriched.candidate.entity_type)
    # Events are bounded: a battle/siege/war that has only one date is a
    # point-in-time, not an open-ended span. Collapse a single bound to a point
    # (start == end) so it doesn't render as "ongoing to the present". Only
    # genuinely open-ended entities (a city, a still-extant institution) keep a
    # null end.
    if group == "EVENT":
        if temporal_start and not temporal_end:
            temporal_end = temporal_start
        elif temporal_end and not temporal_start:
            temporal_start = temporal_end
    record: dict[str, Any] = {
        "name": enriched.candidate.label,
        "entity_type": enriched.candidate.entity_type,
        "entity_group": group,
        "summary": enriched.summary or "",
        "significance": enriched.significance or None,
        "wikidata_id": enriched.wikidata_match.get("qid") if enriched.wikidata_match else None,
        "temporal_start": temporal_start,
        "temporal_end": temporal_end,
        "alternative_names": enriched.candidate.aliases,
        "geojson": _extract_geojson(enriched.geometry),
        "source_citations": _entity_source_citations(enriched, run_id),
    }
    # OHM geo-ref manifest → entity_geo_refs + geometry hydration (Laravel side).
    geo_resolution = getattr(enriched, "geo_resolution", None)
    if geo_resolution:
        record["_geo_resolution"] = geo_resolution
    # An undated record still carries the span db_lookup judged its identity by
    # (its relations' / source event's dates), so ImportEntityJob's dedup can
    # tell it from a same-name row of another era. Never stored on the entity.
    identity_span = getattr(enriched, "identity_span", None)
    if identity_span and not (temporal_start or temporal_end):
        record["_identity_span"] = list(identity_span)
    # Committed unverified by the approval gate (campaign runs): ImportEntityJob
    # keeps needs_review instead of pipeline_draft; EntityData moves
    # validation_flags into attributes.
    verification_status = getattr(enriched, "verification_status", None)
    if verification_status:
        record["verification_status"] = verification_status
        record["validation_flags"] = list(getattr(enriched, "validation_flags", None) or [])
    return record


def _record_identity_span(record: dict[str, Any]) -> list[int] | None:
    """[start, end] years an imported entity record is identified by: its own
    dates, else the _identity_span db_lookup derived for it."""
    span = span_of_dates(record.get("temporal_start"), record.get("temporal_end"))
    if span is not None:
        return list(span)
    derived = record.get("_identity_span")
    return list(derived) if derived else None


def _endpoint_identity_index(enriched_entities, create_entities) -> dict[str, dict[str, str]]:
    """label (lowercased) → known identity {"entity_id"?, "wikidata_id"?} of every
    entity this run will actually have in the DB.

    * Existing matches (db_lookup): the matched row's entity_id (+ its QID).
    * Entities being created: the QID they are imported with. The import dedups
      by QID, so the row may end up under a different name ("Tell Halaf" →
      existing "Guzana"); the QID still finds it, the label would not.

    Entities held for review (not in create_entities) get NO identity — their
    resolved QID was never vetted, and a QID hit on them would link relations to
    a row the import itself never chose.
    """
    index: dict[str, dict[str, str]] = {}
    for enriched in enriched_entities or []:
        existing = (enriched.wikidata_match or {}).get("existing_entity") if enriched.existing_entity else None
        if not existing or not existing.get("entity_id"):
            continue
        ident = {"entity_id": str(existing["entity_id"])}
        if existing.get("wikidata_id"):
            ident["wikidata_id"] = str(existing["wikidata_id"])
        index[enriched.candidate.label.lower()] = ident
    for enriched in create_entities or []:
        qid = (enriched.wikidata_match or {}).get("qid")
        if qid:
            index.setdefault(enriched.candidate.label.lower(), {"wikidata_id": str(qid)})
    return index


def _relation_to_jsonl_record(
    relation, run_id: str, endpoints: dict[str, dict[str, str]] | None = None
) -> dict[str, Any]:
    """Relation record consumed by `php artisan pipeline:import-relations`.

    Ends are named (source_name/target_name) and, when known, identified:
    source_/target_entity_id and source_/target_wikidata_id. The importer
    resolves identity first (entity_id → wikidata_id → name → alias).
    """
    start_date, end_date = _consistent_dates(relation.start_date, relation.end_date)
    start_date, end_date = _collapse_relation_dates(relation.relationship_type, start_date, end_date)
    description = relation.description or _fallback_relation_description(relation, start_date, end_date)
    record: dict[str, Any] = {
        "source_name": relation.source_label,
        "target_name": relation.target_label,
        "relationship_type": relation.relationship_type,
        "start_date": start_date,
        "end_date": end_date,
        "description": description,
        "source_citations": _relation_source_citations(relation, run_id),
    }
    # relationships.confidence: set only for a campaign relation the gate
    # committed below its threshold; otherwise the importer's default applies.
    commit_confidence = getattr(relation, "commit_confidence", None)
    if commit_confidence:
        record["confidence"] = commit_confidence
    for side, label in (("source", relation.source_label), ("target", relation.target_label)):
        ident = (endpoints or {}).get((label or "").lower()) or {}
        for key in ("entity_id", "wikidata_id"):
            if ident.get(key):
                record[f"{side}_{key}"] = ident[key]
    return record


def _run_import_locked(cmd: list[str], output_dir: str | Path) -> dict[str, Any]:
    """Run an import artisan command under a host-wide file lock.

    The importers dedup with check-then-insert (no unique constraint on name/type or
    wikidata_id), so two runs committing at once could both create "Rome". Parallel
    ingests serialise only here; the slow resolve stages still overlap.
    """
    lock_path = Path(output_dir) / ".import.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        return run_artisan_command(cmd)


def commit_writer(state: AgentRunState) -> AgentRunState:
    cfg = AgentConfig()
    output_root = Path(cfg.output_dir) / state["run_id"]
    output_root.mkdir(parents=True, exist_ok=True)
    diff = state["proposed_diff"]
    if diff is None:
        return state

    # Deterministically correct inverted event-anchored relations (e.g. the LLM's
    # "Battle of Waterloo defeated_at Napoleon" → "Napoleon defeated_at Battle of
    # Waterloo") before they are written and imported.
    flipped = _normalize_relation_directions(
        diff.create_relations, _entity_type_index(diff.create_entities)
    )
    if flipped:
        logger.info("Corrected %d inverted event-anchored relation(s)", flipped)

    # Use container-visible path for artisan commands
    container_path = cfg.container_output_dir

    entity_records = [_entity_to_jsonl_record(e, state["run_id"]) for e in diff.create_entities]
    entity_path = output_root / "entities_to_create.jsonl"
    with entity_path.open("w", encoding="utf-8") as f:
        for record in entity_records:
            f.write(json.dumps(record, default=str) + "\n")

    # Relations carry each end's identity (existing entity_id / import QID) next
    # to its name, so the importer links the right row even when the import
    # merged the entity into a differently named one (see pipeline:import-relations).
    endpoints = _endpoint_identity_index(state.get("enriched_entities"), diff.create_entities)
    relation_records = [
        _relation_to_jsonl_record(r, state["run_id"], endpoints) for r in diff.create_relations
    ]
    relations_path = output_root / "relations.jsonl"
    with relations_path.open("w", encoding="utf-8") as f:
        for record in relation_records:
            f.write(json.dumps(record, default=str) + "\n")

    # Items the approval gate held back are otherwise only counted in the audit
    # log; persist them so held entities (and the relation/chronicle links that
    # miss because of them) can be reviewed instead of silently vanishing.
    review_path = output_root / "review_items.jsonl"
    if diff.review_items:
        with review_path.open("w", encoding="utf-8") as f:
            for item in diff.review_items:
                f.write(json.dumps(item, default=str) + "\n")
    elif review_path.exists():
        review_path.unlink()

    if entity_records:
        # Use container-visible absolute path
        container_entity_path = f"{container_path}/{state['run_id']}/entities_to_create.jsonl"
        # Refresh mode: --force so the import UPDATES an existing match in place
        # (UpdateEntityAction) — re-doing type/QID/geo/date while keeping its
        # entity_id, so relationships pointing at it survive.
        cmd = build_artisan_command("pipeline:import", container_entity_path, sync=True,
                                    batch_id=state["run_id"], force=state.get("refresh", False))
        logger.info("Docker import entities (%d records): %s", len(entity_records), " ".join(cmd))
        result = _run_import_locked(cmd, cfg.output_dir)
        logger.info("Docker import entities result: returncode=%d stdout=%s stderr=%s",
                    result["returncode"], result["stdout"][:200], result["stderr"][:200])

        # Gate on returncode - only record committed if successful
        if result["returncode"] == 0:
            for entity, entity_record in zip(diff.create_entities, entity_records):
                state["committed"].append(CommittedChange(
                    change_type="entity",
                    record={
                        "path": str(entity_path),
                        "count": len(entity_records),
                        "name": entity.candidate.label,
                        "entity_type": entity.candidate.entity_type,
                        "wikidata_id": entity.wikidata_match.get("qid") if entity.wikidata_match else None,
                        # resolve_entity_ids tells this row from a same-name
                        # namesake of another era by it.
                        "identity_span": _record_identity_span(entity_record),
                    },
                    committed_at=datetime.now(timezone.utc).isoformat(),
                    batch_id=state["run_id"],
                ))
        else:
            state["errors"].append(PipelineError(
                node="commit_writer",
                error_type="import_failed",
                message=f"Entity import failed with returncode {result['returncode']}",
                context={"stderr": result["stderr"][:500]},
            ))

    if relation_records:
        container_relations_path = f"{container_path}/{state['run_id']}/relations.jsonl"
        # NB: no sync=True — pipeline:import-relations runs inline and has no --sync flag.
        cmd = build_artisan_command("pipeline:import-relations", container_relations_path, batch_id=state["run_id"])
        logger.info("Docker import relations (%d records): %s", len(relation_records), " ".join(cmd))
        result = _run_import_locked(cmd, cfg.output_dir)
        logger.info("Docker import relations result: returncode=%d stdout=%s stderr=%s",
                    result["returncode"], result["stdout"][:200], result["stderr"][:200])

        # Gate on returncode - only record committed if the import did not fault.
        # Real relationship_id values are resolved from the DB by resolve_entity_ids
        # (querying by source/target/type), so we deliberately do NOT fabricate a
        # synthetic "src|type|tgt" id here — that string used to leak into the
        # chronicle's primary_relationship_id (a uuid column) and raise 22P02.
        if result["returncode"] == 0:
            for rel in diff.create_relations:
                state["committed"].append(CommittedChange(
                    change_type="relation",
                    record={
                        "source_label": rel.source_label,
                        "target_label": rel.target_label,
                        "relationship_type": rel.relationship_type,
                        "path": str(relations_path),
                        "count": len(relation_records),
                    },
                    committed_at=datetime.now(timezone.utc).isoformat(),
                    batch_id=state["run_id"],
                ))
        else:
            state["errors"].append(PipelineError(
                node="commit_writer",
                error_type="import_failed",
                message=f"Relation import failed with returncode {result['returncode']}",
                context={"stderr": result["stderr"][:500]},
            ))

    state["audit_log"].append(AuditEvent(
        timestamp=datetime.now(timezone.utc).isoformat(),
        node="commit_writer",
        action="committed",
        output_summary=f"Wrote {len(entity_records)} entities, {len(relation_records)} relations",
    ))
    return state
