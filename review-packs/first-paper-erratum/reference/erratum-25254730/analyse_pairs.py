#!/usr/bin/env python3
"""Analyse the paired phase and write the report.

Reads the registered set, the work file and the freeze. Computes:
  * the cut-text screen: per item counts, recovered target, pass/fail at <9 of 20
  * the pairs: greedy on the L1 distance between cut-text answer distributions,
    one B2-inside and one B2-outside, both qualifying
  * per pair, the target recoveries for both variants (cut and kept)
  * aggregate counts and an exact sign test on the within-pair differences

Writes pairs.v3.report.json. Refuses to write a complete report when any
registered item or condition is missing; the gaps are listed in the report as
function of what is actually present.

Usage: python3 registration-pack/analyse_pairs.py
"""
import json
import math
from collections import Counter
from pathlib import Path

PACK = Path(__file__).resolve().parent
SET = PACK / "items.pairs.v3.jsonl"
WORK = PACK / "pairs.v3.work.json"
FREEZE = PACK / "pairs.v3.freeze.json"
RAW = PACK / "pairs.v3.raw.jsonl"
REPORT = PACK / "pairs.v3.report.json"
LABELS = "ABCD"
THRESHOLD = 9


def load():
    items = [json.loads(l) for l in SET.read_text(encoding="utf-8").splitlines()
             if l.strip()]
    work = json.loads(WORK.read_text()) if WORK.exists() else {}
    freeze = json.loads(FREEZE.read_text())
    raw = [json.loads(l) for l in RAW.read_text(encoding="utf-8").splitlines()
           if l.strip()] if RAW.exists() else []
    return items, work, freeze, raw


def l1(a, b):
    return sum(abs(x - y) for x, y in zip(a, b))


def greedy(pool, dist):
    inside = [i for i in pool if i["strata"]["b2_position"] == "inside"]
    outside = [i for i in pool if i["strata"]["b2_position"] == "outside"]
    pairs = []
    while inside and outside:
        best = None
        for a in inside:
            for b in outside:
                key = (round(l1(dist[a["item_id"]], dist[b["item_id"]]), 12),
                       a["item_id"], b["item_id"])
                if best is None or key < best[0]:
                    best = (key, a, b)
        _, a, b = best
        pairs.append((a, b, best[0][0]))
        inside.remove(a)
        outside.remove(b)
    return pairs, inside + outside


def binom_two_sided(k, n):
    """Exact two-sided sign test at p = 1/2."""
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, i) for i in range(0, min(k, n - k) + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def main():
    items, work, freeze, raw = load()
    rows, missing = [], []
    dist = {}
    for item in items:
        rec = work.get(f"{item['item_id']}::cut", {})
        draws = rec.get("draws") or []
        if len(draws) < 20:
            missing.append({"item_id": item["item_id"], "phase": "cut",
                            "draws": len(draws)})
            continue
        counts = [draws.count(l) for l in LABELS]
        target = item["target"]["label"]
        recovered = counts[LABELS.index(target)]
        dist[item["item_id"]] = [c / 20 for c in counts]
        rows.append({"item_id": item["item_id"],
                     "b2_position": item["strata"]["b2_position"],
                     "target_label": target, "cut_counts": counts,
                     "cut_recovered": recovered,
                     "cut_passes": recovered < THRESHOLD})
    passing = [i for i in items if i["item_id"] in dist
               and next(r for r in rows if r["item_id"] == i["item_id"])["cut_passes"]]
    pairs, unpaired = greedy(passing, dist)

    paired = []
    missing_kept = []
    for a, b, d in pairs:
        entry = {"inside": a["item_id"], "outside": b["item_id"], "l1_cut": round(d, 6)}
        for side, item in (("inside", a), ("outside", b)):
            iid = item["item_id"]
            row = next(r for r in rows if r["item_id"] == iid)
            entry[f"{side}_cut_recovered"] = row["cut_recovered"]
            rec = work.get(f"{iid}::kept", {})
            draws = rec.get("draws") or []
            if len(draws) < 20:
                entry[f"{side}_kept_recovered"] = None
                missing_kept.append({"item_id": iid, "phase": "kept",
                                     "draws": len(draws)})
                continue
            counts = [draws.count(l) for l in LABELS]
            entry[f"{side}_kept_counts"] = counts
            entry[f"{side}_kept_recovered"] = counts[LABELS.index(item["target"]["label"])]
        paired.append(entry)

    complete_pairs = [p for p in paired
                      if p["inside_kept_recovered"] is not None
                      and p["outside_kept_recovered"] is not None]
    diffs = []
    for p in complete_pairs:
        for side in ("inside", "outside"):
            diffs.append(p[f"{side}_kept_recovered"] - p[f"{side}_cut_recovered"])
    positives = sum(1 for d in diffs if d > 0)
    negatives = sum(1 for d in diffs if d < 0)
    zeros = sum(1 for d in diffs if d == 0)

    models = Counter(r.get("model") for r in raw)
    report = {
        "label": "pairs-v3-report",
        "status": "complete" if not missing and not missing_kept else "incomplete",
        "set": SET.name,
        "set_sha256": freeze["set_sha256"],
        "freeze": FREEZE.name,
        "registered_utc": freeze["registered_utc"],
        "q": 20,
        "threshold": THRESHOLD,
        "rule": freeze["rule"],
        "screening_phase": "cut text",
        "comparison_phase": "kept text",
        "items_total": len(items),
        "items_measured_cut": len(rows),
        "items_passing_cut": len(passing),
        "items_failing_cut": len(rows) - len(passing),
        "pairs_planned": freeze["pairs_planned"],
        "pairs_formed": len(pairs),
        "pairs_complete": len(complete_pairs),
        "unpaired_passing": [i["item_id"] for i in unpaired],
        "missing": missing,
        "missing_kept": missing_kept,
        "models": dict(models),
        "raw_rows": len(raw),
        "per_item": rows,
        "pairs": paired,
        "aggregate": {
            "complete_pairs": len(complete_pairs),
            "variant_observations": len(diffs),
            "kept_recovered_sum": sum(p[f"{s}_kept_recovered"] for p in complete_pairs
                                      for s in ("inside", "outside")),
            "cut_recovered_sum": sum(p[f"{s}_cut_recovered"] for p in complete_pairs
                                     for s in ("inside", "outside")),
            "kept_share": round(sum(p[f"{s}_kept_recovered"] for p in complete_pairs
                                    for s in ("inside", "outside"))
                                / (20 * len(diffs)), 4) if diffs else None,
            "cut_share": round(sum(p[f"{s}_cut_recovered"] for p in complete_pairs
                                   for s in ("inside", "outside"))
                               / (20 * len(diffs)), 4) if diffs else None,
            "mean_difference": round(sum(diffs) / len(diffs), 4) if diffs else None,
            "variant_differences_gt0": positives,
            "variant_differences_lt0": negatives,
            "variant_differences_eq0": zeros,
            "sign_test_two_sided_p": round(binom_two_sided(
                min(positives, negatives), positives + negatives), 6),
        },
        "note": "Counts only. No claim about what the model knows beyond these "
                "per-item and per-pair recoveries.",
    }
    REPORT.write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")
    print(f"status {report['status']}: {len(rows)}/{len(items)} cut measured, "
          f"{len(passing)} pass, {len(pairs)} pairs, {len(complete_pairs)} complete")
    if missing:
        print("missing cut:", missing[:5])
    if missing_kept:
        print("missing kept:", missing_kept[:5])
    print("aggregate:", json.dumps(report["aggregate"]))


if __name__ == "__main__":
    main()
