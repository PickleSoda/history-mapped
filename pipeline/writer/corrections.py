"""Writer corrections: turn the proposals made from the writers' notes
(`output/writer/corrections/proposals-*.tsv`) into checked edits, and apply the
relationship ones.

    python -m pipeline.writer corrections-plan [--out DIR]
    python -m pipeline.writer corrections-apply-rels DIR [--apply]
    php artisan entities:apply-edits DIR/entity-edits.jsonl [--dry-run]

Every proposal becomes one concrete operation or is parked with a reason; an
approval never supplies a value the proposal leaves open ("1955 or 1956",
"review or delete", "Q-id to be found"). A change is planned only while the
live value still equals what the writer saw (`current`). If the live value
already equals `proposed`, the proposal is counted as done ("already"); any
other difference is "stale". Proposal ids (p0001…) follow the order of the TSV
files, as on the review page.

The briefs listed a relationship as "year | type | other" without saying which
way it points, so a writer's "direction reversed" may only mean the brief was
read backwards. A reversal is therefore checked against the stored direction
and only swapped when the stored row is the opposite of the proposed one.
"""
from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path

import click
import psycopg
from psycopg.rows import dict_row

from pipeline.local_db import dsn

ROOT = Path(__file__).resolve().parents[2]
CORR = ROOT / "output" / "writer" / "corrections"
FILE_ROOTS = [ROOT / "api" / "resources" / d for d in ("map-stories", "entity-profiles", "collections")]

_CLEAR = re.compile(r"^\(?\s*(remove|blank|clear|unknown|none|null|empty)\b", re.I)
_YEAR = re.compile(r"^(?:c\.\s*|ca\.\s*|~)?(-?\d{1,4})\s*(BCE|BC|CE|AD)?\s*(?:\([^()]*\))?$", re.I)
_RANGE_LIKE = re.compile(r"\d\s*[-–]\s*\d")
_QID = re.compile(r"\bQ\d+\b")
_LEAD_SPAN = re.compile(r"^\s*(-?\d{1,4})(?:\s*[-–]\s*(-?\d{1,4}))?\b")
# Kinship and succession read one way only; the briefs showed them without direction.
DIRECTED = {"child_of", "parent_of", "succeeded_by", "preceded_by", "mentor_of", "student_of",
            "vassal_of", "suzerain_of", "replaced_by", "split_from", "merged_into"}


def parse_year(text: str) -> tuple[str, int | None]:
    """('year', n), ('clear', None) or ('unclear', None) for a proposed or current year."""
    t = (text or "").strip()
    if t == "" or _CLEAR.match(t):
        return ("clear", None)
    if " or " in t.lower() or _RANGE_LIKE.search(t.lstrip("-~")):
        return ("unclear", None)
    m = _YEAR.match(t)
    if not m:
        return ("unclear", None)
    n = int(m.group(1))
    if (m.group(2) or "").upper() in ("BCE", "BC") and n > 0:
        n = -n
    if n == 0:
        return ("unclear", None)
    return ("year", n)


def first_type(text: str, types: set[str]) -> str | None:
    """The entity type a type proposal names: its first token, if it is a real type."""
    m = re.match(r"\s*([a-z_]+)", text or "")
    return m.group(1) if m and m.group(1) in types else None


def rel_types_in(text: str, rel_types: set[str]) -> list[str]:
    return [w for w in re.findall(r"[a-z_]+", text or "") if w in rel_types]


def parse_place(text: str) -> str | None:
    """'place: Scotland', 'place Bhutan', 'Sardinia (Italy)' -> 'Sardinia'; None for 'clear' or an unclear place.

    A cleared place label would leave the map point unnamed, so clearing is not a place."""
    t = (text or "").strip()
    t = re.sub(r"^place\s*:?\s*", "", t, flags=re.I).strip()
    if not t or _CLEAR.match(t) or re.search(r"[;?/]|\b(or|maybe|check|verify|review|replace)\b", t, re.I):
        return None
    t = re.sub(r"\s*\([^()]*\)", "", t).split(",")[0].strip()
    return t if 0 < len(t) <= 60 else None


def load_proposals() -> list[dict]:
    rows = []
    for f in sorted(CORR.glob("proposals-*.tsv")):
        with f.open(newline="") as fh:
            rows += list(csv.DictReader(fh, delimiter="\t"))
    for i, r in enumerate(rows, 1):
        r["pid"] = f"p{i:04d}"
    return rows


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def files_mentioning(qid: str) -> list[str]:
    pat = re.compile(rf'"{re.escape(qid)}"|-{re.escape(qid.lower())}\.json$')
    hits = []
    for root in FILE_ROOTS:
        if not root.exists():
            continue
        for p in root.rglob("*.json"):
            if pat.search(p.name) or f'"{qid}"' in p.read_text(errors="replace"):
                hits.append(str(p.relative_to(ROOT)))
    return hits


class Planner:
    def __init__(self, conn: psycopg.Connection):
        self.conn = conn
        self.types = {r["v"] for r in conn.execute("SELECT unnest(enum_range(NULL::entity_type))::text AS v")}
        self.rel_types = {r["v"] for r in conn.execute("SELECT unnest(enum_range(NULL::relationship_type))::text AS v")}
        self.outcomes: dict[str, tuple[str, str]] = {}
        self.entity_edits: dict[str, dict] = {}
        self.rel_ops: list[dict] = []
        self.qid_ops: list[dict] = []

    # ── bookkeeping ───────────────────────────────────────────
    def out(self, p: dict, outcome: str, reason: str = "") -> None:
        self.outcomes[p["pid"]] = (outcome, reason)

    def live(self, ids: list[str]) -> dict[str, dict]:
        rows = self.conn.execute(
            """SELECT e.entity_id::text AS id, e.name, e.entity_type::text AS type, e.wikidata_id AS qid,
                      t.start_year, t.end_year, l.location_name AS place
                 FROM entities e
                 LEFT JOIN entity_temporal_ranges t ON t.entity_id = e.entity_id AND t.is_primary
                 LEFT JOIN entity_locations l ON l.entity_id = e.entity_id AND l.is_primary
                WHERE e.entity_id = ANY(%s::uuid[])""", (ids,)).fetchall()
        return {r["id"]: r for r in rows}

    def plan_field(self, p: dict, e: dict, field: str, cur, new) -> None:
        """A guarded single-field edit; several proposals on one entity merge into one edit."""
        live = e[field]
        if live == new:
            return self.out(p, "already")
        if live != cur:
            return self.out(p, "stale", f"live {field} is {live!r}, the writer saw {cur!r}")
        edit = self.entity_edits.setdefault(e["id"], {"entity_id": e["id"], "name": e["name"], "expect": {}, "set": {}, "pids": []})
        if field in edit["set"] and edit["set"][field] != new:
            other = [q for q in edit["pids"] if q != p["pid"]]
            for q in other:
                self.out({"pid": q}, "parked", f"conflicts with {p['pid']} on {field}")
            self.out(p, "parked", f"conflicts with {', '.join(other)} on {field}")
            edit["set"].pop(field)
            edit["expect"].pop(field, None)
            return
        edit["expect"][field] = cur
        edit["set"][field] = new
        edit["pids"].append(p["pid"])
        self.out(p, "planned", f"{field}: {cur!r} -> {new!r}")

    # ── categories ────────────────────────────────────────────
    def plan_dates(self, p: dict, e: dict) -> None:
        fields = [f.strip() for f in p["field"].split("/")]
        curs = p["current"].split("/") if len(fields) == 2 else [p["current"]]
        news = p["proposed"].split("/") if len(fields) == 2 else [p["proposed"]]
        if any(f not in ("start_year", "end_year") for f in fields) or len(curs) != len(fields) or len(news) != len(fields):
            return self.out(p, "parked", "not a start or end year")
        if re.search(r"\bonly if\b|\bif the\b", p.get("note", ""), re.I):
            return self.out(p, "parked", "conditional proposal")
        start, end = e["start_year"], e["end_year"]
        for f, c, n in zip(fields, curs, news):
            ck, cv = parse_year(c)
            nk, nv = parse_year(n)
            if ck == "unclear":
                return self.out(p, "parked", f"current {f} unreadable: {c!r}")
            if nk == "unclear":
                return self.out(p, "parked", f"proposed {f} names no single year: {n!r}")
            if f == "start_year":
                start = nv
            else:
                end = nv
        if start is not None and end is not None and end < start:
            return self.out(p, "parked", f"would end ({end}) before it starts ({start})")
        for f, c, n in zip(fields, curs, news):
            self.plan_field(p, e, f, parse_year(c)[1], parse_year(n)[1])

    def plan_identity(self, p: dict, e: dict) -> None:
        f = p["field"]
        if f in ("start_year", "end_year"):
            return self.plan_dates(p, e)
        if f == "type":
            new = first_type(p["proposed"], self.types)
            if new is None:
                return self.out(p, "parked", f"no entity type named: {p['proposed'][:60]!r}")
            cur = first_type(p["current"], self.types) or p["current"].strip()
            return self.plan_field(p, e, "type", cur, new)
        if f == "name":
            new = p["proposed"].strip()
            if not new or len(new) > 120:
                return self.out(p, "parked", "no name given")
            return self.plan_field(p, e, "name", p["current"].strip(), new)
        if f == "merge":
            return self.out(p, "parked", "merge: needs the duplicate procedure")
        if f == "other" and re.match(r"\s*place\b", p["current"], re.I) or re.match(r"\s*place\b", p["proposed"], re.I):
            new = parse_place(p["proposed"])
            if new is None:
                return self.out(p, "parked", f"no single place named: {p['proposed'][:60]!r}")
            cur = re.sub(r"^place\s*(field)?\s*:?\s*", "", p["current"].strip(), flags=re.I).strip() or None
            if cur is None:          # "place field": the writer saw none or did not quote it
                cur = e["place"]
            return self.plan_field(p, e, "place", cur, new)
        return self.out(p, "parked", "free-form identity note")

    def plan_qid(self, p: dict, e: dict) -> None:
        if p["field"] in ("start_year", "end_year"):
            return self.plan_dates(p, e)
        new = _QID.findall(p["proposed"])
        cur = _QID.findall(p["current"])
        if (len(new) != 1 or not re.match(r"\s*(Q-?id:?\s*)?Q\d+\b", p["proposed"], re.I)
                or re.search(r"verify|to be found|review|check|\?", p["proposed"], re.I)):
            return self.out(p, "parked", "no single verified Q-id named")
        new, cur = new[0], (cur[0] if cur else None)
        if e["qid"] == new:
            return self.out(p, "already")
        if e["qid"] != cur:
            return self.out(p, "stale", f"live Q-id is {e['qid']}, the writer saw {cur}")
        owner = self.conn.execute("SELECT entity_id::text, name FROM entities WHERE wikidata_id = %s", (new,)).fetchone()
        if owner:
            return self.out(p, "parked", f"{new} already belongs to {owner['name']} ({owner['entity_id'][:8]}): a merge, not an update")
        refs = files_mentioning(cur) if cur else []
        if refs:
            return self.out(p, "parked", f"{cur} is referenced in {', '.join(refs[:3])}")
        self.qid_ops.append({"pid": p["pid"], "entity_id": e["id"], "name": e["name"], "from": cur, "to": new})
        self.out(p, "planned", f"wikidata_id: {cur} -> {new}")

    def rel_rows(self, eid: str, types: list[str]) -> list[dict]:
        return self.conn.execute(
            """SELECT r.relationship_id::text AS rid, r.relationship_type::text AS type,
                      r.source_entity_id::text AS src, r.target_entity_id::text AS tgt,
                      r.start_year, r.end_year, coalesce(r.description, '') AS description,
                      s.name AS src_name, t.name AS tgt_name
                 FROM relationships r
                 JOIN entities s ON s.entity_id = r.source_entity_id
                 JOIN entities t ON t.entity_id = r.target_entity_id
                WHERE (r.source_entity_id = %s OR r.target_entity_id = %s)
                  AND r.relationship_type::text = ANY(%s)""", (eid, eid, types)).fetchall()

    def match_rel(self, p: dict, eid: str) -> tuple[list[dict], str | None]:
        """Rows the proposal's `current` describes: the entity, one type, the other entity's name, the year if given."""
        types = rel_types_in(p["current"], self.rel_types)
        if len(set(types)) != 1:
            return [], "current names no single relationship type"
        rows = self.rel_rows(eid, types[:1])
        cur = _norm(p["current"])
        hits = []
        for r in rows:
            other = r["tgt_name"] if r["src"] == eid else r["src_name"]
            if _norm(other) and _norm(other) in cur:
                hits.append((len(other), r))
        if not hits:
            return [], None
        best = max(n for n, _ in hits)
        hits = [r for n, r in hits if n == best]
        m = _LEAD_SPAN.match(p["current"])
        if m and len(hits) > 1:
            y = int(m.group(1))
            hits = [r for r in hits if r["start_year"] == y] or hits
        return hits, None

    def plan_rel(self, p: dict, e: dict) -> None:
        prop = p["proposed"].strip()
        low = prop.lower()
        if re.search(r"\breview\b|keep one|replace with|\bmove\b|retarget|\blink to\b|\bsplit\b", low):
            return self.out(p, "parked", "names no single change (review, retarget or move)")
        rows, err = self.match_rel(p, e["id"])
        if err:
            return self.out(p, "parked", err)
        if not rows:
            return self.out(p, "already", "no matching row left")
        if "duplicate" in low or "listed twice" in p["current"].lower():
            sig = defaultdict(list)
            for r in rows:
                sig[(r["src"], r["tgt"], r["start_year"], r["end_year"])].append(r)
            extra = [r["rid"] for g in sig.values() for r in sorted(g, key=lambda r: -len(r["description"]))[1:]]
            if not extra:
                return self.out(p, "already", "no duplicate left")
            self.rel_ops.append({"pid": p["pid"], "op": "delete", "rids": extra, "why": "duplicate"})
            return self.out(p, "planned", f"delete {len(extra)} duplicate row(s)")
        if len(rows) > 1:
            return self.out(p, "parked", f"{len(rows)} rows match; which one is meant is unclear")
        r = rows[0]
        if low.startswith(("remove", "delete")) or low in ("drop", "(remove)"):
            if re.search(r"\b(claim|text|sentence|wording|description)\b", low):
                return self.out(p, "parked", "about the link's text, not the link")
            alt = low.split(" or ", 1)[1].strip() if " or " in low else None
            if alt is not None and not re.match(r"(re-?point|reattribute|change|move|retarget|replace)", alt):
                return self.out(p, "parked", f"alternatives: remove or {alt[:30]}")
            if r["tgt"] == e["id"] and r["type"] in DIRECTED and r["src"] != r["tgt"]:
                return self.out(p, "parked", f"the brief hid direction; stored as '{r['src_name']} {r['type']} {r['tgt_name']}', "
                                             "which may be right")
            self.rel_ops.append({"pid": p["pid"], "op": "delete", "rids": [r["rid"]], "why": "wrong link"})
            return self.out(p, "planned", f"delete {r['src_name']} {r['type']} {r['tgt_name']}")
        if low.startswith("reverse"):
            body = re.sub(r"^reverse[d]?\s*:?\s*", "", prop, flags=re.I)
            t = rel_types_in(body, {r["type"]})
            if not t:
                return self.out(p, "parked", "reversal does not say which way it should point")
            head = _norm(body.split(t[0], 1)[0])
            if head and _norm(r["src_name"]) in head and _norm(r["tgt_name"]) not in head:
                return self.out(p, "already", "stored direction already matches (the brief hid direction)")
            if head and _norm(r["tgt_name"]) in head and _norm(r["src_name"]) not in head:
                self.rel_ops.append({"pid": p["pid"], "op": "swap", "rids": [r["rid"]], "why": "reversed"})
                return self.out(p, "planned", f"swap to {r['tgt_name']} {r['type']} {r['src_name']}")
            return self.out(p, "parked", "reversal names neither end clearly")
        kind, n = parse_year(prop)
        if kind == "year":
            if r["start_year"] == n:
                return self.out(p, "already")
            end = n if r["end_year"] == r["start_year"] else r["end_year"]   # an open end stays open
            if end is not None and end < n:
                return self.out(p, "parked", f"new start {n} after the link's end {r['end_year']}")
            self.rel_ops.append({"pid": p["pid"], "op": "years", "rids": [r["rid"]], "start": n, "end": end,
                                 "why": f"was {r['start_year']}..{r['end_year']}"})
            return self.out(p, "planned", f"years {r['start_year']}..{r['end_year']} -> {n}..{end}")
        return self.out(p, "parked", f"free-form: {prop[:60]!r}")

    def run(self, props: list[dict]) -> None:
        live = self.live(list({p["entity_id"] for p in props}))
        cat = {"entity_dates": self.plan_dates, "entity_identity": self.plan_identity,
               "wrong_article": self.plan_qid, "relationship": self.plan_rel}
        for p in props:
            e = live.get(p["entity_id"])
            if e is None:
                self.out(p, "gone", "entity no longer exists (merged or deleted)")
                continue
            fn = cat.get(p["category"])
            if fn is None:
                self.out(p, "parked", f"unknown category {p['category']}")
                continue
            if p["category"] == "entity_dates" and p["field"] not in ("start_year", "end_year", "start_year/end_year"):
                self.out(p, "parked", "not an entity start or end year")
                continue
            fn(p, e)
        # Edits whose fields all fell to conflicts carry nothing.
        self.entity_edits = {k: v for k, v in self.entity_edits.items() if v["set"]}


def register(cli: click.Group) -> None:
    @cli.command("corrections-plan")
    @click.option("--out", "out_dir", type=click.Path(file_okay=False), default=None)
    def corrections_plan(out_dir: str | None) -> None:
        """Plan guarded edits from the correction proposals (writes nothing to the DB)."""
        props = load_proposals()
        out = Path(out_dir) if out_dir else CORR / f"plan-{datetime.now():%Y%m%d-%H%M}"
        out.mkdir(parents=True, exist_ok=True)
        with psycopg.connect(dsn(), row_factory=dict_row) as conn:
            pl = Planner(conn)
            pl.run(props)
        field_map = {"start_year": "temporal_start", "end_year": "temporal_end", "type": "entity_type",
                     "place": "location_name", "name": "name"}
        with (out / "entity-edits.jsonl").open("w") as fh:
            for ed in pl.entity_edits.values():
                fh.write(json.dumps({
                    "entity_id": ed["entity_id"], "name": ed["name"], "pids": ed["pids"],
                    "expect": {field_map[k]: v for k, v in ed["expect"].items()},
                    "set": {field_map[k]: v for k, v in ed["set"].items()},
                }, ensure_ascii=False) + "\n")
        (out / "rel-ops.jsonl").write_text("".join(json.dumps(o, ensure_ascii=False) + "\n" for o in pl.rel_ops))
        (out / "qid-ops.jsonl").write_text("".join(json.dumps(o, ensure_ascii=False) + "\n" for o in pl.qid_ops))
        byp = {p["pid"]: p for p in props}
        with (out / "outcomes.tsv").open("w", newline="") as fh:
            w = csv.writer(fh, delimiter="\t")
            w.writerow(["pid", "outcome", "reason", "entity_id", "category", "field", "confidence", "current", "proposed"])
            for pid in sorted(byp):
                o, why = pl.outcomes.get(pid, ("parked", "not handled"))
                p = byp[pid]
                w.writerow([pid, o, why, p["entity_id"], p["category"], p["field"], p["confidence"],
                            p["current"].replace("\t", " "), p["proposed"].replace("\t", " ")])
        counts = defaultdict(int)
        for o, _ in pl.outcomes.values():
            counts[o] += 1
        click.echo(f"{out}: {len(props)} proposals: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
        click.echo(f"  {len(pl.entity_edits)} entity edits, {len(pl.rel_ops)} relationship ops, {len(pl.qid_ops)} Q-id changes")

    @cli.command("corrections-apply-rels")
    @click.argument("plan_dir", type=click.Path(exists=True, file_okay=False))
    @click.option("--apply", "do_apply", is_flag=True, help="Write (default: dry run, rolled back).")
    def corrections_apply_rels(plan_dir: str, do_apply: bool) -> None:
        """Apply the plan's relationship ops and Q-id changes in one transaction, after a backup."""
        d = Path(plan_dir)
        ops = [json.loads(l) for l in (d / "rel-ops.jsonl").read_text().splitlines() if l.strip()]
        qops = [json.loads(l) for l in (d / "qid-ops.jsonl").read_text().splitlines() if l.strip()]
        rids = sorted({r for o in ops for r in o["rids"]})
        with psycopg.connect(dsn(), row_factory=dict_row) as conn:
            backup = {
                "relationships": conn.execute("SELECT * FROM relationships WHERE relationship_id = ANY(%s::uuid[])", (rids,)).fetchall(),
                "geometry_periods": conn.execute("SELECT * FROM geometry_periods WHERE relationship_id = ANY(%s::uuid[])", (rids,)).fetchall(),
                "entities": conn.execute("SELECT entity_id, wikidata_id, attributes FROM entities WHERE entity_id = ANY(%s::uuid[])",
                                         ([o["entity_id"] for o in qops],)).fetchall(),
            }
            (d / "rels-backup.json").write_text(json.dumps(backup, default=str, ensure_ascii=False))
            touched: set[str] = set()
            done = defaultdict(int)
            for o in ops:
                rows = conn.execute("SELECT relationship_id::text AS rid, source_entity_id::text AS src, target_entity_id::text AS tgt, "
                                    "relationship_type::text AS type FROM relationships WHERE relationship_id = ANY(%s::uuid[])",
                                    (o["rids"],)).fetchall()
                for r in rows:
                    touched.update((r["src"], r["tgt"]))
                if o["op"] == "delete":
                    conn.execute("DELETE FROM geometry_periods WHERE relationship_id = ANY(%s::uuid[])", (o["rids"],))
                    conn.execute("DELETE FROM relationships WHERE relationship_id = ANY(%s::uuid[])", (o["rids"],))
                elif o["op"] == "swap":
                    r = rows[0]
                    twin = conn.execute("SELECT 1 FROM relationships WHERE source_entity_id = %s AND target_entity_id = %s "
                                        "AND relationship_type::text = %s", (r["tgt"], r["src"], r["type"])).fetchone()
                    if twin:   # the right direction exists already: this row is the wrong twin
                        conn.execute("DELETE FROM geometry_periods WHERE relationship_id = %s", (r["rid"],))
                        conn.execute("DELETE FROM relationships WHERE relationship_id = %s", (r["rid"],))
                        o["op"] = "delete-twin"
                    else:
                        conn.execute("UPDATE relationships SET source_entity_id = target_entity_id, target_entity_id = source_entity_id "
                                     "WHERE relationship_id = %s", (r["rid"],))
                elif o["op"] == "years":
                    conn.execute("UPDATE relationships SET start_year = %s, end_year = %s, temporal_start = %s, temporal_end = %s "
                                 "WHERE relationship_id = ANY(%s::uuid[])",
                                 (o["start"], o["end"], str(o["start"]), None if o["end"] is None else str(o["end"]), o["rids"]))
                done[o["op"]] += 1
            for q in qops:
                # The image came from the wrong item; the nightly image job fetches the new one.
                conn.execute("UPDATE entities SET wikidata_id = %s, attributes = coalesce(attributes, '{}'::jsonb) - 'media_refs', "
                             "updated_at = now() WHERE entity_id = %s AND wikidata_id IS NOT DISTINCT FROM %s",
                             (q["to"], q["entity_id"], q["from"]))
                touched.add(q["entity_id"])
                done["qid"] += 1
            (d / "timeline-ids.txt").write_text("\n".join(sorted(touched)) + "\n")
            if do_apply:
                conn.commit()
            else:
                conn.rollback()
        click.echo(("APPLIED " if do_apply else "DRY RUN (rolled back) ") + ", ".join(f"{k} {v}" for k, v in sorted(done.items()))
                   + f"; {len(touched)} entities to rebuild (timeline-ids.txt)")
