# Outside-review pack: pairs-v3 paper and erratum

This pack is for outside review of the corrected original paper and its erratum only.

- Corrected original paper: record 25252400, version `pairs-v3`, DOI `10.5281/zenodo.25252400`.
- Erratum: record 25254730, version `pairs-v3-erratum`, DOI `10.5281/zenodo.25254730`.
- Screening-phase record: 25101790, DOI `10.5281/zenodo.25101790`.

The frozen follow-up, record 25257889, is a separate companion. It is not part of this pack.

## Start here: core review files

Reviewers need only the 6 files in `core/`. Start with the one-page brief. Do not read all the source files first.

1. [REVIEW-BRIEF.md](core/REVIEW-BRIEF.md)
2. [OUTSIDE-REVIEW-INVITATION.md](core/OUTSIDE-REVIEW-INVITATION.md)
3. [OUTSIDE-REVIEW-CHECKLIST.md](core/OUTSIDE-REVIEW-CHECKLIST.md)
4. [CORRECTION-NOTE.md](core/CORRECTION-NOTE.md)
5. [pairs.v3.corrected.report.json](core/pairs.v3.corrected.report.json)
6. [pairs.v3.report.json](core/pairs.v3.report.json) (original report, for comparison)

## Reference files

The `reference/` folder holds 24 exact source files for hash checks. Use
[PACK-MANIFEST.json](PACK-MANIFEST.json) to check file paths, sizes, MD5, and
SHA-256 values. The exact archived erratum correction note is
`reference/erratum-25254730/CORRECTION-NOTE.md`; its status line retains the
pre-publication words "draft erratum, not published". The review copy in
`core/CORRECTION-NOTE.md` updates only that status wording and points to the
record 25254730, which is a published erratum.

- `reference/original-record-25252400/` holds the remaining 9 files from
  original record 25252400: `items.pairs.v3.jsonl`,
  `items.pairs.v3.manifest.json`, `pairs.v3.freeze.json`, `pairs.v3.raw.jsonl`,
  `pairs.v3.work.json`, `make_pairs_set.py`, `run_pairs.py`,
  `analyse_pairs.py`, and `register_pairs.py`.
- `reference/erratum-25254730/` holds the remaining 15 files from erratum
  record 25254730: `CORRECTION-NOTE.md` (the byte-exact archived copy),
  `MANIFEST.json`, `MANIFEST.sha256`, `pairs.v3.work.json`,
  `pairs.v3.raw.jsonl`, `pairs.v3.label-corrections.json`,
  `make_pairs_set.py`, `rescore_pairs_v3.py`, `analyse_pairs.py`,
  `register_pairs.py`, `items.pairs.v3.jsonl`, `run_pairs.py`,
  `pairs.v3.report.json`, `items.pairs.v3.manifest.json`, and
  `pairs.v3.freeze.json`.

All 10 original record files and all 16 erratum files are in this pack. Two
exact source files (the corrected and original reports) are in `core/` and the
other 24 exact source files are in `reference/`. `core/CORRECTION-NOTE.md` is a
repository review copy with the status corrected to published; the exact
archived note is in `reference/erratum-25254730/`.

The original builder `reference/original-record-25252400/make_pairs_set.py` has
8,562 bytes, MD5 `c458d39ac7af64a15d9cbb4c985aa406`, and SHA-256
`3f45b593da88d5538700cface5eb97e52da779b6b90c56c8ae1a3546dabc231d`. It
matches the original record baseline. The old copy was restored by reversing
the documented erratum patch. The corrected builder is in
`reference/erratum-25254730/make_pairs_set.py`.

## Scope note

The original record 25252400 and erratum record 25254730 were not edited. This
pack records them as published. If review finds a real issue, the response is a
new note or correction, not an edit to those records.
