# Outside-review pack: pairs-v3 paper and erratum

This pack is for outside review of the corrected original paper and its erratum only.

- Corrected original paper: record 25252400, version `pairs-v3`, DOI `10.5281/zenodo.25252400`.
- Erratum: record 25254730, version `pairs-v3-erratum`, DOI `10.5281/zenodo.25254730`.
- Screening-phase record: 25101790, DOI `10.5281/zenodo.25101790`.

The frozen follow-up, record 25257889, is a separate companion. It is not part of this pack.

## Start here

1. Read [OUTSIDE-REVIEW-INVITATION.md](OUTSIDE-REVIEW-INVITATION.md).
2. Use [OUTSIDE-REVIEW-CHECKLIST.md](OUTSIDE-REVIEW-CHECKLIST.md) to guide the check.
3. Read the original record files in `original-record-25252400/`.
4. Read the erratum files in `erratum-25254730/`.
5. Use [PACK-MANIFEST.json](PACK-MANIFEST.json) to check file sizes and hashes.

## Folder contents

### `original-record-25252400/`

All 10 files from the original published record 25252400:
- `items.pairs.v3.jsonl`
- `items.pairs.v3.manifest.json`
- `pairs.v3.freeze.json`
- `pairs.v3.report.json`
- `pairs.v3.raw.jsonl`
- `pairs.v3.work.json`
- `make_pairs_set.py`
- `run_pairs.py`
- `analyse_pairs.py`
- `register_pairs.py`

`make_pairs_set.py` has 8,562 bytes, MD5
`c458d39ac7af64a15d9cbb4c985aa406`, and SHA-256
`3f45b593da88d5538700cface5eb97e52da779b6b90c56c8ae1a3546dabc231d`. It
matches the original record 25252400 baseline. The old copy was restored by
reversing the documented erratum patch. The corrected builder is in
`erratum-25254730/make_pairs_set.py`.

### `erratum-25254730/`

All 16 files from erratum record 25254730:
- `MANIFEST.json`
- `CORRECTION-NOTE.md`
- `pairs.v3.work.json`
- `pairs.v3.raw.jsonl`
- `pairs.v3.label-corrections.json`
- `pairs.v3.corrected.report.json`
- `MANIFEST.sha256`
- `make_pairs_set.py`
- `rescore_pairs_v3.py`
- `analyse_pairs.py`
- `register_pairs.py`
- `items.pairs.v3.jsonl`
- `run_pairs.py`
- `pairs.v3.report.json`
- `items.pairs.v3.manifest.json`
- `pairs.v3.freeze.json`

## Scope note

The original record 25252400 and erratum record 25254730 were not edited. This
pack records them as published. If review finds a real issue, the response is a
new note or correction, not an edit to those records.
