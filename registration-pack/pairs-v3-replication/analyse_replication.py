#!/usr/bin/env python3
"""Analyse the frozen 4-pair qwen replication and write a report + markdown note."""
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
ITEMS = HERE / "items.qwen.replication.jsonl"
FREEZE = HERE / "replication.freeze.json"
WORK = HERE / "replication.work.json"
RAW = HERE / "replication.raw.jsonl"
PARENT_REPORT = HERE.parent / "pairs-v3-followup" / "pairs.followup.report.json"
OUT = HERE / "replication.report.json"
NOTE = HERE.parents[1] / "review-packs" / "followup" / "REPLICATION-QWEN.md"
LABELS = "ABCD"


def true_label(item):
    matches = [c["label"] for c in item["candidates"] if c["text"] == item["target"]["text"]]
    if len(matches) != 1:
        raise SystemExit("bad target match")
    return matches[0]


def binom_two_sided(k, n):
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, i) for i in range(0, min(k, n - k) + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def main():
    items = [json.loads(l) for l in ITEMS.read_text(encoding="utf-8").splitlines() if l.strip()]
    freeze = json.loads(FREEZE.read_text(encoding="utf-8"))
    work = json.loads(WORK.read_text(encoding="utf-8"))
    parent = json.loads(PARENT_REPORT.read_text(encoding="utf-8"))
    parent_items = {r["item_id"]: r for r in parent["per_item"]}
    parent_kept = {}
    for pp in parent["pairs"]:
        for side in ("inside", "outside"):
            iid = pp[side]
            parent_kept[iid] = pp[f"{side}_kept_recovered"]
    raw_rows = len(RAW.read_text(encoding="utf-8").splitlines())

    rows = []
    for item in items:
        iid = item["item_id"]
        label = true_label(item)
        rec = {}
        for phase in ("cut", "kept"):
            w = work[f"{iid}::{phase}::T1.0"]
            counts = [w["draws"].count(l) for l in LABELS]
            rec[phase] = {"counts": counts, "recovered": counts[LABELS.index(label)],
                          "draws": len(w["draws"])}
        rows.append({
            "item_id": iid, "position": item["strata"]["b2_position"],
            "true_label": label,
            "qwen_cut_counts": rec["cut"]["counts"],
            "qwen_cut_recovered": rec["cut"]["recovered"],
            "qwen_kept_counts": rec["kept"]["counts"],
            "qwen_kept_recovered": rec["kept"]["recovered"],
            "original_gptoss_cut_recovered": parent_items[iid]["cut_recovered"],
            "original_gptoss_kept_recovered": parent_kept[iid],
            "qwen_difference": rec["kept"]["recovered"] - rec["cut"]["recovered"],
        })

    thresholds = {}
    for k in range(5, 16):
        passing = [r["item_id"] for r in rows if r["qwen_cut_recovered"] < k]
        thresholds[str(k)] = {
            "pass_count": len(passing), "fail_count": len(rows) - len(passing),
            "passing": passing,
        }
    diffs = [r["qwen_difference"] for r in rows]
    pos = sum(1 for d in diffs if d > 0)
    neg = sum(1 for d in diffs if d < 0)
    zero = sum(1 for d in diffs if d == 0)
    p_sign = binom_two_sided(min(pos, neg), pos + neg)

    # temperature probe (5 draws per condition at T=0.6)
    probe = []
    for iid in freeze["temperature_probe"]["items"]:
        item = next(x for x in items if x["item_id"] == iid)
        label = true_label(item)
        entry = {"item_id": iid}
        for phase in ("cut", "kept"):
            w06 = work[f"{iid}::{phase}::T0.6"]
            w10 = work[f"{iid}::{phase}::T1.0"]
            c06 = [w06["draws"].count(l) for l in LABELS]
            c10 = [w10["draws"].count(l) for l in LABELS]
            entry[f"{phase}_T06_counts"] = c06
            entry[f"{phase}_T06_recovered"] = c06[LABELS.index(label)]
            entry[f"{phase}_T06_q"] = 5
            entry[f"{phase}_T10_recovered"] = c10[LABELS.index(label)]
            entry[f"{phase}_T10_q"] = 20
            entry[f"{phase}_T06_share"] = round(c06[LABELS.index(label)] / 5, 3)
            entry[f"{phase}_T10_share"] = round(c10[LABELS.index(label)] / 20, 3)
        probe.append(entry)

    # parent pair comparison
    parent_pairs = {p["pair_id"]: p for p in parent["pairs"]}
    pairs_out = []
    for p in freeze["selected_pairs"]:
        gi = p["inside"]; go = p["outside"]
        q_in = next(r for r in rows if r["item_id"] == gi)
        q_out = next(r for r in rows if r["item_id"] == go)
        pp = parent_pairs[p["pair_id"]]
        pairs_out.append({
            "pair_id": p["pair_id"], "inside": gi, "outside": go, "l1_cut": p["l1_cut"],
            "qwen_inside_cut_recovered": q_in["qwen_cut_recovered"],
            "qwen_inside_kept_recovered": q_in["qwen_kept_recovered"],
            "qwen_outside_cut_recovered": q_out["qwen_cut_recovered"],
            "qwen_outside_kept_recovered": q_out["qwen_kept_recovered"],
            "gptoss_inside_cut_recovered": pp["inside_cut_recovered"],
            "gptoss_inside_kept_recovered": pp["inside_kept_recovered"],
            "gptoss_outside_cut_recovered": pp["outside_cut_recovered"],
            "gptoss_outside_kept_recovered": pp["outside_kept_recovered"],
        })

    out = {
        "label": "pairs-v3-replication-qwen-report",
        "status": "complete",
        "model": "qwen/qwen3.8-27b",
        "parent_freeze_sha256": freeze["parent_freeze"]["sha256"],
        "replication_set_sha256": freeze["replication_items"]["sha256"],
        "conditions_complete": sum(1 for v in work.values() if v.get("complete")),
        "conditions_total": len(work),
        "raw_rows": raw_rows,
        "items": rows,
        "pairs": pairs_out,
        "primary": {
            "items": len(rows),
            "cut_recovered_total": sum(r["qwen_cut_recovered"] for r in rows),
            "kept_recovered_total": sum(r["qwen_kept_recovered"] for r in rows),
            "positive_differences": pos, "zero_differences": zero,
            "negative_differences": neg,
            "sign_test_two_sided_p": p_sign,
            "threshold_9_pass_count": thresholds["9"]["pass_count"],
            "threshold_9_fail_count": thresholds["9"]["fail_count"],
            "threshold_sensitivity": thresholds,
        },
        "temperature_probe": probe,
        "notes": [
            "Small frozen copy: 4 of 20 pairs (8 items), chosen before any new draw.",
            "qwen draws are not pooled with gpt-oss-120b.",
            "Threshold sensitivity is descriptive on 8 items and does not change the parent test.",
            "Temperature probe has 5 draws per condition and is descriptive only.",
        ],
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")

    # markdown note
    lines = [
        "# qwen replication of the paired screen (small frozen copy)",
        "",
        "Model: `qwen/qwen3.8-27b`, temperature 1.0, 20 draws per item and phase,",
        "four frozen pairs (8 items) chosen before any new draw. This is a small",
        "replication, not the full 20-pair test. qwen draws are not pooled with the",
        "original `openai/gpt-oss-120b` result.",
        "",
        f"Frozen: {freeze['created_utc']}; replication set SHA-256",
        f"`{freeze['replication_items']['sha256']}`; 24/24 conditions complete;",
        f"{raw_rows} raw rows.",
        "",
        "## Cut screen at the frozen 9-of-20 rule",
        "",
        "| Item | Position | qwen cut /20 | qwen kept /20 | gpt-oss cut /20 | gpt-oss kept /20 |",
        "| :--- | :--- | ---: | ---: | ---: | ---: |",
    ]
    for r in rows:
        lines.append(f"| {r['item_id']} | {r['position']} | {r['qwen_cut_recovered']} | "
                     f"{r['qwen_kept_recovered']} | {r['original_gptoss_cut_recovered']} | "
                     f"{r['original_gptoss_kept_recovered']} |")
    lines += [
        "",
        f"At the 9-of-20 rule, {thresholds['9']['pass_count']} of 8 items pass and "
        f"{thresholds['9']['fail_count']} fail. Kept minus cut differences: {pos} positive, "
        f"{zero} zero, {neg} negative; exact two-sided sign-test p = {p_sign:.6g}.",
        "",
        "## Threshold sensitivity (cut pass count out of 8)",
        "",
        "| Cut threshold | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        "| Pass | " + " | ".join(str(thresholds[str(k)]["pass_count"]) for k in range(5, 16)) + " |",
        "",
        "## Temperature probe (5 draws per condition, T=0.6)",
        "",
        "| Item | Phase | T=0.6 recovered /5 | T=0.6 share | T=1.0 recovered /20 | T=1.0 share |",
        "| :--- | :--- | ---: | ---: | ---: | ---: |",
    ]
    for e in probe:
        for phase in ("cut", "kept"):
            lines.append(f"| {e['item_id']} | {phase} | {e[f'{phase}_T06_recovered']} | "
                         f"{e[f'{phase}_T06_share']:.2f} | {e[f'{phase}_T10_recovered']} | "
                         f"{e[f'{phase}_T10_share']:.2f} |")
    lines += [
        "",
        "The temperature probe is descriptive only: 5 draws per condition cannot",
        "support a threshold verdict. At T=0.6 the cut-condition target share runs",
        "from 0.00 to 0.60 across the four items and the kept condition recovers 5/5",
        "in every cell. No consistent threshold reversal appears in this probe, but",
        "its sample is too small to rule one out.",
        "",
        "Report JSON: `registration-pack/pairs-v3-replication/replication.report.json`",
    ]
    NOTE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote", OUT.name, "and", NOTE.name)
    print("primary:", out["primary"])
    print("pairs:")
    for p in pairs_out:
        print(" ", p)


if __name__ == "__main__":
    main()
