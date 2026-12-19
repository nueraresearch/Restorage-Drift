# Reproducing and verifying the evidence

This guide separates three activities:

1. **Offline verification** of the arithmetic, documents and archived analyses.
2. **Deterministic rebuilds** of the PDF, DOCX and replication outputs.
3. **New data collection** with an external model provider.

Offline verification needs no API key and no network. No secret or API key is stored in this repository.

## 1. Environment

The current verification environment is:

| Requirement | Tested version / status | Used by |
| :--- | :--- | :--- |
| Python | 3.12.3 | all scripts |
| `pypdf` | 7.2.0 | page counts in `check_thresholds.py` and `build.py` |
| `python-docx` | 1.2.0 | `make_docx.py` |
| `pandoc` | 3.14 | PDF and DOCX builds |
| `pdflatex` | TeX Live 2026 (pdfTeX 3.40.29) | PDF builds |
| `kpsewhich` | kpathsea 6.4.2 | font lookup in figure builds |
| Pillow (`PIL`) | **not installed in the tested shell** | `figures/make_figures.py` only; needed for a full figure rebuild, not for `--skip-figures` |

`BUILDING.md` gives install commands for pandoc, TinyTeX and the Python packages. The scripts otherwise use only the Python standard library. On this machine, `python3` has `pypdf` and `python-docx`; `python3 build.py --skip-figures --no-archive` therefore works without Pillow. If `python3` is missing a package, use the documentation virtual environment shown in `BUILDING.md` (`~/.venvs/docs/bin/python`).

Run every command below from the repository root.

## 2. Documents and publication rebuilds

### 2.1 Rebuild the PDFs and DOCX files

```sh
python3 build.py --skip-figures --no-archive
python3 make_docx.py
```

What they do:

- `build.py` checks the metadata and derived arithmetic, then runs pandoc/pdflatex for both PDFs. It sets `SOURCE_DATE_EPOCH` and normalises each PDF trailer `/ID` so the same sources produce the same bytes. `--skip-figures` uses the committed PNG figures; `--no-archive` skips the tag/archive comparison because the working tree is being prepared for a new release.
- `make_docx.py` rebuilds both DOCX companions and pins zip and `core.xml` timestamps so they are byte-reproducible.

Expected successful output includes:

```text
=== manuscript PDF ==============================================
    -> Restorage Drift.pdf, 22 pages
=== protocol PDF ================================================
    -> Iterative-Summarization Protocol.pdf, 17 pages
=== quoted counts ===============================================
all builds finished in ...s
```

and, from `make_docx.py`, the table-fix lines followed by exit 0. In a temporary copy of the working tree, both commands exited 0 and `cmp` confirmed that the rebuilt `Restorage Drift.pdf` and `Restorage Drift.docx` were byte-identical to the current files in this tree. A full rebuild without `--skip-figures` additionally runs `figures/make_figures.py` and needs Pillow plus the fonts described in `BUILDING.md`.

### 2.2 Run the document and release checks

```sh
python3 check_thresholds.py --build
python3 release.py check
python3 simulation.py --check
python3 scripts/check-author.py
```

Expected key output:

- `check_thresholds.py --build` ends with `consistent: 7.1 thresholds, 9 cost table and every quoted count` and exits 0. It checks the documents against their arithmetic and quoted counts, including the new Proposition 4 fixture where a higher-prior rival lies below the initial floor.
- `release.py check` ends with `release: v... labels, artifact label, command prose, citation, author metadata and fold-in agree` and exits 0. The version string follows the current tree.
- `simulation.py --check` ends with `check: 36 rows, 12 with two candidates at T_d, 0 violations; the closed form matches T_A on 36/36` and exits 0.
- `scripts/check-author.py` prints `check-author: every citation and author metadata surface uses Beebe, J.B.T.` and exits 0.

`check_thresholds.py --build` is the working-tree check. The plain form below is for a tagged release after its inventory is regenerated; it checks the four binary digests and the tag inventory:

```sh
python3 check_thresholds.py
```

A clone without the deposit tag can pass `--no-archive` to skip only the tag/archive comparison. At a prepared or modified tree, expect binary digest differences until the release inventory is refreshed. Do not suppress those differences in a tagged release.

## 3. Prediction and protocol arithmetic

```sh
python3 scripts/prediction_audit.py
```

This read-only script recomputes the Section 7.1 planning lines, Prediction 1 null sensitivity, and the exact joint power of Prediction 5 under the beta-binomial dependence model. It exits 0 and prints conditional arithmetic: the Prediction 1 sensitivity, the 5a/5b/5c/7/9 rates and the Prediction 9 reference alpha are not established experimental error rates (S1 Section 7.2). Prediction 5c now uses the conservative dependence-free `p0 = .25`, giving alpha `2.95e-5`. It prints:

- per-row alpha, beta and power matching the S1 table;
- Prediction 1 support probability `.0082945` at `p0=.50`, `.0012307` at `.45`, `.0001193` at `.40`, `.00000021` at `.30`;
- Prediction 5 per-clause power `.785782`, independent joint power `.485184`, and joint power `.539329`, `.595539`, `.662043`, `.785782` at intraclass correlation `.25`, `.50`, `.75`, `1.00`.

The paired-design calibrations are separate:

```sh
python3 scripts/null_calibration.py
```

This read-only script prints provisional paired-design null results for Predictions 1, 5a, 5b, 7 and 9. None is frozen or established: the calibration becomes binding only when a later protocol version and registration fix the null generators, tie rules, candidate thresholds and script digest. It prints the exact discordant-item sign/McNemar null for Prediction 1; strict no-drift matched-start simulations for 5a (`p0 = .016` working bound) and 5b (conservative pair bound `1/4`); the shared-paraphrase `p0 = 2/3` null for Prediction 7 with the current and candidate lines; and the within-item permutation checking results for Prediction 9. The full prediction audit table, the provisional results and the three validation levels are in `PREDICTION-AUDIT.md`.

## 4. Archived empirical analyses

### 4.1 Corrected follow-up

In the prepared working tree, the completed follow-up materials live at `registration-pack/pairs-v3-followup/`. Most of `registration-pack/` is ignored by git; the immutable public source is Zenodo record `25349321` (`https://doi.org/10.5281/zenodo.25349321`, 11 files). Restore any missing files from that record before rerunning.

```sh
python3 registration-pack/pairs-v3-followup/verify_and_rerun.py
```

Expected output:

```text
OK: frozen hashes, manifest, 2400 raw rows, 120 complete conditions, and byte-identical report rebuild all pass
```

The script makes no network call and does not write the frozen files. It checks:

- design and code digests in `pairs.followup.freeze.json`;
- final raw/work MD5s against `registration-pack/osf/zenodo.followup-report.json` when that record metadata file is present;
- item and paired-set counts and digests against `items.pairs.followup.manifest.json`;
- 2,400 raw rows, 120 complete conditions with 20 draws each, and the single model name;
- a fresh report rebuilt in a temporary directory is byte-identical to `pairs.followup.report.json`.

### 4.2 Qwen replication

The nine replication files are tracked in the repository under `registration-pack/pairs-v3-replication/`.

```sh
python3 registration-pack/pairs-v3-replication/analyse_replication.py
```

This script **writes** `registration-pack/pairs-v3-replication/replication.report.json` and `review-packs/followup/REPLICATION-QWEN.md`. It reads only archived files, makes no API call, and is deterministic. Expected console output begins:

```text
wrote replication.report.json and REPLICATION-QWEN.md
primary: {'items': 8, 'cut_recovered_total': 38, 'kept_recovered_total': 160, 'positive_differences': 8, 'zero_differences': 0, 'negative_differences': 0, 'sign_test_two_sided_p': 0.0078125, 'threshold_9_pass_count': 7, 'threshold_9_fail_count': 1, ...}
```

In a temporary copy of the tree, this script exited 0 and both rewritten outputs matched the current files byte for byte. After running it in a checkout, `git diff --exit-code` should show no changes. If it does not, the archived report and note were stale.

### 4.3 Frozen checksums

The immutable sources of truth are:

- `RESEARCH-HISTORY.md` §2.3 and §5: Zenodo timestamps, file sizes, MD5/SHA-256 comparisons and traceability;
- `DEPOSIT.md`: the tagged-tree inventory and the four built-file digests;
- `review-packs/first-paper-erratum/PACK-MANIFEST.json`: bytes, MD5 and SHA-256 for all 10 original-record and 16 erratum files. The exact archived correction note is at `reference/erratum-25254730/CORRECTION-NOTE.md`; `core/CORRECTION-NOTE.md` is the status-corrected review copy and is not one of the 26 pinned record files;
- `registration-pack/osf/zenodo.erratum.json`: MD5s and metadata for record 25254730;
- `registration-pack/osf/zenodo.followup-report.json`: MD5s for completed follow-up record 25349321;
- `pairs.followup.freeze.json`, `items.pairs.followup.manifest.json`, `replication.freeze.json`, and the reports' embedded SHA-256 fields.

Spot-check the main completed data files:

```sh
sha256sum \
  registration-pack/pairs-v3-followup/pairs.followup.report.json \
  registration-pack/pairs-v3-followup/pairs.followup.raw.jsonl \
  registration-pack/pairs-v3-followup/pairs.followup.work.json \
  registration-pack/pairs-v3-followup/pairs.followup.freeze.json \
  registration-pack/pairs-v3-followup/items.pairs.followup.jsonl \
  registration-pack/pairs-v3-replication/replication.report.json \
  registration-pack/pairs-v3-replication/replication.raw.jsonl \
  registration-pack/pairs-v3-replication/replication.freeze.json
```

Expected SHA-256 values from this tree, consistent with `RESEARCH-HISTORY.md`:

| File | SHA-256 |
| :--- | :--- |
| `pairs.followup.report.json` | `97e9f6cbca4fad4d8c29a819438643de90bda82bbcfec291e56c7983e7b01c32` |
| `pairs.followup.raw.jsonl` | `f66eafd87103d79333c3d1d4da4a054e21005ab5299f93a17c6557eca7ab4af2` |
| `pairs.followup.work.json` | `2f523e25ec0501e4235287d3856c71fedd6e90aeeacbe0b1c0dd99c15ef72f13` |
| `pairs.followup.freeze.json` | `023743b60a84a2dd53a222afee73679153047062f8fd2da28332dfbebc5e8289` |
| `items.pairs.followup.jsonl` | `0ff45c5f75e333c020873cdd32eecf82c52298dfb4c354358c9cd177b73db0b1` |
| `replication.report.json` | `e6d5399bbc323c03fe81e4750e935239b456f7b2453199dec5027a3cd61b42e6` |
| `replication.raw.jsonl` | `54852a0c4ae92e1b4944c5ccde7e2cfc30e31373f661fda0295691c19263f5da` |
| `replication.freeze.json` | `863091f28f1c03f290d5dcae4604e336a8fb0be7fc2c66daa36f950c3efe32ac` |

Verify the erratum review pack against `PACK-MANIFEST.json` offline:

```sh
python3 - <<'PY'
import hashlib, json
from pathlib import Path
root = Path("review-packs/first-paper-erratum")
m = json.loads((root / "PACK-MANIFEST.json").read_text())
bad = []
for section in ("original_record_25252400", "erratum_record_25254730"):
    for rec in m[section]["files"].values():
        p = root / rec["path"]
        b = p.read_bytes() if p.exists() else b""
        if not p.exists() or len(b) != rec["bytes"] or \
           hashlib.md5(b).hexdigest() != rec["md5"] or \
           hashlib.sha256(b).hexdigest() != rec["sha256"]:
            bad.append(rec["path"])
print(len([r for s in ("original_record_25252400", "erratum_record_25254730")
           for r in m[s]["files"].values()]), "files checked;", len(bad), "mismatches")
PY
```

The current pack gives `26 files checked; 0 mismatches`. For a completed release, `check_thresholds.py` also hashes every member of the tag inventory against `DEPOSIT.md`; `--archive` additionally downloads the served Zenodo archive and verifies its MD5 before comparing it. Those archive checks need network access. The original rescore can also be checked offline from the files under `review-packs/first-paper-erratum/`; `rescore_pairs_v3.py` needs to sit beside the published items, work and report files, as `CORRECTION-NOTE.md` states.

## 5. What is deterministic, what needs the provider, and what cannot be regenerated

**Deterministic offline operations:**

- `build.py --skip-figures --no-archive` and `make_docx.py` rebuild the PDF/DOCX pair byte for byte (pinned timestamps and PDF `/ID`).
- `check_thresholds.py --build`, `release.py check`, `simulation.py --check`, `scripts/prediction_audit.py`, `scripts/check-author.py`.
- `verify_and_rerun.py` and `analyse_replication.py`: both re-analyse archived rows into reproducible reports without model calls.
- The review-pack hash check above.

**Operations that need an external provider or network:**

- New data collection with `registration-pack/pairs-v3-followup/run_pairs.py`, `registration-pack/pairs-v3-replication/run_sequential.py`, or `registration-pack/loop.py` for the proposed S1 protocol. These require provider endpoint access and environment keys such as `GROQ_API_KEY`, `GROQ_API_KEY2..4`, or `OPENAI_API_KEY`; no keys are stored here.
- Fetching records or archives from Zenodo or GitHub, `check_thresholds.py --archive`, and online release checks (`release.py check --online` / `verify`). These were not run in this offline check.

**Historical model responses cannot be regenerated reliably:**

- Model outputs are stochastic and provider/model revisions are not guaranteed to remain identical. The archived raw rows are therefore the evidence. You can re-analyse them offline, but you cannot recover the same historical draws by calling a model again.
- The completed follow-up's 2,400 raw rows (`1,600` reused cut + `800` kept: `180` reused + `620` new kept) and the qwen replication's 360 raw rows are preserved in the archived files above. The original/erratum raw rows are in `review-packs/first-paper-erratum/reference/`.
- `registration-pack/pairs-v3-replication/analyse_replication.py` generates `review-packs/followup/REPLICATION-QWEN.md`; `analyse_replication.py` output is deterministic given the frozen raws.

## 6. Contamination and item handling

Do not publish the confirmatory item text or assemble it into a public repository or prompt file. S1's contamination screen assumes the target model has not seen the confirmatory items. Publishing item text places it in future training data and defeats the screen that justifies item retention. The two unmeasured pilot sets under `registration-pack/` exercise construction and predate the current arm-share rules; they are not confirmatory items. The forty-item confirmatory set does not yet exist. It must be built under the included `Item-Construction Standard.md`, measured at q = 20, screened, paired and frozen under a manifest before any chain runs, and only after the S1 Section 7.2 null calibration. This guide does not print item text.

## 7. What this guide does not claim

- It does not claim the direct multi-cycle study has been run. S1 remains a proposed protocol with no chain data.
- It does not claim archived model responses can be recreated from prompts. Only the archived replies can be re-analysed.
- It does not replace the authoritative chronology and checksum tables in `RESEARCH-HISTORY.md`, the release inventory in `DEPOSIT.md`, or the recorded limitations in S1 and the theory paper.
