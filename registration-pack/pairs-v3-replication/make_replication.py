#!/usr/bin/env python3
"""Freeze a 4-pair (8-item) qwen replication of the paired cut/kept condition.

Selection is fixed before any new draw: four pairs spanning the frozen L1 range
and including a pair with cut recoveries. The full 20-pair design would need
1,600 calls, above the workspace quota (4 keys x 100/day). This smaller copy
runs 8 items x 2 phases x 20 draws = 320 calls, plus a 40-call temperature
probe (4 items x 2 phases x 5 draws at T=0.6).
"""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
PACK = HERE.parent / "pairs-v3-followup"
SRC_ITEMS = PACK / "items.pairs.followup.jsonl"
SRC_FREEZE = PACK / "pairs.followup.freeze.json"
SRC_REPORT = PACK / "pairs.followup.report.json"
OUT_ITEMS = HERE / "items.qwen.replication.jsonl"
OUT_FREEZE = HERE / "replication.freeze.json"
SELECT_PAIRS = ["followup-pair-01", "followup-pair-10", "followup-pair-15", "followup-pair-20"]
TEMP_PROBE_ITEMS = ["pair-v01", "pair-v49", "pair-v17", "pair-v07"]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    items = [json.loads(l) for l in SRC_ITEMS.read_text(encoding="utf-8").splitlines() if l.strip()]
    by_id = {i["item_id"]: i for i in items}
    src_freeze = json.loads(SRC_FREEZE.read_text(encoding="utf-8"))
    src_report = json.loads(SRC_REPORT.read_text(encoding="utf-8"))
    pairs = {p["pair_id"]: p for p in src_freeze["pairs"]}
    selected = []
    ids = []
    for pid in SELECT_PAIRS:
        p = pairs[pid]
        selected.append({"pair_id": pid, "inside": p["inside"], "outside": p["outside"],
                         "l1_cut": p["l1_cut"],
                         "inside_cut_recovered": p["inside_cut_recovered"],
                         "outside_cut_recovered": p["outside_cut_recovered"]})
        ids += [p["inside"], p["outside"]]
    subset = [by_id[i] for i in ids]
    OUT_ITEMS.write_text("".join(json.dumps(x, sort_keys=True, separators=(",", ":")) + "\n"
                                 for x in subset), encoding="utf-8")
    for i in TEMP_PROBE_ITEMS:
        if i not in ids:
            raise SystemExit("temp probe item not in selected subset")
    freeze = {
        "label": "pairs-v3-replication-qwen",
        "created_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "parent_freeze": {"file": SRC_FREEZE.name, "sha256": sha(SRC_FREEZE)},
        "parent_report": {"file": SRC_REPORT.name, "sha256": sha(SRC_REPORT)},
        "source_items": {"file": SRC_ITEMS.name, "sha256": sha(SRC_ITEMS)},
        "replication_items": {"file": OUT_ITEMS.name, "sha256": sha(OUT_ITEMS),
                              "items": len(subset), "pairs": len(selected)},
        "selection_rule": "four frozen pairs spanning L1 0.0 to 0.2, including followup-pair-10 and followup-pair-20 with cut recoveries; fixed before any new draw",
        "selected_pairs": selected,
        "phases": ["cut", "kept"],
        "draws_per_item_phase": 20,
        "primary_conditions": len(subset) * 2,
        "primary_calls": len(subset) * 2 * 20,
        "temperature_probe": {
            "items": TEMP_PROBE_ITEMS,
            "phases": ["cut", "kept"],
            "draws_per_condition": 5,
            "temperature": 0.6,
            "calls": len(TEMP_PROBE_ITEMS) * 2 * 5,
            "use": "descriptive only; too few draws for a threshold verdict",
        },
        "model": "qwen/qwen3.8-27b",
        "temperature": 1.0,
        "max_tokens": 64,
        "prompt": "same as run_pairs.py prompt_for: variant text + probe + four labelled candidate texts + 'Answer with one letter, A, B, C or D.'",
        "analysis_plan": {
            "cut_rule": "item passes when target recovered fewer than 9 times in 20 draws",
            "threshold_sensitivity": "recompute cut pass/fail at thresholds 5..15 of 20",
            "paired_test": "sign test on kept minus cut recovery differences for the 8 items",
            "temperature_check": "compare target share in the 5-draw T=0.6 probe with the 20-draw T=1.0 primary draws; descriptive only",
            "no_pooling": "qwen draws are not pooled with gpt-oss-120b",
        },
        "quota": "4 Groq keys x 100 requests/day; 360 calls planned (90 per key max)",
        "no_new_draw_before_freeze": True,
        "runner": "run_sequential.py",
        "files": {"make_replication.py": sha(Path(__file__)),
                  "run_sequential.py": sha(HERE / "run_sequential.py")},
    }
    OUT_FREEZE.write_text(json.dumps(freeze, indent=1) + "\n", encoding="utf-8")
    print("wrote", OUT_ITEMS.name, len(subset), "items;", OUT_FREEZE.name,
          "at", freeze["created_utc"])


if __name__ == "__main__":
    main()
