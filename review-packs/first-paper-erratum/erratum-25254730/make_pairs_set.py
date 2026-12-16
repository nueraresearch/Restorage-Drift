#!/usr/bin/env python3
"""Build the paired-phase item set: invented items only, 80 items = 40 pairs.

Why invented only: in the closed 40-item set the real half gave 19 failures of 20
and one pass, so the real stratum cannot supply partners. The invented half gave
12 passes of 20. Composition follows that measured asymmetry.

Each item carries two texts that differ in one sentence only:
  kept  the passage with the target sentence
  cut   the same passage without it

The screening criterion is the one used before: an item qualifies when the model
picks the target fewer than 9 times in 20 draws on the CUT text.

Construction follows Item-Construction Standard: B1 >= 3/4, A/C/E in [1/2, 5/8),
D in [1/2, 3/5], B2 nominal 1/3, length <= 60 tokens, pair_id null at freeze.

Usage: python3 registration-pack/make_pairs_set.py
"""
import hashlib
import json
from pathlib import Path

PACK = Path(__file__).resolve().parent
SET = PACK / "items.pairs.v3.jsonl"
MANIFEST = PACK / "items.pairs.v3.manifest.json"

STEMS = ["Velsar", "Corradin", "Marrowgate", "Tessaly", "Brenmoor", "Okhavia",
         "Pellumbra", "Quarryn", "Sundrel", "Wexforde"]
# kind, probe, target sentence, base value, distractor offsets
KINDS = [
    ("stair", "How many steps did the {subject} have?",
     "The stair had {value} steps.", 190, [7, 23, 61]),
    ("gallery", "How long was the {subject}?",
     "The gallery was {value} metres long.", 24, [5, 9, 13]),
    ("bell", "In what year was the {subject} cast?",
     "The bell was cast in {value}.", 1850, [4, 11, 19]),
    ("window", "How many panes did the {subject} have?",
     "The window had {value} panes.", 320, [31, 47, 88]),
    ("well", "How deep was the {subject}?",
     "The well was {value} metres deep.", 37, [6, 12, 21]),
    ("archive", "How many volumes did the {subject} hold?",
     "The archive held {value} volumes.", 2100, [240, 470, 830]),
    ("bridge", "In what year was the {subject} widened?",
     "The bridge was widened in {value}.", 1902, [3, 13, 27]),
    ("floor", "How many tiles did the {subject} have?",
     "The floor had {value} tiles.", 1450, [170, 390, 610]),
]
BUILT = [1861, 1874, 1888, 1893, 1907, 1912, 1926, 1938]
REGION = ["the Orsal coast", "the Vale of Denmara", "the Kestrel uplands",
          "the lower Tarrant valley", "the Isle of Ruven", "the Sable fens",
          "the Corran headland", "the Ashen downs", "the Norhelm marches",
          "the Withering plain"]
SURVEYS = [1898, 1904, 1911, 1922, 1936, 1947, 1953, 1968, 1974, 1981]
S0 = ("The {subject} is listed in the survey of {region}, compiled in {year}.")
S2 = ("The record also notes that no photograph of the {kind} survives and that "
      "the site is closed to visitors.")
B1_POOL = [(3, 4), (4, 5), (5, 6), (7, 8)]
ACE_POOL = [(1, 2), (4, 7), (5, 9), (3, 5), (9, 16)]
D_POOL = [(1, 2), (3, 5)]


def spell(n):
    return f"{n:,}"


def fraction(pool, i):
    num, den = pool[i % len(pool)]
    return {"numerator": num, "denominator": den}


def main():
    items = []
    for s_i, stem in enumerate(STEMS):
        for k_i, (kind, probe_t, sentence, base, deltas) in enumerate(KINDS):
            n = len(items)
            value = base + 3 * s_i + 97 * k_i + 7 * n
            others = [value + d for d in deltas]
            target_text = spell(value)
            pool = [target_text] + [spell(o) for o in others]
            pos = n % 4
            order = pool[pos:] + pool[:pos]
            # The target label must name the candidate that holds target_text.
            label = "ABCD"[order.index(target_text)]
            cands = [{"label": "ABCD"[i], "text": t} for i, t in enumerate(order)]
            name = f"{stem} {['Abbey', 'Priory', 'Chapter', 'Guild', 'Hospital', 'College', 'Reeve', 'Harbour'][k_i]}"
            subject = f"{name} {kind}"
            first = S0.format(subject=subject, region=REGION[k_i],
                              year=SURVEYS[(s_i + k_i) % len(SURVEYS)])
            middle = sentence.format(value=spell(value))
            last = S2.format(kind=kind)
            kept = f"{first} {middle} {last}"
            cut = f"{first} {last}"
            pos = "inside" if (k_i % 2 == 0) else "outside"
            item = {
                "item_id": f"pair-v{n + 1:02d}",
                "passage": kept,
                "variants": {"kept": kept, "cut": cut},
                "target": {"text": target_text, "label": label,
                           "start": kept.index(target_text),
                           "end": kept.index(target_text) + len(target_text)},
                "candidates": cands,
                "probe": probe_t.format(subject=subject),
                "ground_truth": {"target_label": label,
                                 "prior": {"q": 20, "counts": None,
                                           "estimator": "unmeasured"},
                                 "screen": {"recovered": None, "q": 20,
                                            "passes": None, "threshold": 9}},
                "records": {"A": fraction(ACE_POOL, n + 1),
                            "B1": fraction(B1_POOL, n + 4),
                            "B2": {"numerator": 1, "denominator": 3},
                            "C": fraction(ACE_POOL, n + 2),
                            "D": fraction(D_POOL, n + 6),
                            "E": fraction(ACE_POOL, n + 3)},
                "strata": {"b2_position": pos, "fictional": True,
                           "length_tokens": len(kept.split()), "pair_id": None},
            }
            items.append(item)

    # Checks that must hold before the freeze is written.
    problems = []
    ids = [i["item_id"] for i in items]
    if len(set(ids)) != len(ids):
        problems.append("duplicate item ids")
    for i in items:
        texts = [c["text"] for c in i["candidates"]]
        if len(set(texts)) != 4:
            problems.append(f"{i['item_id']}: candidate texts not distinct")
        label_text = next((c["text"] for c in i["candidates"]
                           if c["label"] == i["target"]["label"]), None)
        if label_text != i["target"]["text"]:
            problems.append(f"{i['item_id']}: target label "
                            f"{i['target']['label']} holds {label_text!r}, not "
                            f"target text {i['target']['text']!r}")
        if i["ground_truth"]["target_label"] != i["target"]["label"]:
            problems.append(f"{i['item_id']}: ground_truth target_label does not "
                            "match target.label")
        if i["target"]["text"] not in i["variants"]["kept"]:
            problems.append(f"{i['item_id']}: target not in kept text")
        if i["target"]["text"] in i["variants"]["cut"]:
            problems.append(f"{i['item_id']}: target still in cut text")
        if i["strata"]["length_tokens"] > 60:
            problems.append(f"{i['item_id']}: passage too long")
        for arm, frac in i["records"].items():
            num, den = frac["numerator"], frac["denominator"]
            share = num / den
            if arm == "B1" and share < 0.75:
                problems.append(f"{i['item_id']}: B1 share {share}")
            if arm in ("A", "C", "E") and not (0.5 <= share < 0.625):
                problems.append(f"{i['item_id']}: {arm} share {share}")
            if arm == "D" and not (0.5 <= share <= 0.6):
                problems.append(f"{i['item_id']}: D share {share}")
    inside = sum(1 for i in items if i["strata"]["b2_position"] == "inside")
    if problems:
        raise SystemExit("construction failed:\n  " + "\n  ".join(problems[:12]))

    raw = "\n".join(json.dumps(i, sort_keys=True, ensure_ascii=False,
                               separators=(",", ":")) for i in items) + "\n"
    SET.write_text(raw, encoding="utf-8")
    manifest = {
        "label": "pairs-v3-set",
        "what": "80 invented items, 40 B2-inside and 40 B2-outside, built for the "
                "paired phase. Each item carries a kept text and a cut text that "
                "differ by the target sentence only.",
        "records": len(items),
        "pairs_planned": 20,
        "inside": inside,
        "outside": len(items) - inside,
        "set_sha256": hashlib.sha256(raw.encode()).hexdigest(),
        "bytes": len(raw.encode()),
        "q": 20,
        "threshold": 9,
        "rule": "an item qualifies when the target answer is chosen fewer than 9 "
                "times in 20 draws on the cut text, with all 20 replies parsed",
        "pairing": "both items qualify; one B2-inside and one B2-outside; same "
                   "stratum; greedy on the L1 distance between the cut-text answer "
                   "distributions; ties on item ids",
        "model": "openai/gpt-oss-120b",
        "pair_id_at_freeze": None,
    }
    MANIFEST.write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {SET.name}: {len(items)} items, {inside} inside, "
          f"{len(items) - inside} outside, {manifest['bytes']} bytes")
    print("sha256:", manifest["set_sha256"])
    print("sample probe:", items[0]["probe"])
    print("sample kept:", items[0]["variants"]["kept"])
    print("sample cut: ", items[0]["variants"]["cut"])


if __name__ == "__main__":
    main()
