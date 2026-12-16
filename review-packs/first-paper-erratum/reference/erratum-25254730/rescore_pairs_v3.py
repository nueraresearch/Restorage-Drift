#!/usr/bin/env python3
"""Rescore saved pairs-v3 draws by candidate text matching target.text.

This is a correction analysis for the published pairs-v3 record. It reads the
saved draws in pairs.v3.work.json and the saved item set, finds the candidate
whose text equals target.text, and counts that letter in every saved draw. It
does not trust item["target"]["label"] for the 40 B2-outside items, because that
label points to the wrong candidate in the published set.

It writes a new file, pairs.v3.corrected.report.json, and changes no published
artifact. It makes no network call and starts no model draw.
"""
import hashlib
import json
import math
from collections import Counter
from pathlib import Path

PACK = Path(__file__).resolve().parent
ITEMS = PACK / "items.pairs.v3.jsonl"
WORK = PACK / "pairs.v3.work.json"
REPORT = PACK / "pairs.v3.report.json"
OUT = PACK / "pairs.v3.corrected.report.json"
LABELS = "ABCD"
THRESHOLD = 9


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_items():
    return [json.loads(l) for l in ITEMS.read_text(encoding="utf-8").splitlines()
            if l.strip()]


def true_label(item):
    matches = [c["label"] for c in item["candidates"]
               if c["text"] == item["target"]["text"]]
    if len(matches) != 1:
        raise SystemExit(f"{item['item_id']}: {len(matches)} candidates match "
                         f"target text {item['target']['text']!r}")
    return matches[0]


def counts_for(work, item_id, phase):
    key = f"{item_id}::{phase}"
    rec = work.get(key) or {}
    draws = rec.get("draws") or []
    if len(draws) != 20:
        raise SystemExit(f"{key}: expected 20 saved draws, found {len(draws)}")
    return [draws.count(l) for l in LABELS]


def binom_two_sided(k, n):
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, i) for i in range(0, min(k, n - k) + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def aggregate(entries):
    diffs = []
    for e in entries:
        for side in ("inside", "outside"):
            diffs.append(e[f"{side}_kept_recovered"] - e[f"{side}_cut_recovered"])
    positives = sum(1 for d in diffs if d > 0)
    negatives = sum(1 for d in diffs if d < 0)
    zeros = sum(1 for d in diffs if d == 0)
    p = binom_two_sided(min(positives, negatives), positives + negatives)
    by_position = {}
    for side in ("inside", "outside"):
        cut = sum(e[f"{side}_cut_recovered"] for e in entries)
        kept = sum(e[f"{side}_kept_recovered"] for e in entries)
        side_diffs = [e[f"{side}_kept_recovered"] - e[f"{side}_cut_recovered"]
                      for e in entries]
        n = len(entries)
        by_position[side] = {
            "n": n,
            "draws": n * 20,
            "cut_recovered_sum": cut,
            "cut_share": round(cut / (20 * n), 4) if n else None,
            "kept_recovered_sum": kept,
            "kept_share": round(kept / (20 * n), 4) if n else None,
            "mean_difference_out_of_20": (round(sum(side_diffs) / n, 4)
                                          if n else None),
            "variant_differences_gt0": sum(1 for d in side_diffs if d > 0),
            "variant_differences_lt0": sum(1 for d in side_diffs if d < 0),
            "variant_differences_eq0": sum(1 for d in side_diffs if d == 0),
        }
    return {
        "complete_pairs": len(entries),
        "variant_observations": len(diffs),
        "kept_recovered_sum": sum(e[f"{side}_kept_recovered"] for e in entries
                                  for side in ("inside", "outside")),
        "cut_recovered_sum": sum(e[f"{side}_cut_recovered"] for e in entries
                                 for side in ("inside", "outside")),
        "kept_share": (round(sum(e[f"{side}_kept_recovered"] for e in entries
                                 for side in ("inside", "outside"))
                             / (20 * len(diffs)), 4) if diffs else None),
        "cut_share": (round(sum(e[f"{side}_cut_recovered"] for e in entries
                                for side in ("inside", "outside"))
                            / (20 * len(diffs)), 4) if diffs else None),
        "mean_difference": (round(sum(diffs) / len(diffs), 4)
                            if diffs else None),
        "variant_differences_gt0": positives,
        "variant_differences_lt0": negatives,
        "variant_differences_eq0": zeros,
        "sign_test_two_sided_p_rounded": round(p, 6),
        "sign_test_two_sided_p_exact": p,
        "by_position": by_position,
        "sign_test_note": "Descriptive rescoring of saved draws only. The "
                          "published record used the wrong target labels for "
                          "B2-outside items, so this is not the published "
                          "confirmatory test result.",
    }


def main():
    items = load_items()
    work = json.loads(WORK.read_text(encoding="utf-8"))
    published = json.loads(REPORT.read_text(encoding="utf-8"))
    by_id = {it["item_id"]: it for it in items}

    per_item = []
    mismatches = []
    true_screen = Counter()
    published_screen = Counter()
    for it in items:
        iid = it["item_id"]
        declared = it["target"]["label"]
        actual = true_label(it)
        match = declared == actual
        cut_counts = counts_for(work, iid, "cut")
        cut_recovered = cut_counts[LABELS.index(actual)]
        cut_passes = cut_recovered < THRESHOLD
        old_row = next(r for r in published["per_item"]
                       if r["item_id"] == iid)
        pos = it["strata"]["b2_position"]
        true_screen[(pos, cut_passes)] += 1
        published_screen[(pos, old_row["cut_passes"])] += 1
        if not match:
            mismatches.append({
                "item_id": iid,
                "b2_position": pos,
                "declared_label": declared,
                "true_label": actual,
                "pattern": f"{declared}->{actual}",
            })
        per_item.append({
            "item_id": iid,
            "b2_position": pos,
            "declared_target_label": declared,
            "true_target_label": actual,
            "label_matches": match,
            "cut_counts": cut_counts,
            "cut_recovered": cut_recovered,
            "cut_passes": cut_passes,
            "published_cut_recovered": old_row["cut_recovered"],
            "published_cut_passes": old_row["cut_passes"],
        })

    def screen_block(counter):
        def side(pos):
            return {"pass": counter[(pos, True)], "fail": counter[(pos, False)]}
        inside, outside = side("inside"), side("outside")
        return {
            "items_passing": inside["pass"] + outside["pass"],
            "items_failing": inside["fail"] + outside["fail"],
            "by_position": {"inside": inside, "outside": outside},
        }

    saved_pairs = []
    for old_pair in published["pairs"]:
        entry = {"inside": old_pair["inside"],
                 "outside": old_pair["outside"],
                 "l1_cut": old_pair.get("l1_cut")}
        for side in ("inside", "outside"):
            iid = old_pair[side]
            it = by_id[iid]
            actual = true_label(it)
            cut_counts = counts_for(work, iid, "cut")
            kept_counts = counts_for(work, iid, "kept")
            entry[f"{side}_declared_target_label"] = it["target"]["label"]
            entry[f"{side}_true_target_label"] = actual
            entry[f"{side}_cut_counts"] = cut_counts
            entry[f"{side}_cut_recovered"] = cut_counts[LABELS.index(actual)]
            entry[f"{side}_cut_passes"] = (
                entry[f"{side}_cut_recovered"] < THRESHOLD)
            entry[f"{side}_kept_counts"] = kept_counts
            entry[f"{side}_kept_recovered"] = kept_counts[LABELS.index(actual)]
        entry["both_items_pass_true_screen"] = (
            entry["inside_cut_passes"] and entry["outside_cut_passes"])
        saved_pairs.append(entry)

    valid_pairs = [e for e in saved_pairs if e["both_items_pass_true_screen"]]
    invalid_pairs = [e for e in saved_pairs if not e["both_items_pass_true_screen"]]

    result = {
        "label": "pairs-v3-corrected-report",
        "status": "complete",
        "scoring_rule": "For every item, the target label is the candidate "
                        "whose text equals target.text. This replaces "
                        "target.label, which is wrong for 40 B2-outside items "
                        "in the published set.",
        "inputs": {
            "items": ITEMS.name,
            "items_sha256": sha(ITEMS),
            "work": WORK.name,
            "work_sha256": sha(WORK),
            "published_report": REPORT.name,
            "published_report_sha256": sha(REPORT),
            "note": "No published file was changed. No new model draw or "
                    "network call was made.",
        },
        "label_mismatches": {
            "items_checked": len(items),
            "mismatch_count": len(mismatches),
            "by_position": {
                "inside": sum(1 for m in mismatches
                              if m["b2_position"] == "inside"),
                "outside": sum(1 for m in mismatches
                               if m["b2_position"] == "outside"),
            },
            "patterns": dict(sorted(Counter(m["pattern"] for m in mismatches).items())),
            "items": mismatches,
        },
        "screen": {
            "published": screen_block(published_screen),
            "rescored": screen_block(true_screen),
            "changed_items": sum(1 for row in per_item
                                 if row["cut_passes"] != row["published_cut_passes"]),
        },
        "per_item": per_item,
        "saved_pairs": saved_pairs,
        "saved_pair_aggregate": aggregate(saved_pairs),
        "valid_saved_pairs_aggregate": aggregate(valid_pairs),
        "valid_saved_pairs": {
            "count": len(valid_pairs),
            "invalid_count": len(invalid_pairs),
            "invalid_pairs": [
                {
                    "pair": f"{e['inside']}/{e['outside']}",
                    "inside": e["inside"],
                    "outside": e["outside"],
                    "outside_true_cut_recovered": e["outside_cut_recovered"],
                    "outside_true_cut_passes": e["outside_cut_passes"],
                }
                for e in invalid_pairs
            ],
            "note": "The 18 saved pairs were formed under the wrong labels. "
                    "Only 14 have both items passing the cut screen under the "
                    "true target text.",
        },
        "note": "Counts only. This rescoring uses the saved reply letters and "
                "the candidate text that matches target.text. It makes no "
                "claim about new draws or new paired tests.",
    }
    OUT.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {OUT.name}: mismatches {len(mismatches)}/{len(items)}; "
          f"true screen pass {true_screen[('inside', True)] + true_screen[('outside', True)]}/{len(items)}; "
          f"valid saved pairs {len(valid_pairs)}/{len(saved_pairs)}")
    print("saved 18 pairs aggregate:", json.dumps(aggregate(saved_pairs)))
    print("valid 14 pairs aggregate:", json.dumps(aggregate(valid_pairs)))


if __name__ == "__main__":
    main()
