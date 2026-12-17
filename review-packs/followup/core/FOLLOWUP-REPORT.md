# Completed report: corrected paired confirmatory follow-up (pairs-v3-followup)

Report status: **COMPLETE**. Filled from `pairs.followup.report.json` (status `complete`) after all draws finished.

Date: 2026-12-17. Version: `pairs-v3-followup-report`.

This report completes the frozen follow-up registered as record 25257889 (DOI
`10.5281/zenodo.25257889`, version `pairs-v3-followup`). It links to published
record 25252400 (`pairs-v3`, DOI `10.5281/zenodo.25252400`), erratum record
25254730 (DOI `10.5281/zenodo.25254730`), and screening-phase record 25101790
(DOI `10.5281/zenodo.25101790`). The frozen design, the erratum, and the older
records must remain unchanged.

## 1. Summary

This is the completed corrected paired confirmatory follow-up. It uses the
frozen set of 80 items and the frozen 20 pairs. It reuses the saved cut screen
from record 25252400 and the saved kept draws for 9 paired items. It adds the
missing kept draws under the frozen model and rule. No item, pair, label, rule,
model, or analysis was changed after the freeze.

- Kept recovery: 800 / 800 variant draws
  (100.00%, share 1.0000).
- Cut recovery: 12 / 800 variant draws
  (1.50%, share 0.0150).
- Mean paired difference (kept minus cut): 19.7000 of 20 draws.
- Pairwise difference counts: 40 positive, 0 negative,
  0 zero (40 nonzero differences).
- Primary test: exact two-sided sign test p = 0.000000
  (exact value 1.8189894035458565e-12).

Across the 20 frozen pairs (40 item differences), kept recovery was 800 / 800 (100.00%) and cut recovery was 12 / 800 (1.50%). The mean difference (kept minus cut) was 19.7000 of 20 draws. The exact two-sided sign test gave p = 0.000000 on 40 nonzero differences. This report completes the frozen follow-up without changing any earlier record.

## 2. Frozen design

- Corrected item set: 80 items, 40 B2-inside and 40 B2-outside.
- Target label rule: the target label is the label of the candidate whose text
  equals `target.text`. The fixed builder corrected 40 B2-outside labels.
- Pairs: 20 pairs frozen before any new kept draw, each with one B2-inside item
  and one B2-outside item. Both items pass the true cut screen. Pairing used the
  greedy rule on the L1 distance between cut-text answer distributions, with
  ties on item IDs.
- Cut screen: reused saved cut draws from record 25252400 for all 80 items
  (1,600 draws). No new cut draw was made.
- Kept draws: reused saved kept draws for 9 paired items (180 draws). The other
  31 paired items needed 620 new kept draws (20 each). Total kept draws after
  completion: 800. Total draws after completion: 2,400.
- Model: `openai/gpt-oss-120b`, temperature 1.0, max 1024 tokens, reasoning
  effort low.
- Rule: an item qualifies on the cut screen when the model chooses the target
  answer fewer than 9 times in 20 draws. Kept draws use the same candidate order
  and true label rule.
- Primary test fixed in the freeze: exact two-sided sign test at p = 1/2 on the
  40 item differences (kept minus cut), excluding zero differences from the test
  count, as in the original analysis.

## 3. Data completion and integrity

- Cut conditions complete: 80 of 80 items.
- Paired kept conditions complete: 40 of 40.
- New kept draws completed: 620 of 620.
- Complete frozen pairs: 20 of 20.
- Raw rows: 2400 total = 1600 cut + 800 kept.
- Models in raw rows: openai/gpt-oss-120b: 2400.
- Missing cut conditions: none.
- Missing kept conditions: none.

## 4. Cut screen result

- True cut screen: 75 pass and 5 fail.
- B2-inside: 39 pass and 1 fail.
- B2-outside: 36 pass and 4 fail.

## 5. Primary paired result

The primary analysis uses all 20 complete pairs. Each pair gives
two item differences, for 40 variant observations.

| Measure | Result |
| :-- | --: |
| Kept recovered sum | 800 / 800 (100.00%) |
| Cut recovered sum | 12 / 800 (1.50%) |
| Mean difference out of 20 | 19.7000 |
| Variant differences greater than 0 | 40 |
| Variant differences less than 0 | 0 |
| Variant differences equal to 0 | 0 |
| Nonzero differences in sign test | 40 |
| Exact two-sided sign test p | 0.000000 |

Exact sign-test p value: 1.8189894035458565e-12.

## 6. By-position result

| Position | Pairs | Cut recovered | Kept recovered | Mean difference out of 20 | Greater than 0 | Less than 0 | Equal to 0 |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| B2-inside | 20 | 2 / 400 (0.50%) | 400 / 400 (100.00%) | 19.9000 | 20 | 0 | 0 |
| B2-outside | 20 | 10 / 400 (2.50%) | 400 / 400 (100.00%) | 19.5000 | 20 | 0 | 0 |

## 7. Per-pair results

| Pair | B2-inside | Cut recovered / 20 | Kept recovered / 20 | B2-outside | Cut recovered / 20 | Kept recovered / 20 | L1 cut |
| :-- | :-- | --: | --: | :-- | --: | --: | --: |
| `followup-pair-01` | `pair-v01` | 0 | 20 | `pair-v06` | 0 | 20 | 0.0 |
| `followup-pair-02` | `pair-v05` | 0 | 20 | `pair-v14` | 0 | 20 | 0.0 |
| `followup-pair-03` | `pair-v09` | 0 | 20 | `pair-v18` | 0 | 20 | 0.0 |
| `followup-pair-04` | `pair-v13` | 0 | 20 | `pair-v66` | 0 | 20 | 0.0 |
| `followup-pair-05` | `pair-v21` | 0 | 20 | `pair-v22` | 0 | 20 | 0.0 |
| `followup-pair-06` | `pair-v25` | 0 | 20 | `pair-v26` | 0 | 20 | 0.0 |
| `followup-pair-07` | `pair-v33` | 0 | 20 | `pair-v30` | 0 | 20 | 0.0 |
| `followup-pair-08` | `pair-v45` | 0 | 20 | `pair-v34` | 0 | 20 | 0.0 |
| `followup-pair-09` | `pair-v47` | 0 | 20 | `pair-v38` | 0 | 20 | 0.0 |
| `followup-pair-10` | `pair-v49` | 0 | 20 | `pair-v24` | 4 | 20 | 0.0 |
| `followup-pair-11` | `pair-v53` | 0 | 20 | `pair-v76` | 5 | 20 | 0.0 |
| `followup-pair-12` | `pair-v61` | 0 | 20 | `pair-v42` | 0 | 20 | 0.0 |
| `followup-pair-13` | `pair-v65` | 0 | 20 | `pair-v46` | 0 | 20 | 0.0 |
| `followup-pair-14` | `pair-v75` | 0 | 20 | `pair-v50` | 0 | 20 | 0.0 |
| `followup-pair-15` | `pair-v17` | 0 | 20 | `pair-v02` | 0 | 20 | 0.1 |
| `followup-pair-16` | `pair-v27` | 0 | 20 | `pair-v10` | 0 | 20 | 0.1 |
| `followup-pair-17` | `pair-v29` | 0 | 20 | `pair-v74` | 0 | 20 | 0.1 |
| `followup-pair-18` | `pair-v39` | 1 | 20 | `pair-v58` | 0 | 20 | 0.1 |
| `followup-pair-19` | `pair-v67` | 0 | 20 | `pair-v54` | 0 | 20 | 0.1 |
| `followup-pair-20` | `pair-v07` | 1 | 20 | `pair-v70` | 1 | 20 | 0.2 |

## 8. Scope and limitations

- This is a corrected confirmatory follow-up on the frozen 20 pairs. It is not a
  repair of the withdrawn numbers in record 25252400. Record 25252400 and
  erratum record 25254730 remain unchanged history.
- The cut screen uses reused saved draws under true text-matched labels. No new
  cut draw was made.
- The paired result uses one model and one frozen rule. No item, pair, condition,
  or draw was added, replaced, dropped, or padded after the freeze.
- Zero differences are excluded from the sign-test count, as fixed in the
  freeze. The report gives all positive, negative, and zero counts so the test
  count is visible.
- The analysis covers the 20 frozen pairs only. The 35 true-passing unpaired
  items are not part of the paired test.

## 9. Interpretation

All 20 frozen pairs were complete, giving 40 item differences. Kept recovery was 800 / 800 (100.00%, share 1.0000) and cut recovery was 12 / 800 (1.50%, share 0.0150). The mean paired difference (kept minus cut) was 19.7000 of 20 draws. Of the 40 item differences, 40 were greater than zero, 0 were less than zero, and 0 were equal to zero. The exact two-sided sign test used 40 nonzero differences and gave p = 0.000000 (exact value 1.8189894035458565e-12). These numbers describe the frozen 20 pairs only. They do not change records 25257889, 25252400, 25254730, or 25101790.

## 10. Files and SHA-256

| File | SHA-256 |
| :-- | :-- |
| `FOLLOWUP-REPORT.md` | `not embedded; see followup.report.metadata.json` |
| `pairs.followup.report.json` | `97e9f6cbca4fad4d8c29a819438643de90bda82bbcfec291e56c7983e7b01c32` |
| `pairs.followup.work.json` | `2f523e25ec0501e4235287d3856c71fedd6e90aeeacbe0b1c0dd99c15ef72f13` |
| `pairs.followup.raw.jsonl` | `f66eafd87103d79333c3d1d4da4a054e21005ab5299f93a17c6557eca7ab4af2` |
| `items.pairs.followup.jsonl` | `0ff45c5f75e333c020873cdd32eecf82c52298dfb4c354358c9cd177b73db0b1` |
| `items.pairs.followup.paired.jsonl` | `48b028c7cc802eb2471abdf3917510c5462dc88c591b197437e8aa3896f79c83` |
| `items.pairs.followup.manifest.json` | `a43dd5b035c6bfa688b97bc684db8d5e428097f2e0067da857adb88e80ca2585` |
| `pairs.followup.freeze.json` | `023743b60a84a2dd53a222afee73679153047062f8fd2da28332dfbebc5e8289` |
| `make_pairs_set.py` | `bb4c3db034085a2a50922d4eaf5a5aa00490e8e6f61cc6e16dd957cf11395cf3` |
| `run_pairs.py` | `5a6eabb20156ce5bc9362e97cf4da3f51e9693dafefe9b606d685c6415530da0` |
| `analyse_pairs.py` | `7e4d54e853d438499225bc2c1ea04d49b9e01175d0dd8918388efa939da7cbf7` |

The record metadata file is sent through the Zenodo deposit API and is not
uploaded as a data file.

## 11. Source records and links

- Frozen follow-up design: record 25257889, DOI `10.5281/zenodo.25257889`,
  version `pairs-v3-followup`.
- Corrected original record: record 25252400, DOI `10.5281/zenodo.25252400`,
  version `pairs-v3`, concept DOI `10.5281/zenodo.25252399`.
- Erratum: record 25254730, DOI `10.5281/zenodo.25254730`, version
  `pairs-v3-erratum`.
- Screening phase: record 25101790, DOI `10.5281/zenodo.25101790`.
- Code and data history: https://github.com/nueraresearch/Restorage-Drift.
