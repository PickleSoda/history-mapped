"""Content triage of every atlas entity.

Reads the local DB (never writes it) and sorts each entity into the treatment
its text needs: a dated profile, a summary rewrite, a cleanup of a raw
Wikipedia lead, an identity fix, or nothing. Results go to
output/triage/<date>/. Design: docs/superpowers/specs/2026-11-28-entity-phases-and-enrichment-design.md
"""
