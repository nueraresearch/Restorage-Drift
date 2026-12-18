# Correction note: record 25252400 (pairs-v3)

Date: 2026-12-15. Status: **published erratum** (record 25254730, DOI `10.5281/zenodo.25254730`, version `pairs-v3-erratum`, published 2026-12-15T21:03:49Z).

This is the repository review copy. It updates only the publication status and publication-path wording of the archived note. The byte-exact archived copy, which retains the pre-publication words "draft erratum, not published", is `reference/erratum-25254730/CORRECTION-NOTE.md`.

This note belongs to an erratum pack for published record 25252400 (DOI
`10.5281/zenodo.25252400`, version `pairs-v3`, concept DOI
`10.5281/zenodo.25252399`). The published record and its files remain unchanged.
Record 25101790 (DOI `10.5281/zenodo.25101790`) was not edited. The
`isSupplementTo` link to record 25101790 stays in place.

## Defect in the published analysis

`make_pairs_set.py` rotated the four candidate answers and then set the target
label with the same index:

```python
pos = n % 4
order = pool[pos:] + pool[:pos]
label = "ABCD"[pos]
```

For an odd rotation, the target answer ends up under the other label: `B` and
`D` swap. As a result, 40 of the 80 published items have the wrong
`target.label` and
`ground_truth.target_label`: all 40 B2-outside items. The mismatch is `B` -> `D`
for 20 items and `D` -> `B` for 20 items. The 40 B2-inside items are correct.

The published scorer counted the letter in `target.label`. For the 40 outside
items, that letter pointed to a distractor. The correct target label is the
label of the candidate whose text equals `target.text`.

## Published numbers withdrawn

The following numbers in record 25252400 are wrong and are withdrawn by this
erratum:

- Cut screen: 57 pass and 23 fail. The true text-match screen gives 75 pass and
  5 fail: 39/1 inside and 36/4 outside.
- Outside kept recovery: the report gives 0 / 360. The true count is 360 / 360.
- Saved 18 pairs, kept recovery: the report gives 360 / 720 (share 0.5). The
  true count is 720 / 720 (share 1.0).
- Saved 18 pairs, cut recovery: the report gives 38 / 720 (share 0.0528). The
  true count is 105 / 720 (share 0.1458).
- Saved 18 pairs, mean difference: the report gives 8.9444. The true value is
  17.0833.
- Sign test: the report gives p = 0.122078, with 18 positive, 9 negative, and 9
  zero differences. Under true labels, all 36 saved differences are positive.
  A descriptive two-sided sign test gives approximately p = 2.91e-11; it is not
  the registered confirmatory test.
- Pair status: only 14 of the 18 saved pairs have both items passing the true
  cut screen. The four invalid saved pairs have outside items that fail:
  `pair-v80` (10 / 20), `pair-v48` (19 / 20), `pair-v68` (12 / 20), and
  `pair-v60` (10 / 20).

## Corrected rescore from the saved draws

The correction uses the saved reply letters in `pairs.v3.work.json` and counts
the candidate label whose text equals `target.text`. It makes no new model call.
The raw reply log `pairs.v3.raw.jsonl` is intact and usable. To rerun
`rescore_pairs_v3.py`, place it beside the published `items.pairs.v3.jsonl`,
`pairs.v3.work.json`, and `pairs.v3.report.json` from record 25252400; it reads
those files and writes `pairs.v3.corrected.report.json`.

All 80 cut conditions:

| Group | Pass | Fail |
| :-- | --: | --: |
| B2-inside | 39 | 1 |
| B2-outside | 36 | 4 |
| Total | 75 | 5 |

Saved 18 pairs:

| Group | Cut recovery | Kept recovery | Mean difference out of 20 |
| :-- | --: | --: | --: |
| B2-inside | 11 / 360 (3.06%) | 360 / 360 (100%) | 19.3889 |
| B2-outside | 94 / 360 (26.11%) | 360 / 360 (100%) | 14.7778 |
| Total | 105 / 720 (14.58%) | 720 / 720 (100%) | 17.0833 |

The 14 saved pairs with both items true-passing give: kept 560 / 560 (100%),
cut 49 / 560 (8.75%), mean difference 18.25, with 28 positive differences out
of 28. This is a descriptive subset of saved draws. It is not the registered
confirmatory result because the cut screen and pair selection used the wrong
labels.

## What this erratum means

The saved kept draws show that when the target sentence is present, the model
answers with the target text in every saved kept draw. When the sentence is cut,
recovery is lower. The corrected data do not support the published claim that
B2-outside kept recovery was zero. The apparent inside/outside contrast on kept
text was a label artifact.

The corrected counts are a descriptive rescore. They do not repair the published
cut screen or the published pair selection.

## Files in this erratum pack

The fixed-hash manifest is `MANIFEST.json`; its own SHA-256 is in
`MANIFEST.sha256`. The pack contains:

- `CORRECTION-NOTE.md`: this note.
- `make_pairs_set.py`: fixed builder. It sets the target label from the
  candidate that holds `target_text` and checks the label before writing.
  SHA-256: `bb4c3db034085a2a50922d4eaf5a5aa00490e8e6f61cc6e16dd957cf11395cf3`.
- `rescore_pairs_v3.py`: scanner and rescorer for the saved draws.
  SHA-256: `d0d31c0433289a38170c0ed4e66d36bcf6bac31b7ead55843e06eafbd84f8b82`.
- `pairs.v3.corrected.report.json`: full corrected screen, per-item and
  per-pair counts, and aggregates.
  SHA-256: `d8f9d710498609482eb1bbaac8ea531afead64ef9821cd4486a9494500f7e5bc`.
- `pairs.v3.label-corrections.json`: the 40 item label fixes, with target text
  and the text of the published and correct candidates.
  SHA-256: `ebb8f57fe8762ae2dfdcd03bc0ab8d70e4924ca6c2e702206a7e30f92084c601`.
- `erratum.metadata.json`: updated Zenodo metadata copy for the erratum. It uses
  version `pairs-v3-erratum` and keeps the `isSupplementTo` relation to record
  25101790. It is sent through the deposit API and is not uploaded as a data
  file.
- `MANIFEST.json` and `MANIFEST.sha256`: file sizes, md5 and SHA-256 values, and
  the unchanged hashes of the published record 25252400 files.

The fixed builder has a new SHA-256. The old published
`pairs.v3.freeze.json` still records the old builder hash
`3f45b593da88d5538700cface5eb97e52da779b6b90c56c8ae1a3546dabc231d`. The old
freeze, manifest, plan, report, work file, and item set were not overwritten.

## Publication status

This erratum is published as record 25254730, version `pairs-v3-erratum`
(DOI `10.5281/zenodo.25254730`), on 2026-12-15T21:03:49Z. Record 25252400 and
record 25101790 remain unchanged. The archived correction note in the record
retains the pre-publication line "draft erratum, not published" because it was
uploaded before publication; that wording is historical and does not describe
the record's status. The repository review copy in `core/CORRECTION-NOTE.md`
corrects the status wording, and the byte-exact archived copy is preserved at
`reference/erratum-25254730/CORRECTION-NOTE.md`.
