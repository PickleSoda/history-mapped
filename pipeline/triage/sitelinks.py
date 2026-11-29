"""Wikipedia sitelink counts for entities the bulk import did not bring (the
bulk rows carry theirs in attributes._bulk.sitelinks). Cached in
output/triage/sitelinks.json, so a rerun only asks for new Q-ids."""
from __future__ import annotations

import json
from pathlib import Path

from pipeline.bulk.wdqs import Client

BATCH = 400


def fetch(qids: list[str], cache: Path) -> dict[str, int]:
    known: dict[str, int] = json.loads(cache.read_text()) if cache.exists() else {}
    todo = sorted({q for q in qids if q not in known})
    client = Client(min_interval=1.0)
    for i in range(0, len(todo), BATCH):
        chunk = todo[i:i + BATCH]
        values = " ".join(f"wd:{q}" for q in chunk)
        rows = client.sparql(f"SELECT ?item ?sl WHERE {{ VALUES ?item {{ {values} }} OPTIONAL {{ ?item wikibase:sitelinks ?sl . }} }}")
        for r in rows:
            qid = r["item"]["value"].rsplit("/", 1)[-1]
            known[qid] = int(r.get("sl", {}).get("value", 0) or 0)
        for q in chunk:
            known.setdefault(q, 0)  # deleted or redirected items
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps(known))
        print(f"sitelinks: {min(i + BATCH, len(todo))}/{len(todo)}", flush=True)
    return known
