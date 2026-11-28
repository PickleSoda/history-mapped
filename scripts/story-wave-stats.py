#!/usr/bin/env python3
"""Cost, turns and verdicts of a story wave, from the agents' own transcripts.

    scripts/story-wave-stats.py <dir> … [--label REGEX] [--json]

<dir> is a Claude Code session directory, its `subagents/` folder, or one
workflow run (`subagents/workflows/wf_…`); every `agent-*.meta.json` under it
is read. Per agent type it prints the count, mean turns, mean billed tokens
(input + cache writes + cache reads + output) with the cache-read share, mean
output, and an estimate in dollars at each message's model's list price. Reviewer verdicts are
tallied from the reviewers' structured output or their `verdict=` line, so a
commit message can quote the tally instead of a recount.

Billed tokens are about 90% cache reads, which cost a tenth of an input
token: compare waves in dollars as well as tokens.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

#: USD per million tokens by model family (list prices, 2026-11): input, cache write (5 min), cache read, output.
#: A message is priced by the first family name its model id contains; unknown models at Sonnet's.
PRICES = {
    "fable": {"input": 8.0, "cache_write": 10.0, "cache_read": 0.20, "output": 40.0},
    "opus": {"input": 4.0, "cache_write": 5.0, "cache_read": 0.20, "output": 20.0},
    "sonnet": {"input": 2.0, "cache_write": 2.5, "cache_read": 0.10, "output": 10.0},
    "haiku": {"input": 0.10, "cache_write": 0.125, "cache_read": 0.01, "output": 0.50},
}


def price(model: str | None) -> dict[str, float]:
    return next((p for k, p in PRICES.items() if k in (model or "")), PRICES["sonnet"])
_VERDICT = re.compile(r"verdict[=:]\s*\"?(PASS|FIXED|REDO|ESCALATE|REGATHER)")


def agent_rows(root: Path, label: str | None) -> list[dict]:
    rows = []
    for meta_path in sorted(root.rglob("agent-*.meta.json")):
        meta = json.loads(meta_path.read_text())
        name = meta.get("description") or ""
        if label and not re.search(label, name):
            continue
        usage, seen, turns, verdict, usd = Counter(), set(), 0, None, 0.0
        for line in meta_path.with_name(meta_path.name.replace(".meta.json", ".jsonl")).open():
            rec = json.loads(line)
            if rec.get("type") != "assistant":
                continue
            msg = rec["message"]
            if msg.get("id") not in seen:
                seen.add(msg.get("id"))
                turns += 1
                u = msg.get("usage") or {}
                one = {"input": u.get("input_tokens") or 0, "cache_write": u.get("cache_creation_input_tokens") or 0,
                       "cache_read": u.get("cache_read_input_tokens") or 0, "output": u.get("output_tokens") or 0}
                usage.update(one)
                p = price(msg.get("model") or meta.get("model"))
                usd += sum(one[k] * p[k] / 1e6 for k in one)
            for c in msg.get("content", []):
                if c.get("type") == "tool_use" and c.get("name") == "StructuredOutput":
                    verdict = c.get("input", {}).get("verdict") or verdict
                elif c.get("type") == "text" or (c.get("type") == "tool_use" and c.get("name") == "SubagentHandback"):
                    m = _VERDICT.search(c.get("text") or json.dumps(c.get("input", {})))
                    verdict = m.group(1) if m else verdict
        billed = sum(usage.values())
        rows.append({"type": meta.get("agentType") or "?", "label": name, "model": meta.get("model"), "turns": turns,
                     "billed": billed, "cache_read": usage["cache_read"], "output": usage["output"], "usd": round(usd, 3),
                     "verdict": verdict})
    return rows


def report(rows: list[dict]) -> str:
    by = defaultdict(list)
    for r in rows:
        by[r["type"]].append(r)
    out = [f"{'agent type':<22} {'n':>4} {'turns':>6} {'billed/agent':>13} {'cache %':>8} {'out/agent':>10} {'$/agent':>8} {'$ total':>8}"]
    for t, rs in sorted(by.items()):
        n = len(rs)
        billed = sum(r["billed"] for r in rs)
        out.append(f"{t:<22} {n:>4} {sum(r['turns'] for r in rs) / n:>6.0f} {billed / n / 1e6:>12.2f}M "
                   f"{100 * sum(r['cache_read'] for r in rs) / max(billed, 1):>7.0f}% {sum(r['output'] for r in rs) / n / 1e3:>9.1f}k "
                   f"{sum(r['usd'] for r in rs) / n:>8.2f} {sum(r['usd'] for r in rs):>8.2f}")
    total = sum(r["billed"] for r in rows)
    out.append(f"total: {len(rows)} agents, {total / 1e6:.1f}M billed, ${sum(r['usd'] for r in rows):.2f} at list prices")
    verdicts = Counter((r["type"], r["verdict"]) for r in rows if r["type"].endswith("reviewer"))
    if verdicts:
        out.append("verdicts: " + ", ".join(f"{t.replace('-reviewer', '')} {v or 'none'} {n}" for (t, v), n in sorted(verdicts.items(), key=str)))
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("dirs", nargs="+", type=Path)
    ap.add_argument("--label", help="Only agents whose description matches this regex.")
    ap.add_argument("--json", action="store_true", help="One row per agent.")
    args = ap.parse_args()
    rows = [r for d in args.dirs for r in agent_rows(d, args.label)]
    if not rows:
        sys.exit("no agent-*.meta.json found")
    print(json.dumps(rows, indent=1) if args.json else report(rows))


if __name__ == "__main__":
    main()
