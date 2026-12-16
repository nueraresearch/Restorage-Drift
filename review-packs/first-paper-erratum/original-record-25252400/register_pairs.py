#!/usr/bin/env python3
"""Register the paired-phase design before the first model call.

Writes pairs.v3.freeze.json: the set digest, the qualifying rule, the pairing
rule, the draws per item, the model, the code digests, and a UTC timestamp. It
refuses to overwrite an existing freeze, and it records how many model calls the
work files already hold, so a freeze written after calls would show it.

Usage: python3 registration-pack/register_pairs.py
"""
import hashlib
import json
import os
import time
from pathlib import Path

PACK = Path(__file__).resolve().parent
SET = PACK / "items.pairs.v3.jsonl"
MANIFEST = PACK / "items.pairs.v3.manifest.json"
FREEZE = PACK / "pairs.v3.freeze.json"
WORK = PACK / "pairs.v3.work.json"
RAW = PACK / "pairs.v3.raw.jsonl"
RUNNER = PACK / "run_pairs.py"
BUILDER = PACK / "make_pairs_set.py"
BASE_RECORD = 25101790


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if FREEZE.exists():
        raise SystemExit(f"{FREEZE.name} already exists; the design is frozen once")
    manifest = json.loads(MANIFEST.read_text())
    if sha(SET) != manifest["set_sha256"]:
        raise SystemExit("the set does not match its manifest digest")
    calls = 0
    if RAW.exists():
        calls = sum(1 for line in RAW.read_text().splitlines() if line.strip())
    freeze = {
        "label": "pairs-v3-freeze",
        "status": "registered before the first call",
        "registered_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "calls_before_freeze": calls,
        "set": SET.name,
        "set_sha256": sha(SET),
        "set_bytes": SET.stat().st_size,
        "items": manifest["records"],
        "inside": manifest["inside"],
        "outside": manifest["outside"],
        "pairs_planned": 20,
        "pairs_at_freeze": 0,
        "pair_id_at_freeze": None,
        "draws_per_item": 20,
        "threshold": 9,
        "rule": "an item qualifies when the model chooses the target answer fewer "
                "than 9 times in 20 draws on the cut text, with all 20 replies "
                "carrying a letter",
        "conditions": {
            "cut": "the passage without the target sentence; the screening and "
                   "qualifying condition",
            "kept": "the same passage with the target sentence restored; the "
                    "comparison condition",
        },
        "pairing": "both items qualify; one B2-inside and one B2-outside; same "
                   "stratum; greedy on the L1 distance between the cut-text answer "
                   "distributions; ties broken on item ids",
        "model": "openai/gpt-oss-120b",
        "model_policy": "one model string on every draw; no pooling with qwen",
        "temperature": 1.0,
        "max_tokens": 1024,
        "reasoning_effort": "low",
        "no_change_rule": "no item is added, dropped, redrawn or reworded to reach "
                          "the pair count after this file is written",
        "note": os.environ.get("NOTE", "").strip(),
        "code": {"run_pairs.py": sha(RUNNER), "make_pairs_set.py": sha(BUILDER)},
        "studies": {"screening_phase_record": BASE_RECORD,
                    "screening_phase_doi": "10.5281/zenodo.25101790"},
    }
    FREEZE.write_text(json.dumps(freeze, indent=1) + "\n", encoding="utf-8")
    print("registered:", freeze["label"], freeze["registered_utc"])
    print("set:", freeze["set_sha256"][:16], "| items", freeze["items"],
          "| calls before freeze", calls)
    print("rule:", freeze["draws_per_item"], "draws, threshold", freeze["threshold"])


if __name__ == "__main__":
    main()
